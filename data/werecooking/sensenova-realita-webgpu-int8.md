# WeReCooking/SenseNova-Realita-WebGPU-INT8

## Resumen

SenseNova-Realita-WebGPU-INT8 es una conversión independiente del modelo SenseNova-Realita V1.0 realizada por el usuario WeReCooking, empaquetada en formato INT8 y ONNX para su ejecución en navegador mediante WebGPU. El modelo original, desarrollado por SenseNova, es un sistema de image-to-video orientado a la animación de retratos (avatares) a partir de una imagen fija y estímulos de voz o movimiento libre. Esta versión cuantizada reduce el peso de los componentes principales (transformer DiT, decodificador de vídeo y codificador de texto Qwen3-VL) para que un runtime WebGPU pueda cargarlos y ejecutarlos localmente en el navegador.

El paquete está pensado como un conjunto de artefactos para una aplicación concreta (el Space Vidu-S3-SenseNova-Realita-webgpu) y no como una distribución autónoma del modelo. Incluye 120 artefactos que suman 33,36 GB en unidades decimales (34,65 GB incluyendo el modelo de diálogo Qwen3.5-2B-GGUF y el tokenizador visual original). La arquitectura base combina un transformer de difusión para vídeo, un codificador de texto multimodal Qwen3-VL (50 primeras capas), un codificador de retrato dinámico (flex.onnx), un codificador de audio y un decodificador de vídeo rápido de 8 capas (FastH3).

Su relevancia radica en demostrar que un modelo generativo de vídeo de gran tamaño puede ejecutarse localmente en el navegador con cuantización INT8 y WebGPU, sin depender de servidores externos, aunque con las limitaciones de memoria y latencia propias de esta aproximación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) para vídeo + codificador de texto Qwen3-VL + decodificador FastH3 de 8 capas + codificadores ONNX de retrato y audio |
| Parámetros totales | No disponible (repo de 36,8 GB; 120 artefactos suman 33,36 GB decimales) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 por fila con signo (matrices grandes del transformer y visual encoder), Q4_0 (attention) y Q3_K (feed-forward) en el text encoder, FP16/FP32 en parámetros auxiliares |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license-agreement (etiquetada como "other") |
| Formato de pesos | ONNX, binarios propios `.h3`/`.bin`/`.qwen`/`.f32`, headers JSON con offsets y longitudes, SHA256SUMS |

## Arquitectura y entrenamiento

El componente principal es un transformer de difusión (DiT) con 50 capas (`dit0.h3` a `dit49.h3`) más dos capas de refinamiento (`refine*.h3`), cuantizadas a INT8 por fila de salida a partir del transformer BF16 original. Las matrices se ordenan en layout K/4, N, 4 y las filas de query, key y value se intercalan por cabeza. Los parámetros de normalización, muestreo y modulación permanecen en coma flotante, y las tablas de modulación usan timesteps precalculados (`context.h3`, `intent.h3`, `stream2.h3`).

El condicionamiento textual se realiza con las primeras 50 capas de la rama de texto de Qwen3-VL-32B (`text*.qwen`), con atención en Q4_0 y feed-forward en Q3_K, más `embedding.qwen` como vocabulario de entrada. El codificador visual (`visual-int8.bin`) contiene 27 bloques del encoder visual de Qwen3-VL con 590.376.960 elementos lineales cuantizados simétricamente por fila a INT8. El retrato se codifica independientemente en el navegador mediante `flex.onnx` (encoder dinámico por tiles de hasta 256×256 píxeles, presupuesto total de 1.048.576 píxeles), y el audio con `drive-int8.onnx` (68.000 muestras mono a 32 kHz que producen 85 filas latentes). El decodificador de vídeo es un FastH3 de 8 capas (`fast.h3`, `fast0.h3` a `fast7.h3`), además de `sound-window-int8.onnx` para decodificación de audio a 32 kHz y `nano-226k.bin` (NanoVSR 226K en FP16) para agrandamiento temporal recurrente 2×.

No se proporcionan datos sobre el entrenamiento original: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO. Tampoco se detalla la innovación técnica del modelo base más allá de la propia conversión a WebGPU. El pipeline de generación emplea un muestreo en dos pasos (primera predicción a resolución reducida según aspecto, segunda a resolución mayor) y agrandamiento recurrente 2× hasta la resolución de visualización.

## Capacidades

- Generación de vídeo image-to-video a partir de un retrato fijo y estímulos de voz o movimiento libre.
- Animación de avatares con sincronización labial condicionada por audio (ruta "Realita · Sound").
- Codificación independiente del retrato de referencia (encoder dinámico por tiles).
- Condicionamiento multimodal mediante codificador de texto Qwen3-VL y encoder visual de 27 bloques.
- Generación de latentes de audio directamente junto al vídeo (ruta Sound) o mediante encoder de audio (`drive-int8.onnx`) con voces nombradas.
- Resolución nativa según relación de aspecto (por ejemplo, 768×1344 para la imagen de referencia de snowboard), con primera predicción a 352×608 y segunda a 512×896, y agrandamiento temporal 2× hasta 1024×1792.
- Ejecución en navegador con WebGPU y carga de pesos reutilizable entre llamadas en la misma pestaña.
- Modelo de diálogo separado (Qwen3.5-2B-GGUF) para planificar cada turno conversacional.
- Reconocimiento de voz y síntesis opcional descargados aparte.

