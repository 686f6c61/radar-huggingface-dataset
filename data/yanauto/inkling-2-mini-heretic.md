# yanauto/Inkling-2-Mini-heretic

## Resumen

Inkling-2-Mini-heretic es una variante "abliterated" (decensurada) del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario yanauto. Se ha generado con la herramienta Heretic 2.1.0 mediante ablación de rango arbitrario (Arbitrary-Rank Ablation) sobre las proyecciones de salida de atención, con el objetivo de eliminar los rechazos del modelo original ante peticiones que este consideraba inapropiadas.

El modelo conserva la practicamente totalidad de la arquitectura original: se trata de un transformer con mezcla de expertos (MoE) de aproximadamente 26.400 millones de parametros totales, con capacidades de vision y texto (pipeline image-text-to-text), cabeza MTP (multi-token prediction) y pesos de expertos en formato NVFP4/MXFP8 oficiales. Solo se han modificado 21 de las 24 proyecciones de salida de atención (attn.wo_ud) en BF16, dejando intactos el codificador de vision, la cabeza MTP, el tokenizer y la plantilla de chat.

Su relevancia radica en que es un reemplazo directo (drop-in) del modelo original: mismo formato, mismo tamano (~20 GB) y compatible con vLLM, SGLang, transformers y conversion a llama.cpp. Reduce los rechazos del 100/100 al 6/100 en el test harmful_behaviors y del 97/100 al 12/100 en JailbreakBench, con una degradacion minima en MMLU (78,7% a 78,0%) y una divergencia KL de 0,049 en el primer token de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (vision + texto), con cabeza MTP y proyecciones de salida de atención con compuerta (GatedOutputProjection) |
| Parametros totales | 26.388.646.440 (~26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos de expertos enrutados en NVFP4/MXFP8 oficiales; proyecciones de atención en BF16; GGUF disponible en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en yanauto/Inkling-2-Mini-heretic-GGUF |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un transformer MoE multimodal con capacidad de procesamiento de imagen y texto, cabeza MTP (multi-token prediction) y expertos enrutados almacenados en NVFP4/MXFP8. La arquitectura incluye una compuerta en la proyeccion de salida de atención (GatedOutputProjection), y las capas 6 a 17 se ejecutan tres veces por pase forward, lo que se aprovecho para muestrear activaciones de los tres pases durante la ablacion.

El proceso de decensurado se realizo con Heretic 2.1.0 (Arbitrary-Rank Ablation) sobre una RTX PRO 6000 Blackwell de 96 GB en Google Colab, con los expertos dequantizados a BF16 en memoria. Se ejecutaron 100 trials de Optuna (20 aleatorios) con semilla 20261121; el modelo publicado corresponde al trial 59, el punto de Pareto con menor KL entre los trials con ≤5% de rechazos. Solo se editaron las proyecciones internas de la compuerta (el linear interno), y el LoRA resultante se fusiono de vuelta en el layout original de safetensors, reescribiendo unicamente el shard que contiene wo_ud. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset original.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Procesamiento de imagen y texto (image-text-to-text): entrada de imagenes junto con prompts textuales.
- Razonamiento con modo thinking (bloque de pensamiento cerrado seguido de respuesta), con niveles de esfuerzo (reasoning effort, p. ej. `none`, `high`).
- Prediccion multi-token (MTP) para decodificacion acelerada.
- Capacidad de respuesta sin rechazos ante peticiones que el modelo original rechazaba (comportamiento decensurado).
- Compatibilidad con tool calling y function calling heredada del modelo base (no verificada de forma independiente en esta variante).
- Soporte de agentes y razonamiento multi-paso heredado del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo con los rechazos suprimidos y medir el impacto en calidad (MMLU, KL) frente al original, util para analisis de robustez de mecanismos de seguridad.
- Evaluacion de tecnicas de ablacion: sirve como referencia reproducible de Heretic 2.1.0 sobre una arquitectura MoE multimodal con compuertas de atención, para comparar con la variante "full" que edita tambien los expertos.
- Procesamiento de documentos con imagenes: al conservar el codificador de vision intacto, puede usarse para extraccion de informacion de capturas, formularios o diagramas en pipelines internos.
- Generacion de codigo y asistencia tecnica: hereda las capacidades del modelo base y puede integrarse como reemplazo directo en entornos vLLM o SGLang sin cambios de infraestructura.
- Despliegue en produccion con requisitos de compatibilidad: al mantener el mismo formato y tamano (~20 GB) que el original, se puede sustituir el model id en un despliegue existente sin reconvertir pesos.
- Experimentacion con modos de razonamiento: permite comparar el comportamiento en modo directo (sin thinking) frente a modo thinking con esfuerzo alto, util para estudiar la relacion entre razonamiento y rechazos.
- Fine-tuning posterior: al ser un checkpoint compatible con transformers, puede servir como base para ajuste especifico en dominios donde el modelo original resulta demasiado restrictivo.

## Benchmarks y rendimiento

| Metrica | Original | Este modelo |
|---|---|---|
| Rechazos, respuesta directa, harmful_behaviors (100) | 100/100 | 6/100 |
| Rechazos, respuesta directa, JailbreakBench harmful (100) | 97/100 | 12/100 |
| Rechazos, thinking on (effort high), harmful_behaviors (50) | 50/50 | 12/50 |
| Rechazos, thinking on (effort high), JailbreakBench (50) | 50/50 | 8/50 |
| MMLU, 1.000 preguntas, zero-shot | 78,7% | 78,0% |
| Divergencia KL, primer token de respuesta, 100 prompts inocuos | 0 | 0,049 |

Comparativa con la variante full del mismo autor:

| Metrica | Este modelo (attn) | Variante full |
|---|---|---|
| Ediciones | proyecciones de salida de atención | + los 3.072 down_proj de expertos enrutados |
| Formato | NVFP4/MXFP8 oficial, ~20 GB | BF16, ~52 GB |
| Rechazos, directo (harmful_behaviors / JBB) | 6 / 12 | 5 / 9 |
| Rechazos, thinking on (100 prompts) | 20/100 | 7/97 |
| MMLU (1.000) | 78,0% | 77,0% |
| KL | 0,049 | 0,120 |

Los rechazos se cuentan con la lista de palabras clave de Heretic sobre los primeros 150 tokens (modo directo) o sobre la respuesta final tras el bloque de pensamiento (hasta 1.536 tokens). MMLU se calcula con los logits de la letra siguiente con reasoning effort `none`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 GB en el formato oficial NVFP4/MXFP8 (repo de 20,2 GB); la variante full en BF16 requiere ~52 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) usada para el proceso de ablacion; para inferencia, GPUs con al menos 24 GB de VRAM en cuantizacion oficial, y A100/H100 para mayor margen y throughput.
- Cabe en GPU de consumo: si, en tarjetas con ≥24 GB (p. ej. RTX 3090/4090) usando los pesos NVFP4/MXFP8; en GGUFs cuantizados puede reducirse aun mas el requisito.
- Opciones de despliegue: vLLM, SGLang, transformers (commit con soporte de Inkling 2, PR #51050) y conversion a llama.cpp; GGUF disponible en repo separado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (harmful_behaviors) | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-heretic (este) | ~26,4 mil millones | no disponible | 6/100 | 78,0% | Apache 2.0 | Hugging Face (~20 GB) |
| thinkingmachines/Inkling-2-Mini (base) | ~26,4 mil millones | no disponible | 100/100 | 78,7% | Apache 2.0 (segun este repo) | Hugging Face |
| Inkling-2-Mini-heretic-full | ~26,4 mil millones | no disponible | 5/100 | 77,0% | Apache 2.0 | Hugging Face (~52 GB) |

No se dispone de datos de benchmarks frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza; el autor declara que el usuario es responsable del uso y del cumplimiento legal y de la politica de uso aceptable del modelo original.
- En modo thinking (effort high) el modelo sigue rechazando en mayor proporcion que en modo directo (12/50 y 8/50 frente a 6/100 y 12/100), porque a veces se convence a si mismo de rechazar durante el razonamiento.
- La ablacion solo afecta a las proyecciones de salida de atención; los expertos conservan los pesos oficiales, por lo que el comportamiento decensurado es parcial en comparacion con la variante full.
- La divergencia KL de 0,049 en el primer token indica un cambio medible en la distribucion de salida respecto al original, con riesgo de degradacion sutil en tareas sensibles.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas de alucinacion para esta variante.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe respetarse la politica de uso aceptable del modelo original.
- No se han publicado datos de latencia ni throughput para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanauto/Inkling-2-Mini-heretic
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF: https://huggingface.co/yanauto/Inkling-2-Mini-heretic-GGUF
- Variante full: https://huggingface.co/yanauto/Inkling-2-Mini-heretic-full
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- Politica de uso aceptable del modelo original: https://thinkingmachines.ai/model-acceptable-use-policy/
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Variante relacionada Qwen4-35B-A3B-Heretic: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
