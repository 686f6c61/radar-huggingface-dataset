# WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3

## Resumen

Qwen4-35B-A3B-Q8_0-NInfer-v3 es un artefacto de cuantizacion Q8_0 en formato GGUF del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, publicado por el usuario WaveCut y basado en la cuantizacion GGUF de Unsloth. El modelo original esta desarrollado por Qwen (Alibaba) y esta disenado para tareas de generacion de texto e imagen-texto (pipeline `image-text-to-text`), incorporando una torre de vision y un bloque MTP (multi-token prediction).

La relevancia de este artefacto concreto es que no es una cuantizacion generica: esta empaquetado especificamente para el motor de inferencia NInfer-all, un fork de NInfer mantenido por el propio autor. El motor multiplica los bloques ggml en su lugar sin descomprimirlos, lo que permite ejecutar el modelo en GPU de consumo como RTX 3090 o RTX A6000. Las versiones estandar de NInfer rechazan este archivo porque la familia de modelos y los formatos `gguf_*` solo existen en NInfer-all.

Con licencia Apache 2.0, 16.582 descargas y un repositorio de 117,8 GB, el artefacto incluye la torre de vision en BF16, el bloque MTP actualizado el 7 de diciembre de 2026 y una tabla de n-gramas publicada por separado. Es un ejemplo de cuantizacion especializada para un runtime concreto mas que un modelo nuevo en si mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 40 capas (30 Gated DeltaNet + 10 sparse attention QSA), 256 expertos enrutados por capa, 8 activos mas 1 compartido, embedding de n-gramas hasheado, torre de vision y bloque MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (expertos, proyecciones de atencion, cabezal de salida), BF16 (routers, indexer, torre de vision, controles GDN), FP32 (algunos controles) |
| Idiomas soportados | no disponible (la tabla de n-gramas menciona 1.024 tokens frecuentes en ruso entre los 131.072 del cabezal de propuesta) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3, no compatible con llama.cpp estandar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una mezcla de expertos de 35.000 millones de parametros con 40 capas: 30 capas de Gated DeltaNet (un mecanismo de atencion lineal/SSM hibrido) y 10 capas de sparse attention (QSA). Cada capa contiene 256 expertos enrutados, de los cuales 8 mas un experto compartido se activan por token, resultando en unos 3.000 millones de parametros activos. Ademas incluye un embedding de n-gramas hasheado, una torre de vision para entrada de imagenes y video, y un bloque MTP (multi-token prediction) con su cabezal de propuesta.

El artefacto de WaveCut no modifica los pesos: conserva cada bloque ggml byte a byte del GGUF de Unsloth y el motor NInfer-all los multiplica en su lugar. La cuantizacion Q8_0 se aplica a expertos enrutados, expertos compartidos, proyecciones de atencion dispersa, capas Gated DeltaNet, cabezal de salida y tabla de tokens; los routers se mantienen en BF16 (los valores F32 del GGUF son exactamente representables en BF16), y los controles GDN, normas, convoluciones, `A_log` y `dt_bias` se restauran en BF16/FP32 segun las convenciones del exportador de llama.cpp. La torre de vision usa el `mmproj-BF16.gguf` de Unsloth (0,9 GB). El bloque MTP se actualizo el 7 de diciembre de 2026 con los pesos publicados por Qwen en el commit `e45bb952`, tomados del GGUF de Unsloth en la revision `400b9113`.

