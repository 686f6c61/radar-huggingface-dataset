# shardiolabs/GLM-5.4-MXFP4-FP8

## Resumen

GLM-5.4-MXFP4-FP8 es un checkpoint cuantizado en precisión mixta publicado por Shardio Labs a partir del modelo base zai-org/GLM-5.4 de Z.ai. Se trata de un transformer de tipo Mixture-of-Experts (MoE) con capacidad multimodal (pipeline image-text-to-text), que combina expertos enrutados en MXFP4 con el tronco denso en FP8 por bloques de 128. El objetivo es reducir el peso del checkpoint original en MXFP8 (726,64 GiB) hasta 384,15 GiB, un 47,1 % menos, manteniendo el codificador visual y la capa de borrador NextN/MTP integrada.

La relevancia de esta conversión es práctica: permite servir un modelo MoE de gran tamaño con vLLM y SGLang estándar, sin archivos Python personalizados (`trust_remote_code=False`) y con soporte declarado en NVIDIA SM80, SM89, SM90, SM100 y SM120/SM121, incluido DGX Spark GB10. La model card detalla un contrato de cuantización verificable y una auditoría independiente de los 141 shards y 118.980 tensores, con métricas de reconstrucción frente a los pesos MXFP8 de origen.

El modelo está orientado a generación de texto y comprensión de imagen-texto en inglés y chino, con licencia GLM-5.4 heredada del modelo base. No se han publicado datos de parámetros totales ni de rendimiento en benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (glm_loop), con codificador visual y capa borrador NextN/MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), FP8 block-128 (tronco y expertos compartidos), BF16/FP32 (tensores preservados) |
| Idiomas soportados | en, zh |
| Licencia | glm-5.4 (other, heredada de zai-org/GLM-5.4) |
| Formato de pesos | safetensors (141 shards, 384,15 GiB / 412.481.201.860 bytes) |

## Arquitectura y entrenamiento

El checkpoint deriva de zai-org/GLM-5.4 en la revisión fijada `e123c583d8cea643b7fec941d9b4b925a4ca4c2b`, cuyo origen MXFP8 ocupaba 726,64 GiB repartidos en 282 shards. La arquitectura es un MoE con 256 expertos por capa en las capas 3 a 78 y tres proyecciones por experto (gate_proj, up_proj, down_proj), lo que suma 58.368 proyecciones enrutadas. El tronco no enrutado incluye MLPs densos en las capas 0 a 2, atención MLA en las capas 0 a 78, indexadores DSA (wk, wq_b) y expertos compartidos en las capas 3 a 78, con 676 proyecciones en total. Se conserva además el codificador visual completo (`model.visual.*`) y la capa borrador NextN/MTP en `layers.78.*`.

La cuantización aplica OCP MXFP4 a los expertos enrutados, con pesos empaquetados E2M1 en uint8 de forma `[N, K/2]` y escalas UE8M0 en uint8 de forma `[N, K/32]`, calculadas con redondeo hacia arriba del exponente `ceil(log2(amax / 6.0))` y redondeo RTNE sin sesgo. El tronco escalado usa FP8 block-128 (`float8_e4m3fn` más escalas `weight_scale_inv` en float32 con bloques de 128×128). Se preservan byte a byte 892 tensores en alta precisión (816 BF16 y 76 FP32): torre visual, patch merger, embed_tokens, lm_head, layer norms, gates del router MoE, e_score_correction_bias, loop_region_gate_1_{0,1}, `layers.78.eh_proj` e `indexer.weights_proj`. El `quantization_config` declara `quant_method: "fp8"`, `activation_scheme: "dynamic"`, `fmt: "e4m3"`, `weight_block_size: [128, 128]`, `store_dtype: "mxfp4"` y `mxfp4_block_size: 32`, con 895 prefijos de módulo sin cuantizar en `ignored_layers` y `modules_to_not_convert`.

