# wejyy888/Qwen3.5-0.8B-PureText-ZH-EN

## Resumen

Qwen3.5-0.8B-PureText-ZH-EN es un derivado text-only del modelo Qwen/Qwen3.5-0.8B, publicado por el usuario wejyy888 en Hugging Face. No se trata de un modelo entrenado desde cero ni de un fine-tune con nuevos datos: es una conversión estructural que elimina la torre de visión, los pesos MTP (multi-token prediction) y todos los tokens especiales de imagen, grounding, audio y TTS del modelo original, y poda el vocabulario de 248.320 filas a 182.684 tokens reales (con padding hasta 182.784 filas por alineación). Los pesos de cada token retenido se conservan exactamente igual que en el modelo fuente.

El resultado es un checkpoint de 685.284.160 parámetros (aproximadamente 1,3 GiB en safetensors BF16) que ocupa un 26 % menos de filas de embedding que el original y que mantiene intacta la tokenización en chino e inglés tras el remapeo de IDs. La arquitectura subyacente es la de Qwen3.5, que combina capas de atención lineal con atención estándar (el autor menciona capas de linear-attention que caen a un path puro de PyTorch si no se instalan `causal-conv1d` y `flash-linear-attention`).

Su relevancia es acotada pero clara: sirve como caso de estudio de poda de vocabulario sin pérdida medible en una tarea concreta (clasificación de intención en búsqueda de e-commerce chino, con 81,0 % de accuracy y 97/100 de coincidencia por fila frente al modelo sin podar) y como checkpoint base más ligero para despliegues de solo texto en zh/en. El autor advierte que conviene una etapa corta de continued-pretraining o SFT antes de usarlo en producción para adaptarse al vocabulario reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con capas de atención lineal (linear-attention) y atención estándar; clase `Qwen3_5ForCausalLM` |
| Parametros totales | 685.284.160 |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | chino (zh) e inglés (en); otros idiomas decodifican por byte fallback con más tokens |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), ~1,3 GiB; repositorio de 1,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y aplica una conversión puramente estructural: pasa de `Qwen3_5ForConditionalGeneration` a `Qwen3_5ForCausalLM`, elimina la torre de visión y los pesos MTP, y suprime los tokens especiales visuales, de grounding, audio y TTS. La poda de vocabulario reduce de 248.320 filas a 182.684 tokens reales, con padding hasta 182.784 filas; las filas de padding se inicializan a cero para que no puedan producir logits altos inválidos. Los IDs del tokenizer se remapean y se conserva `old2new.json` para convertir datasets ya tokenizados.

No se realizó ningún entrenamiento adicional: los pesos de cada ítem de vocabulario retenido son idénticos a los del modelo fuente, y el autor verifica que los logits de los tokens retenidos coinciden exactamente con el modelo original en su test de comparación. La innovación técnica, por tanto, es de ingeniería de checkpoint (poda de vocabulario con preservación exacta de pesos y remapeo de tokenizer), no de entrenamiento. El script de conversión está en `prune_qwen35_zh_en.py`. Las capas de atención lineal usan un path puro de PyTorch si no están instaladas `causal-conv1d` y `flash-linear-attention`; el autor recomienda instalar ambas para acelerar entrenamiento e inferencia.

## Capacidades

- Generación de texto conversacional en chino e inglés, con la plantilla de chat del modelo original (`apply_chat_template`).
- Clasificación de intención y otras tareas de comprensión textual; el autor valida clasificación de intención de búsqueda en e-commerce chino con tres clases (LIVE / BRAND / ITEM).
- Tokenización zh/en preservada exactamente tras el remapeo de IDs, lo que permite reutilizar datasets tokenizados previa conversión con `old2new.json`.
- Decodificación correcta de otros idiomas mediante byte fallback, aunque con mayor consumo de tokens.
- Solo texto: no acepta imagen, vídeo, audio ni TTS.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible (las capacidades multimodales fueron eliminadas en la conversión).

## Casos de uso