El cabezal de propuesta del MTP contiene 131.072 filas del cabezal de salida en sus bloques Q8_0, correspondientes a los tokens mas frecuentes del corpus de ranking del repositorio, incluyendo 1.024 tokens frecuentes en ruso. La tabla de n-gramas no esta en este archivo: el componente `ngram` del modelo nombra su tabla (constantes hash, filas Q8_0, SHA-256 `3d2a20b5…`), publicada aparte en `WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all`. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto multimodal: el pipeline es `image-text-to-text`, con torre de vision en BF16 que procesa imagenes y video mediante preprocesadores incluidos en el release.
- Razonamiento y generacion de texto en el modelo base Qwen4-35B-A3B (capacidades heredadas del modelo original, no detalladas en la informacion disponible).
- Decodificacion especulativa mediante el bloque MTP: el bloque MTP genera borradores que se proyectan a traves de las filas del cabezal de propuesta y se verifican con el cabezal completo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la unica referencia es la mencion a 1.024 tokens frecuentes en ruso en el cabezal de propuesta.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en GPU de consumo: el artefacto esta disenado y probado para NInfer-all en RTX 3090 y RTX A6000, permitiendo ejecutar un modelo MoE de 35B con vision en hardware de gama alta consumer o workstation sin necesidad de GPUs de datacenter.
- Despliegue con decodificacion especulativa: el bloque MTP incluido permite generar borradores de tokens y verificarlos con el cabezal completo, reduciendo la latencia de generacion en el motor NInfer-all; es adecuado para aplicaciones interactivas donde la latencia por token es critica.
- Procesamiento de imagenes y video: la torre de vision en BF16 con preprocesadores de imagen y video permite tareas de descripcion de imagenes, extraccion de informacion de documentos escaneados o analisis de fotogramas de video.
- Experimentacion con arquitecturas hibridas SSM/attention: las 30 capas Gated DeltaNet y 10 capas QSA hacen del modelo un banco de pruebas para investigar atencion lineal frente a atencion dispersa en un MoE de gran escala.
- Evaluacion de cuantizacion Q8_0 en MoE: al conservar los bloques ggml byte a byte y multiplicarlos en su lugar, el artefacto sirve para medir el impacto de Q8_0 frente a BF16 en calidad y rendimiento dentro de NInfer-all.
- Integracion en pipelines de investigacion con runtime personalizado: para equipos que ya usan NInfer-all (imagen Docker `ghcr.io/iamwavecut/ninfer-all` o releases de GitHub), este artefacto ofrece un modelo multimodal listo para usar con cache de contexto en disco y perfilado de expertos.
- Analisis de tokens frecuentes y ranking: el cabezal de propuesta con 131.072 filas del cabezal de salida puede aprovecharse para estudiar distribuciones de tokens frecuentes, aunque su funcion principal es la decodificacion especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 117,8 GB, pero la inferencia con Q8_0 y 3B activos requiere cargar los pesos cuantizados; no se proporciona una cifra exacta de VRAM en la informacion disponible. El autor indica que esta probado en RTX 3090 (24 GB) y RTX A6000 (48 GB), lo que sugiere que el motor NInfer-all gestiona la memoria de forma que cabe en 24 GB o que el perfil de expertos reduce el uso.
- GPU recomendadas: RTX 3090 y RTX A6000 segun los tags del repositorio; no se mencionan A100 ni H100.
- Cabe en consumer GPU: si, al menos en RTX 3090 segun los tags del autor.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer en `github.com/iamwavecut/ninfer-all`, commit `e626020593` o posterior, imagen Docker `ghcr.io/iamwavecut/ninfer-all`). Las versiones estandar de NInfer rechazan el archivo; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | no disponible | Hugging Face (`Qwen/Qwen4-35B-A3B`) |
| Qwen4-35B-A3B-GGUF (Unsloth) | 35B totales / ~3B activos | no disponible | no disponible | Hugging Face (`unsloth/Qwen4-35B-A3B-GGUF`) |
| WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3 | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face, solo NInfer-all |

No se dispone de datos de rendimiento comparativo ni de modelos alternativos de la misma categoria en la informacion proporcionada. La diferencia clave entre las tres variantes es el formato: el original en pesos nativos, el de Unsloth en GGUF generico y este artefacto en GGUF especifico para NInfer-all con MTP y torre de vision integrados.

## Limitaciones y advertencias

- Compatibilidad restringida: las versiones estandar de NInfer rechazan este archivo; solo funciona con NInfer-all desde el commit `e626020593`. No es utilizable con llama.cpp, Ollama, vLLM ni otros runtimes sin conversion.
- Bloque MTP actualizado: si se descargo el archivo antes del 7 de diciembre de 2026, contiene el bloque MTP antiguo y debe descargarse de nuevo. El identificador del artefacto es nuevo, por lo que las caches de contexto en disco y los perfiles de expertos registrados con el archivo anterior se reinician.
- Dependencia de la tabla de n-gramas: la tabla de n-gramas no esta incluida en este archivo; el motor debe leerla desde `WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all` (se recomienda la version BF16) o de cualquier tabla con las mismas constantes hash y geometria. Sin ella, el componente de n-gramas del modelo no funciona correctamente.
- Proyecto mantenido por un solo autor con financiacion inestable: el autor solicita patrocinadores a largo plazo para cubrir cientos de dolares mensuales de alquiler de GPU; el mantenimiento futuro del motor no esta garantizado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Limitaciones de contexto o idioma: la longitud de contexto no se indica; los idiomas soportados no se detallan, y la unica referencia linguistica es la inclusion de 1.024 tokens frecuentes en ruso en el cabezal de propuesta.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y el GGUF de Unsloth tienen licencias no detalladas en la informacion disponible; conviene verificar sus terminos antes de uso en produccion.
- Caveat de produccion: el artefacto esta orientado a investigacion y experimentacion con un runtime personalizado; no hay benchmarks publicados que respalden su calidad frente al modelo original.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Tabla de n-gramas: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Commit del bloque MTP de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Commit de NInfer-all requerido: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Contacto del autor para patrocinio: https://selit.ski/#contact
