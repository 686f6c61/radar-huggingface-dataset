# vrajneesh/Futuristic-Trading-Candles

## Resumen

Futuristic Trading Candles es una utilidad de codigo abierto escrita en Python que transforma barras OHLCV convencionales (de 1 segundo, 1 minuto o cualquier intervalo) en una familia ampliada de representaciones graficas de velas financieras. No se trata de un modelo de inteligencia artificial ni de una red neuronal: es una libreria de analisis y visualizacion de datos de mercado desarrollada por el usuario vrajneesh y publicada en Hugging Face bajo la etiqueta de repositorio de modelos, aunque su contenido es codigo fuente y no pesos entrenados.

El problema que aborda es la perdida de informacion que sufren las velas japonesas clasicas, que solo codifican apertura, maximo, minimo y cierre. La herramienta anade dimensiones como el perfil de volumen por precio, el reparto temporal entre territorio alcista y bajista dentro de cada vela, la forma de la distribucion de volumen y su direccion de construccion, ademas de lineas acumuladas de tiempo y volumen netos. Todo se calcula exclusivamente con las barras de la propia vela y las anteriores, sin look-ahead.

Es relevante para traders cuantitativos, investigadores de microestructura de mercado y desarrolladores que construyen paneles de analisis tecnico, porque ofrece una capa de features interpretables (alrededor de 40 columnas por vela) que pueden alimentar estudios posteriores o servir de base visual para entender como se formo cada barra. El repositorio no incluye pesos, arquitectura de red ni contexto de modelo; su tamano es de 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (utilidad Python de analisis de datos, no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (documentacion en ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (codigo fuente Python; entrada CSV con columnas `ts,o,h,l,c,v`) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento. El proyecto es un unico archivo Python (`futuristic_candles.py`) acompanado de un `requirements.txt` y un conjunto de imagenes de demostracion. La logica se organiza en dos funciones principales expuestas en la API: `build_candles(df, tf_minutes)` genera una tabla con una fila por vela y aproximadamente 40 columnas de features, y `plot_all(candles, bars, tf_minutes, path)` produce la visualizacion multipanel.

El calculo se apoya en agregaciones sobre barras de alta frecuencia: triangulos de volumen (base en el precio con mas volumen, punta en el de menos), triangulos separados para volumen en ticks alcistas y bajistas, reparto de tiempo por encima y por debajo de la apertura, silueta volumen-precio, direccion de construccion de la forma (ascendente, descendente o sin tendencia), rectitud, desplazamiento de volumen y momento del precio mas negociado, ademas de lineas acumuladas de tiempo y volumen netos desde el inicio de sesion. Las velas se alinean al inicio de sesion configurable (por defecto 18:00 hora de Nueva York, ajustable con `--session-start` y `--tz`) mas multiplos de `--tf` minutos. La precision de las formas y del reparto temporal es maxima con barras de 1 segundo y estimada con barras de 1 minuto.

## Capacidades

- Conversion de barras OHLCV en velas enriquecidas con triangulos de volumen y direccion del triangulo.
- Calculo de triangulos de volumen diferenciados para ticks alcistas y bajistas.
- Reparto temporal alcista/bajista dentro de cada vela (tiempo por encima y por debajo de la apertura).
- Generacion de siluetas volumen-precio con coloracion por encima y por debajo de la apertura y marca del cierre.
- Deteccion de la direccion de construccion de la forma (ascendente, descendente, sin tendencia) con metricas de rectitud, desplazamiento de volumen y momento del precio mas negociado.
- Lineas acumuladas de tiempo neto y volumen neto desde el inicio de sesion.
- Metricas de detalle de cierre: posicion del cierre en el rango, mechas, cuerpo y volumen en el cierre.
- Exportacion de resultados a CSV (`--csv-out`) y generacion de PNG por panel con DPI configurable.
- Ejecucion en modo demostracion con datos sinteticos de paseo aleatorio (`--demo`).
- No incluye tool calling, razonamiento multi-paso, capacidades multilingues, vision, audio ni modo de pensamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Investigacion de microestructura: usar las features de reparto temporal y volumen neto para estudiar como se distribuye la actividad compradora y vendedora dentro de cada barra de 1 segundo en un activo concreto, aprovechando que el calculo no emplea look-ahead.
- Construccion de paneles de analisis tecnico: generar imagenes multipanel de alta resolucion (`--dpi 300`) para revisiones diarias de sesion, con cada panel mostrando una dimension distinta de la formacion de la vela.
- Ingenieria de features para modelos predictivos: exportar las aproximadamente 40 columnas por vela a CSV y alimentar con ellas modelos supervisados de clasificacion o regresion, ya que las features son interpretables y se calculan solo con datos pasados.
- Deteccion de divergencias entre tiempo y volumen: comparar las lineas acumuladas de tiempo neto (fina) y volumen neto (gruesa) para identificar sesiones en las que el precio sube con poco volumen o baja con mucho, un patron clasico de agotamiento.
- Analisis de calidad de ejecucion: examinar el volumen en el cierre y la posicion del cierre en el rango para evaluar como se comporta el flujo en los ultimos instantes de cada intervalo, util en estudios de impacto de mercado.
- Docencia y divulgacion: emplear el modo `--demo` con datos sinteticos para explicar visualmente la diferencia entre una vela clasica y una vela con informacion de volumen y tiempo, sin necesidad de datos reales.
- Prototipado rapido de visualizaciones: integrar `build_candles` y `plot_all` en cuadernos o scripts existentes para generar graficos personalizados de una sesion concreta a partir de un CSV propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es una utilidad de CPU que procesa DataFrames y genera graficos con la libreria de plotting correspondiente al `requirements.txt`.
- VRAM estimada: no aplica (0 GB).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer; el cuello de botella es la memoria RAM y el tiempo de CPU al procesar barras de 1 segundo de sesiones largas.
- Despliegue: ejecucion directa con `python futuristic_candles.py` o importacion como modulo (`from futuristic_candles import build_candles, plot_all`); no se contemplan servidores de inferencia como vLLM, llama.cpp, Ollama o TGI porque no hay modelo que servir.
- Latencia y throughput: no disponibles; dependen del volumen de barras de entrada y del DPI de salida.

## Comparativa con modelos similares

| Herramienta | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Futuristic Trading Candles | Utilidad Python | Velas enriquecidas con volumen, tiempo y forma | no disponible | Hugging Face (repo de 0,0 GB, 0 descargas) |
| Librerias clasicas de plotting financiero (por ejemplo mplfinance) | Libreria Python | Velas OHLCV estandar | habitualmente BSD/MIT | PyPI |
| Plataformas de analisis de volumen (perfil de volumen comercial) | Software propietario | Perfil de volumen por precio | propietaria | Comercial |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa de rendimiento con alternativas, al no existir benchmarks publicados ni tratarse de un modelo con parametros comparables.

## Limitaciones y advertencias

- Herramienta exclusivamente de visualizacion e investigacion: no contiene logica de trading, no envia ordenes y no gestiona credenciales.
- No constituye asesoramiento financiero; el autor lo indica explicitamente en la model card.
- La demo utiliza datos sinteticos de paseo aleatorio, por lo que las formas mostradas en las imagenes no tienen significado de mercado.
- La precision de las formas de precio y del reparto temporal depende de la frecuencia de las barras: es maxima con 1 segundo y estimada con 1 minuto.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de integrarlo en productos.
- El repositorio no registra descargas ni likes y su tamano es de 0,0 GB, lo que sugiere un proyecto muy incipiente sin validacion externa.
- No hay documentacion en castellano; la model card esta en ingles.
- Al no ser un modelo de lenguaje, no ofrece garantias de sesgo, alucinacion o comportamiento linguistico; los riesgos se limitan a posibles errores de calculo en las agregaciones y a la calidad de los datos de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/vrajneesh/Futuristic-Trading-Candles
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
