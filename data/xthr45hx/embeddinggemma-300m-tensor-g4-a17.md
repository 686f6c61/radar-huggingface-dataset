# xThr45hx/EmbeddingGemma-300M-Tensor-G4-A17

## Resumen

EmbeddingGemma-300M-Tensor-G4-A17 es una compilación AOT (ahead-of-time) del modelo de embeddings EmbeddingGemma-300M de Google, optimizada específicamente para la NPU del SoC Google Tensor G4 (EdgeTPU/Darwinn), en una versión recompilada para el firmware de Android 17. Está publicada por el usuario xThr45hx en Hugging Face y se distribuye como un único archivo TFLite de 0,4 GB orientado a tareas de extracción de características (embeddings de texto de 768 dimensiones) con una ventana de 256 tokens por pasada.

El problema que resuelve es operativo: el bytecode DGC que alimenta la NPU del Tensor G4 está ligado a una versión concreta de firmware. Las compilaciones hechas contra Android 16 fallan al cargar en Android 17 con errores del tipo "Failed to get Darwinn graph" o errores de invocación SB. Este repositorio ofrece la recompilación contra el SDK Beta oficial de Google Tensor para ese firmware, lo que permite ejecutar inferencia en NPU en dispositivos Pixel de gama alta sin obtener root.

