# pratikgx/NVIDIA-Nemotron-3.5-Decision-8B-mlx-8bit

## Resumen

NVIDIA Nemotron 3.5 Decision 8B es un modelo de decisión de NVIDIA, aquí en una conversión no oficial a MLX en 8 bits realizada por el usuario pratikgx para Apple Silicon. A diferencia de un modelo conversacional, está diseñado para recibir un estado (`state`) junto con una pregunta y devolver una decisión en una única pasada: una opción elegida, una probabilidad sí/no o una puntuación de rúbrica. El modelo base es `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`, de 8,49B parámetros densos, arquitectura Ministral 3 y 128K de contexto.

La relevancia de esta conversión reside en que permite ejecutar el modelo en hardware Apple (MLX) con pesos cuantizados a 8 bits (8,5 bits por peso en media, grupo de 64) y 9,02 GB en disco, manteniendo una fidelidad muy alta respecto al checkpoint BF16 original: 36/36 respuestas coincidentes en una verificación de 36 decisiones fijas. Es importante señalar que se trata de un modelo con atención completamente bidireccional que lee los logits en un token de lectura especial, por lo que no debe usarse con `mlx_lm.generate` (aplica máscara causal y produce respuestas incorrectas).

La ficha describe tanto el modelo base de NVIDIA como los detalles específicos de esta conversión MLX 8-bit, incluyendo requisitos de hardware, verificación de la cuantización y limitaciones de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ministral 3 (transformer denso, atención completamente bidireccional) |
| Parámetros totales | 8,49B (dense) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantización | 8-bit affine, group size 64 (8,5 bits/peso); se mencionan también BF16 y 4-bit en el dataset de benchmarks |
| Idiomas soportados | inglés (en) |
| Licencia | OpenMDW-1.1 (modelo base NVIDIA); conversión MLX por pratikgx |
| Formato de pesos | safetensors (MLX), 9,02 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 8,49B parámetros con arquitectura Ministral 3, según la model card. La innovación clave es el uso de atención completamente bidireccional combinada con la lectura de logits en un token de lectura especial, lo que permite formular la decisión como una única pasada hacia adelante en lugar de una generación autoregresiva. El modelo lee un estado y una pregunta y devuelve directamente la opción elegida, la probabilidad sí/no o la puntuación de rúbrica. Esta conversión MLX se generó con `mlx-lm 0.32.2` sobre `MLX 0.32.4` mediante `mlx_lm convert` con `--q-bits 8 --q-group-size 64 --dtype bfloat16`, partiendo directamente del checkpoint BF16 original (sin cuantizaciones intermedias de la comunidad).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo base de NVIDIA está registrado con el pipeline `text-classification` y etiquetas que incluyen `decision-model`, `nemotron-3.5` y `ministral3`. La conversión incluye los archivos de referencia de NVIDIA sin modificar (`decision_utils.py`, `decision_attention.py`, `modeling_nemotron_decision.py`, `decision.json`, `decision_template.jinja`), además de un script nuevo `decide_example.py` para ejecutar decisiones correctamente en MLX.

## Capacidades

- Toma de decisiones en una sola pasada: selección de opción, probabilidad sí/no o puntuación de rúbrica a partir de un estado y una pregunta.
- Atención bidireccional completa: el modelo considera todo el contexto de entrada de forma no causal, lo que es adecuado para clasificación y decisión sobre documentos largos.
- Procesamiento de contexto largo: hasta 128K tokens, con verificación de "needle-in-a-log" en ~4K y ~16K tokens (6/6 aciertos).
- Enrutamiento y selección de herramientas (tool choice): la verificación incluye preguntas de routing, selección de herramienta, política, seguridad y urgencia.
- Clasificación de texto (pipeline `text-classification`).
- Multilingüe: no; el modelo está etiquetado únicamente para inglés (`en`).
- No es un modelo de chat: no está pensado para generación conversacional ni para `mlx_lm.generate`.

## Casos de uso

- Enrutamiento de consultas en producción: dado un estado (p. ej., el historial de una petición) y una pregunta, el modelo elige entre opciones candidatas en una sola pasada, con latencia de 0,31 s para lecturas de 512 tokens en Apple M5 Pro. Adecuado para clasificar intenciones o dirigir peticiones a microservicios.
- Selección de herramientas en agentes: el modelo puede decidir qué herramienta invocar y con qué parámetros a partir de un estado y una lista de opciones, gracias a su capacidad de "tool choice" verificada en la batería de pruebas.
- Moderación y clasificación de seguridad: clasificación de contenido sensible o urgente en una sola pasada, con la ventaja de la atención bidireccional para considerar el documento completo.
- Evaluación automática por rúbrica: puntuación de respuestas o documentos según criterios predefinidos, devolviendo una puntuación de rúbrica directamente desde los logits del token de lectura.
- Recuperación y verificación sobre documentos largos: preguntas de tipo "needle-in-a-log" sobre contextos de 4K–16K tokens, con latencia de 2,84 s a 17,33 s según longitud en el hardware de referencia, útil para RAG con verificación.
- Clasificación de documentos extensos: hasta 32K tokens procesados en 48,11 s con 13,2 GB de memoria pico MLX, adecuado para análisis de contratos, informes o tickets largos en local.
- Ejecución local en Apple Silicon: despliegue en Mac con MLX para flujos de decisión que requieran privacidad y no dependan de GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks oficiales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica explícitamente que la verificación incluida "no es una evaluación" y no es comparable con los Decision Index publicados por NVIDIA (medidos sobre el checkpoint NVFP4 en modo throughput en GPU NVIDIA).

