# oaica/oaica-35b-a3b-qwen4-uncensored-oqm

## Resumen

OAICA 35B-A3B Qwen4 Uncensored es un ajuste "uncensored" del modelo MoE Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos), publicado por el usuario oaica en Hugging Face el 20 de diciembre de 2026. El modelo se distribuye en un contenedor cifrado propio en formato `.oqm` (variante k4p), protegido mediante una clave de licencia y una identificacion de clave (key id 8), de modo que los pesos no son accesibles en claro: es necesario un arranque autenticado con `oaica_server`.

La relevancia inmediata reside en dos caracteristicas tecnicas: una ventana nativa de 1.048.576 tokens sin necesidad de YaRN (max_position_embeddings declarado por Qwen4) y una torre de vision sidecar (ViT de profundidad 27, hidden 1152, salida 2048; 893 MB en safetensors). El modelo se presenta como un MoE de 35B/3B con capacidades de vision, orientado a despliegues de contexto muy largo. La licencia es propietaria ("other", BizTransit Sdn Bhd, 891234-X) y la inferencia exige software y clave del proveedor, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (derivada de Qwen4-35B-A3B) con torre de vision ViT sidecar |
| Parametros totales | 35.000 millones (etiqueta del modelo; no detallado por componente) |
| Parametros activos | 3.000 millones |
| Longitud de contexto | 1.048.576 tokens nativos (sin YaRN) |
| Tipos de cuantizacion | Contenedor k4p cifrado; KV cache configurable en FP4/F16/I8 mediante variables de entorno (OAICA_KV_FP4, OAICA_KV_F16, OAICA_KV_I8). No se documentan GGUF ni AWQ/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | other (BizTransit Sdn Bhd, 891234-X); arranque sujeto a licencia, pesos no en claro |
| Formato de pesos | Contenedor .oqm cifrado de 33.377.284.736 B en 8 partes de 4 GiB (part-000 a part-007); torre de vision en safetensors (893.175.192 B) |
| Tokenizer | TOK1 embebido en el contenedor |
| Huella sha256 (archivo completo tras `cat`) | 3492f463150a7ec1ad34898a121c9adf0d2c4629ffc63837448f32299058d8f4 |
| Vision | ViT sidecar, profundidad 27, hidden 1152, salida 2048 |

## Arquitectura y entrenamiento

El modelo es un mixto de expertos (MoE) de 35B millones de parametros totales con 3B activos, etiquetado como Qwen4-35B-A3B. La model card no ofrece detalles del proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si documenta es la infraestructura de ejecucion: un contenedor k4p cifrado y un formateo de KV cache anticipado en FP4/I8/F16 con un "GDN" en F32 segun la medicion realizada. La torre de vision es un ViT independiente (profundidad 27, hidden 1152, salida 2048) que se sirve como sidecar, lo que permite desacoplar el encoder visual del modelo de lenguaje.

El autor describe el modelo como un ajuste "uncensored", pero no detalla el metodo de ajuste (SFT, DPO, ablación de rechazos u otros) ni el dataset. La informacion solo verifica pruebas de contexto largo: aguja en 336.916 tokens (acierto en 394 s) y en 948.916 tokens (acierto en 1.318 s) sobre una A100 de 80 GB.

## Capacidades

- Generacion de texto en modo decoder-only con ventana nativa de 1.048.576 tokens sin YaRN.
- Razonamiento de largo alcance y recuperacion de informacion "needle in a haystack" verificado hasta 948.916 tokens en pruebas del autor.
- Procesamiento de imagenes mediante torre de vision sidecar (ViT): prueba de imagen transcribiendo "OAICA VISION 42" con 153 tokens de prompt.
- Ajuste "uncensored": el autor indica que el modelo evita los mecanismos de rechazo habituales, sin documentar el metodo.
- KV cache configurable en FP4/F16/I8, con un pool de slots estimado en 6,97 GiB a 1M en A100 80 GB.
- Tool calling, function calling, agentes y capacidades multilingues: no disponibles en la informacion proporcionada.
- Idiomas: no disponibles.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 1.048.576 tokens nativos, el modelo puede ingerir bases de codigo o manuales completos sin troceado ni recuperacion, lo que reduce errores de contexto y simplifica Pipelines de revision.
- Revision de contratos o expedientes legales largos: la ventana de 1M permite cargar un expediente completo en una sola pasada y plantear preguntas sobre clausulas dispersas; el ajuste uncensored reduce rechazos en la extraccion.
- Analisis forense de transcripciones y logs: la recuperacion verificada a ~950k tokens lo hace apto para localizar eventos concretos en registros muy extensos sin recursion ni resumen intermedio.
- Digitalizacion y descripcion de documentos con imagenes: la torre ViT permite transcribir texto de capturas o escaneos (verificado con una sonda de imagen) e integrarlo en el contexto textual.
- Asistente de investigacion bibliografica: cargar decenas de articulos o libros completos en un solo contexto y comparar metodologias; los 3B activos mantienen un coste de inferencia bajo frente a un denso de 35B.
- Pipeline interno de generacion sin restricciones de moderacion: para tareas de redaccion tecnica o analisis sensible donde los filtros de rechazo interfieren, siempre que la licencia y el cifrado del contenedor lo permitan en el despliegue previsto.
- Despliegue en GPU de 24 GB con contexto reducido: el autor indica `--max-seq 32768`, lo que habilita prototipado local de agentes y chat con vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni comparativas con otros modelos). Solo constan las mediciones de contexto largo del autor:

