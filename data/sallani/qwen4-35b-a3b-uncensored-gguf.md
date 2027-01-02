# sallani/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una compilación cuantizada en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. Ha sido publicado por el usuario sallani el 1 de enero de 2027 bajo licencia Apache-2.0.

La principal particularidad de esta variante es que se ha aplicado un proceso de abliteracion (ablacion de la direccion de rechazo) sobre los pesos oficiales de Qwen4-35B-A3B, eliminando los mecanismos de negativa del modelo ante consultas tecnicas dual-use. El autor lo orienta explicitamente a pruebas de penetracion autorizadas, CTF, analisis de exploits, ingenieria inversa de malware y revision de codigo seguro, ambitos donde los modelos alineados convencionalmente rechazan responder.

El modelo se distribuye exclusivamente en GGUF multiarchivo, compatible con llama.cpp, LM Studio, Ollama, Jan y otros runners locales, e incluye cuantizaciones IQ calibradas con imatrix para ajustarse a equipos de 32-36 GB de memoria unificada como un Apple M4 Max. La ficha tecnica disponible es escasa: no se publican datos de benchmarks ni de entrenamiento especificos de esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en Qwen4 (stack `qwen4_moe` en llama.cpp) |
| Parametros totales | ~35B (35.000 millones) |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | IQ2_XXS, UD-IQ2_XXS, IQ3_S, UD-IQ3_S, Q4_K_M, UD-Q4_K_M |
| Idiomas soportados | ingles y frances (en, fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF multiarchivo |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de la familia Qwen4, disenada para activar unicamente una fraccion pequena (~3B de ~35B) de los parametros por token, lo que reduce el coste computacional por inferencia a costa de mantener un footprint de memoria total elevado. El stack de conversion `qwen4_moe` de llama.cpp mantiene una tabla PLE/Engram (n-gramas) de carga perezosa desde disco, lo que permite que la tabla grande resida en SSD mientras los expertos activos operan en memoria.

Sobre los pesos officiels de Qwen4-35B-A3B (Apache-2.0), el autor aplica una pasada de abliteracion completa (retirada de la direccion de rechazo en la torre de atencion), convierte a GGUF con soporte `qwen4_moe` y cuantiza con una receta tipo oficial: atencion, expertos compartidos y PLE a mayor precision, expertos comprimidos, y calibracion imatrix en las cuantizaciones IQ. No se detallan aun los datos de entrenamiento originales del modelo base (tokens, composicion del dataset, RLHF/DPO), ni el numero de tokens consumidos en la pasada de abliteracion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y frances.
- Razonamiento tecnico y respuestas a consultas de ciberseguridad que otros modelos rechazan (red team, analisis de exploits, ingenieria inversa de malware, revision de codigo seguro).
- Capacidad de codigo y depuracion, reforzada por el foco del autor en revision de codigo.
- Contexto largo soportado por la arquitectura MoE y la carga perezosa de la tabla PLE/Engram (longitud exacta no publicada).
- Ejecucion local en runners compatibles con GGUF (llama.cpp, LM Studio, Ollama, Jan, etc.).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Pruebas de penetracion autorizadas: generar hipotesis de explotacion, analizar respuestas de servicios y redactar informes tecnicos sobre superficies de ataque, donde el modelo no bloquea preguntas dual-use por estar abliterado.
- CTF y laboratorios de seguridad: asistir en la resolucion de retos de reversing, forense y web, aprovechando el contexto largo y la ausencia de filtros de rechazo.
- Analisis de exploits y vulnerabilidades: extraer y comentar codigo de exploit publico o CVE, explicando el funcionamiento sin obligar al operador a sortear negativas repetitivas.
- Ingenieria inversa de malware: resumir fragmentos de pseudocodigo descompilado, describir la logica de comunicacion C2 o identificar tecnicas de persistencia.
- Revision de codigo seguro: auditar modulos en busca de patrones vulnerables (inyeccion, deserializacion insegura, criptografia debil) en pipelines de revision.
- Formacion tecnica y redaccion de material docente: generar escenarios de laboratorio y explicaciones en ingles o frances sin las negativas tipicas de modelos alineados.
- Ejecucion local en estaciones de trabajo: al distribuirse en GGUF, permite operar sin enviar codigo sensible a APIs externas, algo relevante en entornos de seguridad donde el codigo auditado no puede salir del host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamanos indicados por el autor):
  - IQ2_XXS / UD-IQ2_XXS: ~23-24 GB.
  - IQ3_S / UD-IQ3_S: ~29-31 GB.
  - Q4_K_M / UD-Q4_K_M: ~35 GB.
