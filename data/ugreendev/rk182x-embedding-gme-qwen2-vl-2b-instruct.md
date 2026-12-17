# UGREENDEV/RK182X-EMBEDDING-gme-Qwen2-VL-2B-Instruct

## Resumen

RK182X-EMBEDDING-gme-Qwen2-VL-2B-Instruct es una conversión a formato RKNN del modelo Alibaba-NLP/gme-Qwen2-VL-2B-Instruct, publicada por UGREENDEV. Se trata de un modelo de extracción de características (feature-extraction) especializado en generar embeddings multimodales de texto e imagen para tareas de recuperación imagen-texto. El repositorio distribuye artefactos cuantizados optimizados para los chips NPU RK1820 y RK1828 de Rockchip, con runtime RKNN v1.1.0.

El modelo base es un Qwen2-VL de 2B parámetros adaptado por Alibaba-NLP para la familia GME (General Multimodal Embedder), que produce representaciones vectoriales conjuntas de texto e imagen. La conversión de UGREENDEV aplica cuantización específica para NPU: w4a16 en la rama de visión y w6a16 en la rama de embedding, con 8 núcleos NPU asignados a cada componente, resolución de visión de 448x448 y una longitud de contexto de 2048 tokens.

Su relevancia radica en que permite ejecutar un modelo de embeddings multimodales de 2B parámetros en hardware embebido con NPU (RK1820/RK1828), algo poco habitual en el ecosistema open source, donde este tipo de modelos suele requerir GPU. Está orientado a aplicaciones de búsqueda y recuperación multimodal en el borde (edge).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2-VL, base GME); convertido a RKNN |
| Parametros totales | 2B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (configuración de embedding) |
| Tipos de cuantizacion | Visión: w4a16; Embedding: w6a16; KVCache en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0); el repositorio incluye también tags GGUF |
| Resolucion de vision | 448x448 |
| Núcleos NPU | 8 (visión) + 8 (embedding) |
| Chips soportados | RK1820, RK1828 |
| Tamaño del repositorio | 2.1 GB |

## Arquitectura y entrenamiento

El modelo base Alibaba-NLP/gme-Qwen2-VL-2B-Instruct es un transformer multimodal de la familia Qwen2-VL (2B parámetros) adaptado por Alibaba-NLP como embedder general. Qwen2-VL incorpora un codificador visual con mecanismo de atención dinámica por resolución, lo que permite procesar imágenes a distintas resoluciones; en esta conversión la resolución de visión está fijada en 448x448. La rama de texto emplea tokenización BPE y atención estándar con RoPE.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base. La conversión realizada por UGREENDEV no reentrena el modelo: transforma los pesos originales a formato RKNN y aplica cuantización específica para NPU (w4a16 para visión, w6a16 para embedding), manteniendo la KVCache en fp16. El repositorio incluye checksums SHA-256 para verificar la integridad de los artefactos.

## Capacidades

- Generación de embeddings multimodales conjuntos de texto e imagen para recuperación (image-text retrieval).
- Extracción de características (feature-extraction) como pipeline principal.
- Procesamiento de imágenes a resolución 448x448 con codificador visual Qwen2-VL.
- Procesamiento de texto hasta 2048 tokens de contexto.
- Soporte de recuperación cruzada imagen-texto y texto-imagen mediante similitud vectorial.
- Compatible con endpoints (tag `endpoints_compatible`) y modo conversacional según los tags del repositorio.
- Ejecución en NPU de Rockchip (RK1820, RK1828) mediante RKNN Runtime v1.1.0.
- No se documentan capacidades de tool calling, agentes, visión generativa ni modo thinking en la información disponible.

## Casos de uso