La auditoría independiente reporta 118.980 tensores con coincidencia exacta de bytes frente al índice, cero valores no finitos, cero escalas UE8M0 con NaN (255) y cero claves residuales `weight_scale_inv` en expertos enrutados. Frente a la referencia FP32 de los pesos MXFP8 de origen, los expertos MXFP4 muestreados (1.884 proyecciones en los 141 shards) alcanzan una similitud coseno media de 0,992634 (mínimo 0,991655) y un RMSE relativo medio de 0,121342 (máximo 0,128963); el tronco FP8 block-128 (las 676 proyecciones) alcanza 0,999663 de similitud coseno media (mínimo 0,999582) y 0,026023 de RMSE relativo medio (máximo 0,028947). No se detallan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino, con plantilla de chat incluida (`chat_template.jinja`) y configuración de generación (`generation_config.json`).
- Comprensión de imagen y texto (pipeline image-text-to-text) gracias al codificador visual preservado en alta precisión.
- Razonamiento multi-paso y modo agente: la arquitectura glm_loop y la capa borrador NextN/MTP están orientadas a decodificación especulativa y bucles de razonamiento.
- Decodificación especulativa nativa mediante la capa MTP/NextN integrada en `layers.78.*`, que puede acelerar la generación en motores compatibles.
- Soporte de cuantización mixta declarado para vLLM y SGLang estándar, sin código remoto (`trust_remote_code=False`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema transformers.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, audio o thinking mode.

## Casos de uso

- Atención al cliente multilingüe en inglés y chino: el modelo puede gestionar conversaciones multi-turno con plantilla de chat propia y, al conservar el codificador visual, atender consultas con capturas o documentos escaneados. La longitud de contexto no está disponible, por lo que habría que validarla antes de fijar el tamaño de las sesiones.
- Análisis de documentos con imagen: extracción y resumen de información de capturas, formularios o diagramas usando el pipeline image-text-to-text y el codificador visual preservado en BF16/FP32.
- Despliegue en clústeres multi-GPU con vLLM o SGLang: el formato mixto MXFP4/FP8 está soportado de forma nativa por ambos motores en SM80 a SM121, lo que facilita servir el modelo sin parches ni código personalizado.
- Inferencia en nodos DGX Spark GB10: con TP=4 sobre cuatro hosts de 128 GiB de memoria unificada, cada nodo soporta unos 96 GiB de pesos, lo que permite ejecutar el checkpoint en infraestructura de borde de alta capacidad.
- Aceleración de generación con decodificación especulativa: la capa borrador NextN/MTP integrada puede aprovecharse en vLLM o SGLang para reducir la latencia en cargas de generación larga.
- Evaluación de cuantización en investigación: el checkpoint incluye auditoría reproducible y scripts publicados en shardiolabs/recipes, útil para estudiar el impacto de MXFP4 en expertos frente a FP8 block-128 en el tronco.
- Prototipado de asistentes multimodales en inglés y chino: la combinación de visión y generación conversacional permite construir demos de asistencia sobre imágenes sin entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de reconstrucción de pesos frente a la referencia MXFP8 de origen:

| Metrica | MXFP4 expertos enrutados | FP8 block-128 tronco |
|---|---|---|
| Similitud coseno media | 0,992634 | 0,999663 |
| Similitud coseno minima | 0,991655 | 0,999582 |
| RMSE relativo medio | 0,121342 | 0,026023 |
| RMSE relativo maximo | 0,128963 | 0,028947 |
| Proyecciones evaluadas | 1.884 muestreadas de 58.368 | 676 (todas) |

La propia model card advierte de que estas comprobaciones verifican integridad estructural y fidelidad de reconstrucción, no precisión de extremo a extremo ni throughput en hardware objetivo.

## Requisitos de hardware

- Huella de pesos: 384,15 GiB en total (412.481.201.860 bytes) repartidos en 141 shards safetensors.
- Configuración TP=4: aproximadamente 96 GiB por nodo sobre cuatro hosts GB10 de 128 GiB de memoria unificada.
- Configuración TP=8: aproximadamente 48 GiB por GPU sobre ocho GPUs de 80 a 96 GiB (A100 80 GiB, H100 80 GiB, H200, B200).
- Nodos pequeños (1 o 2 GB10, o GPU discreta con RAM de host y NVMe): el checkpoint excede la capacidad de VRAM (128 a 256 GiB) y requiere ejecución MoE con offload a CPU o almacenamiento, o bien un formato de menor precisión.
- No cabe en GPUs de consumo como RTX 4090 (24 GiB) ni en configuraciones de una sola GPU de 80 GiB sin offload.
- Motores de despliegue: vLLM (0.37.0 o superior con soporte `GlmLoopForConditionalGeneration`) y SGLang Day-0 con soporte `glm_loop`. No se documenta compatibilidad con llama.cpp, Ollama ni TGI en la información disponible.
- Arquitecturas GPU soportadas: NVIDIA SM80, SM89, SM90, SM100 y SM120/SM121, incluidas DGX Spark GB10 y GPUs Blackwell discretas.
- Latencia y throughput: no disponibles en la información proporcionada; la model card indica que se miden por separado en las recetas de despliegue Keystone.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shardiolabs/GLM-5.4-MXFP4-FP8 | no disponible | no disponible | MXFP4 + FP8 block-128 | glm-5.4 (other) | Hugging Face, 0 descargas |
| zai-org/GLM-5.4 (base) | no disponible | no disponible | MXFP8 [1, 32] | glm-5.4 (other) | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el checkpoint de origen zai-org/GLM-5.4: el derivado ocupa 384,15 GiB frente a 726,64 GiB (47,1 % menos), pasa de 282 a 141 shards y mantiene el codificador visual y la capa MTP en alta precisión. No se dispone de datos de parámetros, contexto ni rendimiento de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización MXFP4 de los expertos enrutados introduce un RMSE relativo medio del 12,1 % frente a la referencia MXFP8; el impacto en precisión de tareas reales no está medido en la información disponible.
- El modelo solo declara soporte de inglés y chino; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no está disponible, lo que impide planificar cargas de contexto largo sin validación previa.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de benchmarks de precisión, por lo que debe validarse antes de uso en producción.
- Licencia GLM-5.4 (other): es necesario revisar el texto completo en LICENSE antes de uso comercial; la model card indica que la conversión es independiente y no oficial de Z.ai.
- Requiere versiones específicas de vLLM (0.37.0 o superior) o SGLang con soporte `glm_loop`; motores sin esa implementación no podrán cargar el modelo.
- El checkpoint no cabe en una sola GPU de 80 GiB ni en GPUs de consumo; los nodos pequeños exigen offload a CPU o NVMe, con la penalización de latencia correspondiente.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Las métricas de auditoría publicadas validan integridad estructural y reconstrucción de pesos, no el rendimiento de extremo a extremo en hardware objetivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/shardiolabs/GLM-5.4-MXFP4-FP8
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Scripts de conversión y auditoría: https://github.com/shardiolabs/recipes
- Licencia (archivo LICENSE en el repositorio del checkpoint): https://huggingface.co/shardiolabs/GLM-5.4-MXFP4-FP8/blob/main/LICENSE
