# Remidesbois/LightonOCR-2-1b-poneglyph-bbox

## Resumen

Poneglyph · LightOnOCR-2 1B es un ajuste fino (fine-tune) del modelo vision-language `lightonai/LightOnOCR-2-1B-bbox-base` especializado en OCR de paginas completas de manga en frances, con deteccion simultanea de zonas de texto y sus cajas delimitadoras (bounding boxes). Lo desarrolla el usuario Remidesbois y esta pensado para digitalizar mangas en frances leyendo una pagina entera en una sola pasada: recibe unicamente la imagen y devuelve, linea a linea, el texto exacto junto a su bbox normalizada en `[0,1000]`, respetando el orden de lectura japones.

El modelo tiene 1.005.647.872 parametros (~1B), pesa 10,1 GB en el repositorio del Hub y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia practica radica en que sustituye pipelines clasicos de deteccion + reconocimiento por un unico modelo generativo end-to-end, con resultados medidos sobre un conjunto de test retenido de 221 paginas y 1.920 zonas anotadas: 79,62 % F1 a IoU 0,5, 4,48 % CER ponderado por caracteres y 90,63 % de coincidencia exacta de texto en bocadillos, a 6,18 s por pagina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (`LightOnOcrForConditionalGeneration`), variante bbox de LightOnOCR-2 |
| Parametros totales | 1.005.647.872 (~1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el entrenamiento uso BF16 + TF32) |
| Idiomas soportados | frances (`fr`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | `lightonai/LightOnOCR-2-1B-bbox-base` |
| Pipeline | image-text-to-text |
| Resolucion de entrada | borde mas largo de 1.500 px, manteniendo relacion de aspecto |
| Formato de salida | `Texto exacto [x1,y1,x2,y2]` por linea, coordenadas enteras en `[0,1000]` |
| Tamano del repositorio | 10,1 GB |
| Descargas / likes | 36 / 1 |

## Arquitectura y entrenamiento

El modelo es un vision-language transformer de ~1B parametros en la variante bbox de LightOnOCR-2. El condicionamiento es exclusivamente visual: no hay prompt textual de usuario; la imagen se procesa con un borde mas largo de 1.500 px y el modelo genera directamente las zonas de texto con su transcripcion y bbox. Se aplico un ajuste fino con adaptadores rsLoRA (`r=128`, `alpha=256`, dropout 0) sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` tanto en la torre de vision como en el modelo de lenguaje, entrenando ademas de forma completa el puente `vision_projection` (159.384.576 parametros entrenables, ~13,68 % del total). Los adaptadores LoRA se fusionaron en los pesos finales publicados.

El entrenamiento se realizo en local sobre una NVIDIA GeForce RTX 5090 de 32 GB: 3 epocas, 291 pasos de optimizador, learning rate `1e-5` con scheduler coseno y 15 pasos de warmup, optimizador fused AdamW con weight decay `0.01`, precision BF16 + TF32, batch fisico 1 con acumulacion de gradientes 8 (batch efectivo 8) y gradient checkpointing desactivado. El pico de VRAM durante la calibracion fue de 26,68 GiB. El dataset Poneglyph de paginas completas de manga en frances, validado por humanos, se dividio por pagina: 775 paginas de entrenamiento (6.962 zonas), 111 de validacion (1.008 zonas) y 221 de test (1.920 zonas), para un total de 1.107 paginas y 9.890 zonas anotadas.

## Capacidades

- OCR de pagina completa de manga en frances en una sola pasada, sin recortes previos de bocadillos.
- Deteccion de zonas de texto con bounding boxes normalizadas en `[0,1000]` en el marco de referencia de la imagen.
- Salida estructurada linea a linea con formato `Texto exacto [x1,y1,x2,y2]`, sin JSON, Markdown, prefijos ni comentarios.
- Preservacion del orden de lectura japones del manga.
- Procesamiento de imagenes con relacion de aspecto variable, redimensionadas a 1.500 px de borde mas largo.
- Condicionamiento solo por imagen: no requiere prompt textual.
- Generacion conversacional declarada en los tags del modelo (`conversational`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos del frances.

## Casos de uso

- Digitalizacion de bibliotecas de manga en frances: el modelo procesa cada pagina completa en una pasada y devuelve texto y bboxes, lo que permite construir un pipeline de escaneo a texto estructurado sin un detector de bocadillos independiente.
- Traduccion automatica asistida de manga: las bboxes normalizadas permiten superponer el texto traducido sobre la imagen original respetando la posicion de cada bocadillo y el orden de lectura japones.
- Creacion de corpus de investigacion en OCR: con 90,63 % de coincidencia exacta de texto en bocadillos y 1,15 % de CER ponderado en texto de bocadillo, es adecuado para generar transcripciones de referencia con anotacion de zonas.
- Indexacion y busqueda de contenido en mangas: las transcripciones por zona permiten indexar dialogos y narracion para busqueda full-text sobre la obra digitalizada.
- Control de calidad editorial: la comparacion de bboxes y texto generados frente a ediciones existentes permite detectar omisiones o erratas en digitalizaciones previas.
- Extraccion de dialogos para analisis narrativo: al separar el texto por zona y mantener el orden de lectura, se pueden reconstruir secuencias de dialogo por personaje o escena para estudios literarios o de personajes.
- Prototipado en local: con ~1B parametros y pesos safetensors, se puede desplegar en una GPU de consumo para experimentos de OCR de manga sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados sobre el split de test retenido completo (221 paginas, 1.920 zonas anotadas; el modelo genero 1.903 zonas, 99,11 % del recuento de referencia):

| Metrica | Resultado |
|---|---|
| Puntuacion combinada corregida | 0,8257 |
| Page CER, macro | 5,61 % |
| Page CER, ponderado por caracteres | 4,48 % |
| Global mean IoU | 65,00 % |
| F1 @ IoU 0,3 (micro) | 91,29 % |
| F1 @ IoU 0,5 (micro) | 79,62 % |
| Precision @ IoU 0,5 (micro) | 79,98 % |
| Recall @ IoU 0,5 (micro) | 79,27 % |
| F1 @ IoU 0,75 (micro) | 41,75 % |
| F1 @ IoU 0,9 (micro) | 4,71 % |
| Coincidencia exacta de texto en bocadillo | 90,63 % |
| Bubble-text CER, ponderado por caracteres | 1,15 % |
| Tiempo medio de generacion | 6,18 s/pagina |

La puntuacion combinada corregida se define como `0,4 * (1 - Page_CER_macro) + 0,3 * F1@0.5_micro + 0,2 * Global_Mean_IoU + 0,1 * Recall@0.5_micro = 0,8257147803`. El repositorio incluye tambien un artefacto de comparacion anterior (`test/output/metrics_comparison.json`) frente a una linea base etiquetada como `gemma`, pero corresponde a un conjunto de evaluacion distinto y no se dispone de sus cifras completas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, el entrenamiento con LoRA y gradient checkpointing desactivado alcanzo 26,68 GiB de pico en una RTX 5090 de 32 GB con batch fisico 1.
- GPU recomendadas: NVIDIA GeForce RTX 5090 (32 GB) es la GPU usada en el entrenamiento; para inferencia en BF16 de un modelo de ~1B se espera que quepa en GPUs de consumo de gama alta, aunque no se publican cifras de VRAM de inferencia.
- Cabe en GPU de consumo: si, previsiblemente en GPUs de 16-24 GB en BF16 y en GPUs de 8-12 GB con cuantizacion, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: transformers (libreria declarada); el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,18 s por pagina en el entorno de evaluacion del autor; no se especifica la GPU usada para esa medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poneglyph · LightOnOCR-2 1B bbox (este modelo) | ~1B | no disponible | OCR pagina completa manga frances con bboxes | apache-2.0 | Hugging Face |
| Poneglyph LightOnOCR-2 1B bubble-fr | no disponible | no disponible | OCR por recorte de bocadillo en frances | no disponible | Hugging Face (`Remidesbois/poneglyph-lightonocr2-1b-bubble-fr`) |
| Poneglyph LightOnOCR-3 page-fr | no disponible | no disponible | OCR de pagina completa con LightOnOCR-3 | no disponible | Hugging Face (`Remidesbois/poneglyph-lightonocr3-page-fr`) |
| LightOnOCR-2-1B-bbox-base | ~1B | no disponible | Modelo base vision-language con bboxes | no disponible | Hugging Face (`lightonai/LightOnOCR-2-1B-bbox-base`) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Entrenado exclusivamente en frances: no hay evidencia de soporte para otros idiomas, incluido el espanol.
- Dominio muy especifico (manga en frances, paginas completas): el rendimiento fuera de ese dominio (documentos, comics de otro estilo, texto impreso general) no esta evaluado.
- Riesgo de alucinacion en la transcripcion: el modelo es generativo y puede producir texto plausible no presente en la imagen; el CER de pagina macro (5,61 %) y el F1 a IoU 0,75 (41,75 %) indican que la localizacion precisa de bboxes y la fidelidad del texto no son perfectas.
- El F1 a IoU 0,9 es de solo 4,71 %, lo que refleja baja precision en la delimitacion fina de cajas.
- El modelo no devuelve JSON ni Markdown por diseno; cualquier integracion debe parsear el formato `Texto exacto [x1,y1,x2,y2]` linea a linea.
- No hay prompt textual: no se puede guiar la salida con instrucciones en lenguaje natural.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales que conviene verificar antes de produccion.
- El modelo tiene un uso muy reducido en el Hub (36 descargas, 1 like) y un unico autor, por lo que no cuenta con validacion externa amplia.
- No se documentan longitudes de contexto ni opciones de cuantizacion, lo que limita la planificacion de despliegue en entornos con restricciones de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/Remidesbois/LightonOCR-2-1b-poneglyph-bbox
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-2-1B-bbox-base
- Modelo relacionado (bubble-crop OCR): https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-bubble-fr
- Modelo relacionado (LightOnOCR-3 full-page): https://huggingface.co/Remidesbois/poneglyph-lightonocr3-page-fr
- Benchmark (predicciones crudas): https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-page-fr/blob/main/benchmark_lighton_bbox.json
- Benchmark (metricas corregidas): https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-page-fr/blob/main/benchmark_lighton_bbox_corrected.json
- Comparacion con linea base `gemma`: https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-page-fr/blob/main/test/output/metrics_comparison.json
- Paper referenciado en los tags: arXiv:2601.14251 (no se dispone de URL directa en la informacion proporcionada)