| Prueba | Resultado | Tiempo | Hardware |
|---|---|---|---|
| Needle a 336.916 tokens | Acierto | 394 s | A100 80 GB |
| Needle a 948.916 tokens | Acierto | 1.318 s | A100 80 GB |
| Sonda de imagen ("OAICA VISION 42") | Transcripcion correcta, 153 tokens de prompt | no disponible | A100 80 GB |
| Arranque a `--max-seq 1048576` | Slot pool 6,97 GiB; vision encoder READY | no disponible | A100 80 GB |

## Requisitos de hardware

- VRAM para contexto completo (1M): el autor indica 80 GB de GPU; el pool de KV con la escalera FP4/I8 ocupa aproximadamente 5,9 GiB por slot a 1M.
- VRAM para contexto reducido: `--max-seq 32768` en GPU de 24 GB (recomendacion del propio autor).
- Contenedor completo: 33.377.284.736 B (unos 31,1 GiB) mas la torre de vision (893.175.192 B, unos 0,83 GiB) que hay que descargar y ensamblar con `cat` en 8 partes.
- GPU recomendadas: A100 80 GB para la ventana completa; para 24 GB (p. ej. RTX 4090) se limita a 32.768 tokens. No se documentan requisitos en H100 ni en GPU de consumo menores.
- Despliegue: exclusivamente mediante `oaica_server` con variables de entorno OAICA_VISION_TOWER, OAICA_OQM, OAICA_OQM_STANDALONE, OAICA_KV_FP4/F16/I8 y OAICA_LICENSE_KEY. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: en A100 80 GB, 394 s a ~337k tokens y 1.318 s a ~949k tokens en las pruebas de needle. El throughput general no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Rendimiento documentado |
|---|---|---|---|---|---|
| OAICA 35B-A3B Qwen4 Uncensored | 35B totales / 3B activos | 1.048.576 nativos | Propietaria (BizTransit, "other") | .oqm cifrado + safetensors vision; solo oaica_server | Needle hasta ~949k tokens; sin benchmarks publicos |
| Qwen4-35B-A3B (base) | 35B / 3B activos | 1.048.576 segun max_position_embeddings citado | no disponible en la informacion | no disponible | no disponible |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la informacion proporcionada otros modelos comparables de la misma categoria (MoE 35B/3B con vision y 1M de contexto) para completar la tabla.

## Limitaciones y advertencias

- **Pesos cifrados y licenciamiento:** el contenedor `.oqm` esta cifrado (key id 8, lease-gated) y no se puede inspeccionar ni convertir a GGUF, safetensors o cualquier formato abierto. El arranque exige una clave de licencia y el software `oaica_server`; sin ellos el modelo es inutilizable.
- **Licencia propietaria:** licencia "other" de BizTransit Sdn Bhd (891234-X). No se detallan los terminos de uso comercial; hay que consultar al proveedor antes de integrarlo en produccion.
- **Ajuste uncensored sin documentar:** el autor no especifica el metodo de ajuste ni el dataset. esto implica riesgo de sesgos y de respuestas fuera de politica sin trazabilidad.
- **Riesgo de alucinacion:** al no haber benchmarks publicados, no hay datos objetivos de calidad ni de fidelidad; el caso de uso con 1M de contexto no reduce por si solo el riesgo de alucinacion.
- **Soporte de herramientas y agentes:** no documentado en la model card. No se puede asumir tool calling ni razonamiento multi-paso con llamadas a herramientas.
- **Idiomas:** no disponibles. No hay garantia de comportamiento en castellano ni de cobertura multilingue.
- **Ecosistema y portabilidad:** no hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI. La portabilidad es nula: cualquier migracion exige rehacer el despliegue con el servidor propietario.
- **Coste computacional en contexto largo:** las pruebas de needle a ~949k tokens tardan 1.318 s en A100 80 GB; a esa escala la latencia interactiva no es viable y el uso es por lotes.
- **Reputacion y senales debiles:** el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la verificacion independiente es inexistente.
- **Enlaces de vision con el mismo cifrado:** la torre ViT es safetensors en claro pero su uso esta integrado en `oaica_server` con la clave de licencia; requiere el software del proveedor.

## Enlaces

- Hugging Face: https://huggingface.co/oaica/oaica-35b-a3b-qwen4-uncensored-oqm
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
