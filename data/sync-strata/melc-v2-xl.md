# sync-strata/Melc-v2-XL

## Resumen

Melc-v2-XL es un repack cuantizado del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) publicado por el equipo Qwen. Lo desarrolla el usuario sync-strata dentro de su coleccion Melc-v2, y utiliza el codec propietario FITQ v2.0.0 con un presupuesto de 4,00 bits por peso (bpw), `s_row` en FP32 y bloques A8 de tamano 128. El objetivo es reducir los pesos del modelo base a 16,92 GB (15,75 GiB) para que la inferencia quepa en una unica GPU de consumo con 32 GB de RAM o mas.

No es un GGUF autonomo: requiere el motor Sync-Strata v0.3.0 o posterior (un fork de Strata) y el repositorio compartido `sync-strata/Melc-v2-shared`, que contiene la tabla PLE y el mmproj en BF16. El pack se publica bajo Apache 2.0, la misma licencia que el modelo base, y se creo el 29 de diciembre de 2026 con un tamano de repositorio de 16,9 GB.

Su relevancia es practica: permite ejecutar un modelo MoE de 35.000 millones de parametros totales en hardware de consumo, a costa de depender de un motor de inferencia especifico y no compatible con llama.cpp ni con Strata upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (segun el identificador del modelo base) |
| Parametros activos | 3.000 millones (segun el identificador del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ v2.0.0: 4,00 bpw, `s_row` en FP32, bloques A8 de 128 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack propietario FITQ v2 (`dense.bin`, `experts.v3.bin`), no GGUF; requiere Sync-Strata v0.3.0+ |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador. Melc-v2-XL no modifica la arquitectura: re-cuantiza los expertos enrutados con el codec FITQ v2.0.0 y mantiene los pesos densos en un fichero separado (`dense.bin`, 772 MiB) junto con una tabla de perfiles de uso de expertos (`expert-profile.bin`).

El pack incluye metadatos de rotacion Hadamard (`hadamard.txt`), una tabla de anchos de bit y libros de codigo por experto (`experts_k.txt`) y metadatos de verificacion del codec (`fitq_pack_meta.json`). No se dispone en la informacion proporcionada de datos sobre tokens de entrenamiento, composicion del dataset, ni de si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B; la model card no detalla capacidades concretas.
- No se documenta soporte de tool calling o function calling en la informacion disponible.
- No se documenta soporte de agentes o razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: no disponibles.
- No se documentan modos especiales (thinking, vision, audio) en la model card; el repositorio compartido menciona un mmproj en BF16, lo que sugiere componentes multimodales en el ecosistema, pero no se confirma su funcionalidad en este pack.

## Casos de uso

- Inferencia local en una unica GPU de consumo: el pack ocupa 15,75 GiB, por lo que encaja en tarjetas de 24 GB o mas con 32 GB de RAM del sistema, usando el motor Sync-Strata.
- Sustitucion de cuantizaciones GGUF de menor precision: para usuarios que ya trabajan con Sync-Strata o Strata y quieren un modelo MoE de 35B con 4 bpw y rotacion Hadamard para reducir el error de cuantizacion.
- Evaluacion de codecs de cuantizacion: el pack incluye checksums SHA-256, tabla de anchos de bit por experto y metadatos de verificacion, lo que facilita estudios comparativos de degradacion frente a BF16.
- Despliegue en estaciones de trabajo con una RTX 4090 o similar: el presupuesto de VRAM de 16 GB de pesos deja margen para la cache KV y el contexto.
- Pruebas de perfilado de expertos: `expert-profile.bin` permite al motor ajustar la carga de expertos a patrones de uso reales.
- Experimentacion academica con modelos MoE cuantizados: al estar bajo Apache 2.0, se puede usar en investigacion y en productos comerciales con atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 15,75 GiB para los pesos del pack (expertos y densos); la cache KV y el contexto anaden consumo no especificado.
- RAM recomendada: 32 GB o mas, segun la model card.
- GPU recomendadas: no se indican modelos concretos; por tamano de pesos, encaja en GPU de 24 GB o mas (RTX 4090, RTX 3090, A5000) y en GPU de datacenter (A100, H100).
- Opciones de despliegue: exclusivamente Sync-Strata v0.3.0 o posterior; no es compatible con llama.cpp ni con Strata upstream. Requiere descargar ademas `sync-strata/Melc-v2-shared`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Melc-v2-XL (FITQ v2) | 35B totales / 3B activos | no disponible | Pack FITQ v2 | Apache 2.0 | Solo Sync-Strata v0.3.0+ |
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | safetensors (BF16) | Apache 2.0 | Transformers, vLLM, TGI |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | GGUF | Apache 2.0 | llama.cpp, Ollama, LM Studio |

La ventaja de Melc-v2-XL frente a BF16 es el tamano (15,75 GiB frente a pesos BF16 de aproximadamente 70 GB); frente a las cuantizaciones GGUF, ofrece un codec con rotacion Hadamard y `s_row` en FP32, pero pierde portabilidad al requerir un motor propio.

## Limitaciones y advertencias

- Dependencia de motor: no carga en llama.cpp ni en Strata upstream; solo funciona con Sync-Strata v0.3.0 o posterior.
- Requiere descargar el repositorio compartido `sync-strata/Melc-v2-shared` ademas del pack; sin el, la inferencia no funciona.
- 4,00 bpw implica perdida de precision respecto a BF16; no se publican evaluaciones de degradacion de calidad.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la model card.
- Idiomas soportados y longitud de contexto: no disponibles.
- Licencia Apache 2.0 permisiva para uso comercial, con obligacion de mantener avisos de licencia y atribucion al modelo base Qwen y al autor del repack.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/sync-strata/Melc-v2-XL
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio compartido: https://huggingface.co/sync-strata/Melc-v2-shared
- GGUF de referencia (PLE y mmproj BF16): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- Motor Strata (upstream): https://github.com/Niko1221/Strata
- Checksums: https://huggingface.co/sync-strata/Melc-v2-XL/blob/main/SHA256SUMS.txt
