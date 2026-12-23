# Renesas/SigLIP-so400m-patch14-384

## Resumen

SigLIP-SO400M-patch14-384 es un modelo dual-encoder de vision y lenguaje desarrollado originalmente por Google, aquí redistribuido por Renesas en formato GGUF y optimizado para su plataforma de hardware X5H con acelerador NPU. No es un modelo generativo: produce embeddings L2-normalizados de imágenes y textos que se comparan mediante producto escalar con una escala y un sesgo aprendidos, seguidos de activación sigmoide, lo que permite clasificación de imágenes zero-shot y emparejamiento imagen-texto.

La arquitectura combina un Vision Transformer (ViT) de 27 capas con parches de 14x14 sobre imágenes de 384x384 (729 parches) y un encoder de texto Transformer también de 27 capas con vocabulario SentencePiece de 32.000 tokens y longitud máxima de 64 tokens. La dimensión oculta es 1152, con 16 cabezas de atención y dimensión de cabeza 72.

Su relevancia actual radica en que demuestra el despliegue de un modelo de visión-lenguaje de gran tamaño (SO400M) sobre NPU embebida con cuantización W4A16 y FP16, con latencias medidas en placa (396 ms para el encoder visual y 43 ms para el de texto en FP16). Es un caso práctico de inferencia en el borde para tareas de clasificación y recuperación multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-encoder: ViT (encoder visual) + Transformer (encoder de texto), similitud por producto escalar con escala/sesgo aprendidos y activación sigmoide |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto (MAX_TEXT_SEQ_LEN); imagen de 384x384 con 729 parches |
| Tipos de cuantizacion | FP16 y W4A16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mmproj-siglip-f16.gguf) y grafos precompilados para NPU (siglip-ve-w4a16, siglip-te-w4a16) |

## Arquitectura y entrenamiento

SigLIP (Sigmoid Loss for Language Image Pre-Training) sustituye la pérdida contrastiva softmax habitual por una pérdida sigmoide independiente por par imagen-texto, lo que permite entrenar sin normalización global sobre el lote y mejora la eficiencia del preentrenamiento. El modelo aquí presente es la variante SO400M con parches de 14 y resolución 384, con HIDDEN_SIZE 1152, INTERMEDIATE_SIZE 4304, 16 cabezas y 27 capas en ambos encoders.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (en un modelo dual-encoder de este tipo no aplica el ajuste por preferencias). La innovación destacable en esta redistribución es la compilación de grafos para la NPU de la plataforma Renesas X5H, con runners específicos para FP16 y W4A16 y gestión de estado de la NPU (es necesario reiniciar la placa al alternar entre variantes FP16 y W4A16 porque la ejecución de W4A16 corrompe el estado interno de la NPU y provoca NaN en ejecuciones posteriores en FP16).

## Capacidades

- Clasificación de imágenes zero-shot mediante similitud imagen-etiqueta.
- Emparejamiento imagen-texto y recuperación multimodal (image-text retrieval).
- Generación de embeddings L2-normalizados para búsqueda vectorial.
- Procesamiento por lotes de imágenes (modo batch con `-L`) y de prompts (modo batch con `-f`).
- Inferencia sobre NPU embebida con cuantización W4A16 y FP16.
- No es un modelo generativo: no produce texto, no tiene tool calling, no soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (el vocabulario SentencePiece de 32.000 tokens no garantiza cobertura multilingüe declarada).

## Casos de uso

