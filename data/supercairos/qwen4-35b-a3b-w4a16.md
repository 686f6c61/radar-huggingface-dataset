# supercairos/Qwen4-35B-A3B-W4A16

## Resumen

Qwen4-35B-A3B-W4A16 es una cuantizacion weight-only a int4 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario supercairos. Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: el autor toma los pesos oficiales de Qwen y aplica cuantizacion simetrica de grupo 128 sobre los expertos enrutados, dejando el resto de componentes en BF16. El objetivo es reducir el peso en GPU de un MoE de gran tamano para que pueda servirse en hardware de gama profesional sin perder la estructura completa del modelo.

El modelo base es un MoE de la familia Qwen4 con 256 expertos enrutados por capa (incluida la capa MTP), atencion hibrida con Gated DeltaNet, un experto compartido, un encoder de vision y una tabla de embeddings n-gram de 20.500 millones de parametros. El repositorio declara 56.823.261.843 parametros totales en safetensors, aunque el nombre comercial del modelo base hace referencia a 35B, lo que sugiere que parte de esos parametros corresponden a la tabla n-gram y no al cuerpo del transformer.

La relevancia de esta ficha es practica: demuestra una via de despliegue de un MoE grande en dos GPU Ampere de 24 GB (RTX A4500) usando kernels Marlin W4A16 de vLLM, con la tabla n-gram residiendo en RAM de host. Es un checkpoint experimental, sin benchmarks publicados y con cero descargas en el momento de la consulta, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido con atencion y Gated DeltaNet, capa MTP, experto compartido y encoder de vision (qwen4_moe) |
| Parametros totales | 56.823.261.843 (safetensors del checkpoint cuantizado) |
| Parametros activos | no disponible (el nombre del modelo base indica A3B, es decir, ~3B activos) |
| Longitud de contexto | 131.072 tokens en la configuracion de servicio recomendada |
| Tipos de cuantizacion | W4A16 int4 simetrico, group size 128, round-to-nearest, sin calibracion; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized), libreria vllm |

## Arquitectura y entrenamiento

El checkpoint no introduce entrenamiento propio: es una cuantizacion post-entrenamiento del modelo base Qwen/Qwen4-35B-A3B. La arquitectura del base combina capas de atencion con Gated DeltaNet (un mecanismo de estado recurrente lineal), un esquema MoE con 256 expertos enrutados por capa mas un experto compartido, una capa de prediccion multi-token (MTP) usada para decodificacion especulativa, un encoder de vision y una tabla de embeddings n-gram de 20.500 millones de parametros. El prefijo A3B del nombre sugiere aproximadamente 3.000 millones de parametros activos por token.

La innovacion tecnica de este checkpoint es la estrategia de cuantizacion selectiva: solo los expertos enrutados se cuantizan a int4 (simetrico, grupos de 128, round-to-nearest sin datos de calibracion), mientras que atencion, Gated DeltaNet, experto compartido, router, encoder de vision, lm_head y la tabla n-gram permanecen en BF16. Esta decision preserva la precision de los componentes sensibles (router y atencion) a costa de mantener un peso total elevado. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B; el checkpoint no altera las capacidades, solo la precision numerica de los expertos.
- Modo de razonamiento explicito: la configuracion de servicio incluye `--reasoning-parser qwen4`, lo que indica soporte de etiquetas think en las respuestas.
- Tool calling / function calling: soportado via `--enable-auto-tool-choice --tool-call-parser qwen4` en vLLM.
- Capacidades de agente y razonamiento multi-paso: el parser de razonamiento y el soporte de tool calling permiten flujos agenticos multi-turno.
- Vision: el modelo base incluye encoder de vision, que se mantiene en BF16 en este checkpoint.
- Decodificacion especulativa: soporte de MTP con `num_speculative_tokens: 3` para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Contexto largo: hasta 131.072 tokens en la configuracion recomendada, con prefix caching habilitado.

## Casos de uso

