# UGREENDEV/RK182X-VIT-siglip-so400m-patch14-384

## Resumen

RK182X-VIT-siglip-so400m-patch14-384 es una conversión al formato RKNN del codificador visual del modelo google/siglip-so400m-patch14-384, publicada por UGREENDEV para su ejecución sobre los chips NPU RK1820 y RK1828 de Rockchip. Se trata, por tanto, de un artefacto de despliegue en hardware embebido y no de un modelo nuevo: el pipeline declarado es image-feature-extraction y el paquete contiene únicamente el vision encoder, sin el text encoder del SigLIP original.

La relevancia del repositorio es operativa: permite ejecutar en NPU una extracción de características de imagen a 384x384 con cuantización de pesos de 4 y 6 bits (w4a16 y w6a16) sobre 8 núcleos NPU, lo que reduce de forma notable la huella de memoria frente a los pesos en precisión completa del SigLIP so400m (aproximadamente 400 millones de parámetros en la parte visual). El repositorio ocupa 0,7 GB e incluye dos configuraciones con checksums SHA-256, documentación de compatibilidad y la licencia Apache 2.0 heredada del modelo fuente.

Su interés practico se limita a desarrolladores que integran búsqueda de imágenes, similitud visual o clasificación zero-shot mediante embeddings SigLIP en dispositivos con acelerador Rockchip RK182X; en entornos GPU o CPU convencionales conviene usar directamente el modelo original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), patch size 14, resolución 384x384; derivado de SigLIP so400m |
| Parametros totales | No disponible en la información proporcionada (el modelo fuente se denomina so400m) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (codificador de imagen; ventana de contexto de texto no disponible) |
| Tipos de cuantizacion | w4a16 y w6a16 (configuraciones RKNN); pesos de 4 o 6 bits, activaciones de 16 bits |
| Idiomas soportados | No disponible (modelo de visión; la información no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto es una conversión cuantizada del codificador visual de google/siglip-so400m-patch14-384, un ViT con tamaño de parche 14 y resolución nativa 384x384. SigLIP propone una función de perdida sigmoidea independiente por par en lugar del softmax contrastivo de CLIP, lo que facilita el entrenamiento y la transferencia a tareas de similitud imagen-texto. En este repositorio no se incluye el text encoder, por lo que el modelo solo produce embeddings de imagen.

No se han publicado en la información disponible datos sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO. La innovación de este repositorio no reside en el entrenamiento, sino en la conversión: el paquete incluye dos configuraciones (siglip-so400m-patch14-384-384x384-w4a16-8 y w6a16-8) para 8 núcleos NPU, con manifest config.json y sumas SHA-256 para verificar la integridad de los archivos antes del despliegue. Se indica que el runtime RKNN v1.1.0 del dispositivo debe coincidir con el de compilación (comprobable con rknn-smi -v).

## Capacidades

- Extracción de características de imagen: genera embeddings visuales a partir de imágenes de entrada de 384x384.
- Similitud visual y búsqueda por imagen: los embeddings permiten comparar imágenes entre sí mediante distancia coseno o similitud escalar.
- Clasificación zero-shot solo si se dispone de embeddings de texto precalculados con el text encoder original de SigLIP (no incluido en el paquete).
- Inferencia en NPU de Rockchip: ejecución en chips RK1820 y RK1828 con 8 núcleos NPU.
- Cuantización agresiva: modos w4a16 y w6a16 para reducir el consumo de memoria y ancho de banda.
- No soporta tool calling, generación de texto, razonamiento multi-paso ni agentes: es un modelo exclusivamente vision encoder.
- Capacidades multilingües: no disponibles en este artefacto.

## Casos de uso

- Búsqueda visual inversa en dispositivos embebidos: indexar embeddings de un catálogo de imágenes y recuperar las más similares a una consulta, aprovechando la ejecución sobre NPU RK1820/RK1828 sin GPU.
- Deduplicación de imágenes en cámaras o pasarelas IoT: calcular el embedding de cada captura y descartar duplicados comparando similitud coseno por encima de un umbral, con la cuantización w4a16 para minimizar memoria.
- Clasificación zero-shot en el borde: precalcular embeddings de texto de las clases con el SigLIP original y compararlos en el dispositivo con el embedding de la imagen generado por este RKNN.
- Filtrado previo a inferencia de modelos generativos: usar los embeddings como selector de imágenes relevantes antes de invocar un modelo multimodal o de visión de mayor coste.
- Detección de similitud de producto en kioscos o terminales de tienda: comparar la imagen de una cámara con un catálogo de referencia y ofrecer coincidencias o recomendaciones.
- Verificación de integridad en pipelines de visión: comprobar que una captura coincide con una referencia registrada (control de calidad, cámaras de seguridad en dispositivos de bajo consumo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de precisión, latencia ni throughput; tampoco resultados comparativos de SigLIP so400m en tareas como ImageNet zero-shot o retrieval.

## Requisitos de hardware

- Hardware objetivo: chips Rockchip RK1820 y RK1828 con 8 núcleos NPU; no se ha diseñado para GPU convencional.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar con rknn-smi -v antes de ejecutar.
- VRAM/RAM estimada: no disponible en la información proporcionada; el repositorio completo ocupa 0,7 GB, lo que da una cota superior aproximada del espacio de disco y memoria de carga.
- Cuantización: w4a16 (menor huella) y w6a16 (mayor precisión teórica) según la división de memoria disponible en el chip.
- Despliegue: las herramientas estándar (vLLM, llama.cpp, Ollama, TGI) no aplican; se usa el SDK RKNN y copiando la configuración completa a la placa objetivo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Cuantización / formato | Licencia | Plataforma de destino |
|---|---|---|---|---|---|
| RK182X-VIT-siglip-so400m-patch14-384 (este) | No disponible (so400m) | 384x384 | w4a16 / w6a16, RKNN | Apache 2.0 | NPU Rockchip RK1820/RK1828 |
| google/siglip-so400m-patch14-384 | ~400M en la parte visual (denominación so400m) | 384x384 | FP16/BF16, safetensors | Apache 2.0 | GPU/CPU |
| google/siglip-base-patch16-384 | Denominación base (menor que so400m) | 384x384 | FP16/BF16, safetensors | Apache 2.0 | GPU/CPU |
| google/siglip-so400m-patch14-224 | ~400M en la parte visual (denominación so400m) | 224x224 | FP16/BF16, safetensors | Apache 2.0 | GPU/CPU |

La diferencia principal con los modelos de Google no es la calidad del modelo, sino el formato y el destino: este RKNN solo funciona en NPU Rockchip y únicamente como vision encoder, mientras que los originales incluyen text encoder y se ejecutan en ecosistemas estándar.

## Limitaciones y advertencias

- Solo incluye el vision encoder: no hay text encoder, por lo que no se puede calcular el embedding de texto en el dispositivo con este paquete.
- Compatibilidad estricta de hardware: únicamente RK1820 y RK1828 con RKNN Runtime v1.1.0 y el driver adecuado; versiones no coincidentes pueden fallar.
- Los archivos de una configuración deben usarse en conjunto; mezclar directorios de configuraciones distintas no está soportado.
- La cuantización w4a16 puede degradar la calidad de los embeddings frente a FP16; w6a16 es el compromiso recomendado si la memoria lo permite.
- Licencia Apache 2.0 heredada del modelo fuente, pero también aplican las licencias del RKNN Toolkit y del RKNN Runtime, que no van incluidas en el paquete.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de emparejamientos incorrectos en recuperación por imagen si los embeddings están degradados por la cuantización.
- Sesgos conocidos: no se han documentado en la información disponible; dependen del dataset de entrenamiento de SigLIP.
- Verificar las sumas SHA-256 antes de desplegar con sha256sum -c SHA256SUMS en el directorio de la configuración.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/RK182X-VIT-siglip-so400m-patch14-384
- Modelo fuente: https://huggingface.co/google/siglip-so400m-patch14-384
- Paper de SigLIP: https://arxiv.org/abs/2303.15343
- Repositorio de SigLIP en Big Vision: https://github.com/google-research/big_vision
- Documentación del runtime RKNN de Rockchip: https://github.com/airockchip/rknn-toolkit2