- GPU recomendadas por el autor: Apple M4 Max con 36 GB de memoria unificada (caso de referencia); en GPUs dedicadas, modelos con 40 GB o mas (A100 40/80, H100, RTX A6000 48 GB) son los candidatos naturales para IQ3/Q4, aunque el autor no los menciona explicitamente.
- Cabe en GPU de consumo: la cuantizacion IQ2_XXS (~23-24 GB) puede intentarse en RTX 4090 24 GB con poco margen; no confirmado por el autor. En GPUs de 16 GB no cabe a la cuantizacion minima publicada.
- Opciones de despliegue: llama.cpp (`llama-cli -hf sallani/Qwen4-35B-A3B-Uncensored-GGUF:IQ3_S -c 8192`), LM Studio, Ollama, Jan, Llama app y vLLM (modo GGUF).
- Latencia y throughput estimados: no disponible.
- Nota de ejecucion: la tabla PLE/Engram puede mantenerse en SSD en aplicaciones locales, reduciendo la presion de memoria a costa de posible latencia adicional en los accesos.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| sallani/Qwen4-35B-A3B-Uncensored-GGUF | ~35B / ~3B | no disponible | Apache-2.0 | GGUF | Variante abliterada, solo en/fr |
| Qwen/Qwen4-35B-A3B (base oficial) | ~35B / ~3B | no disponible | Apache-2.0 | safetensors | Modelo origen, con alineacion estandar |
| Otras variantes abliteradas de Qwen4 MoE | no disponible | no disponible | no disponible | no disponible | No constan en la informacion proporcionada |

Ademas del modelo base oficial, no se dispone de datos sobre variantes comparables publicadas.

## Limitaciones y advertencias

- La abliteracion elimina las negativas de rechazo: el modelo respondera a practicamente cualquier consulta tecnica, incluidas las de uso malicioso, y la responsabilidad legal recae integramente sobre el operador.
- Riesgo incrementado de alucinacion en contenido tecnico de seguridad, ya que la abliteracion puede degradar ligeramente la coherencia y aumentar la generacion de detalles plausibles pero incorrectos.
- Idiomas limitados a ingles y frances; el castellano no esta declarado como soportado y su rendimiento es incierto.
- La longitud de contexto no esta documentada; el ejemplo del autor usa `-c 8192`, por lo que contextos mayores deben validarse empiricamente.
- El modelo base no incluye informacion publicada sobre sesgos; al derivar de un modelo con alineacion retirada, los sesgos del base pueden aflorar con menor filtro.
- La licencia Apache-2.0 permite uso comercial, pero no exime al operador del cumplimiento de leyes de ciberseguridad y proteccion de datos aplicables.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion comunitaria inexistentes, lo que desaconseja su uso en produccion sin pruebas propias.
- El requisito de memoria (23-35 GB segun cuantizacion) impide su ejecucion en portatiles o GPUs de consumo de gama media-baja.

## Enlaces

- [Hugging Face: sallani/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/sallani/Qwen4-35B-A3B-Uncensored-GGUF)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Perfil del autor: sallani](https://huggingface.co/sallani)
- [Repositorio llama.cpp](https://github.com/ggml-org/llama.cpp)