- Despliegue de un MoE grande en hardware de gama media-alta: con 2x RTX A4500 (48 GB de VRAM total) y unos 45 GB de RAM de host, se puede servir un modelo de la familia Qwen4 que en BF16 no cabria en ese hardware. Adecuado para laboratorios con presupuesto limitado que quieran evaluar el modelo base sin comprar A100/H100.
- Evaluacion comparativa de cuantizaciones: util para medir la degradacion de calidad de int4 round-to-nearest frente al BF16 o al FP8 oficial en tareas de razonamiento y codigo, aunque el autor advierte que aun no hay benchmarks publicados.
- Prototipado de agentes con tool calling: la configuracion de vLLM con `--enable-auto-tool-choice` y el parser qwen4 permite montar pipelines de agentes que invocan funciones externas en un entorno de desarrollo con dos GPU consumer/profesionales.
- Procesamiento de documentos largos con vision: el encoder de vision en BF16 y la ventana de 131k tokens permiten tareas de extraccion y resumen sobre documentos extensos, siempre que el throughput no sea critico.
- Generacion de codigo asistida en entornos internos: el modelo base soporta generacion de codigo; este checkpoint permite ejecutarlo en infraestructura propia sin depender de APIs externas, con la cautela de validar la calidad tras la cuantizacion.
- Investigacion sobre cuantizacion selectiva: el checkpoint es un caso de estudio de que componentes conviene mantener en BF16 (router, atencion, experto compartido) y cuales toleran int4 sin calibracion, util para quienes disenan sus propias recetas de cuantizacion.
- Servicio con prefix caching para cargas repetitivas: con `--enable-prefix-caching` y contexto largo, resulta adecuado para escenarios con prompts de sistema extensos reutilizados (por ejemplo, asistentes con base de conocimiento fija).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay numeros comparativos frente a los checkpoints BF16 o FP8 oficiales.

Datos de rendimiento operativo declarados por el autor:

| Metrica | Valor |
|---|---|
| VRAM de pesos en GPU | ~24 GB (con la tabla n-gram en RAM de host) |
| RAM de host recomendada | ~45 GB |
| Tiempo de carga | ~35 minutos desde almacenamiento en red (~85 s por shard, limitado por CPU) |
| Hardware probado | 2x RTX A4500 (Ampere), kernels Marlin W4A16 MoE |
| Version de vLLM | >= 0.34.0 (imagen vllm/vllm-openai:qwen4) |

## Requisitos de hardware

- VRAM estimada: ~24 GB de pesos en GPU segun el autor, mas memoria para KV cache y activaciones; con contexto de 131k tokens el consumo adicional puede ser considerable.
- RAM de host: ~45 GB recomendados para mantener la tabla n-gram de 20.500 millones de parametros fuera de la GPU.
- GPU recomendadas: 2x RTX A4500 (configuracion probada); en general, GPU Ampere o superior con soporte de kernels Marlin W4A16 MoE. Con `--tensor-parallel-size 2` se reparte el modelo entre dos GPU.
- Cabe en GPU consumer: si, en el sentido de que dos GPU de 24 GB (RTX 3090/4090/A4500) suman 48 GB de VRAM; una sola GPU de 24 GB no es suficiente para los ~24 GB de pesos mas KV cache a contexto largo.
- Opciones de despliegue: vLLM >= 0.34.0 con la imagen `vllm/vllm-openai:qwen4` (las wheels publicadas no cargan aun `qwen4_moe`). No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP con 3 tokens puede mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| supercairos/Qwen4-35B-A3B-W4A16 | 56,8B totales (A3B activos segun nombre) | 131.072 | W4A16 int4 en expertos, resto BF16 | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible en esta ficha | no disponible | BF16 | apache-2.0 (segun checkpoint derivado) | Hugging Face |
| Checkpoint FP8 oficial de Qwen4-35B-A3B | no disponible | no disponible | FP8 | no disponible | mencionado por el autor, sin enlace |

No se dispone de datos de rendimiento comparativos entre estas variantes. La comparativa se limita a formato y disponibilidad.

## Limitaciones y advertencias

- Cuantizacion sin calibracion: round-to-nearest sobre los expertos puede degradar la calidad frente al BF16 o al FP8 oficial; el autor no ha publicado benchmarks que lo cuantifiquen.
- Checkpoint experimental: 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria.
- Dependencia de una imagen no estandar de vLLM: requiere `vllm/vllm-openai:qwen4` porque las wheels publicadas no cargan `qwen4_moe`; esto complica el mantenimiento y las actualizaciones.
- Carga lenta: ~35 minutos desde almacenamiento en red, con carga de expertos int4 limitada por CPU; poco adecuado para despliegues con arranque frecuente o escalado elastico.
- Requisito de RAM de host elevado (~45 GB) por la tabla n-gram; sin ella el modelo no funciona segun la configuracion descrita.
- Riesgo de alucinacion: inherente al modelo base; no evaluado en esta variante cuantizada.
- Idiomas soportados: no documentados; no se puede garantizar calidad multilingue sin evaluacion.
- Sesgos: no documentados en la informacion disponible.
- Licencia apache-2.0 declarada, lo que en principio permite uso comercial, pero conviene verificar la licencia del modelo base y de los pesos originales antes de produccion.
- No apto para produccion sin una evaluacion propia de calidad y latencia: el autor lo presenta como checkpoint de prueba con caveats explicitos.

## Enlaces

- Hugging Face: https://huggingface.co/supercairos/Qwen4-35B-A3B-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
