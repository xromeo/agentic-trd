import ccxt
import pandas as pd
import pandas_ta as ta
import mplfinance as mpf
from utils.logger import setup_logger

logger = setup_logger(__name__)

# Crear la conexión con el exchange
exchange = ccxt.binance()

# Obtener las velas más recientes
symbol = 'BTC/USDT'
timeframe = '1h'
limit = 500

try:
    ohlcv = exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
    df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
    df['datetime'] = pd.to_datetime(df['timestamp'], unit='ms')
    df.set_index('datetime', inplace=True)

except Exception as e:
    logger.error(f"Error al conectar o extraer datos: {e}")
    exit()

# --- CÁLCULO DE INDICADORES ---
df.ta.sma(length=25, append=True)   # SMA 25
df.ta.sma(length=50, append=True)   # SMA 50
df.ta.ema(length=12, append=True)   # EMA 12
df.ta.ema(length=26, append=True)   # EMA 26
df.ta.rsi(length=14, append=True)   # RSI 14

# --- MOSTRAR DATOS EN CONSOLA ---
logger.info(f"Últimas 10 velas de {symbol} - {timeframe}:")
logger.info("=" * 80)
logger.info(f"\n{df[['close', 'SMA_25', 'SMA_50', 'RSI_14']].tail(10)}")

# --- GRÁFICA CON PANEL DE RSI ---

# Indicadores para el gráfico principal
apds_main = [
    mpf.make_addplot(df['SMA_25'], color='orange', width=1.0, label='SMA 25'),
    mpf.make_addplot(df['SMA_50'], color='blue', width=1.0, label='SMA 50'),
    mpf.make_addplot(df['EMA_12'], color='purple', width=1.0, label='EMA 12'),
]

# Indicador RSI en panel separado
apds_rsi = [
    mpf.make_addplot(df['RSI_14'], panel=1, color='red', width=1.0, label='RSI 14'),
]

# Combinar todos los indicadores
all_apds = apds_main + apds_rsi

# CORRECCIÓN: panel_ratios debe coincidir con el número de paneles
# 2 paneles: Precio+Volumen (1) y RSI (2)
fig, axes = mpf.plot(
    df,
    type='candle',
    style='binance',
    title=f'{symbol} - {timeframe}',
    ylabel='Precio (USDT)',
    volume=True,
    ylabel_lower='Volumen',
    addplot=all_apds,
    figratio=(12, 8),
    panel_ratios=(4, 1),  # ← CORREGIDO: 2 paneles = 2 ratios
    
)

# Configurar límites del RSI en el segundo panel (axes[2] porque: 0=precio, 1=volumen, 2=RSI)
axes[2].set_ylim(0, 100)
axes[2].axhline(y=70, color='r', linestyle='--', alpha=0.7)
axes[2].axhline(y=30, color='g', linestyle='--', alpha=0.7)

logger.info("\nGráfica con RSI generada correctamente!")