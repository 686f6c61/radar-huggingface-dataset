# oreriano/qwen3.5-9b-agent-rsi-round3

## Resumen

Model C es un checkpoint BF16 fusionado de la familia Qwen3.5, publicado por el usuario oreriano dentro de una serie experimental de mejora recursiva de agentes (recursive self-improvement). Deriva de la ronda 2 (modelo B) mediante un ajuste fino supervisado con LoRA que posteriormente se fusionó en los pesos finales. El modelo está orientado a tareas de agente y codigo, y se distribuye junto a un harness (H3.mjs) que funciona como extension de Pi para guiar la ejecución del agente durante tareas de resolución de issues.

Con 9.409.813.744 parámetros (aproximadamente 9,4 mil millones) y un contexto configurado de 131.072 tokens en el stack de servicio de referencia, el checkpoint ocupa 18,82 GB repartidos en seis shards de safetensors con 760 tensores en el índice. La licencia es Apache 2.0. Es relevante ahora porque documenta un flujo completo y reproducible de adaptación de un modelo base de 9B a tareas de agente sobre SWE-bench Verified, con trazabilidad de procedencia, manifiesto de artefactos y scripts de servicio.

El pipeline declarado es image-text-to-text, aunque la model card no detalla capacidades de visión más allá de esa etiqueta. La serie se presenta como experimental, sin claims de rendimiento en el conjunto de evaluación reservado (held-out).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles de capas y atención no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configuración del servidor de referencia) |
| Tipos de cuantizacion | No disponible (checkpoint distribuido en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, 760 tensores, 18,82 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5, un transformer de aproximadamente 9,4 mil millones de parámetros. La model card no especifica el número de capas, dimensiones ocultas, tipo de atención ni si incorpora mecanismos híbridos. El checkpoint hereda de la ronda anterior la omisión de 15 tensores auxiliares de predicción multi-token (multi-token prediction), lo que indica que el modelo base original incluía cabeceras MTP que no están presentes en este artefacto.

El entrenamiento de la ronda 3 consistió en un ajuste fino supervisado con LoRA sobre el modelo B (ronda 2), con 120 pasos, rango 4, alpha 8 y tasa de aprendizaje 0,0001. Se usaron 500 ejemplos finales de asistente extraídos de 238 tareas del split de evolución de 400 tareas de SWE-bench Verified; de ellos, 485 eran ejemplos de estudiante y 15 de profesor (teacher). La pérdida se promedió sobre los tokens supervisados por ejemplo y luego se balanceó entre fuentes, tareas y actualizaciones. El adaptador final se fusionó en los pesos del modelo C. Las 100 tareas reservadas (held-out) se excluyeron de las actualizaciones y la evaluación sobre ellas seguía en curso en el momento de la publicación; la model card no hace ninguna afirmación sobre el rendimiento en ese conjunto.

Como innovación destacable del release, se incluye el harness H3.mjs, una extensión única para Pi que añade guía durante la ejecución del agente sin introducir herramientas adicionales ni realizar llamadas al modelo por sí misma. El flujo completo de servicio de referencia usa SGLang 0.5.9, PyTorch 2.9.1 con CUDA 12.8 y Transformers 5.12.0.

## Capacidades

- Generación de texto conversacional y de código, orientada a tareas de agente.
- Resolución de issues y tareas de ingeniería de software dentro de un harness de agente (Pi con la extensión H3.mjs).
- Soporte de ejecución multi-paso mediante el harness, que puede editar archivos y ejecutar comandos de shell en un checkout aislado.
- Capacidad declarada de image-text-to-text por el pipeline tag, sin detalles adicionales en la model card.
- Capacidad multilingüe: no disponible (los idiomas no están documentados).
- Tool calling / function calling: no documentado explícitamente en la información disponible.
- Modo de razonamiento extendido (thinking): no documentado.

## Casos de uso

- Resolución automática de issues en repositorios: el modelo, ejecutado bajo el harness H3 con Pi, recibe un issue y un checkout aislado, edita archivos y ejecuta comandos para proponer un parche. Es adecuado porque el ajuste se realizó precisamente sobre tareas de SWE-bench Verified.
- Evaluación de pipelines de agentes de codigo: el launcher incluido (`harness/run_agent.py`) genera trazas JSONL por trayectoria, lo que permite medir tasas de éxito y depurar el comportamiento del agente en tareas reproducibles.
- Generación de parches en entornos de integración continua: el modelo puede integrarse en un servidor compatible con la API de OpenAI (SGLang lo expone en `/v1`) para que un orquestador externo solicite cambios de código sobre un workspace dado.
- Asistencia conversacional técnica con contexto largo: con 131.072 tokens de contexto configurados, puede mantener conversaciones multi-turno sobre bases de código extensas o documentación larga.
- Investigación en mejora recursiva de agentes: al ser una ronda documentada de una serie (round 1, 2 y 3) con procedencia y manifiestos, sirve como punto de partida reproducible para estudiar adaptación iterativa de modelos de 9B.
- Prototipado de extensiones de harness: H3.mjs demuestra cómo añadir guía de ejecución a un agente sin herramientas adicionales ni llamadas propias al modelo, patrón reutilizable para otros entornos.
- Fine-tuning posterior sobre tareas de software: el checkpoint fusionado en BF16 y con licencia Apache 2.0 puede servir de base para nuevos ajustes con LoRA sobre dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la evaluación sobre las 100 tareas held-out de SWE-bench Verified seguía en curso en el momento de la publicación y que no se hace ninguna afirmación sobre su rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 131.072 tokens el consumo crece de forma sustancial, como advierte la propia model card ("needs substantial GPU memory").
- GPU recomendadas: el stack de referencia usa SGLang con CUDA 12.8; para el contexto completo de 131.072 tokens se necesita una GPU de datacenter con memoria amplia (A100 80 GB, H100 80 GB o similar). Para contextos reducidos, una GPU de 24 GB (RTX 4090) podría ser insuficiente en BF16 por el tamaño de pesos más overhead; se requeriría cuantización, no distribuida en este repositorio.
- Cabe en consumer GPU: en BF16 no es viable en GPUs de 16-24 GB; no se proporcionan pesos cuantizados (GGUF, AWQ, GPTQ) en el repo.
- Opciones de despliegue: SGLang 0.5.9 (stack de referencia con `serve_model.sh`), Transformers 5.9/5.12 con PyTorch 2.8/2.9 y Accelerate 1.13 (script `run_model.py` con fallback a CPU). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oreriano/qwen3.5-9b-agent-rsi-round3 | 9,41B | 131.072 (config. servidor) | Agente de codigo, ajuste LoRA sobre SWE-bench Verified | Apache 2.0 | Hugging Face, experimental, 0 descargas |
| oreriano/qwen3.5-9b-agent-rsi-round2 | No disponible | No disponible | Ronda previa de la misma serie | Apache 2.0 (heredada) | Hugging Face |
| Modelos Qwen3.5 de 9B (upstream) | ~9B | No disponible en esta ficha | Base generalista | Apache 2.0 (según upstream) | Hugging Face |

La comparación con el modelo upstream Qwen3.5 de 9B es la referencia natural, ya que este checkpoint es un ajuste de la misma familia; sin embargo, la model card no incluye métricas comparativas ni detalles del modelo base original más allá del enlace a `docs/UPSTREAM_MODEL_CARD.md`.

## Limitaciones y advertencias

- Checkpoint experimental: la propia model card lo etiqueta como "experimental-checkpoint" y no reclama rendimiento en el conjunto held-out de SWE-bench Verified.
- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo base generalista, es previsible que herede sesgos del corpus de entrenamiento original.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de agente de código el riesgo se mitiga parcialmente con el harness y un entorno aislado.
- Limitaciones de contexto e idioma: los idiomas soportados no están documentados; el contexto de 131.072 tokens exige memoria de GPU considerable y no se garantiza en configuraciones reducidas.
- Restricciones de licencia: Apache 2.0 permite uso comercial; Pi es MIT y las dependencias empaquetadas conservan sus licencias respectivas.
- Caveat de producción: el harness H3 puede editar archivos y ejecutar comandos de shell; la model card recomienda usar un checkout aislado y mantener credenciales y archivos sensibles fuera del entorno del agente.
- Faltan 15 tensores auxiliares de predicción multi-token respecto al modelo base; si algún pipeline espera esas cabeceras, puede requerir ajustes.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria ni resultados de terceros.
- No se distribuyen pesos cuantizados, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round3
- Modelo de la ronda anterior: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round2
- Harness H3.mjs: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round3/resolve/rsi-round3-v1/harness/H3.mjs
- Model card upstream (referenciada en el repo): docs/UPSTREAM_MODEL_CARD.md dentro del repositorio
- Procedencia y manifiestos: provenance.json, artifact_manifest.json y harness/harness_manifest.json en el repositorio
- Licencia: LICENSE (Apache 2.0) en el repositorio
