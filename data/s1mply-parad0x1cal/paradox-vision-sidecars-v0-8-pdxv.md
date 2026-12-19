# s1mply-parad0x1cal/Paradox-Vision-Sidecars-v0.8-PDXV

## Resumen

Paradox Vision Sidecars v0.8 es un repositorio de contenedores `.pdxv v1` que añaden capacidad de vision a cinco modelos `.pdx v2` existentes del runtime `paradox-inference` (version >= 0.8.0), sin modificar ni recodificar los pesos del modelo padre. Lo desarrolla el usuario `s1mply-parad0x1cal` y se publica bajo licencia Apache-2.0. El problema que resuelve es la habilitacion multimodal de endpoints `/v1/chat/completions` y `/v1/embeddings` sobre modelos ya empaquetados, incorporando el codificador de vision como un sidecar independiente.

El repositorio no contiene un modelo unico: agrupa cinco sidecars de vision que corresponden a `EmbeddingGemma-2-270M-idp-v2-v0.7`, `Qwen3.5-2B-idp-v2-v0.6`, `Qwen3.5-9B-idp-v2-v0.5.1`, `Qwen3.5-27B-idp-v2-v0.5.1` y `Qwen4-35B-A3B-idp-v2-v0.5`. Cada cabecera `.pdxv` enlaza criptograficamente el hash `parent_pdx_sha256` con la imagen `.pdx v2` padre y exige cero discrepancias de desempaquetado, con residencia estatica `alloc=1, free=1` en `VISION_ARENA`.

Es relevante porque propone un patron de extension multimodal aditiva: el operador de vision (`GEMMA4_BIDIR_VIT` o `QWEN_MROPE_VIT`) se sirve como artefacto separado con fidelidad medida frente al modelo original, evitando reempaquetar pesos de gran tamano. El repo ocupa 1.5 GB y esta etiquetado como `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar de codificador de vision (ViT) sobre modelos padre Qwen3.5/Qwen4-A3B y EmbeddingGemma-2; operadores `GEMMA4_BIDIR_VIT` y `QWEN_MROPE_VIT` |
| Parametros totales | no disponible (los sidecars ocupan entre 208.01 MiB y 473.53 MiB en `VISION_ARENA`; el repo completo pesa 1.5 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en el sidecar; el ejemplo de servicio usa `--ctx-size 65536` |
| Tipos de cuantizacion | no disponible (formato contenedor `.pdxv v1`; relacion `base_model:quantized` respecto a los padres) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.pdxv v1` (`pdxv_format_version: 1`) para sidecar de vision; padres en `.pdx v2` |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: empaqueta torres de vision (ViT) como contenedores `.pdxv v1` que se acoplan a modelos `.pdx v2` ya existentes en `paradox-inference >= 0.8.0`. Cada sidecar declara un operador de inferencia de vision: `GEMMA4_BIDIR_VIT` para EmbeddingGemma-2 y `QWEN_MROPE_VIT` para los Qwen3.5 y Qwen4. La cabecera del contenedor vincula criptograficamente `parent_pdx_sha256` con la imagen padre y exige `0` discrepancias de desempaquetado y una residencia estatica en `VISION_ARENA` con `alloc=1, free=1`.

Los datos disponibles son de fidelidad y calidad, no de entrenamiento. Para cada sidecar se reporta `vit_mean_cosine` (entre 0.997134 y 0.999859) y una metrica downstream: `mrl_min_cos = 0.999766` y `max_delta_ndcg10 = 0.00474` para EmbeddingGemma-2; `multimodal_mean_kl` de 0.001516 a 0.020276 nats para los Qwen. No se documentan volumen de tokens, composicion del dataset ni fases de RLHF/DPO.

## Capacidades

- Generacion de texto a partir de imagen y texto (pipeline `image-text-to-text`) cuando el sidecar se sirve junto al modelo padre.
- Embeddings multimodales mediante `/v1/embeddings` para el parent EmbeddingGemma-2.
- Servicio multimodal en `/v1/chat/completions` a traves de `paradox-run --serve --vision`.
- Decodificacion especulativa configurable en el runtime (`--spec-k 4` en el ejemplo de servicio).
- Offload del ViT a una segunda GPU (`--vision-device`) en modelos Radeon.
- Verificacion de integridad y calibracion con `paradox-probe --suite qualify --with-vision`.
- No se documentan capacidades de tool calling, agentes, audio ni modo thinking.

## Casos de uso

