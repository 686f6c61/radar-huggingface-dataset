# oreriano/qwen3.5-9b-appworld-rsi-public

## Resumen

El modelo `oreriano/qwen3.5-9b-appworld-rsi-public` es un ajuste fino (fine-tuning) del checkpoint base `Qwen/Qwen3.5-9B` orientado a tareas de agente sobre el entorno de benchmark AppWorld. Lo publica el usuario de Hugging Face `oreriano` como parte de una serie experimental denominada "Round 3 · Model M3", que acompaña a un harness de agente separado (`agent-rsi-harnesses`) que debe descargarse de forma independiente para reproducir el sistema completo.

El problema que aborda es el entrenamiento de un agente capaz de resolver tareas multi-paso sobre APIs y aplicaciones simuladas de AppWorld, mediante el ajuste con LoRA (rango 4, alpha 8) sobre llamadas a herramientas públicas exitosas. La versión M3 combinada con el harness H3b alcanza 33 de 90 tareas del conjunto Train (TGC 36,7 %), frente a 12 de 90 con el harness H3.

Es relevante ahora por su carácter de investigación: documenta una curva de desarrollo in-sample sobre un subconjunto público de 90 tareas Train, sin evaluaciones en Dev ni Test, y publica hashes de linaje y un archivo de emparejamiento modelo-harness para garantizar reproducibilidad. La arquitectura corresponde a la familia Qwen3.5 (aprox. 9,4 mil millones de parámetros), con soporte declarado de entrada imagen-texto a texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (familia del modelo base `Qwen/Qwen3.5-9B`); detalle interno no disponible |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card (el repo publica pesos safetensors; el formato GGUF u otros no se menciona) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis shards, según la model card) |
| Librería | transformers |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamaño del repositorio | 50,9 GB |
| Descargas | 81 |
| Fecha de creación | 2026-12-24 |
| Última actualización | 2026-12-27 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` y aplica actualizaciones LoRA de rango 4 con alpha de entrenamiento 8 durante dos épocas. La fusión se realizó con alpha 1 y el resultado se integró en los seis shards de pesos del checkpoint completo. El entrenamiento supervisó llamadas a herramientas públicas en episodios exitosos; GLM-5.3 proporcionó retroalimentación de práctica y correcciones durante el desarrollo, aunque el agente evaluó sin asistencia del profesor.

La evaluación se realizó sobre el conjunto Train del paquete de datos público de AppWorld (90 tareas; el paper original lista 105). Con el harness H3 el agente resolvió 12 de 90 tareas; con H3b (que añade guías para paginación, rutas de archivo y verificación) resolvió 33 de 90, con TGC 36,7 % y SGC 16,7 % (5 de 30 escenarios resueltos completamente). Cada estado final se puntuó dos veces con el evaluador oficial. La model card no menciona innovaciones de arquitectura propias del fine-tuning, como decodificación especulativa o atención lineal; el detalle de la arquitectura interna no está disponible.

## Capacidades

- Generación de texto y razonamiento de agente en tareas multi-paso sobre APIs y aplicaciones simuladas de AppWorld.
- Uso de herramientas (tool calling) supervisado durante el entrenamiento; el harness H3b añade guías de paginación, rutas de archivo y verificación.
- Razonamiento multi-paso y gestión de estado entre turnos, según el diseño del agente y el harness emparejado.
- Soporte de entrada imagen-texto a texto (etiqueta `image-text-to-text` en el pipeline declarado); la model card no detalla capacidades de visión concretas.
- Capacidades multilingües: no disponible.
- Capacidad especial: el sistema se diseñó como agente autónomo sin profesor en evaluación; no se menciona un modo "thinking" explícito ni etiquetas think en la documentación.

## Casos de uso

- Automatización de tareas empresariales sobre APIs simuladas (AppWorld): el agente puede encadenar llamadas a herramientas y gestionar estado multi-paso; su afinidad con AppWorld lo hace adecuado para experimentación en este entorno, no necesariamente en producción general.
- Investigación sobre fine-tuning de agentes: la publicación incluye hashes de linaje, un JSON de emparejamiento modelo-harness y un paquete de harness, lo que facilita reproducir la curva Round 1 → Round 3.
- Evaluación comparativa de harnesses: el mismo checkpoint M3 se usó con H3 y H3b para medir el impacto de guías de paginación, rutas y verificación (12/90 frente a 33/90), útil como caso de estudio.
- Desarrollo de pipelines con transformers: el modelo se carga con la librería `transformers` y el pipeline `image-text-to-text`, adecuado para prototipos en Python.
- Experimentación con cuantización y despliegue local: los pesos safetensors permiten aplicar cuantizaciones durante el desarrollo, aunque la model card no ofrece recetas específicas.
- Análisis de desempeño in-sample como referencia metodológica: la publicación documenta explícitamente que las cifras son in-sample y no incluyen Dev ni Test.

## Benchmarks y rendimiento

Datos disponibles en la model card:

| Benchmark | Conjunto | Agente | Tareas resueltas | TGC / SGC |
|---|---|---|---|---|
| AppWorld | Train (90 tareas) | M3 + H3 | 12/90 | no disponible (no se detalla en la model card) |
| AppWorld | Train (90 tareas) | M3 + H3b | 33/90 | TGC 36,7 % · SGC 16,7 % (5/30 escenarios) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores son in-sample sobre Train y no comparables con evaluaciones de Test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repo ocupa 50,9 GB en safetensors (probablemente en precisión alta y con shards redundantes de estado); la inferencia en BF16 requeriría aproximadamente 19 GB para 9,4 mil millones de parámetros, pero este valor es una estimación y no está en la documentación.
- GPUs recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: `transformers` (librería declarada) y un harness de Pi independiente (`oreriano/agent-rsi-harnesses`) que define requisitos de ejecución propios y un comando de lanzamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Resultado AppWorld Train |
|---|---|---|---|---|---|
| oreriano/qwen3.5-9b-appworld-rsi-public (M3) | 9,41 M | no disponible | Apache 2.0 | Hugging Face, 81 descargas | 33/90 con H3b; 12/90 con H3 |
| Qwen/Qwen3.5-9B (base) | no disponible | no disponible | no disponible | Hugging Face (base) | no disponible en esta ficha |
| Checkpoint Round 1 (M1) | no disponible | no disponible | Apache 2.0 | Tag `model-round1` en el mismo repo | no disponible en esta ficha |
| Checkpoint Round 2 (M2) | no disponible | no disponible | Apache 2.0 | Tag `model-round2` en el mismo repo | no disponible en esta ficha |

La comparativa con modelos externos a la familia no está disponible en la documentación proporcionada.

## Limitaciones y advertencias

- Los resultados (33/90, TGC 36,7 %, SGC 16,7 %) son in-sample sobre Train; no hay evaluación en Dev ni Test, por lo que no representan rendimiento fuera de distribución.
- El sistema completo requiere emparejar el modelo con el harness H3b; usar solo el checkpoint no reproduce los resultados publicados.
- La etiqueta `train-only` sugiere que el artefacto está orientado a entrenamiento y desarrollo; el uso en producción no está validado en la documentación.
- Capacidades multilingües no documentadas.
- No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K), por lo que no es posible comparar el modelo fuera del entorno AppWorld.
- Riesgo de alucinación y sesgos: no disponible.
- Restricciones de licencia: el modelo se publica como Apache 2.0, pero la model card indica que las licencias de terceros se aplican a sus respectivos componentes (el harness y el modelo base Qwen3.5-9B pueden tener condiciones propias no detalladas aquí).
- Requisitos de hardware y opciones de despliegue no documentados: la latencia y el rendimiento en producción no se pueden estimar.
- La model card advierte de que el release original combinado (commit `d320e059529f344725e0a44bd3dee5eb02adede8`) se mantiene solo para reproducciones históricas.

## Enlaces

- Modelo: https://huggingface.co/oreriano/qwen3.5-9b-appworld-rsi-public
- Tags de versión: https://huggingface.co/oreriano/qwen3.5-9b-appworld-rsi-public/tree/model-round1 · https://huggingface.co/oreriano/qwen3.5-9b-appworld-rsi-public/tree/model-round2 · https://huggingface.co/oreriano/qwen3.5-9b-appworld-rsi-public/tree/model-round3
- Release combinado histórico: https://huggingface.co/oreriano/qwen3.5-9b-appworld-rsi-public/tree/d320e059529f344725e0a44bd3dee5eb02adede8
- Harness H3b (guía): https://huggingface.co/oreriano/agent-rsi-harnesses/blob/main/appworld/round-3/README.md
- Harness H3b (ficheros): https://huggingface.co/oreriano/agent-rsi-harnesses/tree/main/appworld/round-3
- Extensión Pi H3b: https://huggingface.co/oreriano/agent-rsi-harnesses/resolve/main/appworld/round-3/harness/extension.mjs
- Harness H1: https://huggingface.co/oreriano/agent-rsi-harnesses/blob/main/appworld/round-1/README.md
- Harness H2: https://huggingface.co/oreriano/agent-rsi-harnesses/blob/main/appworld/round-2/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
