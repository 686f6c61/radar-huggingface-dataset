# soumickmj/MIRTO-StRegA

## Resumen

MIRTO-StRegA es el conjunto de pesos del metodo StRegA (context-encoding variational autoencoder) entrenado por el autor del repositorio (soumickmj) dentro del proyecto MIRTO para deteccion no supervisada de anomalias en resonancias magneticas cerebrales. El modelo toma una MRI ponderada en T2, sin craneo y normalizada en espacio SRI24, y reconstruye mediante un autoencoder un mapa de tejidos (FSL FAST) como si el cerebro fuese sano; la diferencia entre la reconstruccion y el mapa real se interpreta como mapa de anomalias.

La salida por escaneo incluye un mapa de anomalias, una segmentacion binaria y una prediccion verdadera/falsa tanto por corte como por volumen completo. El modelo procesa todas las cortes (tomografia por secciones) y es determinista por diseno: la inyeccion de ruido emplea semilla fija, de modo que un mismo escaneo produce el mismo mapa en el mismo tipo de dispositivo.

Es relevante para equipos de investigacion en neuroimagen que necesitan un detector de anomalias no supervisado reproducible y autocontenido, sin necesidad de datos etiquetados de patologia. Los pesos tienen 812.295.576 parametros, ocupan 3,2 GB (safetensors de 3.249 MB) y se distribuyen exclusivamente para uso de investigacion. El pipeline es `image-segmentation` y se ejecuta a traves de la CLI `mirto` o del contenedor oficial MIRTO-containers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder variacional con context-encoding (StRegA, VAE con mapa de tejidos) |
| Parametros totales | 812.295.576 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision por cortes 2D) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16/float32, sin cuantizaciones publicadas) |
| Idiomas soportados | No aplica (vision; metadatos de idioma no disponibles) |
| Licencia | `other` (`see-page`); pesos solo para investigacion; codigo segun NOTICE; requiere FSL (no comercial) |
| Formato de pesos | safetensors (un unico `model.safetensors` de 3.249 MB) |

## Arquitectura y entrenamiento

StRegA es un autoencoder variacional con context-encoding que aprende a reconstruir el mapa de tejidos obtenido con FSL FAST de cada corte, simulando un cerebro sano. Las anomalias se detectan por residuo: lo que el autoencoder anade a la reconstruccion respecto del mapa real marca la alteracion. El modelo recibe MRI T2 sin craneo en espacio SRI24 y devuelve, ademas del mapa de anomalias, una segmentacion y clasificaciones por corte y por volumen.

Los pesos se entrenaron sobre mapas de tejidos derivados de MOOD T1 e IXI T1 y T2, con datos de 1,5 T (Guys) y 3 T (Hammersmith). No se informa del numero de tokens ni de un proceso de RLHF/DPO; el enfoque es no supervisado. La reproducibilidad se garantiza sembrando el ruido del context-encoding, de forma que un mismo escaneo produce el mismo resultado en el mismo tipo de dispositivo.

## Capacidades

- Deteccion no supervisada de anomalias en MRI cerebral a partir de imagenes T2 sin craneo en espacio SRI24.
- Reconstruccion de mapas de tejidos (FSL FAST) para comparar cerebro sano reconstruido frente al mapa real.
- Generacion de mapas de anomalias y segmentaciones binarias por corte.
- Clasificacion por corte y por volumen completo (verdadero/falso).
- Procesamiento de todas las cortes del volumen.
- Inferencia determinista por semilla de ruido fijo en un mismo tipo de dispositivo.
- Integracion mediante CLI `mirto` (fetch de pesos y de upstream, inferencia) o contenedor Docker.
- Capacidades de texto, codigo, vision general, tool calling o agentes: no disponibles (modelo especifico de neuroimagen).

## Casos de uso

- Investigacion de deteccion de anomalias cerebrales: el modelo reconstruye el mapa de tejidos sano y expone como residuo la patologia sin necesidad de etiquetariosas, adecuado para estudios exploratorios sobre datasets MOOD o IXI.
- Cribado poblacional en neurologia: permite ejecutar un volumen T2 y obtener una puntuacion verdadero/falso por volumen para priorizar casos que revisara un radiologo.
- Validacion y reproduccion de resultados: gracias a la semilla fija de ruido, un mismo escaneo arroja el mismo mapa en el mismo tipo de dispositivo, lo que facilita auditorias y comparativas entre laboratorios.
- Pipeline de preprocesado e investigacion en neuroimagen: se integra en flujos `mirto infer --method strega` tras preparar las imagenes en espacio SRI24, automatizando la generacion de segmentaciones.
- Docencia y formacion en imagen medica: muestra de forma explicita como un autoencoder reconstruye un mapa de tejidos sano y donde reside la anomalia, ideal para identificar errores de preprocesado.
- Evaluacion de nuevas cohortes T2: el modelo, entrenado con datos de 1,5 T y 3 T, sirve como detector base no supervisado para validar la calidad de una nueva adquisicion.

## Benchmarks y rendimiento

"No se han publicado resultados de benchmarks en la informacion disponible." La model card remite a la documentacion de resultados del proyecto (`docs/results.md` del repositorio MIRTO), sin cifras detalladas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada (la unica referencia es el tamano de repositorio de 3,2 GB).
- GPU recomendadas: no disponible; el modelo procesa cortes y las dependencias incluyen FSL, pero no se detallan GPU especificas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: CLI `mirto` (`mirto weights fetch --method strega`, `mirto upstream fetch --method strega`, `mirto infer --method strega`) o contenedor `soumickmj/MIRTO-containers`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIRTO-StRegA | 812.295.576 | No disponible | Deteccion de anomalias en MRI cerebral (T2, SRI24) | Investigacion / `see-page` | Hugging Face (repo 3,2 GB) |
| StRegA (autores originales) | No disponible | No disponible | Deteccion de anomalias en MRI cerebral | Codigo en github.com/soumickmj/StRegA | Repositorio publico |
| Otros detectores de anomalias en MRI | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |

No se han proporcionado datos de otros modelos comparables que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- Restriccion de uso: los pesos son solo para investigacion; el codigo se rige por el archivo NOTICE y el uso requiere FSL, cuya licencia tambien es no comercial.
- Entrenado con MOOD (T1) e IXI (T1, T2) a 1,5 T y 3 T: el comportamiento puede degradarse en otras secuencias, intensidades de campo o espacios distintos a SRI24.
- Entrada muy especifica: requiere MRI T2 sin craneo en espacio SRI24; MIRTO realiza el preprocesado, pero errores en esa preparacion afectan al resultado.
- Determinismo limitado: la reproducibilidad exacta se garantiza solo en el mismo tipo de dispositivo.
- Riesgo de sesgo por la composicion de los datasets de entrenamiento, no documentada en la informacion proporcionada.
- Riesgo de falsos positivos y negativos en deteccion de anomalias; no se aportan metricas de rendimiento en la informacion disponible.
- No es una herramienta diagnostica: no se han validado clinicamente los pesos y la documentacion la describe como investigacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/soumickmj/MIRTO-StRegA
- Repositorio de codigo del proyecto MIRTO: https://github.com/soumickmj/MIRTO
- Resultados del proyecto: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md
- Codigo original de StRegA: https://github.com/soumickmj/StRegA
- Paper de MIRTO: https://arxiv.org/abs/2610.02136
- Paper de StRegA: https://arxiv.org/abs/2201.13271
- Contenedor MIRTO: https://huggingface.co/soumickmj/MIRTO-containers
