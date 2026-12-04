# OpenferenceLabs/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es la distribucion en formato GGUF del modelo OpenferenceLabs/Qwen4-35B-A3B-Uncensored, una variante de "refusal reducido" (uncensored) del Qwen/Qwen4-35B-A3B original del equipo Qwen. El repositorio lo mantiene Openference Labs, la division de investigacion de Openference, y su unico proposito es cuantizar el checkpoint editado en safetensors a formato GGUF para su uso con llama.cpp; no aplica fine-tuning, merging ni edicion adicional sobre el modelo.

El modelo base emplea una arquitectura MoE (mixture of experts) con 35B parametros totales y 3B parametros activos por token, lo que explica el sufijo "A3B" del nombre. Segun la model card, el modelo base deriva de Qwen/Qwen4-35B-A3B en la revision 849378c8db0d4537b7c6731738147378729d8920 y conserva licencia Apache-2.0. El pipeline declarado es image-text-to-text, por lo que el modelo incorpora capacidades de vision a traves de un proyector multimodal separado.

La relevancia de esta ficha es doble: por un lado, ofrece una ruta de despliegue en hardware de consumo mediante cuantizacion GGUF con soporte de vision y decodificacion especulativa (MTP); por otro, el propio autor advierte que la publicacion esta pensada para investigacion en seguridad y analisis de modelos con filtros de rechazo reducidos, no para uso general sin supervision. En el momento de la consulta el repositorio registra 0 descargas y 0 likes, y la benchmark del autor sigue en ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer, con vision projector y MTP draft head |
| Parametros totales | 35B (nominal, segun nombre del modelo); 446.571.248 en un tensor safetensors del repo, dato no representativo del total |
| Parametros activos | 3B (segun nombre "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix; BF16 como base, quants derivados con llama-quantize (p. ej. Q4_K_M) |
| Idiomas soportados | no disponible (la calibracion incluye prosa en ingles, chino y codigo Python) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo principal, mmproj BF16 de vision, mtp BF16 draft head) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 35B parametros totales y 3B activos, segun la nomenclatura del nombre. Incluye tres componentes diferenciados en el repositorio GGUF: el modelo principal, un proyector de vision `mmproj-Qwen4-35B-A3B-Uncensored-BF16.gguf` de 0,9 GB y una cabeza de borrador MTP (multi-token prediction) `mtp-Qwen4-35B-A3B-Uncensored-BF16.gguf` de 3,8 GB, lo que habilita decodificacion especulativa. El modelo original Qwen4-35B-A3B procede del equipo Qwen; la variante "Uncensored" fue editada por Openference Labs para reducir la tasa de rechazos, aunque la model card no detalla la tecnica concreta de edicion en este repositorio (remite a la card del modelo base en safetensors).

