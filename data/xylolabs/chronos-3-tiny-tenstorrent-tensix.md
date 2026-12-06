# Xylolabs/chronos-3-tiny-Tenstorrent-Tensix

## Resumen

Chronos-3-tiny para Tenstorrent Tensix es una version cuantizada del modelo de series temporales amazon/chronos-3-tiny, publicada por Xylolabs. El modelo original de Amazon es un modelo de pronostico de series temporales (time-series forecasting) que genera predicciones probabilisticas mediante una cabeza de cuantiles. Esta version adapta los pesos para ejecutarse en aceleradores Tenstorrent (arquitectura Tensix, Blackhole) usando formatos de coma flotante por bloques (BFP4 y BFP8) propios del hardware.

La relevancia de esta publicacion es la portabilidad del modelo a NPUs de Tenstorrent mediante el ecosistema tt-metal, ttnn y tt-forge. Se distribuyen dos variantes: una con proyecciones de atencion en bfloat8_b y proyecciones feed-forward en bfloat4_b (carpeta bfp4), y otra con ambas en bfloat8_b (carpeta bfp8). La cabeza de cuantiles y el resto de tensores permanecen en bf16.

El repositorio ocupa aproximadamente 0,1 GB, tiene licencia Apache 2.0 heredada del modelo base y se ejecuta con la herramienta tensix-runner del propio autor. No se dispone de informacion sobre el tamano en parametros del modelo base ni sobre su longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de pronostico de series temporales con cabeza de cuantiles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b); cabeza de cuantiles y resto en bf16 |
| Idiomas soportados | No disponible (modelo de series temporales, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/ y bfp8/) |

## Arquitectura y entrenamiento

El modelo base amazon/chronos-3-tiny es un modelo de pronostico de series temporales. La model card de esta version cuantizada describe una estructura con bloques de encoder (4 bloques), proyecciones de atencion y proyecciones feed-forward, ademas de una cabeza de cuantiles que produce 103 cuantiles por prediccion. No se detalla en la informacion disponible el numero de parametros, la composicion del dataset de entrenamiento original ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta publicacion es la cuantizacion en formatos de coma flotante por bloques para NPUs Tensix. Las matrices listadas en quant4.json se almacenan como valores bf16 sobre rejillas BFP4 o BFP8, y el resto de tensores se convierte de FP16 (modelo base) a bf16. La calibracion GPTQ se realizo con series sinteticas generadas por el exportador (receta chronos3-synthetic-v1, CC0-1.0). La validacion se hizo sobre Blackhole simulado con ttsim v1.16.0, comparando los 4 bloques del encoder dos a dos contra el modelo base en CPU, con PCC >= 0,999975, y verificando que los 103 cuantiles y la mediana del pronostico se mantienen por encima de PCC 0,99.

## Capacidades

- Pronostico de series temporales univariantes y multivariantes (columna value y columna opcional series_id en la entrada CSV).
- Generacion de pronosticos probabilisticos mediante 103 cuantiles, incluida la mediana.
- Ejecucion en aceleradores Tenstorrent Tensix (Blackhole) a traves de tt-metal, ttnn y tt-forge.
- Dos niveles de precision (BFP4 y BFP8) para ajustar el equilibrio entre fidelidad y coste computacional.
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling ni agentes; es un modelo especializado en forecasting.

## Casos de uso

- Pronostico de demanda en retail: usar la columna series_id para procesar multiples SKU en un mismo CSV y obtener cuantiles de demanda futura que alimenten la planificacion de stock.
- Prediccion de metricas operativas en infraestructura: introducir series de latencia o throughput y obtener intervalos de confianza (cuantiles) para configurar alertas y autoescalado.
- Planificacion energetica: pronosticar consumo por serie (por ejemplo, por sede o por contador) y usar la mediana y los cuantiles extremos para dimensionar capacidad.
- Analisis financiero de series temporales: generar distribuciones de pronostico sobre indicadores para escenarios de riesgo, aprovechando la salida de 103 cuantiles.
- Despliegue en hardware Tenstorrent: ejecutar el modelo en NPUs Tensix en entornos donde no se quiere depender de GPU, usando tensix-runner con la carpeta bfp4 o bfp8 segun la precision requerida.
- Investigacion en cuantizacion: comparar el comportamiento de BFP4 y BFP8 frente al modelo base en FP16 para estudiar la degradacion de pronosticos bajo formatos de bloque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica validacion reportada es de fidelidad numerica frente al modelo base:

| Comprobacion | bfp4 | bfp8 |
|---|---|---|
| PCC de los 4 bloques del encoder (dos a dos, Blackhole ttsim) | >= 0,999975 | >= 0,999975 |
| PCC de los 103 cuantiles y la mediana del pronostico | > 0,99 | > 0,99 |
| Lectura de matrices en su rejilla (host y DRAM del dispositivo) | Exacta | Exacta |

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix (Blackhole). La validacion se realizo en Blackhole simulado con ttsim v1.16.0.
- Tamano de pesos: 47,24 MiB por carpeta (bfp4 y bfp8), por lo que el modelo es muy ligero en almacenamiento.
- VRAM estimada: no aplica en el sentido de GPU; el modelo esta pensado para memoria del dispositivo Tensix. No se especifica la memoria de dispositivo necesaria.
- GPU recomendadas: no disponible. El modelo no esta orientado a GPU; el modelo base en CPU se usa solo como referencia de validacion.
- Cabe en GPU consumer: no disponible; la distribucion esta pensada para Tenstorrent, no para CUDA.
- Opciones de despliegue: tensix-runner (comando forecast), con descarga via hf download. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Formatos |
|---|---|---|---|---|---|
| Xylolabs/chronos-3-tiny-Tenstorrent-Tensix | No disponible | No disponible | Tenstorrent Tensix (Blackhole) | Apache 2.0 | safetensors BFP4/BFP8 |
| amazon/chronos-3-tiny (base) | No disponible | No disponible | CPU/GPU generica | Apache 2.0 | FP16 |
| Otros modelos de forecasting (p. ej. Chronos anteriores) | No disponible | No disponible | CPU/GPU | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo especializado en series temporales; no es un modelo de lenguaje y no admite prompts de texto ni conversacion.
- La calibracion GPTQ se hizo con series sinteticas (receta chronos3-synthetic-v1), lo que puede no representar la distribucion de datos reales del usuario.
- La validacion se realizo en Blackhole simulado (ttsim), no en hardware fisico; el comportamiento en silicio real puede diferir.
- BFP4 introduce menor precision que BFP8; para aplicaciones sensibles conviene usar la carpeta bfp8 o validar contra el modelo base.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto o idioma porque el modelo no opera sobre texto.
- Licencia Apache 2.0, que permite uso comercial, pero cada carpeta incluye su propio LICENSE y NOTICE que deben respetarse.
- Dependencia del ecosistema Tenstorrent (tt-metal, ttnn, tt-forge, tensix-runner); no hay soporte documentado para otros backends.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/chronos-3-tiny-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/amazon/chronos-3-tiny
- Codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/4316383
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion Tenstorrent: https://docs.tenstorrent.com