La verificación de la conversión MLX frente a la referencia PyTorch (transformers 5.27.1, torch 2.15.0, MPS, BF16) sobre 36 decisiones fijas arrojó:

| Métrica | Resultado |
|---|---|
| Misma respuesta elegida que la referencia PyTorch | 36/36 |
| Diferencia máxima en probabilidad de opción | 0,0138 (media de máximos por ítem: 0,0005) |
| Precisión frente a respuestas esperadas (30 decisiones cortas) | 29/30 (referencia PyTorch: 29/30) |
| Precisión en needles (6 preguntas, ~4K y ~16K tokens) | 6/6 (referencia PyTorch: 6/6) |

Rendimiento medido en Apple M5 Pro, 64 GB, macOS 27.2.1, MLX 0.32.4, mlx-lm 0.32.2 (mediana de 3 ejecuciones tras 1 calentamiento; latencia = forward pass sin tokenización):

| Longitud de lectura (tokens) | Latencia por decisión | Tokens de prompt/s | Memoria pico MLX (GB) |
|---|---|---|---|
| 512 | 0,31 s | 1.629 | 9,4 |
| 4.105 | 2,84 s | 1.445 | 10,0 |
| 16.417 | 17,33 s | 948 | 11,1 |
| 32.666 | 48,11 s | 679 | 13,2 |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 9,02 GB en disco para los pesos 8-bit; memoria pico MLX medida entre 9,4 GB (512 tokens) y 13,2 GB (32.666 tokens) en Apple M5 Pro.
- GPU recomendadas: Apple Silicon con MLX (medido en M5 Pro con 64 GB). No hay datos de rendimiento en GPU NVIDIA para esta conversión MLX; el modelo base NVIDIA se midió en GPU NVIDIA con NVFP4.
- Cabe en GPU de consumo: sí, en Apple Silicon con al menos ~16 GB de memoria unificada para contextos cortos; para contextos de 32K se recomienda ≥16 GB (13,2 GB pico medidos).
- Opciones de despliegue: MLX (`mlx-lm 0.32.2` + `transformers>=5.23`) mediante `decide_example.py`; no usar `mlx_lm.generate` (máscara causal incorrecta). El modelo base BF16 puede desplegarse con el código de referencia de NVIDIA (`decision_utils.py`, `modeling_nemotron_decision.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput estimados: ver tabla de benchmarks (0,31 s a 48,11 s por decisión según longitud, 679–1.629 tokens/s de prompt).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La model card menciona como orígenes upstream `nvidia/Nemotron-Labs-Diffusion-8B` (NVIDIA Nemotron Open Model License) y `mistralai/Ministral-3-8B-Instruct-2512-BF16` (Apache-2.0), pero no ofrece comparativas de rendimiento con ellos.

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Decision 8B (MLX 8-bit, esta ficha) | 8,49B dense | 128K | Modelo de decisión, atención bidireccional | OpenMDW-1.1 | Hugging Face (pratikgx) |
| nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8,49B dense | 128K | Modelo de decisión | OpenMDW-1.1 | Hugging Face (NVIDIA) |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | no disponible | no disponible | Modelo instruct (chat) | Apache-2.0 | Hugging Face |
| nvidia/Nemotron-Labs-Diffusion-8B | no disponible | no disponible | no disponible | NVIDIA Nemotron Open Model License | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de chat: no debe usarse con `mlx_lm.generate`; aplicar la máscara causal produce respuestas incorrectas. Es obligatorio usar `decide_example.py` o el código de referencia de NVIDIA.
- Solo inglés: el modelo está etiquetado únicamente para `en`; no hay soporte multilingüe documentado.
- Conversión no oficial: no está respaldada ni afiliada a NVIDIA; la responsabilidad de la cuantización recae en el autor de la conversión (pratikgx).
- La verificación incluida es una comprobación de sanidad de 36 decisiones, no una evaluación; no es comparable con los Decision Index de NVIDIA medidos en NVFP4 sobre GPU NVIDIA.
- Riesgo de alucinación y sesgos: no hay información disponible sobre sesgos conocidos ni tasas de alucinación en la documentación proporcionada.
- Restricciones de licencia: OpenMDW-1.1 permite usar, modificar y redistribuir los materiales del modelo, pero si se distribuye cualquier parte debe conservarse una copia del acuerdo y los avisos de origen originales (incluidos `LICENSE` y `NOTICE` de NVIDIA). Verificar cumplimiento antes de uso comercial.
- Dependencias de versión: requiere `mlx-lm 0.32.2`, `MLX 0.32.4` y `transformers>=5.23`; versiones distintas pueden alterar resultados.
- Contexto largo con coste: a 32K tokens la latencia alcanza 48,11 s y 13,2 GB de memoria pico, lo que puede ser prohibitivo en dispositivos con menos memoria.
- Los archivos de código de NVIDIA (`decision_utils.py`, `decision_attention.py`, `modeling_nemotron_decision.py`, `decision.json`, `decision_template.jinja`) se incluyen sin modificar; cambios en ellos pueden romper la fidelidad de la decisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pratikgx/NVIDIA-Nemotron-3.5-Decision-8B-mlx-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Dataset de benchmarks (BF16 / 8-bit / 4-bit en M5 Pro): https://huggingface.co/datasets/pratikgx/nemotron-3.5-decision-8b-m5-pro-mac-mini-bench
- Origen upstream mencionado: nvidia/Nemotron-Labs-Diffusion-8B (NVIDIA Nemotron Open Model License)
- Origen upstream mencionado: mistralai/Ministral-3-8B-Instruct-2512-BF16 (Apache-2.0)
