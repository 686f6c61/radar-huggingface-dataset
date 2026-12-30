# sync-strata/Melc-v2-L

## Resumen

Melc-v2-L es un pack de pesos re-cuantizado del modelo Qwen4-35B-A3B, publicado por sync-strata bajo el codec FITQ v2.0.0 (3,00 bpw, `s_row` en FP32, bloque A8 de tamano 128). El objetivo es reducir el espacio de memoria de un MoE de 35.000 millones de parametros hasta unos 12,89 GB de carga util para que pueda ejecutarse en una unica GPU de consumo con 32 GB de RAM recomendados.

No es un GGUF autonomo: su formato propietario solo se lee desde el motor Sync-Strata v0.3.0 o posterior (fork de Strata), por lo que no carga en llama.cpp ni en Strata original. Ademas, requiere descargar aparte el paquete `sync-strata/Melc-v2-shared`, que contiene la tabla PLE y el mmproj en BF16 y se reutiliza entre las variantes S, M, L y XL.

Es relevante porque muestra una via practica de inferencia local de modelos MoE grandes mediante cuantizacion por expertos con rotaciones Hadamard y codigos por bloque, aunque con un coste claro de dependencia de un motor especifico y de un ecosistema muy inmaduro (0 descargas y 0 likes en el momento de la ficha). La licencia heredada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE); base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (segun nombre del modelo base) |
| Parametros activos | 3.000 millones (~3B, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ v2.0.0, 3,00 bpw, `s_row` FP32, bloque A8 de tamano 128; tabla de bit-width/codebook por experto en `experts_k.txt` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ v2 (ficheros `.bin`: `dense.bin`, `experts.v3.bin`) con manifiesto JSON y tablas auxiliares; no es safetensors ni GGUF; requiere Sync-Strata v0.3.0+ |

## Arquitectura y entrenamiento

Melc-v2-L es una re-cuantizacion de Qwen4-35B-A3B, un modelo de mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos por token. No se han realizado entrenamientos nuevos que consten en la informacion disponible: el trabajo es un codec de compresion que combina rotaciones Hadamard (metadatos en `hadamard.txt`), cuantizacion por bloques de 128 con factores de escala `s_row` en FP32 y codebooks por experto, de modo que los expertos enrutados ocupan 12.079.595.520 bytes (11,25 GiB) mientras los pesos densos se mantienen aparte en `dense.bin` (809.652.736 bytes).

El pack tambien incluye un perfil de uso de expertos por defecto (`expert-profile.bin`) que el motor usa para decidir que expertos precargar o mantener residentes, y tablas de compatibilidad BF16 (`compat-bf16.json`) para reconstruir los tensores en precision completa cuando lo requiere el motor. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO.

## Capacidades

- No se detallan capacidades especificas del modelo en la informacion disponible; al ser una re-cuantizacion de Qwen4-35B-A3B, sus capacidades son las del modelo base.
- Generacion de texto y razonamiento: heredadas del modelo base, sin evaluacion publicada en esta ficha.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible; el pack comparte un mmproj BF16 procedente de `unsloth/Qwen4-35B-A3B-GGUF`, pero el autor no confirma que se active vision en esta variante.
- Inferencia restringida al motor Sync-Strata v0.3.0 o superior; no funciona en llama.cpp ni en Strata original.

## Casos de uso

- Inferencia local en una GPU de consumo: el pack de 12,89 GB encaja en tarjetas de 16-24 GB con los 32 GB de RAM recomendados, permitiendo ejecutar un MoE de 35B en un solo equipo sin servidores dedicados.
- Ahorro de VRAM en estaciones de desarrollo: usar el codec FITQ v2 en lugar de un BF16 completo reduce la huella a aproximadamente un tercio, util en equipos con RTX 4090 o similar para tareas de generacion de texto en local.
- Servicios con varios packs compartiendo disco: la reutilizacion de `sync-strata/Melc-v2-shared` entre las variantes S, M, L y XL permite desplegar varios perfiles de calidad manteniendo un unico conjunto de pesos compartidos.
- Experimentacion con cuantizacion de expertos: el pack expone `experts_k.txt`, `hadamard.txt` y `fitq_pack_meta.json`, utiles para investigadores que analicen tasas de compresion, error por experto o politicas de enrutamiento.
- Despliegue controlado con motor fijado a version: equipos que ya usen Sync-Strata v0.3.0 o posterior pueden integrar este pack sin reescribir sus pipelines, siempre que acepten la dependencia del fork.
- Evaluacion comparativa de cuantizaciones: al existir variantes S, M, L y XL del mismo codec, se puede medir el compromiso entre bits por peso y calidad percibida en una misma maquina.
- Investigacion sobre codificacion con rotaciones Hadamard: el metadato `hadamard.txt` sirve como referencia reproducible para quienes estudien transformaciones ortogonales aplicadas a pesos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 12,89 GB (12,00 GiB) y los pesos de expertos 11,25 GiB, por lo que cabe en GPUs con 16 GB o mas de VRAM si el motor carga solo los tensores requeridos en cada paso.
- RAM recomendada: 32 GB, segun la model card.
- GPU recomendadas: no disponibles; por el tamanos del pack son candidatas razonables RTX 4080/4090 (16-24 GB) o GPUs de 24 GB en adelante. No se menciona soporte en A100/H100 por parte del autor.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM, siempre que el motor Sync-Strata v0.3.0 o posterior sea compatible con el sistema.
- Opciones de despliegue: unicamente Sync-Strata v0.3.0 o posterior. No hay soporte en llama.cpp, Ollama, vLLM ni TGI segun la model card.
- Latencia y throughput estimados: no disponibles.
- Espacio en disco: alrededor de 12,9 GB para el pack, mas el tamano de `sync-strata/Melc-v2-shared`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor compatible |
|---|---:|---|---|---|---|
| sync-strata/Melc-v2-L | 35B totales / 3B activos | no disponible | FITQ v2.0.0, 3,00 bpw, 12,89 GB | Apache 2.0 | Sync-Strata v0.3.0+ |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | BF16 original | Apache 2.0 | Transformers, vLLM y otros motores estandar |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | GGUF, varias cuantizaciones | Apache 2.0 | llama.cpp, Ollama, LM Studio |

La diferencia principal frente al base y al pack GGUF es el motor: Melc-v2-L solo corre en Sync-Strata, mientras que las alternativas utilizan formatos ampliamente soportados. En el otro lado de la balanza, el pack FITQ v2 a 3,00 bpw ofrece una huella menor que las cuantizaciones GGUF habituales de igual rango.

## Limitaciones y advertencias

- Motor obligatorio: no es un GGUF autonomo; el propio autor avisa de que no carga en llama.cpp ni en Strata original. Cualquier fallo o incompatibilidad de Sync-Strata bloquea el despliegue.
- Ecosistema inmaduro: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que reduce la probabilidad de que otros hayan validado el pack en produccion.
- Dependencia adicional: requiere descargar `sync-strata/Melc-v2-shared`; sin ese paquete la carga no se completa.
- Sesgos: no disponibles; no se documenta nada sobre sesgos del modelo base ni sobre el efecto de la cuantizacion.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evidencia publicada sobre la degradacion introducida por el codec a 3,00 bpw.
- Contexto e idiomas: no disponibles; no se puede asegurar el rango de contexto ni la calidad multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del base se arrastra y conviene revisar los avisos del modelo original.
- Uso en produccion: el pack esta pensado para inferencia en una sola GPU de consumo; no se publican metricas de latencia, throughput ni estabilidad a carga, y el autor no garantiza precision numerica frente a BF16.
- Verificacion: el autor publica `SHA256SUMS.txt`; es recomendable comprobar los checksums antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sync-strata/Melc-v2-L
- Paquete compartido requerido: https://huggingface.co/sync-strata/Melc-v2-shared
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia GGUF del base (PLE y mmproj BF16): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- Strata (proyecto del que deriva el motor): https://github.com/Niko1221/Strata
- Fichero de checksums: https://huggingface.co/sync-strata/Melc-v2-L/blob/main/SHA256SUMS.txt