La cuantizacion se realizo con `convert_hf_to_gguf.py --outtype bf16` desde el checkpoint editado, seguida de `llama-quantize --imatrix` usando una matriz de importancia calculada sobre un corpus de calibracion compuesto por prosa general (wikitext-2 train), codigo de la libreria estandar de Python, prompts de usuario inofensivos, prosa en chino y parrafos cortos de seguridad defensiva, con sha256 `be3d394f...`. Segun el autor, no se uso ningun conjunto de evaluacion (AdvBench, JailbreakBench, XSTest, MMLU ni otros) en la calibracion. El commit de llama.cpp empleado es `d8c5a344f5c090eb2bbccdf43659911ca369a850`, y los hashes de origen y de ficheros se registran en `reproduce.json`. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset original ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-turno, con modo de pensamiento (thinking) configurable mediante `chat_template_kwargs` `{"enable_thinking": false}`.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de vision BF16.
- Generacion de codigo, incluido codigo de la libreria estandar de Python, presente en el corpus de calibracion.
- Decodificacion especulativa mediante la cabeza MTP incluida, orientada a reducir latencia en llama.cpp.
- Soporte de plantilla de chat con Jinja (`--jinja`) en llama-server.
- Capacidades multilingues parciales: la calibracion incluye prosa en chino, pero no se declaran idiomas oficialmente soportados.
- Comportamiento de rechazo reducido (reduced-refusal), orientado a investigación de seguridad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de modelos: evaluar la tasa de rechazo y el comportamiento ante prompts dañinos en un modelo con filtros reducidos, usando el banco cerrado de Openference (benchmark.openference.com) como referencia metodologica.
- Analisis de robustez de salvaguardas: comparar respuestas del modelo uncensored frente al Qwen4-35B-A3B original para identificar que tipos de prompt activan o evitan el rechazo, con fines de auditoria.
- Despliegue local con llama.cpp en hardware de consumo: el formato GGUF y el quant Q4_K_M permiten ejecutar el modelo con `llama-server -ngl 99`, adecuado para entornos sin GPUs de datacenter.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text y el proyector `mmproj` permiten extraer texto o describir figuras en flujos de digitalizacion, aunque la calidad no esta validada por benchmark segun el autor.
- Redaccion asistida y generacion de codigo en entornos controlados: la presencia de codigo Python en la calibracion sugiere utilidad para tareas de programacion, siempre con revision humana dada la ausencia de benchmarks publicados.
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida permite medir ganancias de throughput en llama.cpp frente a decodificacion autoregresiva estandar.
- Prototipado de asistentes conversacionales multilingues (ingles/chino): el corpus de calibracion cubre ambos idiomas, si bien no hay garantia formal de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que "the benchmark is still running" y que los ficheros se subieron a medida que se verificaban, sin afirmar nada sobre su puntuacion, su cercania al BF16 ni su velocidad hasta que finalice la evaluacion. La unica comprobacion reportada es un "load-and-answer check" que arranca llama-server, pregunta `17 * 23` (espera `391`) y pide una explicacion de dos frases sobre un hash map, exigiendo respuesta no vacia, imprimible y sin bucles; el autor aclara que es una puerta de integridad, no una medida de calidad.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,7 GB en total, pero incluye el modelo principal cuantizado, el mmproj de 0,9 GB y el mtp de 3,8 GB; el quant Q4_K_M del modelo de 35B totales requiere aproximadamente 20-24 GB de VRAM solo para pesos, estimacion orientativa no confirmada por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria esperar A100 40/80 GB, H100 o RTX 4090 24 GB para el quant Q4_K_M, pero el autor no publica requisitos.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con Q4_K_M, sujeto a verificacion; no confirmado.
- Opciones de despliegue: llama.cpp (llama-server) con build que soporte Qwen4 (commit `d8c5a344f5c0`); vLLM, TGI, Ollama y otros no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles; la cabeza MTP sugiere soporte de decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| OpenferenceLabs/Qwen4-35B-A3B-Uncensored-GGUF | 35B (nominal) | 3B | no disponible | Apache-2.0 | GGUF | Variante uncensored cuantizada, con vision y MTP; benchmark pendiente |
| Qwen/Qwen4-35B-A3B | 35B (nominal) | 3B | no disponible | Apache-2.0 (segun card) | safetensors (original) | Modelo base sin edicion de rechazo; referencia de comparacion |
| OpenferenceLabs/Qwen4-35B-A3B-Uncensored | 35B (nominal) | 3B | no disponible | Apache-2.0 | safetensors | Checkpoint editado en safetensors del que deriva este GGUF |

No se dispone de datos de rendimiento comparado (benchmarks) para ninguno de los modelos de la tabla en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- El modelo no esta filtrado por seguridad y, segun el autor, una baja tasa de rechazo no es garantia de seguridad: las respuestas a prompts dañinos pueden ser perjudiciales aunque el detector no se active.
- Publicado para investigacion en seguridad y analisis; el usuario es responsable del uso que haga del modelo.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que midan factualidad, y el autor declara que la benchmark sigue en ejecucion.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas de trabajo de contexto largo.
- Idiomas soportados no declarados oficialmente; la calibracion incluye ingles, chino y codigo Python, pero no hay garantia de cobertura multilingue.
- Licencia Apache-2.0 permite uso comercial, pero la naturaleza uncensored del modelo puede implicar obligaciones adicionales de moderacion en productos orientados a usuarios finales.
- El repositorio registra 0 descargas y 0 likes, y el autor advierte que la benchmark no ha finalizado; no se debe asumir paridad de calidad con el BF16 ni con el modelo original.
- La combinacion de `enable_thinking: false` con `reasoning_effort: "off"` provoca error en la plantilla de chat, segun la model card.
- Requiere un build especifico de llama.cpp (commit `d8c5a344f5c0` o posterior con soporte Qwen4); versiones anteriores pueden no cargar los ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenferenceLabs/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base en safetensors: https://huggingface.co/OpenferenceLabs/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentacion de Openference Labs: https://labs.openference.com
- Benchmark de modelos uncensored: https://benchmark.openference.com
- Codigo de construccion y evaluacion: https://github.com/openferencelabs/ofl-uncensored-recipes
- Acceso alojado via API: https://openference.com
- Comunidad en Discord: https://discord.gg/tcPyZuwB9Y
