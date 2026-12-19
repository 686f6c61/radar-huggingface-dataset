# vrajneesh/Futuristic-Trading-Candles

## Resumen

Futuristic Trading Candles es un proyecto publicado en Hugging Face por el usuario vrajneesh que, pese a estar alojado en una plataforma de modelos, no es un modelo de inteligencia artificial ni contiene pesos entrenados. Se trata de un único archivo Python (`futuristic_candles.py`) que transforma barras OHLCV convencionales (de 1 segundo, 1 minuto o cualquier intervalo) en una familia de velas financieras ampliadas que muestran cómo se construyó cada vela, no solo sus cuatro valores clásicos de apertura, máximo, mínimo y cierre.

El proyecto calcula ocho representaciones distintas por vela: triángulos de volumen (base en el precio con más volumen, punta en el menos), triángulos separados para volumen en ticks alcistas y bajistas, reparto de tiempo alcista/bajista respecto a la apertura, silueta de volumen por precio, dirección de construcción de la forma (de abajo arriba, de arriba abajo o sin tendencia), líneas acumuladas de tiempo y volumen netos, perfil de volumen con POC y área de valor del 70 %, y detalles del cierre (posición en el rango, mechas, cuerpo y volumen en el cierre).

Su relevancia es acotada: es una herramienta de visualización e investigación para traders cuantitativos y analistas que quieran inspeccionar la microestructura intrabar sin construir su propio pipeline de agregación. El repositorio tiene 0 descargas, 0 likes y un tamaño de 0,0 GB, lo que indica que no contiene ficheros de pesos ni artefactos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica; es una herramienta Python de procesamiento de datos OHLCV y visualización, no un modelo de IA |
| Parametros totales | No disponible (no es un modelo entrenado) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica; el repositorio contiene código Python (`futuristic_candles.py`) y ficheros de imagen de demostración |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento. El componente técnico es un módulo Python con dos funciones principales expuestas en la API: `build_candles(df, tf_minutes)` y `plot_all(candles, bars, tf_minutes, path)`. La primera agrega las barras de entrada en velas de `tf_minutes` minutos alineadas con el inicio de sesión (por defecto 18:00 hora de Nueva York, configurable con `--session-start` y `--tz`) y devuelve una fila por vela con aproximadamente 40 columnas calculadas.

Entre las columnas de salida destacan `tri_dir`, `tri_height`, `busy`, `thin`, `up_tri_*`, `dn_tri_*`, `bull_time`, `time_net`, `bull_volume`, `bear_volume`, `vol_net`, `close_pos`, `wick_up`, `wick_dn`, `body`, `close_vol_rate`, `close_updn`, `shape_dir`, `shape_corr`, `straightness`, `vol_shift`, `poc_when`, `no_trend`, `cum_time`, `cum_vol`, `cum_time_up` y `cum_vol_up`. Adicionalmente expone `volume_profile(prices, volumes)`, que devuelve el perfil de volumen junto con POC, VAH y VAL para cualquier ventana.

Una característica técnica relevante es que todos los cálculos se realizan únicamente con las barras de la propia vela y las anteriores, sin look-ahead. La precisión de las formas de precio y del reparto de tiempo depende de la resolución de entrada: con barras de 1 segundo son exactas, mientras que con barras de 1 minuto son estimaciones.

## Capacidades

- Agregación de barras OHLCV en velas de intervalo configurable (`--tf` en minutos) alineadas a un inicio de sesión configurable.
- Cálculo de triángulos de volumen: base en el precio con mayor volumen, punta en el menor, con dirección y altura.
- Cálculo separado de triángulos para volumen en ticks alcistas y bajistas.
- Reparto del tiempo de la vela por encima y por debajo del precio de apertura.
- Silueta de volumen por precio con codificación de color respecto a la apertura y marca del cierre.
- Determinación de la dirección de construcción de la forma (abajo-arriba, arriba-abajo o sin tendencia), con métricas de rectitud, desplazamiento de volumen y momento del precio más negociado.
- Líneas acumuladas de tiempo neto y volumen neto (alcista menos bajista) desde el inicio de sesión.
- Perfil de volumen con POC y área de valor del 70 %, más posiciones de bases y puntas de triángulo.
- Detalles de cierre: posición del cierre en el rango, mechas superior e inferior, cuerpo y volumen en el cierre.
- Exportación a CSV (`--csv-out`) y generación de paneles PNG individuales (`--panels-dir`, `--dpi`).
- No incluye lógica de trading, envío de órdenes ni gestión de credenciales.

