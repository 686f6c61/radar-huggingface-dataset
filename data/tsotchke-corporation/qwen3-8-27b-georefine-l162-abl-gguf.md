# Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-L162-abl-GGUF

## Resumen

Qwen3.8-27B-GeoRefine-L162-abl-GGUF es una cuantizacion GGUF experimental y sin certificar, publicada por Tsotchke-Corporation, del modelo abliterado huihui-ai/Huihui-Qwen3.8-27B-abliterated, que a su vez deriva de Qwen/Qwen3.8-27B. Es un modelo de generacion de texto de 27.320.697.856 parametros (27,32 mil millones) en arquitectura tipo Qwen3.5 (tag qwen3_5, con capas SSM y atencion), distribuido en un unico artefacto GGUF v3 de 16.249.419.840 bytes (15,13 GiB) con 866 tensores.

El valor practico de esta ficha es la cuantizacion mixta: un suelo Q4_K para la mayoria de pesos, Q8_0 para las matrices K/V de atencion y para los parametros alpha/beta de SSM, y Q6_K para el embedding y la proyeccion de salida. Eso rebaja el modelo abliterado de ~27B a 15,13 GiB, un tamano manejable en GPU de consumo de 24 GB de VRAM con contexto limitado, y permite ejecutarlo en llama.cpp, LM Studio u Ollama.

