# Remidesbois/poneglyph-lightonocr2-1b-page-fr

## Resumen

Poneglyph · LightOnOCR-2 1B — French full-page manga OCR with bounding boxes es un modelo de vision-lenguaje especializado en OCR de paginas completas de manga en frances. Lo desarrolla Remidesbois como fine-tuning del modelo base `lightonai/LightOnOCR-2-1B-bbox-base`, y resuelve un problema concreto: leer una pagina entera de manga en una sola pasada, devolviendo cada zona de texto con su transcripcion y su caja delimitadora normalizada.

El modelo recibe unicamente una imagen (sin prompt textual) y genera una linea por zona de texto con el formato `texto exacto [x1,y1,x2,y2]`, con coordenadas enteras normalizadas al rango `[0,1000]`. Esta entrenado para preservar el orden de lectura del manga japones y para no devolver JSON, Markdown ni comentarios adicionales.

Con 1.005.647.872 parametros (aproximadamente 1B) y licencia Apache 2.0, es relevante para digitalizacion y traduccion de manga francesa, ya que combina deteccion de zonas y transcripcion en un solo paso, lo que simplifica pipelines que tradicionalmente requieren un detector de burbujas seguido de un OCR independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (`LightOnOcrForConditionalGeneration`) |
| Parametros totales | 1.005.647.872 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un VLM de la familia LightOnOCR-2 en su variante con cajas delimitadoras. La condicion de entrada es exclusivamente visual: no hay prompt de usuario textual. Las imagenes se procesan con un lado mayor de 1.500 px respetando la relacion de aspecto, y las cajas se normalizan a `[0,1000]`. El fine-tuning se realizo con adaptadores rsLoRA (`r=128`, `alpha=256`, dropout 0) sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` tanto en la torre de vision como en la del lenguaje, ademas del bridge `vision_projection` entrenado por completo. Los adaptadores se fusionaron en los pesos finales publicados, sumando 159.384.576 parametros entrenables (aproximadamente el 13,68 % del total).

El entrenamiento se ejecuto localmente en una NVIDIA GeForce RTX 5090 de 32 GB durante 3 epocas y 291 pasos de optimizador, con learning rate `1e-5`, scheduler coseno, 15 pasos de warmup, AdamW fusionado, weight decay `0.01`, precision BF16 + TF32, batch fisico 1 y acumulacion de gradientes de 8 (batch efectivo 8), sin gradient checkpointing. El pico de VRAM durante la calibracion fue de 26,68 GiB. El dataset son paginas completas de manga Poneglyph validadas por humanos, divididas por pagina: 775 de entrenamiento (6.962 zonas), 111 de validacion (1.008 zonas) y 221 de test (1.920 zonas), con un total de 1.107 paginas y 9.890 zonas anotadas.

## Capacidades

- OCR de pagina completa de manga en frances en una sola pasada, generando texto y caja delimitadora por zona.
- Deteccion de zonas de texto con coordenadas normalizadas a `[0,1000]` en el marco de referencia de la imagen.
- Preservacion del orden de lectura del manga japones.
- Salida en formato estricto `texto [x1,y1,x2,y2]`, sin JSON, Markdown ni prefijos.
- Procesamiento de imagenes con lado mayor de 1.500 px y relacion de aspecto preservada.
- Condicionamiento solo por imagen, sin necesidad de prompt textual.
- Capacidad conversacional segun los tags del repositorio (pipeline `image-text-to-text`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al frances en la practica.
- Capacidades especiales (vision, audio, thinking mode): vision integrada; audio y thinking mode no disponibles.

## Casos de uso

- Digitalizacion de manga frances: el modelo procesa una pagina completa en una pasada y devuelve cada zona con su transcripcion y coordenadas, lo que permite reconstruir el texto por burbuja sin un detector previo separado.
- Traduccion asistida de manga: al obtener texto y cajas alineadas, se puede superponer la traduccion sobre la imagen original respetando la posicion de cada burbuja.
- Creacion de corpus de OCR anotados: las salidas con cajas permiten generar datasets de entrenamiento para otros modelos de OCR o de deteccion de burbujas en frances.
- Indexacion y busqueda de contenido: transcribir paginas completas para indexar tomos y permitir busqueda textual sobre el contenido de la obra.
- Control de calidad editorial: comparar la transcripcion automatica con el texto original para detectar erratas o zonas mal digitalizadas en un flujo de prepublicacion.
- Accesibilidad: generar transcripciones de paginas de manga para lectores con discapacidad visual, manteniendo el orden de lectura correcto.
- Pipelines de bajo coste: con 1B de parametros y 6,18 s por pagina, es viable ejecutarlo en una sola GPU consumer para lotes moderados de digitalizacion.

## Benchmarks y rendimiento

Resultados en el split de test retenido (221 paginas, 1.920 zonas; el modelo genero 1.903 zonas, el 99,11 % del recuento de referencia):

| Metrica | Resultado |
|---|---:|
| Puntuacion combinada corregida | 0,8257 |
| Page CER, macro | 5,61 % |
| Page CER, ponderado por caracteres | 4,48 % |
| IoU medio global | 65,00 % |
| F1 @ IoU 0,3, micro | 91,29 % |
| F1 @ IoU 0,5, micro | 79,62 % |
| Precision @ IoU 0,5, micro | 79,98 % |
| Recall @ IoU 0,5, micro | 79,27 % |
| F1 @ IoU 0,75, micro | 41,75 % |
| F1 @ IoU 0,9, micro | 4,71 % |
| Texto exacto de burbuja | 90,63 % |
| CER de texto de burbuja, ponderado por caracteres | 1,15 % |
| Tiempo medio de generacion | 6,18 s/pagina |

La puntuacion combinada corregida se calcula como `0,4 * (1 - Page_CER_macro) + 0,3 * F1@0,5_micro + 0,2 * Global_Mean_IoU + 0,1 * Recall@0,5_micro`. El repositorio incluye tambien un artefacto de comparacion previo contra una linea base etiquetada `gemma`, evaluada sobre un conjunto distinto, por lo que no es directamente comparable con la tabla anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el entrenamiento con LoRA alcanzo un pico de 26,68 GiB en BF16. Para inferencia en BF16 con 1B de parametros se puede estimar en torno a 2-4 GB de pesos mas el coste de las activaciones de vision, aunque la cifra exacta no esta publicada.
- GPU recomendadas: NVIDIA RTX 5090 (usada para el entrenamiento), A100 y H100 para despliegues de mayor volumen.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas en cuantizacion de 8 bits o inferior; no hay datos oficiales de cuantizacion publicados.
- Opciones de despliegue: transformers (libreria declarada), con posibilidad de vLLM, TGI o llama.cpp si se generan pesos compatibles; no se confirma soporte explicito de GGUF ni Ollama.
- Latencia y throughput: 6,18 s por pagina medidos en el entorno de evaluacion del autor; el throughput agregado no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poneglyph LightOnOCR-2 1B page-fr | 1,0B | no disponible | OCR pagina completa de manga francesa con cajas | Apache 2.0 | Hugging Face |
| Remidesbois/poneglyph-lightonocr2-1b-bubble-fr | no disponible | no disponible | OCR de recortes de burbuja en frances | no disponible | Hugging Face |
| Remidesbois/poneglyph-lightonocr3-page-fr | no disponible | no disponible | OCR de pagina completa basado en LightOnOCR-3 | no disponible | Hugging Face |
| lightonai/LightOnOCR-2-1B-bbox-base | no disponible | no disponible | Modelo base de OCR con cajas | no disponible | Hugging Face |

Los dos primeros son variantes del mismo autor y familia; el modelo base es el punto de partida del fine-tuning. No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente para frances y manga: el rendimiento en otros idiomas o en documentos no manga no esta validado.
- El F1 cae drasticamente con umbrales estrictos de IoU (41,75 % a IoU 0,75 y 4,71 % a IoU 0,9), lo que indica cajas poco precisas en terminos absolutos aunque suficientes para umbrales laxos.
- El IoU medio global es del 65,00 %, con zonas no detectadas que contribuyen con IoU 0; la localizacion exacta de burbujas pequenas puede fallar.
- Riesgo de alucinacion en zonas con texto poco legible o artefactos de escaneo; el CER de texto de burbuja del 1,15 % se midio sobre el conjunto de test del autor y puede degradarse en dominios distintos.
- El modelo no acepta prompt textual: no se puede guiar con instrucciones ni corregir el formato de salida en tiempo de inferencia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales que conviene revisar antes de un despliegue en produccion.
- El conjunto de evaluacion es reducido (221 paginas) y procede de una unica fuente (Poneglyph), por lo que la generalizacion a otros estilos de dibujo o editoriales no esta demostrada.
- No hay informacion publicada sobre cuantizaciones oficiales ni sobre el comportamiento en precisiones reducidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-page-fr
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-2-1B-bbox-base
- Variante de burbujas: https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-bubble-fr
- Variante LightOnOCR-3 de pagina completa: https://huggingface.co/Remidesbois/poneglyph-lightonocr3-page-fr
- Benchmark completo: https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-page-fr/blob/main/benchmark_lighton_bbox.json
- Benchmark corregido: https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-page-fr/blob/main/benchmark_lighton_bbox_corrected.json
- Comparacion con linea base: https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-page-fr/blob/main/test/output/metrics_comparison.json
- Metricas de la linea base: https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-page-fr/blob/main/metrics_gemma.json
- Paper de referencia: arxiv:2601.14251
