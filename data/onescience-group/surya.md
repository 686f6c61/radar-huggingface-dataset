# OneScience-Group/Surya

## Resumen

Surya es un modelo fundacional espaciotemporal para heliofísica y meteorología espacial desarrollado conjuntamente por NASA, IBM Research y la Universidad de Alabama en Huntsville. El modelo aprende la dinámica solar a partir de observaciones multi-instrumento del Solar Dynamics Observatory (SDO), combinando dos mecanismos: spectral gating y long-short attention. A partir de dos pasos temporales históricos predice imágenes solares futuras en 13 canales, y permite pronóstico autorregresivo multi-paso.

La relevancia del modelo reside en su carácter de foundation model aplicado a un dominio científico con escasez de datos etiquetados: se preentrena sobre observaciones masivas del SDO (2010-2024, aproximadamente 257 TB) y luego se ajusta fino para tareas concretas como predicción de fulguraciones solares o segmentación de regiones activas. Esto lo sitúa en la intersección entre los modelos de clima terrestre y los sistemas de alerta de meteorología espacial, un área crítica para la protección de infraestructuras satelitales y redes eléctricas.

El modelo tiene 366 millones de parámetros y opera sobre imágenes de resolución 4096x4096 en su configuración original del artículo. El repositorio de Hugging Face distribuye el código de entrenamiento, inferencia y evaluación, aunque los pesos entrenados sobre datos reales del SDO se anuncian como "próximamente disponibles" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer espaciotemporal con spectral gating y long-short attention |
| Parametros totales | 366 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de series temporales de imágenes; ventana de 2 pasos históricos y S pasos de pronóstico configurables) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentación y metadatos; el modelo no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt); checkpoints en result/checkpoints/surya.pt |

## Arquitectura y entrenamiento

Surya es un transformer espaciotemporal diseñado específicamente para datos de imagen solar multiespectral. La innovación arquitectónica principal es la combinación de spectral gating (mecanismo de compuerta sobre el dominio espectral de los canales de entrada) con long-short attention, que permite capturar dependencias tanto de corto como de largo alcance en la evolución temporal de la actividad solar. El modelo recibe una entrada de forma `[N, 2, 13, H, W]` (dos pasos temporales, 13 canales) y produce pronósticos de forma `[N, S, 13, H, W]`, donde S es el número de pasos de pronóstico configurables. Soporta predicción de un paso y pronóstico autorregresivo multi-paso.

El entrenamiento se realizó sobre datos del SDO entre 2010 y 2024: ocho canales de AIA (94, 131, 171, 193, 211, 304, 335 y 1600 Å) y cinco productos de HMI (campo magnético y velocidad Doppler). Los datos se estandarizaron a intervalos de 12 minutos, se registraron espacialmente y se normalizaron con signum-log. El volumen total de datos de entrenamiento es de aproximadamente 257 TB. No se especifica en la información disponible si hubo etapas de RLHF o DPO (poco probables en un modelo de este tipo). El repositorio incluye datos sintéticos por defecto para validar el flujo de código, y los pesos entrenados sobre datos reales se anuncian como pendientes de subida.

## Capacidades

- Predicción de imágenes solares multicanales a partir de dos pasos temporales históricos.
- Pronóstico autorregresivo multi-paso de la evolución solar.
- Procesamiento conjunto de observaciones de múltiples instrumentos (ocho canales AIA y cinco productos HMI).
- Ajuste fino para predicción de fulguraciones solares de clase M y X.
- Ajuste fino para segmentación de regiones activas solares y líneas de inversión de polaridad sobre magnetogramas.
- Análisis de errores en función del horizonte de pronóstico (lead time).
- Validación local del pipeline completo (entrenamiento, inferencia, evaluación, visualización) con datos sintéticos.
- Entrenamiento distribuido data-parallel con `torchrun`.
- No soporta tool calling, function calling, agentes ni generación de texto: es un modelo científico de imágenes, no un LLM.

## Casos de uso

