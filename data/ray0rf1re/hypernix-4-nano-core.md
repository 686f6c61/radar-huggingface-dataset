# ray0rf1re/hyperNix.4-nano-core

## Resumen

hyperNix.4-nano-core es un modelo de lenguaje base de 3,48 millones de parámetros entrenado desde cero por el autor ray0rf1re con la arquitectura experimental HyperNix0xV3. Emplea una combinación de atención Tidepool (ventana exacta de 128 tokens más resúmenes de bloques de 64) y capas de estado Keel (8 ranuras latentes de 64 dimensiones que se reescriben una vez por bloque), lo que reduce el coste por consulta de O(T) a O(ventana + T/chunk). El entrenamiento se realizó íntegramente en fp32 sobre una única NVIDIA GTX 1080 de 8 GB.

El modelo se entrenó sobre un flujo de 1.900 millones de tokens procedente de fineweb-edu, fan fiction de AO3, código Python y Shell de Stack v3 y datos de instrucciones de Nemotron-Pretraining-SFT-v1. Su contexto máximo es de 1664 tokens, con vocabulario byte-level BPE de 8192 tokens y embeddings atados. Es un checkpoint base: continúa texto y código, pero no sigue instrucciones; para la versión de chat el autor publica hyperNix.4-nano.

Su relevancia es principalmente experimental y didáctica: demuestra que es posible entrenar una arquitectura híbrida atención-estado desde cero en hardware de consumo muy antiguo, con un presupuesto de cómputo mínimo. No está pensado para producción ni para tareas de razonamiento complejo.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3 (experimental): 4 bloques Tidepool -> Keel -> SwiGLU, con RMSNorm y residuales con puerta |
| Parámetros totales | 3.481.172 (3,48 M, embeddings atados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1664 tokens |
| Tipos de cuantización | No disponible (pesos publicados en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (model.safetensors) + tokenizer.json |
| Dimensión del modelo | d_model 192, d_ff 512 |
| Cabezas | 4 query / 2 KV (head_dim 48), RoPE theta 10000 |
| Ventana Tidepool | 128 tokens exactos, resumen por bloque de 64 |
| Estado Keel | 8 ranuras x 64 dimensiones, reescritas una vez por bloque |
| Vocabulario | 8192 byte-level BPE; especiales `<|endoftext|>`, `<|im_start|>`, `<|im_end|>` |
| Precisión de entrenamiento | fp32 (sin precisión mixta) |
| Librería | hypernix (no transformers) |

## Arquitectura y entrenamiento

HyperNix0xV3 sustituye la atención completa por dos mecanismos complementarios. Tidepool attention hace que cada consulta atienda, en un único softmax, a los últimos 128 tokens exactos (claves con RoPE) y a un resumen salience-pooled por cada bloque completo de 64 tokens hacia atrás, de modo que el coste por consulta crece con `window + T/chunk` en lugar de con T. Keel state mantiene 8 ranuras latentes persistentes a lo largo de la secuencia: los tokens las leen por cross-attention y al final de cada bloque se reescriben mediante una puerta aprendida; la recurrencia ocurre una vez por bloque, por lo que el entrenamiento es paralelo dentro de cada bloque. Cada bloque sigue el esquema `RMSNorm -> Tidepool -> RMSNorm -> Keel -> RMSNorm -> SwiGLU` con residuales con puerta. El autor señala que la arquitectura es explícitamente experimental y no reclama que supere al diseño V2.

El entrenamiento consumió 1.900 millones de tokens en streaming con presupuesto fijo por fuente: fineweb-edu sample-10BT (1,23 B), AO3-2020 (35 M, con limpieza adicional de HTML/URL/espacios), Stack v3 Python (457,5 M) y Shell (152,5 M), y Nemotron-Pretraining-SFT-v1 (25 M, carpetas General, Code y Math intercaladas). Se usó una GTX 1080 de 8 GB, secuencia de 1664 tokens con documentos empaquetados y separados por `<|endoftext|>`, 212.992 tokens por paso de optimizador, 8.920 pasos, LR pico 0,0003 con esquema PressureCookerV7 (warmup, plateau y cooldown coseno hasta 3e-05), weight decay 0,1 en matrices, grad-norm clip 0,65, pérdida de entropía cruzada next-token y semilla 1337. La pérdida final en held-out fue 4,230 (perplejidad 68,7).

## Capacidades

- Generación de texto en inglés: continuación de texto libre y de código (Python, Shell), sin seguimiento de instrucciones al ser un checkpoint base.
- Modelado de lenguaje autorregresivo con contexto de 1664 tokens.
- Continuación de código Python y Shell, aunque los ejemplos no editados muestran salidas degeneradas (comentarios repetidos, fragmentos vacíos).
- Soporte de etiquetas especiales de chat (`<|im_start|>`, `<|im_end|>`) en el tokenizador, aunque el modelo base no está alineado para conversación.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés, dado que los datos de entrenamiento son mayoritariamente en inglés.

## Casos de uso

- Experimentación académica con arquitecturas híbridas atención-estado: el modelo sirve como banco de pruebas reproducible (semilla 1337, hiperparámetros documentados) para estudiar el comportamiento de Tidepool y Keel frente a atención completa en secuencias cortas.
- Enseñanza de entrenamiento desde cero: su bajo coste (una GTX 1080, 1,9 B tokens) permite reproducir el pipeline completo en un entorno educativo y analizar curvas de pérdida y perplejidad.
- Investigación sobre eficiencia de atención: al comparar el coste por consulta O(ventana + T/chunk) con un transformer equivalente, se puede medir empíricamente el impacto en calidad y velocidad en contextos de hasta 1664 tokens.
- Generación de texto exploratoria en inglés: continuación de prompts cortos para estudiar sesgos y patrones del corpus de entrenamiento (web educativa, fan fiction, código).
- Estudio de tokenizadores pequeños: el vocabulario de 8192 tokens byte-level BPE permite analizar el compromiso entre tamaño de vocabulario y calidad en modelos de menos de 5 M de parámetros.
- Base para fine-tuning experimental: al ser un checkpoint base con embeddings atados y arquitectura documentada, puede servir de punto de partida para experimentos de ajuste supervisado en tareas muy acotadas, siempre que se asuma su baja capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida final en held-out de 4,230 (perplejidad 68,7) sobre bloques reservados del mix de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (3,48 M de parámetros, unos 14 MB de pesos más buffers de activación para contexto de 1664 tokens); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el propio autor entrenó en una GTX 1080 de 8 GB, y la inferencia funciona en GPUs mucho menores o incluso en CPU.
- Cabe en GPU consumer: sí, en prácticamente todas (GTX 1050, RTX 2060, RTX 4090, etc.), así como en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el uso previsto es mediante la librería `hypernix` (clase `HyperNix0xV3Model`) cargando `model.safetensors` y `tokenizer.json` con `safetensors` y `tokenizers`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas por el autor. Como referencia estructural, se compara con modelos de escala similar, aunque no hay métricas comunes:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hyperNix.4-nano-core | 3,48 M | 1664 | other | Hugging Face (librería hypernix) |
| hyperNix.4-nano (chat) | no disponible en la información | no disponible en la información | other | Hugging Face |
| Modelos de <10 M tipo TinyStories | del orden de 1-10 M (no verificado en esta ficha) | variable | variable | Hugging Face |

No hay datos suficientes para establecer una comparativa cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- Calidad muy baja esperable: 3,48 M de parámetros y 1,9 B tokens de entrenamiento producen salidas incoherentes; los ejemplos no editados del autor muestran texto sin sentido y código degenerado.
- No sigue instrucciones: es un checkpoint base; para conversación debe usarse la variante chat del autor.
- Riesgo alto de alucinación y de repetición de patrones del corpus (fan fiction, código, texto web).
- Contexto limitado a 1664 tokens y solo en inglés; no hay soporte multilingüe.
- Licencia "other": no se detallan los términos exactos en la información disponible, por lo que el uso comercial requiere revisar el repositorio antes de adoptarlo.
- Arquitectura experimental y librería no estándar (`hypernix`, no `transformers`): no hay integración con ecosistemas habituales de despliegue, lo que dificulta su uso en producción.
- Sesgos desconocidos: el mix incluye fan fiction de AO3 y texto web sin filtrado documentado de sesgos.
- No apto para producción: sin benchmarks, sin cuantizaciones publicadas y sin soporte de herramientas ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4-nano-core
- Variante chat: https://huggingface.co/ray0rf1re/hyperNix.4-nano
- Banner del proyecto: https://huggingface.co/spaces/ray0rf1re/HyperNix/resolve/main/banner.png
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset AO3-2020: https://huggingface.co/datasets/ray0rf1re/AO3-2020
- Dataset Stack v3: https://huggingface.co/datasets/HuggingFaceCode/stack-v3-train
- Dataset Nemotron-Pretraining-SFT-v1: https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-SFT-v1