- Clasificación automática de imágenes en el borde: el modelo permite etiquetar imágenes en la propia placa X5H sin conexión a la nube, usando similitud con un conjunto de etiquetas de texto predefinidas; la latencia medida (396 ms encoder visual + 43 ms encoder de texto en FP16) es adecuada para flujos de inspección o vigilancia con requisitos de tiempo real moderados.
- Recuperación de imágenes por descripción textual: generando embeddings de imagen y de consultas de texto, se puede construir un índice vectorial para búsqueda semántica sobre catálogos de producto o archivos fotográficos.
- Moderación de contenido visual: comparar imágenes contra etiquetas de categorías sensibles para filtrar contenido en plataformas con procesamiento local.
- Inspección industrial en línea de producción: clasificación zero-shot de piezas o defectos sin reentrenamiento, aprovechando la cuantización W4A16 para reducir el uso de memoria DDR de la NPU.
- Sistemas de accesibilidad: descripción de escenas mediante emparejamiento con etiquetas o frases predefinidas en dispositivos embebidos.
- Filtrado y organización de archivos multimedia: agrupación automática de imágenes por categorías semánticas en dispositivos de almacenamiento con NPU integrada.
- Clasificación de documentos escaneados o formularios: emparejamiento de imágenes de documentos con etiquetas de tipo documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, ImageNet zero-shot, etc.) en la información disponible. Los únicos datos de rendimiento son las latencias medidas en la placa Renesas X5H:

| Precision | Dispositivo | Latencia VE (ms) | Latencia TE (ms) | DDR NPU (MB) |
|---|---|---|---|---|
| FP16 | NPX6 | 396.0 | 43.0 | 1708.04 |

No hay datos de latencia o memoria para la variante W4A16 en la información proporcionada.

## Requisitos de hardware

- VRAM/DD: la variante FP16 consume 1708.04 MB de DDR de la NPU en la placa X5H. No se dispone de datos de memoria para W4A16.
- Hardware objetivo: placa Renesas X5H con SDK v4.32.0 o v4.34.0 y NPU NPX6 (14 núcleos de firmware NPU).
- No cabe en GPU consumer estándar: los runners están compilados específicamente para la NPU de la X5H (dispositivo `/dev/snps/arcnet0/app0`).
- Opciones de despliegue: runners propios `siglip-runner` (FP16) y `siglip-w4a16-runner` (W4A16), instaladores `siglip-runner-3.0.0-Linux.sh` y `siglip-w4a16-runner-3.0.0-Linux.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: 396 ms (encoder visual) + 43 ms (encoder de texto) en FP16 sobre NPX6. Throughput no disponible.
- Requisitos operativos: ciclo de alimentación por USB serial antes del primer uso o tras cualquier cuelgue de la NPU; ejecutar `setup_npu.sh` exactamente una vez tras cada ciclo de alimentación; no alternar FP16 y W4A16 en el mismo arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Licencia | Formato | Plataforma |
|---|---|---|---|---|---|
| Renesas/SigLIP-so400m-patch14-384 | No disponible (SO400M) | 64 tokens | Apache 2.0 | GGUF + grafos NPU | NPU Renesas X5H |
| google/siglip-so400m-patch14-384 | No disponible (SO400M) | 64 tokens | Apache 2.0 | Safetensors (original) | GPU/CPU genérica |
| CLIP ViT-L/14 (referencia de la categoría) | ~428M | 77 tokens | MIT (según variante) | Safetensors/ONNX | GPU/CPU genérica |

La comparativa cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada. La diferencia principal de la versión de Renesas es el empaquetado GGUF y los grafos compilados para NPU, no cambios en los pesos del modelo base.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; solo calcula puntuaciones de similitud.
- Longitud máxima de texto de 64 tokens, lo que limita las descripciones largas; el runner rellena hasta 64 tokens y coloca EOS (ID 1) en la posición 63.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí hay riesgo de clasificaciones erróneas en dominios alejados de los datos de preentrenamiento.
- Sesgos conocidos: no se documentan en la información disponible; hereda los sesgos del modelo base de Google.
- Idiomas soportados no declarados; el vocabulario SentencePiece de 32.000 tokens no garantiza cobertura multilingüe.
- Restricciones operativas importantes: la ejecución de W4A16 corrompe el estado de la NPU y provoca NaN en FP16 posterior; es obligatorio reiniciar la placa al cambiar de variante. `setup_npu.sh` no debe ejecutarse más de una vez sin reiniciar.
- Dependencia de hardware propietario (Renesas X5H, SDK v4.32.0/v4.34.0); no es desplegable en GPU convencional con los runners incluidos.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue está condicionado por el SDK y los binarios de Renesas.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Renesas/SigLIP-so400m-patch14-384
- Modelo base: https://huggingface.co/google/siglip-so400m-patch14-384