Es relevante ahora porque permite hacer búsqueda semántica y RAG en local sobre dispositivos móviles con aceleración NPU y latencias de decenas de milisegundos, en lugar de depender de la CPU o de servicios en la nube. El autor reporta verificación en un Pixel 9 Pro XL con Android 17, con 8 de 8 frases correctas y similitud coseno de 0,9991 a 0,9994 frente al modelo original sin compilar ejecutado en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (EmbeddingGemma-300M de Google, sobre Gemma), compilado AOT para NPU Tensor G4 (Darwinn/EdgeTPU) |
| Parametros totales | 300M (denominacion del modelo base; no se detalla el conteo exacto en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens por pasada (variante seq256); se menciona una posible variante seq512 de forma futura |
| Tipos de cuantizacion | Perfil de precision mixta mxfp4 y fp32 usado por el modelo base (mix precision); la salida es un grafo TFLite compilado con 2265/2265 operaciones fusionadas en 1 partición |
| Idiomas soportados | no disponible |
| Licencia | Gemma (hereda de EmbeddingGemma; consultar la model card del modelo base) |
| Formato de pesos | TFLite (`embeddinggemma-300M_seq256_Google_Tensor_G4.tflite`), 196.993.056 bytes, marcadores DGC0 + rio_a0 + tfl3, SHA-256 `eec2daf64f07f8cc84a92080c5e2afb00fc6bdf0cb688e00638c0229620b0b4a` |

## Arquitectura y entrenamiento

El modelo es un encoder de texto EmbeddingGemma-300M de Google, con salida de embeddings de 768 dimensiones y un máximo de 256 tokens por secuencia. La compilación se ha realizado a partir del archivo `embeddinggemma-300M_seq256_mixed-precision.tflite` de `litert-community/embeddinggemma-300m`, que es la versión de precisión mixta sin compilación para dispositivo.

El proceso de compilación usa `ai-edge-litert-nightly` junto con `ai-edge-litert-sdk-google-tensor==2.1.5` y la llamada oficial `aot_compile(target=[TENSOR_G4])` sin flags adicionales, siguiendo la ruta de precisión mixta y con la importación obligatoria de `google_tensor_backend`. El resultado es un grafo completamente fusionado en una sola partición (2265 de 2265 operaciones descargadas a la NPU, sin fallback a CPU), lo que explica la latencia medida de 51 ms en el mejor caso y unos 65 ms de media para secuencias de hasta 256 tokens.

No se detalla en la información disponible la composición del dataset de entrenamiento, el número de tokens, ni si hubo etapas de RLHF o DPO: esta versión no reentrena el modelo, solo lo recompila para un firmware concreto, por lo que esos datos corresponden a la model card original de EmbeddingGemma-300M.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones para búsqueda semántica, similitud de documentos, clustering y recuperación aumentada (RAG) en local.
- Extracción de características (`feature-extraction`) con entrada tokenizada `embed_256_text_batch`, int32 `[1, 256]`, usando `<bos>`, texto, `<eos>` y relleno de ceros.
- Uso de prefijos específicos para tareas de EmbeddingGemma, como `title: none | text: ` para pasajes y `task: search result | query: ` para consultas.
- Ejecución en la NPU del Tensor G4 (Darwinn/EdgeTPU) mediante LiteRT, y también a través de los backends de ONNX Runtime, MNN y ExecuTorch incluidos en el proyecto `pixel-tensor-npu`.
- Funcionamiento sin root en los backends de runtime alternativos; con acceso root directo el archivo aún no se ejecuta.
- Capacidades multilingües: no disponible en la información proporcionada (dependen del modelo base EmbeddingGemma, no documentadas aquí).
- No es un modelo generativo: no se le debe pedir texto libre, tool calling ni razonamiento multi-paso; su salida es una matriz de embeddings.

## Casos de uso

- Búsqueda semántica en el dispositivo: indexar notas, correos o documentos del usuario y recuperar los fragmentos más relevantes mediante similitud coseno sobre embeddings de 768 dimensiones, con latencia de ~50-65 ms por chunk en el Pixel 9 Pro XL.
- RAG local en aplicaciones Android: fragmentar documentación en bloques de hasta 256 tokens, embeder con este TFLite y alimentar a un LLM local o remoto sin enviar el corpus a la nube.
- Clasificación y agrupamiento de textos en el borde: calcular embeddings de reseñas, tickets o formularios y aplicar k-means o un clasificador ligero para categorizar contenido en tiempo real.
- Detección de duplicados y near-duplicates: comparar embeddings de capturas o artículos para deduplicar contenido en una app de lectura o gestor de conocimiento.
- Búsqueda por consulta en aplicaciones de correo o agenda: embedir la consulta y las entradas del usuario con los prefijos de EmbeddingGemma para recomendaciones o filtros semánticos instantáneos.
- Enriquecimiento de pipelines de analítica offline en móvil: procesar batches de texto con el modelo en NPU para etiquetado automático y enviar solo los metadatos al servidor.
- Integración en runtimes multiplataforma: usar el archivo tal cual con los plugins de ONNX Runtime, MNN o ExecuTorch (`g4/backends`) para pipelines de inferencia sin root.
- Prototipado de búsqueda híbrida: combinar BM25 y embeddings locales en aplicaciones de documentación técnica con necesidad de baja latencia y privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta una verificación funcional y de fidelidad numérica:

| Comprobacion | Resultado |
|---|---|
| Frases evaluadas | 8 de 8 correctas |
| Similitud coseno frente al descompilado en CPU | 0,9991 a 0,9994 |
| Latencia con LiteRT de Google | ~51 ms mejor caso, ~65 ms de media (hasta 256 tokens) |
| Latencia con `libnpu_g4` sin LiteRT ni root | ~51 ms |
| Backends ONNX Runtime / MNN / ExecuTorch | 2 de 2 frases idénticas en los tres |
| Dispositivo y firmware de prueba | Pixel 9 Pro XL, build CP31.260608.007, Android 17 |

## Requisitos de hardware

- Inferencia en la NPU del Google Tensor G4 (EdgeTPU/Darwinn); es un binario ligado a ese SoC y al firmware de Android 17.
- Tamaño del archivo compilado: 0,4 GB en el repo, con salida de 196.993.056 bytes; memoria de trabajo adicional no detallada.
- No está orientado a GPU de escritorio ni a consumer GPU: no se reportan pruebas con A100, H100 o RTX 4090.
- Opciones de despliegue: LiteRT (`ai-edge-litert`), y los plugins de `g4/backends` para ONNX Runtime, MNN y ExecuTorch, además de la librería `libnpu_g4` sin LiteRT ni root.
- Latencia medida: ~51 ms en el mejor caso y ~65 ms de media para hasta 256 tokens en un Pixel 9 Pro XL; el autor advierte de que son medidas cortas en un solo teléfono y sirven solo como guía aproximada.
- Restricción de root: el archivo no se ejecuta con acceso root directo; debe pasar por el servicio de NPU de Google.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma-300M-Tensor-G4-A17 (este) | 300M | 256 tokens por pasada | TFLite compilado para Tensor G4 | Gemma | Hugging Face, 74 descargas, 1 like |
| EmbeddingGemma-300M-Tensor-G4-NPU | 300M | 256 tokens | TFLite compilado para Tensor G4 (Android 16) | Gemma | Hugging Face (repo del mismo autor) |
| litert-community/embeddinggemma-300m | 300M | no disponible | TFLite sin compilación de dispositivo (precisión mixta) | Gemma | Hugging Face |

No se dispone de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no hace razonamiento multi-paso ni soporta tool calling.
- Ventana limitada a 256 tokens por pasada: los documentos largos deben fragmentarse antes de embedirlos.
- Acoplamiento fuerte al entorno: el bytecode DGC está compilado para el firmware de Android 17 y solo se ejecuta en la NPU del Tensor G4; en otras versiones de firmware o en otros SoC no funcionará como está.
- No se ejecuta con acceso root directo; requiere el servicio de NPU de Google.
- Las mediciones de latencia y fidelidad provienen de pruebas cortas (8 frases, un único dispositivo); no constituyen un benchmark reproducible y exhaustivo.
- Idiomas soportados no documentados en esta ficha; hay que remitirse al modelo base para conocer la cobertura lingüística real.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma y a las condiciones de la model card del modelo base; hay que revisarlas antes de distribuir el modelo o sus derivados.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí de falsas recuperaciones si los embeddings se calculan con los prefijos incorrectos o con truncamientos agresivos.
- El repo base del autor (`pixel-tensor-npu`) y los backends alternativos no forman parte de la distribución del archivo TFLite; su soporte y mantenimiento dependen de ese proyecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xThr45hx/EmbeddingGemma-300M-Tensor-G4-A17
- Modelo base (LiteRT community): https://huggingface.co/litert-community/embeddinggemma-300m
- Recompilación para Android 16: https://huggingface.co/xThr45hx/EmbeddingGemma-300M-Tensor-G4-NPU
- Archivos fuente del repositorio: https://huggingface.co/xThr45hx/EmbeddingGemma-300M-Tensor-G4-A17/tree/main/source
- Proyecto pixel-tensor-npu: https://github.com/xThr45hx-npu/pixel-tensor-npu/tree/main/g4
- Backends para ONNX Runtime, MNN y ExecuTorch: https://github.com/xThr45hx-npu/pixel-tensor-npu/tree/main/g4/backends