- Clasificación de intención en búsqueda de e-commerce: el autor ya valida esta tarea con 100 consultas y tres clases, con 81,0 % de accuracy y macro-F1 de 79,8 %. Adecuado porque el checkpoint conserva el comportamiento del modelo fuente en esta tarea (97/100 de coincidencia por fila).
- Clasificación y enrutado de consultas en chino e inglés: al mantener la tokenización exacta en ambos idiomas, se puede usar para etiquetar tickets, correos o consultas de soporte con un modelo de menos de 700 M de parámetros.
- Base para fine-tuning ligero en dominios zh/en: el tamaño reducido (1,3 GiB en BF16) permite iterar rápido en una sola GPU consumer tras una etapa corta de SFT recomendada por el autor.
- Despliegue en entornos con memoria limitada: al eliminar la torre de visión y los pesos MTP, el checkpoint es más pequeño que el original y encaja en escenarios de solo texto donde no se necesita multimodalidad.
- Extracción de etiquetas y normalización de texto en pipelines de datos: útil para preprocesar corpus zh/en con un modelo causal pequeño, siempre que se acepte la recomendación de un SFT previo.
- Conversión de datasets tokenizados existentes: el archivo `old2new.json` permite remapear datasets ya tokenizados con el vocabulario original y reutilizarlos con este checkpoint sin retokenizar.
- Estudio y reproducción de poda de vocabulario: el script `prune_qwen35_zh_en.py` y la validación publicada sirven como referencia metodológica para quien quiera podar vocabularios de otros modelos.

## Benchmarks y rendimiento

El autor publica una única evaluación: clasificación de intención en consultas de búsqueda en vivo de e-commerce chino, con 100 consultas, 3 clases, decodificación greedy, máximo 256 tokens nuevos, bajo transformers 5.2.0.

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| LIVE | 84,2 % | 53,3 % | 65,3 % |
| BRAND | 93,1 % | 90,0 % | 91,5 % |
| ITEM | 73,1 % | 95,0 % | 82,6 % |

Accuracy global 81,0 %, macro-F1 79,8 % y 97/100 de coincidencia por fila con el modelo fuente sin podar bajo el mismo prompt. El autor concluye que la poda de vocabulario no causó degradación medible en esta tarea. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GiB en BF16 solo para pesos; con overhead de activaciones y KV cache, un presupuesto de 2-3 GiB es razonable para contextos moderados (estimación, no dato publicado).
- GPU recomendadas: cualquier GPU con al menos 4 GiB de VRAM para BF16; el autor valida en Apple MPS. Para mayor throughput, A100 o H100 no son necesarias dado el tamaño, pero aceleran el batch.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares con 4 GiB o más; también en CPU y Apple Silicon.
- Opciones de despliegue: transformers (versiones 5.2.0 y 5.17.0 verificadas), con `AutoModelForCausalLM`. Otras opciones como vLLM, llama.cpp, Ollama o TGI no están verificadas en la información proporcionada.
- Aceleración: instalar `causal-conv1d` y `flash-linear-attention` para evitar el path puro de PyTorch en las capas de atención lineal.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-PureText-ZH-EN | 685.284.160 | no disponible | zh, en | Apache 2.0 | Derivado podado, solo texto, sin entrenamiento adicional |
| Qwen/Qwen3.5-0.8B (modelo base) | no disponible (incluye visión y MTP) | no disponible | no disponible | no disponible | Modelo fuente, multimodal, vocabulario de 248.320 filas |
| Otras alternativas de ~0,8B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

La comparación directa más relevante es con su modelo base: este checkpoint elimina visión, MTP y tokens especiales, reduce el vocabulario un 26 % y conserva los pesos de los tokens retenidos, con un 97 % de coincidencia por fila en la tarea evaluada. No se dispone de datos de benchmarks estándar para comparar con otros modelos de tamaño similar.

## Limitaciones y advertencias

- Solo texto: no admite imagen, vídeo, audio ni TTS; cualquier caso de uso multimodal queda descartado.
- Requiere una etapa corta de continued-pretraining o SFT antes de producción para adaptarse al vocabulario reducido, según el autor.
- Los datasets ya tokenizados deben remapearse con `old2new.json`; usar IDs antiguos directamente produce resultados incorrectos.
- Otros idiomas distintos de zh/en decodifican por byte fallback pero consumen más tokens, lo que afecta coste y longitud efectiva.
- La evaluación publicada se limita a una tarea (clasificación de intención en e-commerce chino) con 100 consultas; no hay evidencia de rendimiento en razonamiento, código o matemáticas.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; al no haber entrenamiento adicional, hereda los del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B.
- Requiere una versión de transformers con soporte de `Qwen3_5ForCausalLM`; versiones anteriores no cargarán el checkpoint.
- El autor reporta 37 descargas y 0 likes en el momento de la consulta: es un checkpoint de nicho con validación limitada por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/wejyy888/Qwen3.5-0.8B-PureText-ZH-EN
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Script de conversión: `prune_qwen35_zh_en.py` (incluido en el repositorio del modelo)
- Mapa de remapeo de tokens: `old2new.json` (incluido en el repositorio del modelo)
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
