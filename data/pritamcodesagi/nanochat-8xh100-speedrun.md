# PritamcodesAGI/nanochat-8xh100-speedrun

## Resumen

nanochat-8xh100-speedrun es un checkpoint de entrenamiento publicado por el usuario PritamcodesAGI en Hugging Face, correspondiente a una ejecución de noviembre de 2026 del proyecto nanochat de Andrej Karpathy. El repositorio contiene dos checkpoints de la misma arquitectura de 1.384 millones de parámetros: uno base tras 5.568 pasos de preentrenamiento y otro tras 466 pasos de ajuste supervisado (SFT) orientado a conversación. La arquitectura consta de 24 capas, 12 cabezas de atención, una ventana de contexto de 2.048 tokens y un vocabulario de 32.768 tokens.

El interés de esta publicación es fundamentalmente metodológico y reproducible: documenta una ejecución completa de preentrenamiento y SFT sobre ocho GPU NVIDIA H100 de 80 GB, con 5.840 millones de tokens procesados en 99,05 minutos de entrenamiento base y 9,56 minutos de SFT. Incluye además el estado del optimizador del entrenamiento base repartido en ocho ficheros por rango, lo que permite reanudar la ejecución con el código de entrenamiento correspondiente.

No se trata de un modelo listo para producción: es un checkpoint de investigación con resultados de benchmark modestos (MMLU 36,26 %, GSM8K 2,12 %), pensado para evaluación de modelos base, preentrenamiento continuado o como punto de partida para nuevos experimentos de SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (nanochat, d24) |
| Parametros totales | 1.384 millones (1.384B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos nativos en PyTorch; entrenamiento en FP8) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch nativo (`model_*.pt`) con metadatos `meta_*.json` |

Otras especificaciones relevantes: 24 capas, 12 cabezas de atención, vocabulario de 32.768 tokens. El repositorio ocupa 14,2 GB e incluye checkpoints base (4,23 GB), chat SFT (4,23 GB) y estado del optimizador base (5,74 GB en ocho ficheros de rango).

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nanochat, un transformer decoder-only de 24 capas con 12 cabezas de atención, 1.384 millones de parámetros y un vocabulario de 32.768 tokens. La ventana de contexto es de 2.048 tokens. El entrenamiento se realizó en precisión FP8 sobre ocho GPU NVIDIA H100 de 80 GB, según indican las etiquetas del repositorio y la model card.

El preentrenamiento base procesó 5.840 millones de tokens en 5.568 pasos, con un tiempo registrado de 99,05 minutos. Posteriormente se ejecutó un ajuste supervisado (SFT) de 466 pasos en 9,56 minutos. La model card no detalla la composición del dataset de preentrenamiento ni del dataset de SFT, ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica la innovación técnica concreta del run más allá del uso de FP8 y del formato de checkpoints nativo de nanochat.

Un punto crítico para la reproducibilidad: la carga de los pesos requiere el tokenizador original de la ejecución en `$NANOCHAT_BASE_DIR/tokenizer/tokenizer.pkl`, que no está incluido en el repositorio de Hugging Face. La model card advierte explícitamente que coincidir en el tamaño del vocabulario no garantiza que los IDs de token sean los mismos.

## Capacidades

- Generación de texto autorregresiva en inglés (idioma inferido del uso de benchmarks estándar en inglés; no confirmado en la model card).
- Razonamiento básico y respuesta a preguntas de conocimiento general, con rendimiento limitado según los benchmarks publicados.
- Conversación multi-turno en el checkpoint SFT, aunque con una ventana de contexto de solo 2.048 tokens.
- Evaluación de modelos base: el checkpoint base permite medir bits por byte y métricas CORE.
- Reanudación de entrenamiento: el estado del optimizador permite continuar el preentrenamiento desde el paso 5.568.
- Punto de partida para nuevos experimentos de SFT sobre la misma arquitectura.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Reproducción de experimentos de nanochat: el repositorio permite replicar el run completo sobre ocho H100 y comparar curvas de entrenamiento con el log y el archivo de W&B incluidos.
- Preentrenamiento continuado: el checkpoint base con su estado de optimizador en ocho rangos permite retomar el entrenamiento desde el paso 5.568 sin reiniciar desde cero.
- Investigación sobre eficiencia de entrenamiento en FP8: el run documenta tiempos concretos (99,05 minutos base, 9,56 minutos SFT) que sirven como referencia para estudiar el impacto de FP8 en velocidad y convergencia.
- Evaluación de modelos base pequeños: el checkpoint base es adecuado para medir bits por byte y métricas CORE en arquitecturas de ~1,4B parámetros, y comparar con otros runs de nanochat.
- Nuevos experimentos de SFT: el checkpoint base actúa como punto de partida para probar recetas de ajuste supervisado alternativas sobre la misma arquitectura y tokenizador.
- Estudio de limitaciones de contexto corto: con 2.048 tokens de ventana, el modelo sirve para analizar el impacto de contextos reducidos en tareas de conversación y QA.
- Docencia y formación: el repositorio ilustra el ciclo completo preentrenamiento → SFT → evaluación con artefactos trazables (script, log, W&B), útil en cursos de entrenamiento de LLM.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes:

