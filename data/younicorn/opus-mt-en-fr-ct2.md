# Younicorn/opus-mt-en-fr-CT2

## Resumen

opus-mt-en-fr-CT2 es una conversión a CTranslate2 del modelo de traducción automática Helsinki-NLP/opus-mt-en-fr, publicada por el usuario Younicorn. Se trata de un modelo de traducción neuronal inglés-francés derivado de la familia OPUS-MT de la Universidad de Helsinki, empaquetado en dos carpetas con precisiones distintas (float16 e int8_float16) para su uso con la librería CTranslate2, orientada a inferencia eficiente en CPU y GPU.

El modelo resuelve la tarea de traducción automática directa inglés-francés con un tamaño de repositorio de 0,2 GB, lo que lo hace adecuado para despliegues ligeros en entornos con recursos limitados. La conversión a CTranslate2 permite seleccionar el tipo de cómputo en el momento de la carga, ofreciendo flexibilidad entre precisión y velocidad sin necesidad de descargar artefactos adicionales.

Es relevante porque demuestra el flujo habitual de optimización de modelos OPUS-MT para producción: conversión a un runtime especializado, cuantización a int8 y publicación de métricas de calidad (chrF) y rendimiento medidas en hardware consumer (RTX 4070 Ti). El modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (OPUS-MT, derivado de Marian NMT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (carpeta float16); tipos int8 (carpeta int8_float16) |
| Idiomas soportados | ingles y frances (par en-fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (modelo convertido, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Helsinki-NLP/opus-mt-en-fr pertenece a la familia OPUS-MT, basada en la arquitectura Transformer encoder-decoder de Marian NMT, entrenada sobre corpus paralelos del proyecto OPUS. La versión publicada aquí es una conversión a CTranslate2 que preserva los pesos del modelo original y los reorganiza para inferencia optimizada.

La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino adicional con RLHF o DPO. La única información técnica de entrenamiento disponible es que se trata de un fine-tune del modelo base Helsinki-NLP/opus-mt-en-fr según las etiquetas de Hugging Face. La innovación principal de esta publicación es el empaquetado en dos carpetas con precisiones distintas y la medición de calidad y rendimiento en hardware consumer.

## Capacidades

- Traducción automática inglés-francés en ambas direcciones según el modelo base en-fr.
- Inferencia en CPU y GPU mediante CTranslate2 con CUDA.
- Selección dinámica del tipo de cómputo en la carga del modelo (float16, bfloat16, int8, etc.).
- Ejecución con dos artefactos separados: float16 (154 MB) e int8_float16 (80 MB).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al par inglés-francés.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales y guías de inglés a francés con una calidad medida de 62,13 chrF en el conjunto wmt-en-fr, adecuada para documentación interna o borradores que luego se revisan.
- Localización de interfaces y textos cortos: con 118 frases por segundo en GPU, es viable traducir cadenas de interfaz o mensajes de aplicación en lotes pequeños con baja latencia.
- Procesamiento por lotes de correos o tickets: la carpeta int8_float16 (80 MB) permite desplegar el modelo en servidores modestos para traducir volúmenes moderados de texto de soporte.
- Traducción en tiempo real en aplicaciones de chat: la velocidad de 104-118 frases por segundo en una RTX 4070 Ti permite integrar el modelo en un servicio de mensajería con respuesta casi instantánea.
- Pipeline de análisis de contenido: traducción previa de corpus en inglés a francés para alimentar sistemas de búsqueda, clasificación o análisis de sentimiento en francés.
- Despliegue en entornos sin GPU: la carpeta float16 carga también en CPU con tipos int8 e int16 (Intel), lo que permite usarlo en servidores sin acelerador para tareas de traducción no críticas.
- Prototipado de sistemas de traducción: como base ligera para experimentar con CTranslate2 y comparar precisiones antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | float16 | int8_float16 |
|---|---|---|
| Calidad (wmt-en-fr, chrF) | 62,13 | 61,94 |
| Velocidad (GPU, frases/s) | 118,0 | 104,0 |
| Memoria del proceso (carga ligera) | 601 MB | 825 MB |
| Tamano en disco | 154 MB | 80 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA. La memoria indicada corresponde a carga ligera; lotes mayores consumen más memoria. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 601 MB para float16 y 825 MB para int8_float16 en carga ligera; lotes mayores incrementan el consumo.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; las mediciones se hicieron en una RTX 4070 Ti (12 GB), pero el modelo cabe holgadamente en GPUs consumer de gama media y baja.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM libre; también funciona en CPU.
- Opciones de despliegue: CTranslate2 (librería nativa), con soporte CUDA y CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 118 frases/s (float16) y 104 frases/s (int8_float16) en GPU RTX 4070 Ti; no se reportan cifras de latencia por frase ni throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Formato |
|---|---|---|---|---|---|
| opus-mt-en-fr-CT2 (este) | no disponible | no disponible | 62,13 chrF (float16) | Apache 2.0 | CTranslate2 |
| Helsinki-NLP/opus-mt-en-fr | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | PyTorch/safetensors |
| Otros OPUS-MT en-fr convertidos a CTranslate2 | no disponible | no disponible | no disponible | Apache 2.0 | CTranslate2 |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de benchmarks ni especificaciones de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un modelo de traducción entrenado con corpus OPUS, puede heredar sesgos de género y culturales de esos datos.
- Riesgo de alucinación: en traducción automática el riesgo se manifiesta como omisiones, adiciones o traducciones incorrectas, especialmente en textos largos o dominios especializados.
- Limitaciones de contexto o idioma: solo cubre el par inglés-francés; la longitud máxima de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del modelo base Helsinki-NLP/opus-mt-en-fr.
- Caveats para producción: las métricas se midieron en un único conjunto (wmt-en-fr) y un único hardware; el rendimiento puede variar en otros dominios y configuraciones. La memoria de 825 MB para int8_float16 es superior a la de float16 (601 MB), un dato a tener en cuenta al elegir precisión. El repositorio tiene muy pocas descargas (36) y ningún like, lo que indica una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-fr-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr
- CTranslate2: https://github.com/OpenNMT/CTranslate2
