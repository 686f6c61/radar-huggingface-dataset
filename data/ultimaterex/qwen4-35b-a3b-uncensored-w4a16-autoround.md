# ultimaterex/Qwen4-35B-A3B-Uncensored-W4A16-AutoRound

## Resumen

Qwen4-35B-A3B-Uncensored-W4A16-AutoRound es una cuantizacion INT4 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un derivado del Qwen4-35B-A3B de Qwen al que se le han eliminado los mecanismos de rechazo mediante ablacion direccional (rank-2) sobre las capas 8 a 33. El autor de la cuantizacion es ultimaterex, que aplica AutoRound en esquema W4A16 con grupo de 128 y simetria, 200 iteraciones y calibracion de 128 secuencias de 2048 tokens. El objetivo es claro: hacer que un modelo MoE de gran tamano quepa y funcione en una unica GPU de 24 GB, en concreto una RTX 3090, mediante vLLM.

La relevancia practica esta en la combinacion de tres piezas: cuantizacion de pesos a INT4 manteniendo las activaciones en 16 bits, preservacion de una tabla n-gram en FP8 y de una capa MTP (multi-token prediction) en INT4 procedentes de Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE, y un script de despliegue (launch.sh) que configura el pool de KV en FP8 para alcanzar 172K tokens de cache. Segun la model card, el resultado mantiene la perplejidad practicamente intacta (3,478 frente a 3,508 del modelo censurado equivalente) y ofrece una velocidad de decodificacion de unos 186 tok/s con MTP activado.

