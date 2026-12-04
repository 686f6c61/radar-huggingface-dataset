# tak633b/memt-4b-research-poc

## Resumen

MemT-4B Research PoC es un prototipo de investigación independiente que implementa adaptadores de memoria paramétrica dinámica de estilo MemT sobre dos modelos abiertos de clase 4B: Gemma 4 E4B (`google/gemma-4-E4B-it`) y Qwen3.5-4B (`Qwen/Qwen3.5-4B`). El autor, identificado como tak633b, no tiene vinculación con MemTensor, Google ni Alibaba/Qwen, y distribuye únicamente los pesos de los adaptadores entrenados (no los pesos base). El objetivo es explorar hasta dónde llega un post-entrenamiento ligero (2.000 conversaciones sintéticas en japonés, sin preentrenamiento continuado) para dotar a modelos pequeños de un estado de memoria interno que se actualiza a medida que avanza la conversación.

La propuesta técnica consiste en adaptadores de memoria con compuerta delta (gated-delta) insertados en capas concretas del transformer, con dos runtimes: PyTorch (actualizaciones WY/UT por bloques de 64 tokens) y Apple Silicon MLX (kernel `gated_delta_kernel` de `mlx_lm`). Los adaptadores ocupan 146,5M parámetros en el caso de Gemma 4 E4B y 188,8M en Qwen3.5-4B, y se distribuyen en `safetensors` en fp32 (559 MB y 720 MB respectivamente).

La relevancia del experimento está en sus hallazgos empíricos: demuestra que en Gemma 4 E4B, cuyas capas superiores comparten proyecciones K/V, es necesario añadir cabezas de lectura de memoria en esas capas superiores para que la red pueda leer el estado memorizado (la precisión de recuerdo corto pasa del 7,5% al 96,0%), y que el mecanismo aprendido con datos exclusivamente japoneses transfiere de forma cero-shot a conversaciones en inglés de LoCoMo con ganancias de Token-F1 de 2,1× a 2,6×. Es un PoC de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores de memoria paramétrica gated-delta (MemT) sobre Gemma 4 E4B y Qwen3.5-4B |
| Parametros totales | Adaptadores: 146,5M (Gemma 4 E4B) y 188,8M (Qwen3.5-4B); pesos base no incluidos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las evaluaciones usan conversaciones de hasta ~25K tokens en LoCoMo) |
| Tipos de cuantizacion | No disponible (adaptadores distribuidos en fp32; evaluaciones en bf16) |
| Idiomas soportados | Japones (entrenamiento) e ingles (transferencia cero-shot); etiquetados ja, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carga directa en PyTorch y MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer estándar (Gemma 4 E4B con atención GQA 8→2 y capas superiores con K/V compartidas; Qwen3.5-4B con GQA 16→4 y ocho capas de escritura a lo largo de toda la profundidad). Sobre él se insertan bloques MemT que mantienen un estado de memoria actualizado mediante reglas delta con compuerta. En Gemma 4 E4B las capas de escritura son `[5, 11, 17, 23]` con 2 cabezas de memoria (`d=512`), y se añaden cabezas de solo lectura en `[29, 35, 41]` que leen el estado de la capa 23 (`MEMT_SHARED_READ=1`). En Qwen3.5-4B hay ocho capas de escritura `[3, 7, 11, 15, 19, 23, 27, 31]` con 4 cabezas (`d=256`) y sin capas de solo lectura.

El entrenamiento consistió en destilación KL desde un profesor con top-64 sobre 2.000 conversaciones sintéticas en japonés generadas por `make_data.py`, sin preentrenamiento continuado ni RLHF/DPO documentado. El runtime PyTorch implementa actualizaciones WY/UT exactas por bloques de 64 tokens, salida temprana con `commit()` y poda de la torre multimodal; el runtime MLX usa el kernel Metal `gated_delta_kernel` con fallback `strict=False` para los pesos K/V compartidos no usados del modelo base. Una ablación relevante muestra que habilitar escrituras independientes en las capas superiores de Gemma 4 colapsa a escala 2K por desalineación de representaciones.

## Capacidades

- Recuerdo de conversaciones mediante estado de memoria paramétrico: se hace `commit()` del historial y se descarta el texto, respondiendo solo desde la memoria.
- Generación de texto y respuesta a preguntas sobre hechos conversados (recuerdo corto y largo).
- Generalización a tipos de hechos no vistos durante el entrenamiento (68,3% en Gemma 4 E4B, 51,7% en Qwen3.5-4B).
- Manejo de paráfrasis y de preguntas sin solapamiento léxico con el historial.
- Transferencia cero-shot entre idiomas: el mecanismo aprendido en japonés se aplica a conversaciones en inglés.
- Preservación de capacidades no relacionadas con memoria (82,5% en Gemma 4 E4B, 70,0% en Qwen3.5-4B).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio o modo thinking: no disponible.

## Casos de uso

