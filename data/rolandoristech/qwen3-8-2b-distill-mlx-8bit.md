# RolanDorisTech/Qwen3.8-2B-Distill-MLX-8bit

## Resumen

Qwen3.8-2B-Distill-MLX-8bit es una version cuantizada en formato MLX del modelo empero-ai/Qwen3.8-2B-Distill, un destilado comunitario de Qwen/Qwen3.8-2.4T-A95B reinyectado en la arquitectura Qwen3.5. Lo publica el usuario RolanDorisTech, que aplica su propio esquema de cuantizacion dinamica mixta (oQe, con ponderacion por importancia de activaciones) para producir un checkpoint de aproximadamente 8 bits en safetensors nativo de MLX. No es un lanzamiento oficial de Alibaba ni de Qwen: es una adaptacion de terceros pensada para inferencia local en Apple Silicon.

El modelo resuelve un problema muy concreto: ejecutar un modelo de razonamiento con plantilla de chat Qwen3 y ventana de contexto de 262.144 tokens en un portatil o Mac de sobremesa, sin GPU dedicada. Con 1.881.825.088 parametros reales (unos 1,88 mil millones) y un peso de repositorio de 2,0 GB, ocupa un espacio manejable en disco y en memoria unificada, y el autor reporta 97,5 tokens por segundo con un pico de 2,131 GB en un M1 Max.

Su relevancia actual es doble: por un lado, demuestra que la cuantizacion no uniforme por capas (oQ/oQe) permite conservar capacidad de razonamiento a anchos de bits bajos; por otro, ofrece una via practica de experimentacion con destilados de modelos frontera en hardware de consumo. La licencia Apache-2.0 facilita su reutilizacion, aunque conviene tener presente que las evaluaciones de calidad del propio modelo aun no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura Qwen3.5, tag `qwen3_5`), destilado de Qwen3.8-2.4T-A95B |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | oQ8e (mixta con ponderacion por importancia de activaciones, clase Q8 / ~8 bits); la familia incluye oQ4e, oQ5e y oQ6e en otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (compatible con mlx-lm, oMLX, LM Studio y mlx-swift) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen3.5, segun los tags del repositorio (`qwen3_5`, `qwen3`, `qwen3.5`, `qwen3.8`). El modelo base, empero-ai/Qwen3.8-2B-Distill, es un destilado comunitario de Qwen/Qwen3.8-2.4T-A95B (un modelo de mezcla de expertos de gran escala) hacia la arquitectura Qwen3.5, entrenado sobre aproximadamente 30.000 trazas de razonamiento segun la tabla de la familia publicada por el autor. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica destacable no esta en el entrenamiento sino en la cuantizacion. El esquema oQ mide la sensibilidad real de cada capa al error de cuantizacion mediante datos de calibracion y asigna un presupuesto de bits no uniforme, protegiendo capas criticas como `lm_head`, los embeddings de tokens y los primeros y ultimos bloques del transformer. La variante oQe anade una pasada de calibracion de importancia de activaciones (imatrix) que pondera el error por canal segun su relevancia durante la calibracion. El autor cita como respaldo metodologico SqueezeLLM (arXiv:2306.07629) y el observador `imatrix_mse` de LLM Compressor de vLLM. El resultado es un checkpoint MLX estandar que conserva el template de chat de Qwen3 con etiquetas think.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredado del proceso de destilacion sobre trazas de razonamiento del modelo profesor.
- Modo de razonamiento explicito mediante etiquetas think en el template de chat incluido (`chat_template.jinja`).
- Generacion de codigo y resolucion de problemas matematicos, aunque sin evaluaciones publicadas que lo cuantifiquen.
- Conversacion multi-turno con contexto muy largo: hasta 262.144 tokens nativos.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; el template de Qwen3 lo contempla habitualmente, pero el autor no lo documenta para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: plausibles por herencia del modelo base, sin verificacion publicada.
- Capacidades multilingues: no disponibles; el repositorio no declara lista de idiomas.
- Capacidades de vision o audio: no disponibles; el pipeline declarado es unicamente text-generation.

## Casos de uso

- Asistente local en Mac: con 2,0 GB de pesos y un pico medido de 2,131 GB en M1 Max, el modelo cabe holgadamente en la memoria unificada de cualquier Apple Silicon de 16 GB o mas, lo que permite tener un asistente permanente sin conexion a la nube.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir contratos, informes o bases de codigo extensas en una sola pasada, algo inusual en modelos de menos de 2 B de parametros.
- Prototipado de pipelines de razonamiento: util para validar cadenas de prompts con etiquetas think antes de escalar a modelos mayores, gracias a su bajo coste de inferencia y a su velocidad de 97,5 tok/s en M1 Max.
- Generacion de codigo asistida en el editor: integrable via LM Studio o mlx-lm como backend local para autocompletado y explicacion de fragmentos, con latencia interactiva en hardware de consumo.
- Educacion y tutoria automatica: conversaciones multi-turno con contexto persistente para explicar conceptos, resolver ejercicios paso a paso y mantener el hilo de una sesion larga.
- Evaluacion de tecnicas de cuantizacion: escenario de investigacion para comparar oQe frente a cuantizacion uniforme de mlx-lm a igual ancho de bits, replicando la metodologia descrita por el autor.
- Filtrado y clasificacion de texto a gran escala: su reducido footprint permite desplegar muchas instancias en paralelo sobre un solo equipo para tareas de etiquetado o moderacion.

