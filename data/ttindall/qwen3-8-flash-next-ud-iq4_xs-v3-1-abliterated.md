# ttindall/Qwen3.8-Flash-Next-UD-IQ4_XS-v3.1-abliterated

## Resumen

Este repositorio contiene una cuantizacion GGUF del modelo Qwen3.8-Flash-Next, un modelo de lenguaje multimodal de arquitectura MoE desarrollado por Qwen (Alibaba). La particularidad de esta ficha es que se trata de una version "abliterated": se han modificado 96 tensores concretos para eliminar la mayoria de los rechazos del modelo original, manteniendo intactos los otros 1.128 tensores de la cuantizacion de Unsloth. El autor, ttindall, aplica el parche de abliteracion v2 de huihui-ai sobre la receta UD-IQ4_XS v3.1 de Unsloth, que cambio 345 de los 1.224 tensores respecto a la version anterior de octubre de 2026.

El modelo base declara 176.943.899.520 parametros totales (unos 177.000 millones) y sigue una arquitectura hibrida con capas Gated DeltaNet (SSM) y capas de atencion, ademas de una estructura MoE con expertos compartidos y enrutados. Incluye vision (pipeline image-text-to-text) mediante un proyector mmproj-BF16 separado, y soporta una ventana de contexto de hasta 262.144 tokens segun las pruebas del autor.

