# staccs/Qwen2.5-72B-Instruct-lecore-GGUF

## Resumen

`staccs/Qwen2.5-72B-Instruct-lecore-GGUF` es una cuantización GGUF del modelo `Qwen/Qwen2.5-72B-Instruct` de Alibaba Cloud, publicada por el usuario `staccs` bajo la etiqueta de "open bake". El modelo base es un transformer denso de 72.706.203.648 parámetros (aproximadamente 72,7 mil millones), diseñado originalmente para generación de texto conversacional, razonamiento y código. Esta variante concreta no modifica los pesos del modelo base: se limita a ofrecer versiones cuantizadas en formato GGUF para su ejecución en llama.cpp, Ollama y LM Studio.

La relevancia de esta ficha es doble. Por un lado, documenta una cuantización de un modelo de 72B en dos variantes (lecore-mix de 28,87 GiB y Q4_K_M de 44,16 GiB) que permiten ejecutarlo en hardware de gama alta de consumo, como un equipo con 36 GB de memoria unificada o una Strix Halo con 128 GB. Por otro, la model card del autor incluye un conjunto de afirmaciones sobre "circuitos" internos (SHA-256, QWork/1, Leanify/1) que el propio autor marca como **no verificadas** en la puerta de validación ("gate"), con filas en estado `pending` o `fail`. Es importante tratar esas afirmaciones como no demostradas.

El repositorio ocupa 81,5 GB y acumula 2.576 descargas. La licencia se declara como "other", heredada del modelo base Qwen2.5, cuyos términos conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia `Qwen2ForCausalLM`, `model_type: qwen2`) |
| Parametros totales | 72.706.203.648 (≈72,7 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-72B-Instruct soporta 131.072 tokens, pero la model card de esta variante no lo declara) |
| Tipos de cuantizacion | `lecore-mix` (28,87 GiB de pesos, 31,37 GiB totales) y `Q4_K_M` (44,16 GiB de pesos, 46,66 GiB totales) |
| Idiomas soportados | `en` (segun los tags del repositorio) |
| Licencia | `other` (heredada del modelo base Qwen2.5) |
| Formato de pesos | GGUF (libreria `gguf`); el repositorio incluye ademas un fichero `model-qwencoin-circuits.safetensors` sin manifiesto asociado |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-72B-Instruct: un transformer denso autorregresivo de la familia `Qwen2ForCausalLM`, con 72,7 mil millones de parametros. No se trata de un modelo MoE ni de una arquitectura hibrida. Esta publicacion no entrena ni afina el modelo: es una conversion a GGUF con dos esquemas de cuantizacion (`lecore-mix` y `Q4_K_M`). La model card indica que los pesos de `lecore-mix` en GGUF usan los mismos bits por tensor que los pesos MLX de referencia.

El autor menciona un trabajo en curso llamado "TensorFold" para ROCm, MLX y MPS, cuyos loaders estan en pull requests abiertos y, segun sus propias palabras, "no se ha generado ningun token desde ningun checkpoint" con ellos. Tambien afirma haber integrado circuitos de SHA-256, QWork/1 y Leanify/1 en los pesos, pero la propia tabla de validacion ("gate") marca `forward-reads-circuit` como `fail` y el resto de comprobaciones como `pending`, ademas de retirar explicitamente las afirmaciones de la tarjeta anterior. Por tanto, no hay evidencia publicada de que tales circuitos existan en los pesos de este commit.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen2.5-72B-Instruct.
- Razonamiento y resolucion de problemas de matematicas (el modelo base esta entrenado para ello; la model card solo reporta resultados parciales de GSM8K).
- Generacion de codigo, segun las capacidades del modelo base.
- Soporte de tool calling: la model card menciona la sintaxis nativa `qwen_hermes` / `qwen_hermes_json` con el formato `<tool_call>{"name":...,"arguments":...}</tool_call>` como ranura de herramientas de la familia.
- Capacidades multilingues limitadas en la practica al ingles segun los tags del repositorio (`en`), aunque el modelo base Qwen2.5 es multilingue.
- Modo "thinking" o etiquetas think: no disponible en la informacion proporcionada.
- Vision o audio: no disponibles; es un modelo exclusivamente de texto.
- Ejecucion en llama.cpp (incluidas compilaciones HIP, Vulkan y Metal), Ollama y LM Studio.

## Casos de uso

- **Atencion al cliente automatizada en ingles**: el modelo puede mantener conversaciones multi-turno con contexto amplio (heredado del modelo base) y desplegarse en un servidor con GPU de 48 GB o en una Strix Halo de 128 GB usando `lecore-mix`, lo que reduce el coste frente a servir el modelo en bf16.
- **Asistente de codigo en estaciones de trabajo de gama alta**: con la variante `Q4_K_M` (46,66 GiB totales) cabe en equipos con 128 GB de memoria unificada y permite autocompletado y explicacion de codigo en local, sin depender de APIs externas.
- **Generacion de documentacion tecnica**: el modelo base destaca en redaccion estructurada; la cuantizacion `lecore-mix` permite ejecutarlo en un Mac de 36 GB, adecuado para generar borradores de documentacion a partir de especificaciones.
- **Prototipado de agentes con tool calling**: la sintaxis nativa `qwen_hermes_json` permite integrar el modelo en frameworks de agentes que emitan llamadas a funciones en JSON, aunque conviene validar la calidad de las llamadas tras la cuantizacion.
- **Analisis de textos largos en local**: para equipos con 128 GB de memoria, el modelo puede procesar documentos extensos (contratos, informes) en una unica pasada, siempre que se confirme la ventana de contexto efectiva en el runtime GGUF.
- **Evaluacion comparativa de cuantizaciones**: el repositorio publica resultados parciales de MMLU y GSM8K para `lecore-mix`, lo que permite usarlo como referencia en estudios internos sobre el impacto de la cuantizacion en modelos de 72B.
- **Despliegue en Ollama o LM Studio para pruebas internas**: la model card incluye comandos listos para `ollama run hf.co/staccs/Qwen2.5-72B-Instruct-lecore-GGUF:Q4_K_M`, lo que facilita la evaluacion rapida por parte de equipos de investigacion.

