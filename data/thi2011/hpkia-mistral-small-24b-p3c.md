# Thi2011/HPKIA-Mistral-Small-24B-p3c

## Resumen

HPKIA-Mistral-Small-24B-p3c es un cartucho binario en formato HPKIA (perfil p3c, kd_steps=0) generado a partir de la versión cuantizada Q8_0 de Mistral-Small-24B-Instruct-2501. Lo desarrolla el usuario Thi2011 y no es un modelo entrenado desde cero, sino una compresión del modelo base de Mistral AI (24 000 millones de parámetros, licencia Apache 2.0) que reduce el peso de 25,1 GB a 8,56 GB mediante técnicas de cuantización basadas en RVQ (residual vector quantization) y FWHT (fast Walsh-Hadamard transform).

El interés del artefacto es práctico: permite ejecutar un modelo de 24B en GPUs de consumo de 12 GB de VRAM (RTX 3060, RTX 4070) con una ventana de contexto de 8192 tokens y KV cache en BF16, algo que con el GGUF Q8_0 original no sería posible. Según la model card, la VRAM máxima reservada con max_seq=8192 es de 10 263 MB.

La relevancia es doble: por un lado demuestra una vía de compresión agresiva (ratio aproximado de 3:1 frente al Q8_0) con pérdida de calidad medida y acotada; por otro, el ecosistema HPKIA es aún incipiente (0 descargas, 0 likes en el momento de la consulta) y depende de un runtime propio, no de llama.cpp ni de vLLM, lo que limita su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-Small-24B-Instruct-2501); empaquetado en cartucho binario HPKIA con cuantizacion RVQ + FWHT |
| Parametros totales | 24 000 millones (modelo base); el cartucho ocupa 8,56 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (max_seq validado en la model card) |
| Tipos de cuantizacion | HPKIA perfil p3c (kd_steps=0); derivado de GGUF Q8_0; formato propio, no compatible con GGUF ni safetensors estandar |
| Idiomas soportados | no disponible (heredados del modelo base, sin listado explicito) |
| Licencia | Apache 2.0 |
| Formato de pesos | Cartucho binario HPKIA (.hpkia); origen GGUF Q8_0 |
| Tamano del repo | 9,0 GB |
| Fecha de creacion | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-Small-24B-Instruct-2501, un transformer decoder-only de 24B parámetros afinado por instrucciones por Mistral AI. Sobre él, el autor aplica un pipeline de compresión HPKIA: parte del GGUF Q8_0 (25,1 GB) y genera un cartucho de 8,56 GB mediante cuantización por vectores residuales (RVQ) combinada con transformadas rápidas de Walsh-Hadamard (FWHT), que rotan la base para facilitar la cuantización. El perfil p3c se generó con kd_steps=0, es decir, sin destilación de conocimiento posterior a la cuantización.

No se especifican en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si hubo RLHF/DPO (aunque Mistral-Small-24B-Instruct-2501 se publicó como modelo instruct, presumiblemente con alineamiento, dato no confirmado aquí). Tampoco se detalla la innovación técnica del runtime HPKIA más allá de las siglas RVQ y FWHT. La model card reporta una similitud coseno de 0,999913 en prefill con chunk de 512 tokens, métrica que sugiere que la compresión preserva en gran medida las activaciones del modelo original en esa fase.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base instruct.
- Generación de código: HumanEval reportado en 64,63 % (106/164) tras la compresión.
- Razonamiento matemático: GSM8K reportado en 79,00 % (79/100).
- Recuperación en contexto largo: RULER-8K al 100 % (12/12) en las pruebas multi_key y var_track reportadas.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible; el modelo base lo soporta, pero no se valida tras la compresión.
- Capacidades de agente y razonamiento multi-paso: no validadas en la model card.
- Multilingüismo: no disponible; no se lista el conjunto de idiomas soportados tras la compresión.
- Modo thinking: no disponible.
- Visión y audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 12 GB: el cartucho cabe íntegro en una RTX 3060 12 GB o RTX 4070 12 GB con contexto de 8192 tokens, lo que permite tener un modelo de 24B en hardware de consumo sin offloading a CPU.
- Asistente de código local: con HumanEval al 64,63 %, es adecuado para autocompletado y generación de funciones en entornos con requisitos de privacidad, ejecutando el runtime HPKIA en local.
- Razonamiento matemático asistido: GSM8K al 79 % permite usarlo en tutoría o verificación de cálculos paso a paso donde no se requiere precisión absoluta.
- Procesamiento de documentos largos: la ventana de 8192 tokens y el 100 % en RULER-8K lo hacen viable para resumen y extracción sobre contratos, informes o artículos de extensión media.
- Investigación en compresión de modelos: sirve como referencia reproducible para estudiar el impacto de RVQ+FWHT sobre un modelo instruct de 24B, comparando métricas antes y después de la cuantización.
- Prototipado de pipelines de inferencia con KV cache BF16: la model card documenta throughput de prefill (484 tok/s) y decode (12,71 tok/s) en L4, útil para dimensionar servicios antes de migrar a runtimes maduros.
- Evaluación comparativa de runtimes: al depender de HPKIA v2/v3, permite medir la madurez del ecosistema frente a llama.cpp o vLLM en tareas de chat multi-turno.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalle |
|---|---|---|
| HumanEval | 64,63 % | 106/164 |
| GSM8K | 79,00 % | 79/100 |
| RULER-8K | 100,0 % | 12/12 (multi_key + var_track) |
| Prefill (512t, full) | 484,0 tok/s | TTFT 1,058 s, Chunk512 CosSim 0,999913 |
| Decode (2 Triton L4, 8K BF16) | 12,71 tok/s | — |
| VRAM asignada (max_seq=8192, KV BF16) | 10 263,37 MB | 10 563,12 MB libres en L4 |

