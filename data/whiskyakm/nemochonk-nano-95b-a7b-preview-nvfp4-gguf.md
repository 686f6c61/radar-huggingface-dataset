# WhiskyAKM/NemoChonk-Nano-95B-A7B-Preview-NVFP4-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-NVFP4-GGUF es una cuantizacion en formato GGUF del modelo Mistral 5 Nano Preview (NemoChonk Nano), publicado por el usuario WhiskyAKM. El modelo original lo desarrolla Mistral AI y se trata de un modelo de mezcla de expertos (MoE) dispersa con 95.192.439.599 parametros totales y 6,7B activos por token, disenado para cargas multimodales de imagen-texto a texto con una ventana de contexto de 1M tokens.

La relevancia de esta ficha radica en que el checkpoint original ya cuantiza los pesos de los expertos MoE a MXFP4, y esta version GGUF los conserva tal cual mientras cuantiza el resto a NVFP4, lo que reduce el peso del archivo principal a unos 49 GB frente a los 59 GB de la version base. Incluye ademas proyectores de vision (`mmproj`) y un modelo borrador de prediccion multi-token (`mtp`) para decodificacion especulativa en llama.cpp.

El repositorio esta pensado para ejecutarse con llama.cpp (llama-cli y llama-server con API compatible con OpenAI), lo que facilita el despliegue local de un modelo de 95B en hardware de gama alta o en servidores con GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 72 subcapas con 32 capas de atencion lineal GDP (gated DeltaProduct), 8 capas de atencion MQA dispersa, 28 capas MoE (512 expertos enrutados, top-10 mas un experto compartido) y 4 capas FFN densas; diseno shortcut MoE y prediccion multi-token |
| Parametros totales | 95.192.439.599 (95,2B) |
| Parametros activos | 6,7B por token |
| Longitud de contexto | 1M tokens (segun la model card del modelo base) |
| Tipos de cuantizacion | NVFP4 (archivo principal), MXFP4 (pesos de expertos heredados del checkpoint original), q8_0 y q4_0 (proyectores y borrador MTP) |
| Idiomas soportados | Multilingue |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada; requiere acuerdo separado para model-as-a-service u organizaciones con ingresos anuales superiores a 1000 millones de dolares) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura hibrida de 72 subcapas que combina atencion lineal GDP (gated DeltaProduct) en 32 capas, atencion MQA dispersa en 8 capas, 28 capas de mezcla de expertos con 512 expertos enrutados (top-10 mas un experto compartido) y 4 capas FFN densas. Incorpora un diseno shortcut MoE, prediccion multi-token (MTP) y entrada nativa de vision mediante un codificador de estilo Pixtral. La ventana de contexto alcanza 1M tokens.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la informacion proporcionada corresponde unicamente a la ficha de la cuantizacion GGUF, no a la del modelo original. En cuanto a la cuantizacion, los pesos de los expertos MoE del checkpoint original ya estaban en MXFP4 y se copian sin recuantizar, mientras que el resto del modelo se cuantiza a NVFP4. Se incluye un modelo borrador MTP (`mtp.gguf`, 5,3 GB; `mtp-q4_0.gguf`, 2,7 GB) para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento conversacional (pipeline `image-text-to-text`, tag `conversational`).
- Entrada multimodal de imagen y texto mediante el proyector de vision Pixtral-style (`mmproj.gguf` de 3,2 GB o `mmproj-q8_0.gguf` de 1,8 GB).
- Soporte multilingue.
- Contexto largo de hasta 1M tokens.
- Decodificacion especulativa mediante el modelo borrador MTP incluido.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y servidor con API compatible con OpenAI via llama-server.
- No se especifica en la informacion disponible soporte explicito de tool calling, function calling ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M tokens, manteniendo el historial completo de interacciones sin truncar.
- Analisis de documentos extensos con imagenes: al combinar el proyector de vision con el contexto de 1M tokens, permite procesar informes, facturas o articulos con graficos y texto en una sola pasada.
- Despliegue local en servidor con API OpenAI: llama-server expone un endpoint compatible con OpenAI, lo que permite integrar el modelo en aplicaciones existentes sin cambiar el codigo cliente.
- Asistentes de codigo y generacion de texto tecnico: el modelo puede integrarse en pipelines de desarrollo mediante llama-cli o llama-server, aunque no se documenta soporte de tool calling.
- Procesamiento multilingue: al estar etiquetado como multilingue, es adecuado para tareas de traduccion, resumen y generacion en varios idiomas.
- Inferencia con decodificacion especulativa: el modelo borrador MTP incluido permite acelerar la generacion en llama.cpp, util en entornos de produccion con requisitos de latencia.
- Prototipado e investigacion de modelos MoE de gran tamano: al ser una cuantizacion GGUF de 49 GB, permite experimentar con un modelo de 95B en hardware de gama alta sin necesidad de infraestructura de datacenter completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica "TBA" (por anunciar) en la columna KLD para todos los archivos.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo NVFP4 principal ocupa 49 GB; sumando el proyector de vision (`mmproj.gguf`, 3,2 GB) y el borrador MTP (`mtp.gguf`, 5,3 GB), se superan los 57 GB, por lo que se requiere al menos una GPU de 80 GB o varias GPUs en paralelo. La version base GGUF (59 GB) exige aun mas memoria.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB con reparto de capas, aunque el modelo completo no cabe en una sola consumer GPU).
- No cabe en una consumer GPU individual; requiere al menos 48-64 GB de VRAM combinada.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server con API compatible con OpenAI), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia, el propio repositorio incluye dos variantes del mismo modelo:

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (NVFP4 GGUF) | 95,2B totales / 6,7B activos | 1M | GGUF NVFP4 | 49 GB | mistral-5-ecosystem-open-weight-license |
| NemoChonk-Nano-95B-A7B-Preview (base GGUF) | 95,2B totales / 6,7B activos | 1M | GGUF | 59 GB | mistral-5-ecosystem-open-weight-license |
| Modelo original mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | 1M | safetensors (MXFP4 en expertos) | no disponible | mistral-5-ecosystem-open-weight-license |

No se identifican en la informacion disponible otros modelos de la misma categoria con los que comparar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se documenta; como todo modelo generativo, existe riesgo inherente, especialmente en contextos largos de 1M tokens.
- Limitaciones de contexto o idioma: aunque el modelo soporta multilingue, no se detalla la lista concreta de idiomas ni su nivel de calidad por idioma.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es una MIT modificada que exige un acuerdo separado para uso como model-as-a-service o para organizaciones con ingresos anuales superiores a 1000 millones de dolares; es imprescindible revisar los terminos antes de uso comercial.
- Caveats para produccion: la cuantizacion NVFP4 y la preservacion de MXFP4 en los expertos pueden introducir perdida de precision frente al modelo original; los valores KLD estan marcados como "TBA", por lo que no hay medicion publicada de la degradacion. El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (18 de diciembre de 2026), por lo que no hay validacion comunitaria.
- El modelo requiere hardware de al menos 80 GB de VRAM o multi-GPU, lo que limita su despliegue en entornos consumer.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/WhiskyAKM/NemoChonk-Nano-95B-A7B-Preview-NVFP4-GGUF
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- llama.cpp: https://github.com/ggerganov/llama.cpp
