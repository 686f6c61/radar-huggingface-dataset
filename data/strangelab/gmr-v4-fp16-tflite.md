# strangelab/GMR-v4-FP16-TFLite

## Resumen

GMR-v4-FP16-TFLite es una conversión a TensorFlow Lite en FP16 del modelo de regresión de mallas de cabeza Google GMR v4, publicada por Strange Lab (usuario `strangelab`). No es un modelo de lenguaje: su tarea es `image-to-3d`, concretamente predecir los parámetros de la cabeza GNM v4 a partir de una imagen o un recorte facial, que después se reconstruye como malla de 17.821 vértices. Se integra en el ecosistema Google GNM junto a GLR (detección facial) y GNM Head (reconstrucción).

La aportación principal es el tamaño: el archivo TFLite pasa de 1.873 MB en FP32 a 938 MB en FP16, una reducción del 49,89 %. El autor mide una desviación p95 de vértices de 0,0099 % (entrada por defecto) y 0,01012 % (con intrínsecos de cámara) respecto al modelo original, y latencias medianas de 300,8 ms y 309,9 ms en CPU Apple M4 con LiteRT 2.3.0.

Es relevante ahora porque permite desplegar la regresión de cabezas 3D con pesos a media precisión en entornos LiteRT/TFLite sin descargar el doble de datos, manteniendo ambas firmas de entrada del modelo original (`inference` e `inference_with_camera_to_image`). El repositorio tiene 209 descargas y ningún like en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (red de regresión de parámetros de cabeza GNM v4 convertida de Google GMR v4; no se documenta topología interna) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo image-to-3d, no de texto) |
| Tipos de cuantización | FP16 con conversión de pesos (*weight-only float casting* mediante ai-edge-quantizer 0.10.1) |
| Idiomas soportados | No disponible (no es un modelo multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite / LiteRT (`model.tflite` + `metadata.json`) |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna de GMR v4. Lo que sí se indica es que el modelo predice los parámetros de la cabeza GNM v4 (modelo paramétrico de malla facial con 17.821 vértices por malla) a partir de imagen, y que soporta dos modos de entrada: por defecto, con recortes de imagen; y con intrínsecos de cámara mediante la firma `inference_with_camera_to_image`. El modelo base es `google/gmr-v4`, del que esta publicación es una versión cuantizada.

La conversión se realizó con la receta *weight-only float casting* de `ai-edge-quantizer` 0.10.1 sobre los pesos soportados de la versión TFLite original (`v4_0/tflite/gmr_head`), conservando los metadatos originales. No se han publicado datos de entrenamiento (tokens, composición del dataset, uso de RLHF/DPO o similar), ni innovaciones de entrenamiento en esta ficha; el único procedimiento documentado es la cuantización posteriores y su validación de equivalencia numérica frente al checkpoint FP32.

## Capacidades

- Regresión de parámetros de cabeza GNM v4 desde imagen para reconstrucción de malla facial 3D (image-to-3d).
- Dos modos de inferencia: `inference` (recorte facial, entrada por defecto) e `inference_with_camera_to_image` (con intrínsecos de cámara).
- Integración con Google GNM: detección facial con GLR y reconstrucción con GNM Head, en el ejemplo de imagen de referencia.
- Salida de 17.821 vértices por malla, consistente entre FP32 y FP16 en las 32 imágenes evaluadas.
- Ejecución en CPU mediante LiteRT/TFLite (medido en Apple M4), con carga desde directorio local desde distinto del preset remoto estándar.
- No incluye generación de texto, visión-semántica, tool calling, agentes ni capacidades multilingües: es un modelo de malla de cabeza, no un LLM.

## Casos de uso

- Seguimiento y reconstrucción de cabeza para aplicaciones de avatar: el modelo predice los parámetros GNM v4 que alimentan la reconstrucción de malla de 17.821 vértices, útil para avatares en tiempo real cuando la latencia medida (~300 ms por llamada en M4, sin contar detección ni reconstrucción) es aceptable.
- Control de cabezas en motores de renderizado o videojuegos: la firma con intrinsics permite obtener la pose de cabeza coherente con la cámara, algo necesario para alinear avatares con vídeo de entrada.
- Efectos de vídeo en dispositivos con presupuesto de descarga limitado: el modelo reduce el paquete de 1.873 MB a 938 MB (49,89 %), lo que facilita distribuir la regresión junto a GLR y GNM Head en aplicaciones LiteRT/TFLite.
- Prototipado de filtros AR y prueba de concepto en CPU: se puede ejecutar sin GPU en Apple M4 con LiteRT 2.3.0 usando el ejemplo `run_gmr_on_image.py` sustituyendo únicamente la selección del modelo.
- Investigación en reconstrucción facial paramétrica: sirve como sustituto numéricamente equivalente (p95 de desviación de 0,0099 % en vértices) del checkpoint FP32 para comparaciones y experimentos con menos ancho de banda de descarga.
- Integración en pipelines de captura con cámara calibrada: si se dispone de intrinsics, se usa la firma `inference_with_camera_to_image` y se conservan las intrinsics del ejemplo oficial; en su defecto, la modalidad por defecto procesa recortes sin cámara.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Métrica | Valor |
|---|---|
| Tamaño del archivo (MB decimales) | 938,418368 |
| Reducción de tamaño frente a FP32 estándar (%) | 49,8885 |
| Deriva p95 de vértices, entrada por defecto (%) | 0,0099 |
| Deriva p95 de vértices con cámara (%) | 0,01012 |
| Latencia mediana, entrada por defecto (ms) | 300,8 |
| Latencia mediana con cámara (ms) | 309,9 |

Detalles de la evaluación declarados: 32 retratos públicos del repositorio `unitedstates/images`, 17.821 vértices por malla, GNM ejecutado en CPU Apple M4 con LiteRT 2.3.0; 64 llamadas en caliente por modelo y modo, excluyendo carga, detección facial y reconstrucción de malla. El peor p95 por imagen entre ambos modos fue 0,01251 %.

Comparativa de tamaño y latencia incluida en la model card:

| Checkpoint GMR | Archivo | Con GLR pequeño y datos de forma de cabeza | Entrada por defecto | Con intrínsecos de cámara |
|---|---:|---:|---:|---:|
| Google FP32 | 1.873 MB | 1.960 MB | 344,8 ms | 568,4 ms |
| Strange Lab FP16 | 938 MB | 1.026 MB | 300,8 ms | 309,9 ms |

No se han publicado resultados de benchmarks en la información disponible distintos de los anteriores (no hay MMLU, HumanEval ni GSM8K, puesto que no es un modelo de texto).

## Requisitos de hardware

- VRAM/RAM estimada: no disponible. El modelo se ejecuta en CPU; el autor no mide ahorro de memoria pico.
- GPU recomendadas: no disponibles. Se documenta ejecución en CPU Apple M4 con LiteRT 2.3.0.
- Cabe en GPU de consumo: no disponible. No se ha probado la velocidad en móviles ni el comportamiento en otros aceleradores.
- Opciones de despliegue: LiteRT/TFLite (probado con el paquete Google GNM Prediction y `GMRModel.from_custom_dir(..., accelerator="cpu")`). El preset remoto estándar sigue descargando el modelo original; para usar esta versión hay que elegir el directorio local.
- Latencia: mediana de 300,8 ms (entrada por defecto) y 309,9 ms (con cámara) por llamada en caliente, sin contar carga, detección facial ni reconstrucción. Throughput no disponible.
- Descarga: 938 MB para el TFLite; 1.026 MB si se añaden GLR pequeño (33,4 MB) y GNM Head (53,8 MB).

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Latencia (M4, CPU) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Google GMR v4 FP32 | TFLite | 1.873 MB (1.960 MB con GLR + Head) | 344,8 ms / 568,4 ms con cámara | Según modelo base (no especificada en esta ficha) | Hugging Face (`google/gmr-v4`) |
| GMR v4 FP16 TFLite (`strangelab`) | TFLite | 938 MB (1.026 MB con GLR + Head) | 300,8 ms / 309,9 ms con cámara | Apache-2.0 | Hugging Face (`strangelab/GMR-v4-FP16-TFLite`) |
| GLR v4 (detección facial) | No disponible | 33,4 MB (GLR pequeño, según model card) | No disponible | No disponible | Hugging Face (`google/glr-v4`) |
| GNM Head v4 (reconstrucción de malla) | No disponible | 53,8 MB | No disponible | No disponible | Hugging Face (`google/gnm-v4`) |

No se dispone de comparativa con otras librerías de regresión de cabeza 3D en la información proporcionada.

## Limitaciones y advertencias

- El autor no ha probado velocidad en móviles, seguimiento en vídeo, ahorro de memoria pico ni precisión frente a verdad de referencia; la única validación es la concordancia con el modelo FP32.
- La concordancia con el original no garantiza que ninguna de las dos versiones haya capturado correctamente la cara: mide equivalencia numérica, no exactitud real.
- La latencia varió entre ejecuciones según la model card.
- El preset remoto estándar de GNM sigue descargando el modelo original; hay que apuntar explícitamente al directorio local con `from_custom_dir`.
- Para la modalidad con cámara deben conservarse las intrinsics del ejemplo; si se omiten, se predice con la modalidad por defecto.
- Licencia Apache-2.0 en esta conversión, pero conviene revisar también el NOTICE y la licencia del modelo base `google/gmr-v4` antes de uso comercial.
- Los resultados del `model-index` están marcados como no verificados por el autor.
- No se documentan sesgos, comportamiento multilingüe ni riesgos de alucinación porque no es un modelo de lenguaje; los riesgos son de reconstrucción de malla y calibración de cámara.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/GMR-v4-FP16-TFLite
- Modelo base: https://huggingface.co/google/gmr-v4
- GLR v4: https://huggingface.co/google/glr-v4
- GNM Head v4: https://huggingface.co/google/gnm-v4
- Repositorio GNM: https://github.com/google/GNM
- Guía de predicción GNM: https://github.com/google/GNM/blob/69a73d4e70c0daacdb2af9e71cc8e52260868781/gnm/prediction/README.md
- Ejemplo de imagen: https://github.com/google/GNM/blob/69a73d4e70c0daacdb2af9e71cc8e52260868781/gnm/prediction/examples/run_gmr_on_image.py
- Dataset de retratos: https://github.com/unitedstates/images/tree/aec3e4a88af843b282c0576f420b930f6a9a46ad/congress/450x550
- NOTICE: https://huggingface.co/strangelab/GMR-v4-FP16-TFLite/blob/a73113084da57ab6265143bde704c115ad26d129/NOTICE
- LICENSE: https://huggingface.co/strangelab/GMR-v4-FP16-TFLite/blob/a73113084da57ab6265143bde704c115ad26d129/LICENSE
- Checksums: https://huggingface.co/strangelab/GMR-v4-FP16-TFLite/blob/a73113084da57ab6265143bde704c115ad26d129/checksums.sha256