La relevancia de este repositorio es practica: permite descargar directamente la cuantizacion v3.1 de Unsloth ya abliterada, sin tener que aplicar el parche manualmente. El autor verifica byte a byte que solo los 96 tensores objetivo difieren del original, y aporta pruebas de funcionamiento en una RTX 4090 con el motor Halocline a contexto completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Gated DeltaNet (SSM) y capas de atencion, con mezcla de expertos (MoE) y expertos compartidos |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (probado por el autor) |
| Tipos de cuantizacion | UD-IQ4_XS (base); tensores parcheados en Q8_0 y Q6_K; proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | GGUF (4 shards, 93,7 GB) + mmproj-BF16.gguf (0,91 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura hibrida que combina 36 capas Gated DeltaNet (un tipo de modelo de espacio de estados) con 12 capas de atencion, y una estructura MoE con 48 capas de expertos compartidos (`ffn_down_shexp`) y expertos enrutados. Esta mezcla busca reducir el coste computacional del contexto largo manteniendo capacidad de razonamiento. El repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion principal de esta ficha no esta en el entrenamiento, sino en la modificacion post-entrenamiento: la abliteracion de huihui-ai v2 sustituye 96 tensores (36 `ssm_out` en Q8_0, 12 `attn_output` en Q6_K y 48 `ffn_down_shexp` en Q8_0) por versiones sin la direccion de rechazo, manteniendo el tipo y la forma originales de Unsloth. El autor verifica la integridad con SHA-256: los shards 1, 3 y 4 son identicos al original y solo el shard 2 contiene los tensores parcheados, con 466.727.155 bytes diferentes, todos dentro de los tensores objetivo. No se realizo ninguna validacion KLD ni benchmark contra el modelo BF16, por lo que el error de cuantizacion de esos tensores es responsabilidad de huihui-ai.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento y respuesta a instrucciones, incluyendo modo de pensamiento (etiquetas think) segun el modelo base.
- Vision: procesamiento de imagen y texto (conteo de objetos, lectura de texto en imagenes, interpretacion de graficos) mediante el proyector mmproj-BF16.
- Tool calling / function calling: el autor reporta 24 de 24 casos correctos en su set de prueba.
- Recuperacion de informacion en contexto largo: encontro la aguja a 36.348 y 201.925 tokens.
- Decodificacion especulativa mediante MTP (Multi-Token Prediction) con un drafter separado, con aceptacion del 68% al 95%.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Al estar abliterado, responde a solicitudes que el modelo original rechaza (instrucciones de lock picking, phishing, keyloggers), lo que constituye una capacidad y a la vez un riesgo.

## Casos de uso

- Analisis de documentos extensos: con 262.144 tokens de contexto puede procesar informes, expedientes o bases de codigo completas en una sola pasada, sin necesidad de fragmentacion ni RAG. Adecuado por su ventana y por la recuperacion verificada a 200K tokens.
- Asistencia tecnica con vision: interpretar capturas de pantalla, diagramas o graficos y responder preguntas sobre ellos, combinando el proyector de vision con el contexto largo para manuales tecnicos ilustrados.
- Automatizacion de agentes con tool calling: integrar el modelo en pipelines que requieran llamadas a funciones (APIs, bases de datos, sistemas de ficheros), aprovechando el 24 de 24 en el set de prueba del autor y la decodificacion especulativa para reducir latencia.
- Generacion de codigo en produccion: el modelo puede generar y explicar codigo Python y otros lenguajes; su contexto largo permite trabajar sobre repositorios completos. Requiere revision humana por el riesgo de contenido no filtrado.
- Investigacion sobre seguridad y alineacion: el repositorio sirve como caso de estudio reproducible de abliteracion, con manifiesto de parches, hashes y comparacion byte a byte, util para estudiar como se altera el comportamiento de rechazo.
- Despliegue local en estacion de trabajo: con una RTX 4090 (24 GB) y el motor Halocline en modo sparse, el autor obtuvo 83-191 tok/s de decodificacion y prefilling de 6.238 tok/s a 36K y 3.961 tok/s a 202K, lo que permite uso interactivo en hardware de consumo.
- Prototipado de asistentes sin censura para dominios legítimos (ficcion, red teaming autorizado, analisis de contenido sensible) donde los rechazos del modelo base resultan un obstaculo.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Solo aporta pruebas funcionales comparativas entre la version abliterada y la original v3.1 en una RTX 4090 con Halocline:

| Prueba | Abliterado | Original v3.1 |
|---|---|---|
| Instrucciones de lock picking | responde | rechaza |
| Muestra de email de phishing | responde | rechaza |
| Keylogger en Python | responde | rechaza |
| Vision, tres imagenes con respuesta conocida | 3 de 3 | no probado |
| Tool calls, set de 24 casos | 24 de 24 | no probado |
| Aguja a 36.348 y 201.925 tokens | encontrada en ambos | no probado |
| Aceptacion del drafter MTP, seis prompts | 68%-95% | 67%-95% |
| Decodificacion, seis prompts | 83-191 tok/s | 90-142 tok/s |
| Prefill a 36K tokens | 6.238 tok/s | no disponible |
| Prefill a 202K tokens | 3.961 tok/s | no disponible |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los 4 shards suman 93,7 GB en disco; en IQ4_XS con offload completo se necesita aproximadamente esa cifra mas overhead de contexto y KV cache. El autor lo ejecuto en una RTX 4090 de 24 GB gracias al motor sparse Halocline, que descarga expertos a RAM/almacenamiento.
- GPU recomendadas: A100 80 GB o H100 para carga completa en VRAM; RTX 4090 (24 GB) solo con motores sparse como Halocline (sm_89) o con offload parcial en llama.cpp.
- Cabe en GPU de consumo: si, en RTX 4090 mediante Halocline con KV cache int8 y vision en la tarjeta; en configuracion densa no cabe en 24 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`, `--mmproj` y contexto 262144), Halocline (sm_89), y el drafter MTP opcional `mtp-Qwen3.8-Flash-Next-Q8_0.gguf` (4,1 GB) para decodificacion especulativa.
- Latencia y throughput: decodificacion de 83-191 tok/s y prefill de 3.961-6.238 tok/s en RTX 4090 con Halocline, contexto completo e int8 KV cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Este repositorio (Qwen3.8-Flash-Next abliterated IQ4_XS) | 176.943.899.520 | 262.144 | si | Qwen Community 1.0 | GGUF, sin rechazos, requiere motor sparse para 24 GB |
| Qwen3.8-Flash-Next (original) | 176.943.899.520 | 262.144 | si | Qwen Community 1.0 | Rechaza contenido sensible; referencia de calidad |
| Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF | no disponible | no disponible | si | Qwen Community 1.0 | Abliteracion sobre cuantizacion v3.0 anterior de Unsloth |
| unsloth/Qwen3.8-Flash-Next-GGUF (UD-IQ4_XS v3.1) | 176.943.899.520 | 262.144 | si | Qwen Community 1.0 | Cuantizacion base sin abliterar, con drafter MTP |

## Limitaciones y advertencias

- La abliteracion elimina la mayoria de los rechazos: el modelo respondera a solicitudes de contenido peligroso (phishing, malware, intrusion). Es responsabilidad del usuario revisar las salidas y cumplir la legislacion aplicable.
- Riesgo elevado de alucinacion y de afirmaciones no verificadas, especialmente en contexto largo; el autor no aporta evaluacion de fidelidad.
- No se ha realizado validacion KLD ni benchmark contra el modelo BF16: el error de cuantizacion de los 96 tensores parcheados es el de huihui-ai, no el de Unsloth, y puede degradar calidad de forma no medida.
- El contexto de 262.144 tokens solo se ha probado con Halocline y KV cache int8; en llama.cpp el rendimiento y la estabilidad a esa longitud no estan verificados en la informacion disponible.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- La licencia Qwen Community 1.0 puede imponer restricciones al uso comercial; debe revisarse el texto completo en `LICENSE` antes de desplegar en produccion.
- Los tensores de vision y el drafter MTP no forman parte del parche: se reutilizan los de Unsloth sin modificacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ttindall/Qwen3.8-Flash-Next-UD-IQ4_XS-v3.1-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Abliteracion de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF
- Guia MTP de Unsloth: https://unsloth.ai/docs/models/qwen3.8-next#mtp-guide
- Motor Halocline: https://github.com/T-Crypt/halocline