| Metrica | Base, paso 5.568 | Chat SFT, paso 466 |
|---|---:|---:|
| Bits por byte de validación (evaluación en entrenamiento) | 0,717726 | 0,273101 |
| CORE (evaluación en entrenamiento) | 0,2646 | — |
| ChatCORE (evaluación en entrenamiento) | — | 0,2078 |
| ARC-Easy | — | 62,25 % (1.479/2.376) |
| ARC-Challenge | — | 48,29 % (566/1.172) |
| MMLU | — | 36,26 % (5.092/14.042) |
| GSM8K | — | 2,12 % (28/1.319) |

La model card advierte que los dos valores de bits por byte provienen de cargas de validación distintas y no son directamente comparables. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB en FP16/BF16 para los 1.384 millones de parámetros, más overhead de activaciones y KV cache para 2.048 tokens; en FP8 o cuantización de 8 bits, alrededor de 1,4 GB de pesos.
- GPU recomendadas para entrenamiento: ocho NVIDIA H100 de 80 GB, configuración usada en el run original con FP8.
- GPU para inferencia: cabe en GPU de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB) con margen amplio; también en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: el formato nativo es PyTorch (`model_*.pt`), por lo que la vía directa es el código de nanochat (`scripts.chat_cli`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; sería necesario convertir los pesos a safetensors o GGUF para usar esos ecosistemas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| nanochat-8xh100-speedrun (este) | 1,384B | 2.048 | No disponible | Hugging Face, formato PyTorch nativo |
| SmolLM2-1.7B | 1,7B | 8.192 | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Qwen2.5-1.5B | 1,5B | 32.768 | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Llama 3.2 1B | 1,2B | 131.072 | Llama 3.2 Community License | Hugging Face, safetensors y GGUF |

La comparativa se basa en el tamaño de parámetros; no hay datos de benchmarks comparables publicados en la información disponible para este modelo frente a las alternativas. Las diferencias más marcadas son la ventana de contexto (2.048 tokens frente a 8.192-131.072) y el formato de distribución (PyTorch nativo frente a safetensors/GGUF con amplio soporte de herramientas).

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier uso en producción.
- Tokenizador no incluido: los pesos no son cargables sin el `tokenizer.pkl` original de la ejecución, que no está en el repositorio; la model card advierte que coincidir en el tamaño del vocabulario no garantiza IDs de token idénticos.
- Contexto muy corto: 2.048 tokens limita tareas de razonamiento de largo alcance, documentos extensos y conversaciones multi-turno largas.
- Rendimiento bajo en tareas estándar: MMLU 36,26 % y GSM8K 2,12 % indican capacidad muy limitada en conocimiento y matemáticas; no es adecuado para producción sin un ajuste adicional sustancial.
- Riesgo de alucinación alto: al ser un modelo pequeño con preentrenamiento de solo 5.840 millones de tokens, la fiabilidad factual es baja.
- Idiomas no documentados: no se especifica qué idiomas cubre; los benchmarks son en inglés y no hay evidencia de soporte multilingüe.
- Sesgos no evaluados: no se publican análisis de sesgos ni de seguridad.
- Formato no estándar: al no distribuirse en safetensors ni GGUF, la integración con ecosistemas de inferencia habituales requiere conversión manual.
- Checkpoint de investigación: el autor lo etiqueta como `training-checkpoint`, no como modelo final listo para uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PritamcodesAGI/nanochat-8xh100-speedrun
- Checkpoint Chat SFT (d24): https://huggingface.co/PritamcodesAGI/nanochat-8xh100-speedrun/tree/main/chatsft_checkpoints/d24
- Checkpoint Base (d24): https://huggingface.co/PritamcodesAGI/nanochat-8xh100-speedrun/tree/main/base_checkpoints/d24
- Script de entrenamiento: https://huggingface.co/PritamcodesAGI/nanochat-8xh100-speedrun/blob/main/training/speedrun.sh
- Log de la ejecución: https://huggingface.co/PritamcodesAGI/nanochat-8xh100-speedrun/blob/main/logs/speedrun.log
- Archivo W&B: https://huggingface.co/PritamcodesAGI/nanochat-8xh100-speedrun/blob/main/artifacts/wandb-all-runs.tar.gz
- Revisión original: https://huggingface.co/PritamcodesAGI/nanochat-8xh100-speedrun/tree/39fa94928435e931ee345364db705fa7efbee122
- Proyecto nanochat (Karpathy): https://github.com/karpathy/nanochat