No se han publicado en la información disponible resultados comparativos frente al modelo base sin comprimir ni frente a otras cuantizaciones (Q4_K_M, AWQ, etc.), por lo que no es posible cuantificar la pérdida exacta de calidad.

## Requisitos de hardware

- VRAM estimada: 10 263 MB con max_seq=8192 y KV cache en BF16; el cartucho en sí ocupa 8,56 GB.
- GPU recomendadas: NVIDIA L4 24 GB (entorno de validación); cabe en GPUs de 12 GB como RTX 3060 12 GB o RTX 4070 12 GB.
- GPU de gama alta (A100, H100, RTX 4090): compatibles por capacidad, pero el runtime HPKIA no documenta optimizaciones específicas para ellas.
- Opciones de despliegue: exclusivamente el runtime HPKIA (v3.0 Native con hpkia/hpkia-worker-v3, o v2.0 con `python -m engine.v2_triton chat`). No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: prefill de 484 tok/s (TTFT 1,058 s para 512 tokens) y decode de 12,71 tok/s medidos en 2× Triton L4 con contexto de 8K y KV en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| HPKIA-Mistral-Small-24B-p3c | 24B (comprimido a 8,56 GB) | 8192 | Apache 2.0 | .hpkia / runtime HPKIA | Hugging Face, 0 descargas |
| Mistral-Small-24B-Instruct-2501 (Q8_0 GGUF) | 24B | 32 768 (modelo base) | Apache 2.0 | GGUF / llama.cpp | Amplia |
| Mistral-Small-24B-Instruct-2501 (Q4_K_M GGUF) | 24B | 32 768 (modelo base) | Apache 2.0 | GGUF / llama.cpp | Amplia |

La comparación con otras cuantizaciones del mismo modelo base es la más directa: el Q8_0 original ocupa 25,1 GB y no cabe en 12 GB; una cuantización Q4_K_M típica ronda los 14-15 GB y tampoco entra en 12 GB con contexto completo, mientras que HPKIA p3c sí. No se dispone de datos de benchmarks de esas alternativas en la información proporcionada para comparar calidad.

## Limitaciones y advertencias

- Ecosistema propietario: requiere el runtime HPKIA, no compatible con llama.cpp, vLLM, Ollama ni TGI; esto complica el despliegue en producción y la integración con herramientas existentes.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; el proyecto depende de un repositorio GitHub personal.
- Pérdida de calidad no cuantificada: los benchmarks reportados (HumanEval 64,63 %, GSM8K 79 %) no se comparan con el modelo base, por lo que no se puede aislar el impacto de la compresión.
- Contexto reducido: 8192 tokens validados, frente a los 32 768 del modelo base; insuficiente para tareas de contexto muy largo.
- Idiomas no documentados: no se lista qué idiomas conservan calidad tras la compresión.
- Tool calling y capacidades de agente no validadas tras la cuantización.
- Riesgo de alucinación: inherente al modelo base instruct, no mitigado por la compresión.
- Sesgos: no documentados en la model card; se heredan los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de mantenimiento del runtime HPKIA es un riesgo operativo.
- Fecha de creación futura (2026-12-04) en los metadatos de Hugging Face; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thi2011/HPKIA-Mistral-Small-24B-p3c
- Repositorio oficial HPKIA: https://github.com/thiag02011/HPKIA
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