## Benchmarks y rendimiento

La model card reporta resultados parciales con `lm-eval-harness 0.4.9`, ejecutados sobre los pesos enviados, dequantizados a bf16 en GPU. MMLU se evalua en 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K en 5-shot sobre los primeros 100 problemas del conjunto de test (greedy, 320 tokens nuevos, sin plantilla de chat). El propio autor advierte de un ruido de muestreo de ±2–4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (pesos MLX; GGUF lecore-mix usa los mismos bits por tensor) | 82,1 % | 83,0 % | 75,0 % |
| 3-bit affine stock, grupo 64 (simulado) | 84,0 % | 92,0 % | 76,0 % |

No se han publicado resultados de benchmarks de tareas downstream (HumanEval, MATH, MT-Bench, etc.) en la informacion disponible. Los datos de MMLU y GSM8K son subconjuntos, no el conjunto completo, por lo que no deben compararse directamente con cifras oficiales de otros modelos.

## Requisitos de hardware

- **VRAM/memoria estimada para inferencia**:
  - `lecore-mix`: 31,37 GiB totales (28,87 GiB de pesos). No cabe en 24 GB; si cabe en 36 GB y en 128 GB (Strix Halo).
  - `Q4_K_M`: 46,66 GiB totales (44,16 GiB de pesos). No cabe en 24 GB ni en 36 GB; si cabe en 128 GB.
- **GPU recomendadas**: para `Q4_K_M`, GPUs con 48 GB o mas (A6000, L40S, A100 80 GB, H100). Para `lecore-mix`, equipos con 36 GB de memoria unificada (Mac con chip M-series de gama alta) o GPUs de 40–48 GB.
- **Consumer GPU**: no cabe en RTX 4090 (24 GB) en ninguna de las dos variantes. Si cabe en configuraciones con memoria unificada de 36 GB o mas y en Strix Halo con 128 GB.
- **Opciones de despliegue**: llama.cpp (compilaciones HIP, Vulkan y Metal), Ollama (`ollama run hf.co/staccs/Qwen2.5-72B-Instruct-lecore-GGUF:Q4_K_M`) y LM Studio (buscando `staccs/Qwen2.5-72B-Instruct-lecore-GGUF`). TensorFold para ROCm, MLX y MPS esta en desarrollo y, segun el autor, aun no ha generado tokens desde ningun checkpoint.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `staccs/Qwen2.5-72B-Instruct-lecore-GGUF` | 72,7 B (denso) | No disponible en la ficha | `other` | GGUF (`lecore-mix`, `Q4_K_M`) | Hugging Face, 2.576 descargas |
| `Qwen/Qwen2.5-72B-Instruct` (base) | 72,7 B (denso) | 131.072 tokens (segun documentacion oficial del modelo base) | Qwen (revisar terminos) | safetensors | Hugging Face, ampliamente utilizado |
| `meta-llama/Llama-3.3-70B-Instruct` | 70 B (denso) | 128.000 tokens | Llama 3.3 Community License | safetensors, GGUF (comunidad) | Hugging Face |
| `mistralai/Mistral-Large-Instruct-2411` | 123 B (denso) | 128.000 tokens | Mistral Research / Commercial | safetensors | API y Hugging Face |

La comparativa se limita a parametros, contexto y licencia; no se dispone de resultados de benchmarks homogeneos entre estos modelos en la informacion proporcionada, por lo que no se comparan cifras de rendimiento.

## Limitaciones y advertencias

- **Afirmaciones no verificadas**: la model card retira explicitamente las afirmaciones de la tarjeta anterior sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos. La tabla "gate" marca `forward-reads-circuit` como `fail` y el resto como `pending`. No debe asumirse que tales circuitos existen o funcionan.
- **Fichero sin manifiesto**: el repositorio incluye `model-qwencoin-circuits.safetensors`, un fichero que ningun manifiesto cubre y cuya finalidad no esta documentada.
- **Idioma**: los tags del repositorio declaran solo `en`; el rendimiento en castellano no esta garantizado ni documentado.
- **Contexto**: la model card no declara la longitud de contexto efectiva en el runtime GGUF; conviene verificarla antes de usarla en produccion.
- **Licencia**: la licencia `other` hereda los terminos del modelo base Qwen2.5. Es imprescindible revisar la licencia original de Qwen antes de un uso comercial.
- **Riesgo de alucinacion**: inherente al modelo base; la cuantizacion puede amplificarlo en tareas de razonamiento largo.
- **Sesgos**: no documentados en la informacion proporcionada; se heredan los del modelo base.
- **Soporte de tooling**: TensorFold (ROCm, MLX, MPS) esta en pull requests abiertos y, segun el autor, no ha generado tokens; no debe considerarse estable.
- **Benchmarks parciales**: los resultados de MMLU y GSM8K son subconjuntos con ruido de ±2–4 puntos y no deben compararse directamente con cifras oficiales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen2.5-72B-Instruct-lecore-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- Pull request TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- Pull request TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- Pull request TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