- Servicio multimodal sobre modelos ya empaquetados: desplegar `paradox-run --serve --vision` con un sidecar `.pdxv` permite atender peticiones de imagen y texto sin reempaquetar ni recodificar los pesos `.pdx v2` del padre.
- Busqueda y recuperacion multimodal: el sidecar de EmbeddingGemma-2 habilita `/v1/embeddings` sobre imagenes con `mrl_min_cos = 0.999766` frente al original, adecuado para indexacion de imagenes y busqueda semantica.
- Clasificacion y descripcion de imagenes en lotes: el sidecar de Qwen3.5-2B (377.03 MiB de `VISION_ARENA`, `multimodal_mean_kl = 0.001516` nats) es el de menor huella y permite procesar imagenes en entornos con VRAM limitada.
- Analisis de documentos con imagenes: los sidecars de Qwen3.5-9B y 27B, con `vit_mean_cosine` de 0.998804 y 0.999859, permiten servir contexto visual junto a `--ctx-size 65536` para tareas de lectura de capturas o diagramas.
- Despliegue en estaciones con dos GPU: el offload del ViT con `--vision-device` en modelos Radeon separa la carga de vision del modelo de lenguaje, util en servidores con GPU secundaria.
- Validacion de integridad en pipelines de despliegue: `sha256sum --strict -c SHA256SUMS` y `paradox-probe --suite qualify --with-vision` permiten verificar el sidecar y su parent antes de exponer el servicio.
- Extension multimodal de un modelo MoE: el sidecar de Qwen4-35B-A3B (463.19 MiB, `multimodal_mean_kl = 0.020276` nats) añade vision a un modelo de mezcla de expertos sin tocar sus pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de calidad son las metricas de fidelidad del sidecar frente al modelo original:

| Parent | Sidecar | Operador | `VISION_ARENA` | `vit_mean_cosine` | Calidad downstream |
|---|---|---|---:|---:|---|
| EmbeddingGemma-2-270M-idp-v2-v0.7 | EmbeddingGemma-2-270M-vision-v0.8.pdxv | `GEMMA4_BIDIR_VIT` | 208.01 MiB | 0.997134 | `mrl_min_cos = 0.999766`, `max_delta_ndcg10 = 0.00474` |
| Qwen3.5-2B-idp-v2-v0.6 | Qwen3.5-2B-vision-v0.8.pdxv | `QWEN_MROPE_VIT` | 377.03 MiB | 0.997415 | `multimodal_mean_kl = 0.001516` nats |
| Qwen3.5-9B-idp-v2-v0.5.1 | Qwen3.5-9B-vision-v0.8.pdxv | `QWEN_MROPE_VIT` | 470.08 MiB | 0.998804 | `multimodal_mean_kl = 0.001672` nats |
| Qwen3.5-27B-idp-v2-v0.5.1 | Qwen3.5-27B-vision-v0.8.pdxv | `QWEN_MROPE_VIT` | 473.53 MiB | 0.999859 | `multimodal_mean_kl = 0.001635` nats |
| Qwen4-35B-A3B-idp-v2-v0.5 | Qwen4-35B-A3B-vision-v0.8.pdxv | `QWEN_MROPE_VIT` | 463.19 MiB | 0.999220 | `multimodal_mean_kl = 0.020276` nats |

## Requisitos de hardware

- VRAM del sidecar: entre 208.01 MiB (EmbeddingGemma-2) y 473.53 MiB (Qwen3.5-27B) de residencia estatica en `VISION_ARENA`, segun el sidecar.
- VRAM total: la del modelo padre `.pdx v2` mas la del sidecar; no disponible para los padres en la informacion proporcionada.
- GPU recomendadas: no disponible; el ejemplo de servicio menciona modelos Radeon con offload del ViT a una GPU secundaria mediante `--vision-device`.
- GPU de consumo: no disponible.
- Opciones de despliegue: `paradox-run --serve --coexist` y `paradox-probe --suite qualify --with-vision` (runtime `paradox-inference >= 0.8.0`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye alternativas comparables; el artefacto es un sidecar de vision para un runtime especifico (`paradox-inference`) y no un modelo multimodal autonomo.

## Limitaciones y advertencias

- El repositorio no es un modelo autonomo: requiere el runtime `paradox-inference >= 0.8.0` y los parents `.pdx v2` correspondientes para funcionar.
- Cada sidecar esta vinculado criptograficamente a su parent (`parent_pdx_sha256`); usar un sidecar con un parent distinto invalida la verificacion.
- La calidad multimodal depende del parent: `Qwen4-35B-A3B` presenta `multimodal_mean_kl = 0.020276` nats, un orden de magnitud superior al resto (0.0015-0.0017 nats).
- No se documentan idiomas soportados, sesgos, tasas de alucinacion ni longitud de contexto del sidecar.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- No se documentan restricciones adicionales de licencia para uso comercial mas alla de Apache-2.0; la atribucion upstream corresponde a Google LLC y Alibaba Cloud / Qwen Team.

## Enlaces

- Hugging Face: https://huggingface.co/s1mply-parad0x1cal/Paradox-Vision-Sidecars-v0.8-PDXV
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
