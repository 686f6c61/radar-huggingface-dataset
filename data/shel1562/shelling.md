# sHEL1562/shelling

## Resumen

`sHEL1562/shelling` es un repositorio de Hugging Face publicado por el usuario sHEL1562 que, segun su propia model card, funciona como archivo de forks y referencias de snapshots mas que como un modelo entrenado de forma independiente. El repositorio ocupa 15,8 GB, emplea el formato safetensors y se distribuye bajo licencia AGPL-3.0. No se proporciona informacion sobre arquitectura, numero de parametros, longitud de contexto ni idiomas soportados.

El contenido de la model card se centra en instrucciones de despliegue con vLLM para varios modelos de terceros cuantizados (Agents-A1 en GPTQ INT4 y AWQ NVFP4, y Qwen-AgentWorld-35B-A3B en GPTQ Pro Int4), orientadas a un presupuesto maximo de 32 GB de VRAM. Tambien incluye notas sobre la instalacion de CUDA en WSL y enlaces a documentacion externa en docs.shel.sh. El repositorio se presenta como un snapshot de un proyecto AGPL llamado Odyssues.

Por su naturaleza de archivo y por la ausencia de especificaciones propias del modelo, esta ficha debe interpretarse con cautela: los datos tecnicos disponibles describen los modelos referenciados en la model card, no necesariamente los pesos alojados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card cita configuraciones de servicio de hasta 196.608 tokens para modelos de terceros) |
| Tipos de cuantizacion | no disponible para los pesos del repo; la model card referencia INT4 (GPTQ) y NVFP4 (AWQ) de modelos externos |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la informacion disponible. La model card no describe tipo de transformer, mecanismo de atencion, datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El autor indica que el repositorio es "un archivo de forks y referencias de snapshots" y que los ficheros incluidos provienen de entrenamientos independientes con licencias iniciales propias. Se menciona un snapshot de Git (`/repo.tar`) mantenido al dia para el proyecto AGPL Odyssues. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento propios.

## Capacidades

- No se documentan capacidades propias del modelo en la informacion disponible.
- La model card menciona configuraciones de vLLM con `--tool-call-parser qwen3_coder`, `--reasoning-parser qwen3` y `--enable-auto-tool-choice` para los modelos referenciados (Agents-A1 y Qwen-AgentWorld-35B-A3B), lo que sugiere soporte de tool calling y modo de razonamiento en esos modelos de terceros, no necesariamente en los pesos de este repositorio.
- No se documenta soporte multilingue, vision, audio ni agentes multi-paso para el modelo alojado.
- No se documenta modo de pensamiento ni etiquetas think propias.

## Casos de uso

- Archivo y trazabilidad de snapshots: el repositorio puede usarse como referencia versionada de un proyecto AGPL (Odyssues) mediante el fichero `/repo.tar`, util para equipos que necesitan reproducir un estado concreto del codigo fuente.
- Despliegue de modelos de terceros en vLLM: las ordenes de servicio incluidas sirven como plantilla para levantar Agents-A1 en GPTQ INT4 o AWQ NVFP4 con un presupuesto de 32 GB de VRAM, ajustando `--max-model-len`, `--gpu-memory-utilization` y `--kv-cache-dtype`.
- Servicio de agentes con tool calling: las configuraciones con `--tool-call-parser qwen3_coder` y `--enable-auto-tool-choice` permiten exponer un endpoint compatible con OpenAI para agentes que invocan herramientas, siempre que se usen los modelos referenciados.
- Entorno de pruebas en WSL: las instrucciones de instalacion de CUDA para WSL permiten montar un entorno de inferencia en Windows sin depender de paquetes .deb genericos.
- Evaluacion de cuantizaciones NVFP4 en Blackwell consumer: la model card documenta variables de entorno (`VLLM_USE_FLASHINFER_SAMPLER=0`) y `--moe-backend marlin` para sm120 (RTX 5090) y sm121 (RTX 6000+), util para comparar rendimiento entre INT4 y NVFP4.
- Referencia de configuracion para modelos MoE: las ordenes con `--moe-backend marlin` y `--max-num-seqs 2` sirven como punto de partida para desplegar modelos MoE de ~35B con 3B activos en GPUs de 32 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los pesos del repositorio. La model card orienta las configuraciones a un maximo de 32 GB de VRAM para los modelos referenciados.
- GPU recomendadas: no disponible de forma especifica. La model card menciona sm120 (RTX 5090) y sm121 (RTX 6000+ y Blackwell de datacenter) para las configuraciones NVFP4.
- Cabe en consumer GPU: si, segun la model card, en GPUs de 32 GB o menos con cuantizacion INT4 o NVFP4 de los modelos referenciados (por ejemplo, RTX 5090).
- Opciones de despliegue: vLLM (con wheels de vllm-windows para Windows), con `--tensor-parallel-size 1`, `--gpu-memory-utilization` entre 0,73 y 0,88, `--kv-cache-dtype fp8` o `fp8_e5m2` y `--max-num-seqs 2`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones propias que permitan comparar este repositorio con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio se describe como un archivo de forks y snapshots, no como un modelo entrenado de forma independiente; su uso como modelo de inferencia no esta documentado.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma.
- La licencia AGPL-3.0 impone obligaciones de copyleft: cualquier uso en red puede requerir la publicacion del codigo fuente derivado. Es una restriccion relevante para uso comercial en produccion.
- La model card advierte de que los ficheros provienen de entrenamientos independientes con licencias iniciales propias, lo que puede implicar obligaciones adicionales no detalladas.
- Las configuraciones de vLLM citadas corresponden a modelos de terceros (Agents-A1, Qwen-AgentWorld-35B-A3B) y no garantizan compatibilidad con los pesos alojados en este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- No se especifica el contenido exacto de los 15,8 GB de safetensors ni su correspondencia con los modelos mencionados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sHEL1562/shelling
- Documentacion del autor: https://docs.shel.sh/
- Wheels de vLLM para Windows: https://github.com/SystemPanic/vllm-windows/releases
- Referencia de configuracion NVFP4 en sm120: https://huggingface.co/protoLabsAI/Agents-A1-NVFP4
- Repositorio de CUDA para WSL: https://developer.download.nvidia.com/compute/cuda/repos/wsl-ubuntu/x86_64/
- Nota sobre la politica de firmas SHA1 de APT: https://neilzone.co.uk/2026/01/dealing-with-apts-warning-policy-will-reject-signature-within-a-year-see---audit-for-details/