## Casos de uso

- Investigación de microestructura intrabar: un analista cuantitativo puede alimentar barras de 1 segundo y obtener, para cada vela de 6 minutos, el reparto exacto de tiempo por encima y por debajo de la apertura y la ubicación temporal del precio más negociado (`poc_when`), lo que permite estudiar patrones de absorción y rechazo que las velas clásicas ocultan.
- Construcción de features para modelos predictivos: las aproximadamente 40 columnas por vela (`time_net`, `vol_net`, `shape_corr`, `straightness`, `vol_shift`, etc.) sirven como variables de entrada en pipelines de machine learning financiero, exportables directamente con `--csv-out`.
- Validación visual de estrategias: `plot_all` genera paneles con triángulos de volumen, formas de precio y perfiles de volumen que permiten revisar manualmente si una señal de entrada coincide con una construcción de vela coherente (por ejemplo, forma construida de abajo arriba con volumen creciente).
- Análisis de perfil de volumen por sesión: la función `volume_profile(prices, volumes)` devuelve POC, VAH y VAL para cualquier ventana, útil para localizar zonas de valor y comparar la posición de las bases y puntas de triángulo respecto al área del 70 %.
- Monitorización de desequilibrio de flujo: las líneas acumuladas `cum_time` y `cum_vol` (alcista menos bajista) desde el inicio de sesión permiten detectar sesiones con presión compradora o vendedora sostenida más allá de lo que refleja el precio.
- Docencia y divulgación de análisis técnico: los paneles de demostración con datos sintéticos sirven para explicar conceptos como POC, área de valor o delta de volumen sin depender de datos de mercado con derechos.
- Integración en cuadernos de investigación: al exponerse `build_candles` y `plot_all` como funciones importables, el módulo se puede incrustar en notebooks de Jupyter para experimentación iterativa con distintos `tf_minutes` y ventanas de sesión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El proyecto no es un modelo de IA y la model card no reporta métricas de rendimiento, precisión ni comparativas cuantitativas.

## Requisitos de hardware

- VRAM: no aplica; el proyecto no carga pesos de modelo ni requiere GPU.
- GPU recomendadas: no aplica; el cálculo es de agregación y trazado sobre CPU.
- Cabe en cualquier equipo: el repositorio ocupa 0,0 GB y las dependencias se instalan con `pip install -r requirements.txt`.
- Despliegue: ejecución directa como script (`python futuristic_candles.py --demo --tf 6 --out demo.png`) o importación como módulo Python (`from futuristic_candles import build_candles, plot_all`). No hay opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo.
- Latencia y throughput: no disponibles; dependerán del volumen de barras de entrada, del intervalo `--tf` y de la resolución de los PNG generados (`--dpi`, por defecto 300 en el ejemplo de la model card).

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos o herramientas comparables de la misma categoría con datos verificables de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier expectativa de inferencia con pesos es incorrecta.
- La model card declara explícitamente que es una herramienta de visualización e investigación, sin lógica de trading, sin órdenes y sin credenciales, y que no constituye asesoramiento financiero.
- La precisión de las formas de precio y del reparto de tiempo depende de la resolución de entrada: con barras de 1 segundo son exactas, con barras de 1 minuto son estimaciones.
- Los datos de la demostración son un paseo aleatorio sintético, por lo que las formas mostradas en las imágenes no tienen significado de mercado.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en un producto.
- El repositorio tiene 0 descargas y 0 likes, sin señales de mantenimiento ni comunidad; el riesgo de abandono o de cambios incompatibles en la API es alto.
- El proyecto no incluye tests, documentación de dependencias más allá de `requirements.txt` ni garantías de compatibilidad con versiones futuras de las librerías de trazado.
- La alineación de velas depende de la zona horaria y del inicio de sesión configurados; un valor incorrecto de `--session-start` o `--tz` desplaza todas las velas y sesga los acumulados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vrajneesh/Futuristic-Trading-Candles
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios de código o demos.