- Pronóstico de dinámica solar: dado un par de imágenes SDO consecutivas (separadas 12 minutos), el modelo genera las imágenes de los siguientes pasos temporales en los 13 canales, permitiendo estudiar la evolución de regiones activas y estructuras del campo magnético.
- Investigación en meteorología espacial: el modelo permite analizar la habilidad predictiva y los errores en distintos horizontes de pronóstico (rollout forecast skill), útil para calibrar sistemas de alerta temprana de eventos solares.
- Predicción de fulguraciones solares: mediante ajuste fino de las representaciones aprendidas, se puede entrenar un cabezal de clasificación para anticipar fulguraciones de clase M y X, con aplicación directa en la protección de satélites y astronautas.
- Segmentación de regiones activas: el ajuste fino sobre magnetogramas HMI permite segmentar regiones activas y líneas de inversión de polaridad, tarea relevante para la caracterización del campo magnético solar.
- Modelado multi-instrumento del SDO: el modelo procesa de forma conjunta AIA y HMI, lo que facilita estudios que requieren correlacionar emisiones en distintas longitudes de onda con el campo magnético y la velocidad Doppler.
- Validación de pipelines de IA4S: con los datos sintéticos incluidos (`fake_data.py`), equipos de ingeniería pueden validar el flujo completo de entrenamiento, inferencia, evaluación y visualización en CPU antes de escalar a datos reales.
- Entrenamiento a escala en clústeres: el soporte de `torchrun` con 8 GPUs por nodo permite reproducir el preentrenamiento sobre los 257 TB de datos SDO en infraestructuras HPC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la existencia de un artículo ("Surya: Foundation Model for Heliophysics", NASA NTRS 20250008498) que presumiblemente contiene las métricas del modelo, pero los valores numéricos no se incluyen en la información proporcionada. Los resultados sobre datos sintéticos se indican explícitamente como validación del flujo de código y no representan los resultados del artículo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 366 millones de parámetros, el peso del modelo en precisión completa ronda 1,5 GB, pero la activación sobre imágenes de 4096x4096 y 13 canales eleva sustancialmente los requisitos de memoria.
- GPU recomendadas: se recomienda GPU o DCU. El entrenamiento con la configuración original del artículo (resolución 4096x4096, 366 millones de parámetros) requiere recursos de cómputo multi-GPU a gran escala.
- GPU de consumo: el modelo puede ejecutarse en CPU para validación del pipeline con la configuración pequeña por defecto; no se confirma que quepa en GPU de consumo para la configuración completa.
- Opciones de despliegue: el repositorio proporciona scripts propios de entrenamiento (`scripts/train.py`), inferencia (`scripts/inference.py`) y evaluación (`scripts/result.py`), así como entrenamiento distribuido con `torchrun`. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Entornos: paquetes `onescience[earth-gpu]` y `onescience[earth-dcu]` para GPU y DCU respectivamente, sobre Python 3.11.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos fundacionales espaciotemporales para heliofísica) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Los pesos entrenados sobre datos reales del SDO no están disponibles todavía en el repositorio; solo se anuncia su subida próxima. Hasta entonces, el modelo no puede usarse para inferencia real sin entrenamiento previo.
- Los datos sintéticos incluidos solo sirven para validar el flujo de código; sus resultados no representan el rendimiento del modelo.
- El modelo está entrenado exclusivamente con datos del SDO (2010-2024); su generalización a otras misiones, instrumentos o periodos fuera de ese rango no está garantizada.
- La resolución original de 4096x4096 y el volumen de datos de 257 TB implican un coste computacional elevado para reproducir el preentrenamiento.
- Al ser un modelo científico de pronóstico, existe riesgo de error acumulado en el pronóstico autorregresivo multi-paso; la model card sugiere analizar los errores por horizonte de pronóstico.
- No se documentan sesgos en el sentido de sesgos sociales, pero sí posibles sesgos de dominio derivados de la cobertura temporal y instrumental del dataset de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones de atribución y las políticas de las fuentes de datos (SDO/AIA, SDO/HMI) para uso en producción.
- El modelo no procesa lenguaje natural ni soporta interacción conversacional; no debe confundirse con un LLM pese a compartir el término "foundation model".

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/Surya
- Artículo (NASA NTRS): https://ntrs.nasa.gov/citations/20250008498
- Entorno OneCode (experiencia interactiva): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