- Investigación sobre memoria nativa en LLM: reproducir el experimento con `train_poc.py` y `eval_poc.py` para estudiar cómo se actualiza el estado interno durante una conversación y comparar con el baseline sin memoria.
- Asistentes conversacionales con historial descartado: commitear el historial y liberar el contexto de texto para responder desde el estado de memoria, útil cuando el coste de mantener prompts largos es prohibitivo.
- Evaluación de arquitecturas con K/V compartidas: usar el caso Gemma 4 E4B como referencia de por qué las capas superiores necesitan cabezas de lectura para acceder a la memoria.
- Estudio de transferencia cross-lingual: entrenar con datos sintéticos en un idioma y medir la generalización a otro con LoCoMo en inglés.
- Prototipado en Apple Silicon: desplegar con `quickstart_mlx.py` y el kernel Metal para experimentar con memoria gated-delta en hardware de consumo.
- Análisis de retención a largo plazo: usar los conjuntos `dist20`, `dist100` y `dist400` para medir la degradación del recuerdo conforme crece la distancia en la conversación.
- Base para investigación de destilación: el pipeline de destilación KL top-64 sirve como plantilla para transferir mecanismos de memoria a modelos pequeños.

## Benchmarks y rendimiento

Evaluaciones en bf16 sobre Apple Silicon MLX con los modelos base originales. Se comparan tres configuraciones: `none` (sin historial), MemT (historial commiteado y texto descartado) y `full` (historial completo en el prompt).

| Benchmark | Metrica | Gemma 4 E4B (none / MemT / full) | Qwen3.5-4B (none / MemT / full) |
|---|---|---|---|
| Short Recall (200q) | Tipos de hecho vistos | 0,0% / 96,0% / 100,0% | 0,0% / 82,5% / 99,0% |
| Long Context dist20 (~500 tok) | Aciertos / 30 | 0 / 27 / 30 | 0 / 24 / 30 |
| Long Context dist100 (~2,5K tok) | Aciertos / 30 | 0 / 14 / 29 | 0 / 15 / 30 |
| Long Context dist400 (~10K tok) | Aciertos / 30 | 0 / 1 / 30 | 0 / 3 / 30 |
| Long Context many15 (15 hechos) | Aciertos / 30 | 0 / 7 / 30 | 1 / 4 / 30 |
| Long Context para (parafraseado) | Aciertos / 30 | 0 / 28 / 30 | 0 / 23 / 30 |
| Long Context nolex (sin solapamiento) | Aciertos / 30 | 0 / 21 / 10 | 0 / 23 / 19 |
| Unseen Fact Types (60q) | Tipos no vistos | 0 / 41 (68,3%) / 52 | 0 / 31 (51,7%) / 57 |
| Preservacion no-memoria | Porcentaje | — / 82,5% / — | — / 70,0% / — |
| LoCoMo ingles (zero-shot) | Token-F1 | — / ganancia 2,1×–2,6× sobre none / — | — / F1 0,0726 → 0,1503; temporal 14,3× / — |

## Requisitos de hardware

- VRAM estimada: los adaptadores suman 559 MB (Gemma 4 E4B) y 720 MB (Qwen3.5-4B) en fp32, a lo que hay que añadir los pesos del modelo base de 4B en la precisión elegida (aproximadamente 8 GB en bf16, 4-5 GB en cuantización de 4 bits).
- GPU recomendadas: el runtime oficial es MLX, por lo que el hardware objetivo es Apple Silicon (M1/M2/M3/M4); el runtime PyTorch permite GPUs NVIDIA (A100, H100, RTX 4090) sin datos de rendimiento publicados.
- Cabe en GPU de consumo: sí, tanto en Apple Silicon como en GPUs de consumo con 8-16 GB de VRAM para el modelo base cuantizado.
- Opciones de despliegue: MLX (`mlx_lm` con `gated_delta_kernel`), PyTorch (`memt_block.py`); vLLM, llama.cpp, Ollama y TGI no están documentados para estos adaptadores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria nativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemT-4B PoC (Gemma 4 E4B) | 4B + 146,5M adaptador | No disponible | Sí (gated-delta) | Apache 2.0 | Hugging Face (adaptadores) |
| MemT-4B PoC (Qwen3.5-4B) | 4B + 188,8M adaptador | No disponible | Sí (gated-delta) | Apache 2.0 | Hugging Face (adaptadores) |
| Qwen3.5-4B base | 4B | No disponible | No | No disponible | Hugging Face |
| Gemma 4 E4B base | 4B | No disponible | No | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de memoria nativa (por ejemplo, MemT-1.0 de MemTensor) en la información proporcionada.

## Limitaciones y advertencias

- Es un prototipo de investigación no oficial, sin respaldo de MemTensor, Google ni Alibaba/Qwen; no debe usarse en producción.
- El recuerdo a larga distancia se degrada con fuerza: en `dist400` (~10K tokens) solo 1/30 aciertos en Gemma 4 E4B y 3/30 en Qwen3.5-4B.
- El entrenamiento usó solo 2.000 conversaciones sintéticas en japonés; la precisión absoluta en inglés es baja aunque mejore sobre el baseline.
- Riesgo de alucinación alto cuando la memoria está vacía o el hecho no fue commiteado: el modelo responde sin acceso al historial de texto.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los pesos base tienen sus propias licencias y no se redistribuyen aquí.
- Los pesos K/V compartidos de Gemma 4 requieren el fallback `strict=False` en MLX; un uso incorrecto puede cargar parámetros no deseados.
- Habilitar escrituras independientes en las capas superiores de Gemma 4 colapsa el entrenamiento a escala 2K; no se debe intentar sin rediseñar la alineación de representaciones.
- No hay soporte documentado de tool calling, agentes, visión ni modo thinking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tak633b/memt-4b-research-poc
- MemTensor/MemT-1.0 (inspiración): https://huggingface.co/MemTensor
- Modelo base Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B-it
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
