# zlinwzx/Dongfangshuo-Qwen3.8-Flash-Next-Basalt

## Resumen

Dongfangshuo-Qwen3.8-Flash-Next-Basalt es un paquete de despliegue (no un modelo entrenado desde cero) publicado por el usuario zlinwzx, que envuelve el modelo base dongfangshuo/Dongfangshuo-Qwen3.8-Flash-Next-NSFW y lo distribuye junto con scripts de arranque automatico para tres GPUs de Google Colab: RTX PRO 6000 Blackwell de 96 GB, H100 de 80 GB con memoria alta y A100 de 80 GB con memoria alta. El repositorio pesa 125,1 GB y se distribuye bajo licencia Apache 2.0.

El modelo subyacente es una variante afinada del supuesto Qwen3.8-Flash-Next, con una arquitectura de mezcla de expertos (MoE) segun se deduce de la terminologia de la model card: 24 de 48 capas "ancla" cuantizadas en Q5_K/Q8_0, enrutamiento Top-10, y un modulo PLE (probablemente "Per-Layer Embedding" o similar) de 26,8 GiB. El autor no publica el numero total de parametros ni de parametros activos, aunque el tamano de los pesos cuantizados (116,52 GiB en formato basalt, 112,82 GiB en GGUF de cuatro particiones) sugiere un modelo del orden de 120-130 mil millones de parametros en precision Q5.

La relevancia actual del repositorio es practica: ofrece recetas de despliegue "llave en mano" con decodificacion especulativa (DFlash 2 y MTP), contexto extendido hasta 512K mediante YaRN, y un pool de sesiones multiples de hasta 32 conversaciones, todo pensado para entornos de investigacion con recursos limitados. No obstante, la model card esta integramente en chino, no incluye benchmarks y el modelo base tiene un sesgo explicito hacia contenido NSFW, lo que limita su uso en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con enrutamiento Top-10 y modulo PLE; detalles exactos no disponibles |
| Parametros totales | no disponible (estimado por tamano de pesos: orden de 120-130 mil millones en Q5) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K nativo; 512K con escalado YaRN; hasta 1M en configuraciones de la carpeta configs (segun la model card) |
| Tipos de cuantizacion | Q5_K, Q8_0, Q4_K, Q5_1 (mezcla UD-Q5_96G-Max: 24/48 capas ancla en Q5_K/Q8_0); variante UD-Q4_K_XL |
| Idiomas soportados | no disponible (la model card solo menciona un vocabulario de borrador CJK para decodificacion especulativa) |
| Licencia | Apache 2.0 |
| Formato de pesos | .basalt (propietario, motor Basalt) y GGUF (4 particiones para Strata) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de lo que se deduce de los scripts de despliegue: se trata de un transformer con mezcla de expertos, con enrutamiento Top-10 exacto (la variable STRATA_ROUTE_TAIL_SKIP=0 garantiza el 100% de precision en el enrutamiento), 48 capas de las cuales 24 son "ancla" con cuantizacion reforzada Q5_K/Q8_0, y un modulo PLE de 26,8 GiB que se mantiene en RAM. El modelo base es un finetune de dongfangshuo/Dongfangshuo-Qwen3.8-Flash-Next-NSFW, presumiblemente derivado de la familia Qwen 3.8.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona decodificacion especulativa mediante "DFlash 2" (difusion de bloques) y "MTP" (multi-token prediction) con cuatro vias de batching continuo, asi como un modo de pensamiento con cuatro niveles de esfuerzo (low, med, high, xhigh) que asignan presupuestos de 2.048, 6.144, 16.384 y 32.768 tokens respectivamente. Tambien se menciona un mecanismo de "rewind-keep" que permite retroceder 36K tokens descartando bloques de pensamiento sin copia de memoria.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable en cuatro niveles (low, med, high, xhigh), con presupuestos de tokens explicitos.
- Razonamiento multi-paso y agentes: la model card menciona "multi-sesion super pool" con hasta 32 sesiones concurrentes y un pool de anclaje de 12-32 GB, orientado a conversaciones largas y agentes persistentes.
- Tool calling / function calling: no se menciona explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles; solo se referencia un vocabulario de borrador CJK para decodificacion especulativa, lo que sugiere soporte al menos de chino.
- Contexto largo: 256K nativo, 512K con YaRN y hasta 1M en configuraciones especificas.
- Decodificacion especulativa: DFlash 2 (difusion de bloques) y MTP (multi-token prediction) con cuatro vias de concurrencia.
- Capacidad NSFW: el modelo base esta explicitamente afinado para contenido para adultos, segun su nombre.
- Vision y audio: no disponibles.

## Casos de uso