## Benchmarks y rendimiento

El autor declara explicitamente que las evaluaciones de precision (MMLU, GSM8K, HumanEval, etc.) se publicaran en una futura actualizacion y que aun no estan disponibles. Los unicos datos medidos son de rendimiento de inferencia en M1 Max 64 GB:

| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput | 97,5 tok/s | M1 Max 64 GB, medicion local del autor |
| Pico de memoria | 2,131 GB | M1 Max 64 GB, medicion local del autor |
| Tamano en disco | 1,9 GB | Pesos oQ8e |

El benchmark de MMLU que aparece en la model card (300 muestras) corresponde a Qwen3.5-35B-A3B y documenta la metodologia oQ, no la calidad de este modelo:

| Bits | Cuantizacion uniforme (mlx-lm) | oQ |
|---:|---:|---:|
| 2-bit | 14,0 % | 64,0 % |
| 3-bit | 76,3 % | 85,0 % |
| 4-bit | 79,7 % | 83,3 % |

No se han publicado resultados de benchmarks de calidad para este checkpoint en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 2,1 GB en pico segun la medicion del autor; reservar 3-4 GB para margen de contexto largo y cache KV.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra). El formato MLX no es compatible con CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o mas; con 16 GB se puede ejecutar con contexto extendido con comodidad.
- Opciones de despliegue: mlx-lm (CLI y API de Python), oMLX, LM Studio y mlx-swift. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no leen safetensors MLX.
- Latencia y throughput: 97,5 tok/s medidos en M1 Max 64 GB por el autor; no hay datos para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-2B-Distill-MLX-8bit (este) | 1,88 B | 262.144 | MLX safetensors oQ8e | Apache-2.0 | Solo Apple Silicon; 1,9 GB; 97,5 tok/s en M1 Max |
| empero-ai/Qwen3.8-2B-Distill | 2 B (nominal) | no disponible | safetensors | no disponible | Modelo base sin cuantizar; requiere conversion a MLX o a otro runtime |
| Qwen3.8-2B-Distill-MLX-oQ4e (misma familia) | 1,88 B | 262.144 | MLX safetensors oQ4e | Apache-2.0 | 1,1 GB; menor huella, mayor perdida de precision esperada |
| Qwen3.8-4B-Distill-MLX-8bit (misma familia) | 4 B (nominal) | no disponible | MLX safetensors oQ8e | Apache-2.0 | 4,2 GB; mas capacidad a costa de memoria y velocidad |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un destilado comunitario, no un lanzamiento oficial de Alibaba o Qwen; la calidad puede diferir sustancialmente del modelo profesor Qwen3.8-2.4T-A95B.
- No hay evaluaciones de precision publicadas (MMLU, GSM8K, HumanEval); el autor las anuncia para una actualizacion futura. Cualquier uso en produccion deberia ir precedido de una evaluacion propia.
- Riesgo de alucinacion inherente a un modelo de 1,88 B de parametros, especialmente en tareas de conocimiento factual y contextos muy largos.
- La cuantizacion oQ8e, aunque preserva capas sensibles, introduce error respecto al base sin cuantizar; el impacto exacto no esta medido para este checkpoint.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base y los del dataset de destilacion, sin auditar.
- Idiomas soportados no declarados; no se garantiza un rendimiento multilingue equilibrado.
- Compatibilidad limitada a Apple Silicon: no funciona en CUDA, ROCm ni CPU x86 mediante los runtimes habituales. La compatibilidad con aplicaciones concretas (LM Studio, mlx-swift) debe verificarse contra la version instalada.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero el usuario asume la responsabilidad de verificar las obligaciones heredadas del modelo base y de los datos de destilacion.
- El repositorio tiene un volumen de descargas muy bajo (61) y cero likes, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RolanDorisTech/Qwen3.8-2B-Distill-MLX-8bit
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-2B-Distill
- Canal del autor (YouTube): https://www.youtube.com/@RolanDorisTech
- Documentacion de la metodologia oQ: https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
- Paper SqueezeLLM: https://arxiv.org/abs/2306.07629
- Documentacion de imatrix en LLM Compressor: https://docs.vllm.ai/projects/llm-compressor/en/latest/examples/imatrix/