Es relevante ahora porque la oferta de modelos abliterados (sin alineamiento de rechazo) de tamano medio-grande y con pesos abiertos es escasa, pero tambien es un artefacto marcado explicitamente como "uncertified" y "experimental": no hay evaluacion de calidad conductual, ni certificacion SAE, ni cualificacion de runtime. Debe tratarse como material de archivo para pruebas, no como release de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con componentes SSM (tag qwen3_5; parametros SSM alpha/beta presentes), base Qwen3.8-27B abliterado |
| Parametros totales | 27.320.697.856 (27,32B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixto: Q4_K (351 tensores), Q8_0 (128), Q5_K (25), Q6_K (2), F32 (360). Etiqueta de fichero `Q4_K_M_CUSTOM`; header hereda `general.file_type = 7` (Q8_0), que no describe la mezcla real |
| Idiomas soportados | ingles (en), chino (zh), multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF v3, 866 tensores, 51 entradas de metadatos, alineacion de 32 bytes, 16.249.419.840 bytes (15,13 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion (no un entrenamiento nuevo) de huihui-ai/Huihui-Qwen3.8-27B-abliterated, fijado al commit `739e3c5b89849f6c238ce1e5b70008612ae42cdd`, que a su vez procede de Qwen/Qwen3.8-27B. Los tags de arquitectura apuntan a la familia Qwen3.5/qwen3_5 y la propia disposicion de cuantizacion menciona parametros SSM alpha/beta, lo que indica una arquitectura hibrida con capas de espacio de estados junto a atencion. La abliteracion consiste en la supresion de direcciones de rechazo en los pesos de un modelo alineado; no se documentan en esta ficha los datos de entrenamiento del modelo original, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica a destacar es la politica de cuantizacion GeoRefine L162: suelo Q4_K para el grueso de los tensores, Q8_0 para las matrices K/V de atencion y para alpha/beta de SSM, y Q6_K para embedding y salida, buscando preservar los tensores mas sensibles al error. La calibracion reutiliza el imatrix historico de stock de Qwen3.8-27B (SHA-256 `0405bcb37a6ab0b7bb94ccb98d0fb4d8e87fd53daf9750eb4bb331aceabbc7a3`), no una matriz calculada sobre el modelo abliterado (esa seria la variante v2). No se usa receta estandar Q4_K_M de llama.cpp pese a la etiqueta del fichero. Existe un verificador `verify_artifact.py` y un `artifact-manifest.json` para comprobar el SHA-256 completo del peso.

## Capacidades

- Generacion de texto conversacional multi-turno, con los tags `conversational`, `coding` y `reasoning`.
- Generacion de codigo y razonamiento tecnico, segun los tags del repositorio.
- Respuestas sin rehusar por alineamiento (abliterated / uncensored), util para tests de robustez y para dominios con filtros excesivos.
- Capacidades multilingues declaradas: ingles, chino y multilingue.
- Compatible con runtimes GGUF (llama.cpp, LM Studio, Ollama) y con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de tool calling / function calling y de agentes: no disponible (no documentado en la informacion proporcionada).
- Modo de razonamiento explicito con etiquetas think y capacidades de vision o audio: no disponible.

## Casos de uso

- Evaluacion de robustez y red teaming: el modelo abliterado permite medir hasta que punto el alineamiento de Qwen3.8-27B bloquea peticiones sensibles, comparando respuestas antes y despues de la abliteracion en un entorno GGUF local sin servicios de terceros.
- Investigacion sobre cuantizacion mixta: sirve como artefacto de referencia para estudiar el impacto de Q4_K frente a Q8_0 en K/V y SSM alpha/beta, con verificacion de integridad mediante `verify_artifact.py` y el SHA-256 publico.
- Asistente de programacion en local: su etiqueta `coding` y su tamano de 15,13 GiB permiten cargarlo en una GPU de 24 GB con contexto corto para autocompletado y generacion de funciones, sin enviar codigo a una API externa.
- Analisis y generacion de texto en ingles y chino: utiles para prototipos multilingues donde se prefiera una sola ventana de contexto y no depender de modelos comerciales.
- Experimentos de conversacion multi-turno: el tag `conversational` y la plantilla de chat heredada (`chat_template.jinja` del padre) permiten montar un chatbot de laboratorio en LM Studio u Ollama para comparar estilos de respuesta.
- Banco de pruebas de agentes y prompting: pese a no estar documentado el soporte de tool calling, puede usarse en pipelines de investigacion para validar formatos de prompt y salidas estructuradas antes de pasar a un modelo certificado.
- Docencia y formacion en IA abierta: como ejemplo real de cadena de derivacion (base Qwen -> abliterado -> cuantizacion mixta -> archivo experimental), con trazabilidad completa de revisiones y digests.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las comprobaciones numericas historicas de L162 no son veredictos de capacidad, que la comprobacion CPU de aritmetica con un solo prompt es solo una prueba de cordura y que la calidad conductual, la certificacion SAE y la cualificacion de runtime estan sin testear (UNTESTED).

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 15,13 GiB en disco; con overhead de contexto y buffers de KV en Q8_0, calcular en torno a 16-18 GiB de VRAM para contexto moderado. Las capas K/V en Q8_0 reducen el coste de la cache respecto a Q4_K, pero un contexto muy largo sigue aumentando la memoria de forma significativa.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para produccion; RTX 4090 / RTX 6000 Ada (24-48 GB) para uso individual con contexto acotado.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y RTX 5090 de 24 GB o mas; en tarjetas de 16 GB solo con offload parcial a CPU o cuantizacion mas agresiva (no incluida en este repo).
- Despliegue: llama.cpp, LM Studio, Ollama, y endpoints compatibles con GGUF v3. La cualificacion de runtime esta marcada como no testeada por el autor; para releases certificados de Selenite recomienda `pip install -U "georefine-runtime>=3.9.0"`.
- Latencia y throughput: no disponibles. No hay mediciones de tokens por segundo publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-L162-abl-GGUF | 27,32B | no disponible | sin benchmarks (uncertified) | Apache 2.0 | GGUF en Hub, 618 descargas |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27B (padre) | no disponible | no disponible | Apache 2.0 | pesos completos en Hub (referenciado por el repo) |
| Qwen/Qwen3.8-27B | 27B (base) | no disponible | no disponible | Apache 2.0 | pesos oficiales en Hub |
| Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Facet / Clear | 27B | no disponible | releases certificados por el autor | Apache 2.0 | en Hub (alternativas recomendadas) |

## Limitaciones y advertencias

- Artefacto experimental y uncertified: calidad conductual, certificacion SAE y cualificacion de runtime estan sin probar. No hay veredicto PASS de comportamiento.
- La calibracion usa el imatrix historico del modelo base stock, no una matriz del modelo abliterado; el autor identifica una variante v2 con matriz propia, pero este fichero no es esa.
- El header GGUF conserva `general.file_type = 7` (Q8_0), que no refleja la mezcla real de tensores; cualquier herramiena que decida por ese campo puede clasificarlo mal. La etiqueta de nombre `Q4_K_M_CUSTOM` no equivale a la receta Q4_K_M estandar.
- La abliteracion elimina el mecanismo de rechazo del padre: es esperable que el modelo no decline peticiones sensibles, con riesgo de contenido inapropiado, sesgos sin moderacion y daño en aplicaciones publicas.
- Riesgo de alucinacion tipico de un cuantizado Q4_K: sin evaluacion publicada, no hay evidencia de su degradacion frente al padre en tareas de codigo o razonamiento.
- Contexto e idiomas: la longitud de contexto no esta documentada; no asumir capacidad larga. Los idiomas declarados son ingles, chino y multilingue generico, sin garantia de calidad en castellano.
- Licencia Apache 2.0 en el repo; sin embargo, conviene revisar las condiciones heredadas de Qwen3.8-27B y las implicaciones de la abliteracion para uso comercial y de cara al publico.
- El autor recomienda no usar este archivo como release de produccion y apunta a Selenite-Qwen3.8-27B-Abliterated-Facet y Selenite-Qwen3.8-27B-Abliterated-Clear como releases certificados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-L162-abl-GGUF
- Modelo padre abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Release certificado Facet: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Facet
- Release certificado Clear: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Clear
- Paper, blog y demos: no disponible en la informacion proporcionada.