- Despliegue de investigacion en Colab: el repositorio ofrece scripts de arranque para G4, H100 y A100 con una sola linea de comando, lo que permite reproducir experimentos con un modelo MoE de gran tamano en entornos gratuitos o de bajo coste.
- Role-play y narrativa interactiva: el modelo esta afinado para contenido NSFW y la model card menciona integracion con SillyTavern, con un preset "xhigh-A" que fija temperatura 0,68, top_p 0,90 y top_k 40 para conversaciones largas.
- Procesamiento de documentos extensos: con 256K-512K tokens de contexto, se puede usar para resumir o analizar contratos, informes o bases de codigo completas en una sola pasada, especialmente en la configuracion de 512K YaRN.
- Agentes conversacionales persistentes: el pool de 32 sesiones con anclaje en memoria permite mantener estado de multiples usuarios o tareas sin recargar el modelo, adecuado para prototipos de asistentes multi-usuario.
- Generacion de codigo asistida: aunque no se documenta un benchmark de codigo, el modo de pensamiento xhigh con 32K tokens de presupuesto es adecuado para tareas de programacion que requieren planificacion extendida.
- Experimentacion con decodificacion especulativa: investigadores pueden comparar DFlash 2 frente a MTP y medir el impacto en throughput (la model card reporta ~220-265 tok/s en flujo unico con DFlash 2 en G4) para estudiar tecnicas de aceleracion.
- Fine-tuning y destilacion: al ser Apache 2.0 y estar disponible en GGUF, se puede usar como base para ajustes posteriores en dominios especializados, aunque el sesgo NSFW del modelo base debe tenerse en cuenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta cifras de rendimiento de inferencia: ~220-265 tok/s en flujo unico con DFlash 2 en la GPU G4 (Blackwell de 96 GB), y ~95% de los pesos en VRAM en la configuracion UD-Q4_K_XL en A100. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: 96 GB para la configuracion completa UD-Q5_96G-Max en G4 (100% de expertos en VRAM); ~69 GiB de expertos en HBM mas ~14% en DDR5 via PCIe Gen5 en H100; ~69 GiB en HBM2e mas 80,9 GiB de expertos y 26,8 GiB de PLE en RAM del sistema en A100.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), H100 80 GB (HBM3, 3.350 GB/s) y A100-SXM4-80GB (HBM2e, 2.039 GB/s), todas con memoria alta en Colab (167-206 GiB).
- GPU de consumo: no cabe en ninguna GPU de consumo actual (RTX 4090 con 24 GB es insuficiente incluso para la variante Q4 de ~95 GiB); se requiere al menos 80 GB de VRAM mas RAM del sistema.
- Opciones de despliegue: motor Basalt v0.7.1 (para G4, formato .basalt) y motor Strata v0.2.28 (para H100 y A100, formato GGUF con lectura directa). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato .basalt es propietario y el GGUF se carga mediante Strata, no mediante llama.cpp estandar.
- Latencia y throughput: ~220-265 tok/s en flujo unico con DFlash 2 en G4; el modo MTP permite 4 vias de batching continuo, aunque no se reporta el throughput agregado.
- Almacenamiento: el repositorio ocupa 125,1 GB; la variante GGUF de cuatro particiones pesa 112,82 GiB y la variante .basalt 116,52 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dongfangshuo-Qwen3.8-Flash-Next-Basalt | no disponible (MoE, ~120-130B estimado) | 256K-512K (hasta 1M en configs) | Apache 2.0 | Hugging Face, 4.298 descargas | Paquete de despliegue con scripts para Colab; sin benchmarks publicados |
| Qwen2.5-72B-Instruct | 72B denso | 128K | Apache 2.0 (variantes) | Hugging Face, ampliamente usado | Menor contexto, sin scripts de despliegue especificos; benchmarks publicos disponibles |
| DeepSeek-V3 | 671B totales, 37B activos | 128K | Licencia propia | Hugging Face | MoE mucho mayor; requiere hardware muy superior |
| Llama 3.3 70B | 70B denso | 128K | Llama Community License | Hugging Face | Restricciones de licencia para uso comercial; sin modo de pensamiento configurable |

La comparacion es aproximada: no se dispone de datos de rendimiento del modelo evaluado, por lo que la tabla se limita a parametros, contexto y licencia. El modelo de referencia mas cercano en tamano y filosofia (MoE con contexto largo) seria DeepSeek-V3, aunque este ultimo es mucho mayor y cuenta con benchmarks publicos.

## Limitaciones y advertencias

- El modelo base esta explicitamente afinado para contenido NSFW, lo que puede producir respuestas inapropiadas en contextos profesionales o academicos; se recomienda filtrar o ajustar antes de cualquier uso en produccion.
- No se han publicado benchmarks, por lo que no es posible evaluar su calidad objetiva frente a alternativas; el usuario debe realizar su propia evaluacion.
- La model card esta integrada en chino y no documenta los idiomas soportados ni la composicion del dataset de entrenamiento, lo que dificulta evaluar sesgos linguisticos y culturales.
- Riesgo de alucinacion no cuantificado; al ser un modelo de gran tamano sin evaluacion publica, se debe validar en dominios criticos.
- El formato .basalt es propietario del motor Basalt, lo que limita la portabilidad a otros entornos de inferencia; la variante GGUF requiere el motor Strata, no llama.cpp estandar.
- Los requisitos de hardware son elevados (80-96 GB de VRAM mas RAM del sistema), lo que restringe su uso a entornos de investigacion con acceso a GPUs de gama alta.
- La licencia Apache 2.0 permite uso comercial, pero el sesgo NSFW del modelo base y la falta de documentacion sobre el dataset pueden generar problemas de cumplimiento en empresas.
- El repositorio tiene 0 likes y fue creado y actualizado en diciembre de 2026, lo que sugiere que es muy reciente y no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zlinwzx/Dongfangshuo-Qwen3.8-Flash-Next-Basalt
- Modelo base: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen3.8-Flash-Next-NSFW
- Script de arranque G4: https://huggingface.co/zlinwzx/Dongfangshuo-Qwen3.8-Flash-Next-Basalt/resolve/main/bootstrap_g4.sh
- Script de arranque H100: https://huggingface.co/zlinwzx/Dongfangshuo-Qwen3.8-Flash-Next-Basalt/resolve/main/h100_strata/bootstrap_h100_strata.sh
- Script de arranque A100: https://huggingface.co/zlinwzx/Dongfangshuo-Qwen3.8-Flash-Next-Basalt/resolve/main/a100_strata/bootstrap_a100_strata.sh
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