## Casos de uso

- Avatares conversacionales en navegador: animar un retrato fijo a partir de la voz del usuario o de voces nombradas, con sincronización labial generada por la ruta de audio y sin envío de datos a servidores externos.
- Demos interactivas de vídeo generativo en web: aprovechar la carga WebGPU y la reutilización de pesos entre peticiones para ofrecer una experiencia de generación local con latencia controlada.
- Prototipado de asistentes con presencia visual: integrar el modelo de diálogo Qwen3.5-2B-GGUF junto con la generación de avatar para construir un asistente que responde hablando con una cara animada.
- Investigación en generación de vídeo cuantizada: estudiar el efecto de la cuantización INT8 por fila y Q4_0/Q3_K en la calidad de vídeo generado frente al modelo BF16 original.
- Evaluación de pipelines de difusión en dos pasos con agrandamiento temporal: probar la combinación de predicciones a baja y alta resolución con NanoVSR 226K para obtener vídeo a resolución de visualización.
- Benchmarking de decodificadores FastH3: usar los archivos `fast*.h3` (8 capas) frente al decodificador opcional de 36 capas para medir calidad frente a coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las mediciones del Space (tamaños nativos, latencia y resultados de tests) para datos empíricos, pero no se incluyen tablas numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El paquete total de artefactos cargados por la aplicación suma 33,36 GB decimales (34,65 GB incluyendo modelo de diálogo y tokenizador visual). La cuantización INT8 del transformer y Q4_0/Q3_K del text encoder reduce el peso respecto a BF16, pero no se publica un desglose por componente.
- GPU recomendadas: no disponible. El modelo está diseñado para ejecutarse mediante WebGPU en el navegador, por lo que depende de la GPU del cliente y del soporte WebGPU del navegador.
- ¿Cabe en GPU de consumo? No se especifica. Dado el tamaño del paquete (más de 33 GB), encaja más en GPUs con 32 GB o más de VRAM o requiere gestión explícita de memoria por tiles y artefactos, pero no hay confirmación en la información disponible.
- Opciones de despliegue: runtime WebGPU del Space `Vidu-S3-SenseNova-Realita-webgpu`; los componentes ONNX (`flex.onnx`, `drive-int8.onnx`, `sound-window-int8.onnx`, `sound-int8.onnx`) pueden cargarse con cualquier runtime ONNX compatible. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; se enlaza a las mediciones del Space.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|
| SenseNova-Realita-WebGPU-INT8 | Image-to-video (avatar), cuantizado INT8/WebGPU | INT8, Q4_0, Q3_K, FP16/FP32 | minimax-h3-community-license-agreement | Hugging Face, 0 descargas |
| SenseNova-Realita-V1.0 (base) | Image-to-video (avatar), BF16 | BF16 (original) | no disponible | Hugging Face (sensenova/SenseNova-Realita-V1.0) |
| Qwen3.5-2B-GGUF | LLM de diálogo incluido en el pack | GGUF | no disponible | Hugging Face (unsloth/Qwen3.5-2B-GGUF) |

No se dispone de tablas comparativas de rendimiento ni de parámetros de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- La licencia `minimax-h3-community-license-agreement` es "other" y debe revisarse antes de cualquier uso comercial; no se detalla su alcance en la información disponible.
- No se especifican idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La propia model card advierte de que el audio generado por la ruta Sound puede improvisar, omitir o repetir palabras.
- El navegador no localiza ni retoca rostros individuales; el resultado depende de la resolución de la imagen de entrada y del presupuesto de píxeles del encoder de retrato (1.048.576 píxeles).
- La ventana de contexto y la arquitectura del modelo base no se documentan en la información proporcionada, lo que limita la evaluación rigurosa del condicionamiento.
- Es una conversión independiente, no oficial, del modelo SenseNova; los artefactos deben verificarse con `SHA256SUMS` y la compatibilidad está atada al runtime del Space.
- El paquete incluye archivos de compatibilidad obsoletos (`vidu-scene.h3`, `native-scene.h3`, `portrait.onnx`, `sound-int8.onnx`, `nanovsr-644k.onnx`) que no se cargan, pero incrementan el tamaño del repositorio.
- La descarga de reconocimiento de voz, scripts de runtime y síntesis opcional se realiza por separado, lo que complica la reproducibilidad completa fuera del Space.

## Enlaces

- Hugging Face: https://huggingface.co/WeReCooking/SenseNova-Realita-WebGPU-INT8
- Modelo base: https://huggingface.co/sensenova/SenseNova-Realita-V1.0
- Space de referencia: https://huggingface.co/spaces/WeReCooking/Vidu-S3-SenseNova-Realita-webgpu
- Mediciones del Space: https://huggingface.co/spaces/WeReCooking/Vidu-S3-SenseNova-Realita-webgpu/blob/main/README.md
- Modelo de diálogo: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Decodificador FastH3: https://huggingface.co/locraftapp/h3-realtime/tree/64c03c22a68cc1ed24b68ca78fbe816a08ae789d/vae/fast-8L
- Pesos NanoVSR 226K: https://github.com/filippawlicki/nanovsr/releases/download/v1.0/nanovsr_226k.pth
- Repositorio NanoVSR: https://github.com/filippawlicki/nanovsr