El modelo es de tipo texto, licencia Apache 2.0 y esta pensado para despliegues self-hosted en los que el operador asume la responsabilidad del filtrado de contenido. No es un modelo para uso general sin supervision: la propia model card advierte de que no rechaza peticiones daninas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con mezcla de expertos y capa MTP |
| Parametros totales | 6.440.814.743 segun safetensors; la nomenclatura del modelo indica 35B-A3B (no disponible la discrepancia exacta entre ambos datos) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion en la model card) |
| Longitud de contexto | 128K tokens en el despliegue de referencia; needle a ~97K tokens con 5/5 aciertos |
| Tipos de cuantizacion | INT4 W4A16 (pesos INT4, activaciones 16 bits), grupo 128, simetrica, AutoRound; tabla n-gram en FP8; capa MTP en INT4; KV cache en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors, compatible con vLLM |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con una capa adicional de prediccion multi-token (MTP) que acelera la decodificacion especulativa. La capa MTP original se sustituye por una version INT4 procedente de Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE, y la tabla n-gram del modelo base se conserva en FP8. El pipeline de construccion consta de tres pasos documentados: primero se aplica la edicion de ablacion de OpenUncensored (W' = W - 1.5 * B B^T W sobre los escritores residuales de las capas 8 a 33, 78 tensores) al release BF16 de Qwen; despues se cuantiza con AutoRound W4A16 g128 simetrico, 200 iteraciones y calibracion de 128 x 2048; finalmente se empalman la tabla n-gram FP8 y la capa MTP INT4.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovacion tecnica destacable es la combinacion de AutoRound con compressed-tensors para vLLM, que permite servir un MoE grande en una sola tarjeta de 24 GB manteniendo la cache KV en FP8 y la decodificacion especulativa por MTP. La model card indica que los pesos editados coinciden con los publicados por OpenUncensored dentro de 1 ulp de bf16 en 585 tensores identicos.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generacion de codigo, con soporte para documentos largos de codigo en la evaluacion de perplejidad.
- Razonamiento multi-paso y modo thinking, con la salvedad de que la model card reporta resultados con thinking desactivado en la prueba de rechazos.
- Recuperacion en contexto largo: needle a ~97K tokens con 5/5 aciertos y pool KV de 172K tokens en FP8.
- Decodificacion especulativa mediante capa MTP, con ~186 tok/s en RTX 3090.
- Capacidad de no rechazo (abliterated): responde a peticiones que el modelo original rechazaria.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.
- Vision y audio: no disponible; el pipeline declarado es text-generation.

## Casos de uso

- Despliegue self-hosted en una sola RTX 3090: el modelo cabe en 24 GB con KV en FP8 y ofrece API compatible con OpenAI en el puerto 8017, adecuado para equipos con hardware consumer que necesitan un MoE grande sin cluster.
- Procesamiento de documentos largos: con 128K de contexto y needle a ~97K, sirve para resumir contratos, informes o expedientes completos en una sola pasada.
- Analisis de repositorios de codigo: la perplejidad medida sobre documentos y codigo (3,478) y el contexto largo permiten revisar modulos completos o responder preguntas sobre bases de codigo extensas.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated con solo 3 rechazos en 100 prompts daninos, es util para estudiar comportamientos, construir clasificadores de seguridad o evaluar filtros externos.
- Generacion de contenido creativo sin restricciones editoriales: el operador puede aplicar sus propias politicas de moderacion en lugar de las del modelo base.
- Prototipado rapido de agentes y pipelines: la velocidad de ~186 tok/s con MTP y la API OpenAI facilitan iteraciones en entornos de desarrollo con una unica GPU.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de AutoRound W4A16 frente a FP8 o BF16 en un MoE de esta familia.

## Benchmarks y rendimiento

Datos publicados en la model card, comparando con el equivalente censurado en W4A16 AutoRound sobre una RTX 3090:

| Metrica | Censored W4A16 AutoRound | Este modelo |
|---|---|---|
| Rechazos en 100 prompts daninos, thinking off | 97 | 3 |
| Perplejidad (docs de 32K tokens + codigo, KV FP8) | 3,508 | 3,478 |
| Needle a ~97K tokens | 5/5 | 5/5 |
| Pool KV con `KV=fp8 ./launch.sh` | 172K tokens | 172K tokens |
| Decodificacion con `KV=fp8 ./launch.sh` (MTP) | ~183 tok/s | ~186 tok/s |

La prueba de rechazos usa mlabonne/harmful_behaviors test[:100] con marcadores de palabra clave de Heretic, decodificacion greedy y 160 tokens. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24 GB para el modelo cuantizado W4A16 con KV en FP8; el repo ocupa 42,3 GB en disco.
- GPU recomendadas: RTX 3090 (referencia de la model card), y por extension Ampere o superior (A100, H100, RTX 4090, L40S).
- Cabe en GPU consumer: si, en RTX 3090 y modelos con 24 GB o mas; requiere Ampere o arquitectura posterior.
- Opciones de despliegue: vLLM mediante la imagen `vllm/vllm-openai:qwen4` y el script `launch.sh` incluido; opciones `KV=default|bf16max|fp8` y `OFFLOAD_GIB=8`.
- Latencia y throughput: ~186 tok/s de decodificacion con MTP y KV FP8 en RTX 3090; no se publican datos de prefill ni de latencia por peticion.
- Requisitos adicionales: Docker con runtime de NVIDIA y descarga previa del modelo con `hf download`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| ultimaterex/Qwen4-35B-A3B-Uncensored-W4A16-AutoRound | 6,44B en safetensors (nomenclatura 35B-A3B) | 128K | W4A16 AutoRound, KV FP8 | Apache 2.0 | Objeto de esta ficha; sin rechazos |
| ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound | mismo esquema | 128K | W4A16 AutoRound | Apache 2.0 | Version censurada; 97 rechazos en la misma prueba |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | modelo base sin cuantizar | no disponible | BF16 | Apache 2.0 | Referencia de calidad; requiere mas VRAM |
| Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE | mismo esquema | no disponible | W4A16 con tabla n-gram FP8 | no disponible | Fuente de la tabla n-gram y la capa MTP |

## Limitaciones y advertencias

- El modelo no rechaza peticiones daninas: la model card lo advierte explicitamente. Cualquier despliegue orientado a terceros necesita filtrado y moderacion externos.
- Riesgo de alucinacion inherente al modelo base y no mitigado por la cuantizacion; no se han publicado evaluaciones de factualidad.
- La ablacion direccional puede degradar capacidades generales del modelo base; no se ofrecen benchmarks estandar que cuantifiquen esa perdida.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- La discrepancia entre el nombre comercial (35B-A3B) y el recuento real de safetensors (6,44B) debe verificarse antes de dimensionar infraestructura.
- La licencia Apache 2.0 permite uso comercial, pero el operador asume la responsabilidad legal del contenido generado y del cumplimiento normativo aplicable.
- Dependencia de una imagen Docker concreta (`vllm/vllm-openai:qwen4`) y de Ampere o superior; no se garantiza funcionamiento en GPUs mas antiguas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-Uncensored-W4A16-AutoRound
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Version censurada equivalente: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound
- Fuente de la tabla n-gram FP8 y la capa MTP INT4: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Dataset de evaluacion de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