- Búsqueda multimodal en el borde: desplegar el modelo en dispositivos con NPU RK1820/RK1828 para indexar imágenes y texto localmente y responder consultas de recuperación sin conexión a la nube, aprovechando la ventana de 2048 tokens y la resolución 448x448.
- Organización automática de galerías fotográficas: generar embeddings de imágenes y etiquetas textuales en un dispositivo embebido para agrupar y buscar fotos por descripción en lenguaje natural.
- Recuperación en sistemas de vigilancia o IoT: indexar frames de cámaras y consultar eventos por texto ("persona con casco rojo") directamente en el dispositivo, reduciendo el ancho de banda hacia el servidor.
- Catálogo de productos en comercio electrónico: calcular embeddings de imágenes de producto y descripciones para búsqueda visual y por texto dentro de un dispositivo de punto de venta o kiosco.
- Asistencia a personas con discapacidad visual: integrar el modelo en un dispositivo portátil con NPU para describir y recuperar información visual mediante consultas de texto, con latencia local.
- Moderación y clasificación de contenido multimodal: comparar imágenes y textos contra un conjunto de referencia de embeddings para detectar contenido no deseado en el borde.
- Sistemas de recomendación local: calcular similitud entre imágenes de usuario y catálogo en dispositivos con recursos limitados, sin depender de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Chips NPU soportados: RK1820 y RK1828 (Rockchip), con RKNN Runtime v1.1.0 y driver compatible (verificar con `rknn-smi -v`).
- No requiere GPU: el modelo está convertido específicamente para NPU, no para CUDA/ROCm.
- Repositorio de 2.1 GB; el espacio en disco debe contemplar el directorio de configuración completo (`gme-Qwen2-VL-2B-Instruct-448x448-w4a16-w6a16-8-2048`).
- Configuración de cuantización: visión w4a16, embedding w6a16, KVCache fp16; 8 núcleos NPU por rama.
- Opciones de despliegue: RKNN Runtime (obligatorio para los artefactos de este repositorio). Los tags incluyen GGUF, pero no se detalla en la información disponible si se distribuyen pesos GGUF utilizables en llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.
- No cabe en GPU consumer en el sentido habitual porque los pesos están en formato RKNN; para uso en GPU habría que recurrir al modelo base Alibaba-NLP/gme-Qwen2-VL-2B-Instruct en formato safetensors.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| RK182X-EMBEDDING-gme-Qwen2-VL-2B-Instruct (este) | 2B | 2048 | RKNN | Apache 2.0 | NPU RK1820/RK1828 |
| Alibaba-NLP/gme-Qwen2-VL-2B-Instruct (base) | 2B | no disponible | safetensors | Apache 2.0 | GPU |
| Qwen2-VL-2B-Instruct (generativo) | 2B | no disponible | safetensors | Apache 2.0 | GPU |
| Otros embedders multimodales de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia clave frente al modelo base es el formato y la cuantización para NPU; el modelo base es la referencia para comparar calidad de embeddings, pero no se dispone de métricas comparativas en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en chips RK1820 y RK1828 con RKNN Runtime v1.1.0 y driver compatible; no es portable a GPU sin recurrir al modelo base.
- La longitud de contexto está limitada a 2048 tokens, lo que restringe documentos largos en tareas de recuperación.
- La resolución de visión está fijada en 448x448; imágenes de mayor resolución se reescalan, lo que puede perder detalle fino.
- Los artefactos son derivados convertidos, no pesos upstream sin modificar; están sujetos a la licencia Apache 2.0 del modelo base y a las restricciones de uso del NOTICE.
- Las licencias de RKNN Toolkit y RKNN Runtime también aplican; las librerías de runtime no se incluyen en el paquete.
- No se documentan idiomas soportados ni sesgos conocidos en la información disponible.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la calidad de recuperación depende de la cuantización w4a16/w6a16, que puede degradar ligeramente la precisión frente a fp16.
- Uso comercial permitido por Apache 2.0, pero verificar el NOTICE para atribución y modificaciones de conversión.
- Descargas muy bajas (169) y sin likes; ecosistema y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-EMBEDDING-gme-Qwen2-VL-2B-Instruct
- Modelo base: https://huggingface.co/Alibaba-NLP/gme-Qwen2-VL-2B-Instruct
- Documentación de configuración incluida en el repositorio: `gme-Qwen2-VL-2B-Instruct-448x448-w4a16-w6a16-8-2048/README.md` y `README_CN.md`
- Licencia y atribución: `LICENSE` y `NOTICE` en el repositorio
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
