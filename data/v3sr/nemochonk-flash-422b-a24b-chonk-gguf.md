# V3sr/NemoChonk-Flash-422B-A24B-chonk-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-chonk-GGUF es un conjunto de cuantizaciones GGUF multi-parte del modelo multimodal mistralai/NemoChonk-Flash-422B-A24B-Preview, publicadas por el usuario V3sr. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con aproximadamente 433.775 millones de parametros totales y unos 24.000 millones de parametros activos por token, disenado para tareas de imagen-a-texto y conversacion. El modelo base pertenece a la familia Mistral y se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license.

La relevancia de esta publicacion radica en que ofrece cuantizaciones optimizadas para ejecutar un modelo de 422B en un unico GPU de consumo o de gama de estacion de trabajo, gracias a la combinacion de pesos MoE cuantizados y un tronco (trunk) mantenido en BF16. Se ofrecen cuatro niveles de cuantizacion (IQ2_M, IQ3_XS, MXFP4 y Q4_K_M) con calibracion mediante importance matrix, junto con un proyector de vision y una cabeza MTP (NextN) independiente.

El repositorio ocupa 1.090,8 GB en total, e incluye checksums SHA-256 para todos los ficheros, lo que facilita la verificacion de integridad en despliegues de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con componentes SSM/Mamba, atencion, expertos compartidos, k-pool indexer y cabeza NextN/MTP |
| Parametros totales | 433.775.134.547 (~433,8B) |
| Parametros activos | ~24B (segun nomenclatura A24B del nombre) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa -c 32768) |
| Tipos de cuantizacion | IQ2_M, IQ3_XS, MXFP4 (nativo), Q4_K_M; tronco en BF16, normas/routers/hc_* en F32 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (multi-split, 6 partes por cuantizacion) + mmproj de vision (Q8_0 o BF16) + cabeza MTP MXFP4 |
| Modelo base | mistralai/NemoChonk-Flash-422B-A24B-Preview |
| Tamano del repositorio | 1.090,8 GB |
| Libreria | gguf (chonk.cpp / llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE hibrido que incorpora componentes de tipo SSM/Mamba ademas de atencion clasica, expertos compartidos y un k-pool indexer. Los expertos enrutados (routed MoE experts) se cuantizan a partir de la exportacion nativa MXFP4, mientras que el tronco no-MoE (atencion, SSM/Mamba, expertos compartidos, k-pool indexer, embeddings y LM head) se mantiene en BF16 nativo, y las normas, routers y tensores hc_* permanecen en F32.

La cuantizacion se realiza con calibracion mediante importance matrix (imatrix.gguf publica de Xylolabs) y aplica un parche Wiener del upstream #35058 sobre IQ3_XS. No se ha medido aun la divergencia KLD entre cuantizacion y BF16. El modelo base incluye una cabeza NextN/MTP (multi-token prediction) que se distribuye como fichero independiente en MXFP4, y un proyector de vision separado (mmproj) para las capacidades de imagen-a-texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text, tag conversational).
- Procesamiento de imagenes y texto combinados (vision-language) mediante el proyector mmproj.
- Razonamiento y generacion de codigo (capacidades inferidas del modelo base Mistral; no verificadas en la model card).
- Decodificacion especulativa mediante la cabeza NextN/MTP independiente.
- Soporte de function calling / tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no listados).
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente multimodal de atencion al cliente: el modelo procesa imagenes adjuntas por el usuario (capturas, fotos de productos) junto con texto, manteniendo conversaciones multi-turno con una ventana de al menos 32.768 tokens segun el ejemplo de ejecucion.
- Analisis de documentos con imagenes en un unico GPU: gracias a las cuantizaciones IQ2_M (158,74 GiB) e IQ3_XS (189,42 GiB), se puede desplegar un modelo de 422B en estaciones de trabajo con 1-2 GPUs de gran memoria, extrayendo informacion de graficos y tablas.
- Generacion de codigo asistida con contexto visual: para tareas de desarrollo donde se aportan diagramas de arquitectura o capturas de errores, el modelo puede razonar sobre la imagen y generar codigo.
- Despliegue con decodificacion especulativa: usando la cabeza MTP (11,60 GiB) se puede acelerar la generacion en entornos de baja latencia, util en aplicaciones interactivas.
- Evaluacion de investigacion en cuantizacion MoE: los cuatro niveles de cuantizacion (IQ2_M, IQ3_XS, MXFP4, Q4_K_M) permiten estudiar el compromiso entre calidad y memoria en un modelo de 422B con expertos enrutados.
- Servidor de inferencia local con llama.cpp/chonk.cpp: el ejemplo de la model card muestra un despliegue con llama-server y --moe-cache-mib 14336, adecuado para entornos con GPU de 16-24 GB de VRAM mas memoria del sistema para los expertos no cacheados.
- Procesamiento de imagenes medicas o tecnicas en entornos aislados: al poder ejecutarse en local con GGUF, se evita enviar datos sensibles a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la divergencia KLD entre cuantizacion y BF16 no se ha medido todavia.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion y del presupuesto de cache MoE. El ejemplo oficial usa --moe-cache-mib 14336 (14 GiB de cache MoE) con -ngl 99, lo que sugiere un objetivo de GPU de 16-24 GB de VRAM para la cache de expertos, con el resto de pesos residentes en memoria del sistema o en disco.
- Tamano en disco por cuantizacion: IQ2_M 158,74 GiB; IQ3_XS 189,42 GiB; MXFP4 237,59 GiB; Q4_K_M 268,98 GiB. Mas 11,60 GiB para la cabeza MTP y 1,73-3,19 GiB para el proyector de vision.
- GPU recomendadas: no disponibles de forma explicita; el diseno apunta a GPUs de consumo o estacion de trabajo con 16-24 GB de VRAM (RTX 4090, RTX 5090, A6000) combinadas con RAM del sistema para los expertos no cacheados. Para despliegue completo en GPU se requeririan GPUs de centro de datos (A100 80GB, H100 80GB) en configuracion multi-GPU.
- Cabe en consumer GPU: si, parcialmente, mediante cache MoE en VRAM y el resto en RAM/disco, segun el ejemplo de la model card.
- Opciones de despliegue: llama.cpp (llama-server) y chonk.cpp (fork especifico con soporte de cache MoE). No se menciona soporte de vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-chonk-GGUF (esta ficha) | 433,8B totales / ~24B activos | no disponible (ejemplo con 32768) | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 433,8B totales / ~24B activos | no disponible | mistral-5-ecosystem-open-weight-license | Pesos originales en Hugging Face |
| Otros modelos MoE de ~400B (p. ej., familias tipo DeepSeek o Qwen MoE) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es con el modelo base sin cuantizar, del que esta publicacion es una version GGUF optimizada para inferencia en hardware limitado. No se dispone de datos de benchmarks para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- La divergencia KLD entre las cuantizaciones y el modelo BF16 no se ha medido, por lo que la perdida de calidad es desconocida.
- Los idiomas soportados no estan documentados; no se garantiza un rendimiento uniforme fuera del ingles.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones que deben revisarse antes de uso comercial; no es una licencia permisiva tipo Apache 2.0.
- El repositorio ocupa 1.090,8 GB, lo que exige almacenamiento significativo y descarga de 6 splits por cuantizacion.
- Requiere chonk.cpp o una version de llama.cpp con soporte de cache MoE y del formato BF16p; no funciona con herramientas GGUF genericas sin adaptacion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- El modelo es una cuantizacion no oficial (quantized_by: V3sr); el soporte y la responsabilidad de calidad recaen en el cuantizador, no en Mistral.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos sin validacion previa.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/V3sr/NemoChonk-Flash-422B-A24B-chonk-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- chonk.cpp (repositorio): https://github.com/V3sr/chonk.cpp
- chonk.cpp (releases): https://github.com/V3sr/chonk.cpp/releases
- Coleccion de packs MoE verificados: https://huggingface.co/collections/V3sr/chonkcpp-verified-single-gpu-moe-packs-6b2c3c4862fe30a887bae8be
