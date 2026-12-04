# tinylens/tiny-manga-ocr-small

## Resumen

tiny-manga-ocr-small es un modelo de reconocimiento óptico de caracteres (OCR) especializado en bocadillos y bloques de texto de manga japonés, desarrollado por tinylens. Con 7,4 millones de parámetros, es una alternativa ligera a kha-white/manga-ocr-base (111 millones de parámetros, 424 MB), pensada para ejecutarse incluso en un navegador web sin subir imágenes a ningún servidor. El modelo recibe un recorte de un solo bloque de texto (vertical u horizontal) y devuelve la cadena de caracteres correspondiente.

La arquitectura combina un codificador de imagen ConvNeXt-atto (timm `convnext_atto.d2_in1k`, Apache-2.0) con un decodificador Transformer de 4 capas y anchura 256, sobre entradas de 224x224 en escala de grises. Se distribuye en formato ONNX (fp32 e int8) y safetensors, con licencia Apache-2.0, lo que facilita su integración en aplicaciones comerciales y en el navegador.

Su relevancia actual radica en la relación entre precisión y tamaño: con un 3,66 % de CER en el conjunto de evaluación Manga109-s, se sitúa a la par de manga-ocr-base (3,61 %) con una huella de 11 MB en int8, lo que lo hace viable para OCR local en dispositivos de bajos recursos y para pipelines de traducción de manga en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-atto (codificador de imagen) + Transformer decoder de 4 capas (anchura 256) |
| Parametros totales | 7.387.832 (7,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia de salida de hasta 62 caracteres) |
| Tipos de cuantizacion | int8 (ONNX quantized) y fp32 (ONNX); pesos safetensors en fp32 |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder/decoder, fp32 e int8), safetensors, vocab.json, preprocess.json |
| Entrada | imagen 224x224 en escala de grises (3 canales replicados), normalizada a [-1, 1] |
| Vocabulario | 6.144 caracteres (tokenizer de manga-ocr-base) |
| Dataset de entrenamiento | Manga109-s (72 títulos) + datos sintéticos de CC-100 |
| Metrica principal | CER (character error rate) |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder: un ConvNeXt-atto preentrenado en ImageNet procesa la imagen de entrada de 224x224 en escala de grises y produce una representación (memory) que un decodificador Transformer de 4 capas y anchura 256 consume de forma autorregresiva. La decodificación es greedy, carácter a carácter, con un máximo de 62 caracteres y tokens especiales BOS/EOS. La capa de salida comparte pesos con el embedding de tokens (weight tying), lo que exige cargar los pesos PyTorch con `strict=False`.

El entrenamiento se realizó en dos etapas. La primera (90.000 pasos de 64 imágenes) usó exclusivamente texto sintético: fragmentos japoneses de CC-100 renderizados con 25 fuentes SIL Open Font License, en disposición vertical y horizontal, de 1 a 3 líneas, con fondos de tramado, degradados y líneas de velocidad, contornos, desenfoque, ruido y reducción de escala. La segunda etapa (40.000 pasos de 64 imágenes, AdamW con lr 0,0003 y schedule coseno) mezcló al 50 % datos sintéticos con recortes reales de los 72 títulos de entrenamiento de Manga109-s (103.377 cajas de texto). El checkpoint se seleccionó sobre 5 títulos adicionales reservados. Todo el entrenamiento se ejecutó en una única RTX 5070 Ti.

## Capacidades

- Reconocimiento de texto japonés en recortes de bocadillos y bloques de texto de manga, tanto en disposición vertical como horizontal.
- Salida carácter a carácter con vocabulario de 6.144 símbolos, incluyendo kanji, kana y signos de puntuación propios del manga.
- Ejecución en navegador mediante ONNX Runtime Web (11 MB en int8), sin envío de datos a servidores.
- Inferencia en CPU muy rápida: 26 ms por recorte con 4 hilos en int8.
- Integración con detectores de texto externos (por ejemplo, ogkalu/comic-text-and-bubble-detector) para localizar primero las cajas de texto.
- No soporta tool calling, function calling, agentes, visión general, audio ni modo de razonamiento; es un OCR puro de un solo bloque.

## Casos de uso

- Traducción de manga en el navegador: el modelo lee cada bocadillo en local y el texto se pasa a un traductor; su tamaño int8 de 11 MB permite ejecutarlo en el cliente sin subir páginas a un servidor.
- Digitalización de archivos de manga para bibliotecas: procesamiento por lotes de escaneos con un detector de texto previo y este OCR para extraer el texto de cada caja, con 26 ms por recorte en CPU.
- Aplicaciones móviles de lectura asistida: integración en apps Android/iOS mediante ONNX Runtime para superponer traducciones sobre el manga original en tiempo real.
- Extracción de diálogos para análisis lingüístico: generación de corpus de japonés coloquial a partir de Manga109-s y otros títulos con licencia para investigación.
- Subtitulado y doblaje de anime basado en manga: lectura de bocadillos para producir guiones de referencia y sincronizar con el audio.
- Herramientas de accesibilidad: conversión de texto de manga a voz para lectores con discapacidad visual, ejecutándose en el dispositivo sin conexión.
- Preprocesamiento en pipelines de OCR a gran escala: primera pasada rápida y ligera para descartar cajas vacías o ruidosas antes de un modelo mayor.

## Benchmarks y rendimiento

Evaluación sobre Manga109-s con 13.722 recortes de 10 títulos nunca vistos en entrenamiento ni selección (margen de 10 px por caja). CER tras normalización NFKC y eliminación de espacios, con variantes de convención tipográfica unificadas; la CER estricta no las unifica.

| Modelo | Params | Tamano (MB) | Licencia | CER % | Exact match % | CER estricta % | CPU, 4 hilos, por recorte |
|---|---|---|---|---|---|---|---|
| tiny-manga-ocr-small (este modelo) | 7,4 M | 11 (int8) / 29 (fp32) | Apache-2.0 | 3,66 | 84,7 | 6,60 | 26 ms (int8 ONNX) |
| tiny-manga-ocr-base | 24,3 M | 33 (int8) / 94 (fp32) | Apache-2.0 | 3,05 | 85,9 | 6,09 | 67 ms (int8 ONNX) |
| kha-white/manga-ocr-base | 111 M | 424 | Apache-2.0 | 3,61 | 84,5 | 8,04 | 197 ms (PyTorch) |

CER por longitud de texto (caracteres):

| Longitud | Este modelo | manga-ocr-base |
|---|---|---|
| 1-5 | 6,01 | 5,26 |
| 6-15 | 2,95 | 2,91 |
| 16-30 | 2,20 | 2,45 |
| 31+ | 12,21 | 11,12 |

El int8 ONNX del propio modelo obtiene CER 3,67 % y exact match 84,7 % sobre los mismos recortes. Nota del autor: manga-ocr-base fue entrenado con el 90 % aleatorio de todas las cajas de Manga109-s, por lo que vio aproximadamente el 90 % de estos recortes de test durante el entrenamiento; este modelo nunca vio los títulos de test.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 de 11 MB cabe en memoria de cualquier dispositivo, incluido un navegador.
- GPU recomendadas: no necesarias; una RTX 5070 Ti fue suficiente para entrenar. Para inferencia, cualquier GPU moderna acelera el proceso pero no es requisito.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en CPU y en el navegador.
- Opciones de despliegue: ONNX Runtime (Python, Web, mobile), llama.cpp no aplica (no es un LLM), vLLM/TGI no aplican; integración directa con `onnxruntime` o `onnxruntime-web`.
- Latencia y throughput: 26 ms por recorte en CPU con 4 hilos en int8 ONNX; 197 ms para manga-ocr-base en PyTorch como referencia comparativa.

## Comparativa con modelos similares

| Modelo | Params | Contexto/salida | CER % | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-manga-ocr-small | 7,4 M | hasta 62 caracteres | 3,66 | Apache-2.0 | Hugging Face, ONNX, navegador |
| tiny-manga-ocr-base | 24,3 M | hasta 62 caracteres | 3,05 | Apache-2.0 | Hugging Face, ONNX |
| kha-white/manga-ocr-base | 111 M | no disponible | 3,61 | Apache-2.0 | Hugging Face, PyTorch |

El modelo base de tinylens ofrece mejor CER (3,05 %) a costa de triplicar parámetros y tamaño (33 MB int8). manga-ocr-base, la referencia del sector, tiene un CER comparable pero un tamaño 38 veces mayor y una latencia 7,5 veces superior en CPU; además, su evaluación está favorecida por haber visto el 90 % de los recortes de test.

## Limitaciones y advertencias

- Procesa un solo bloque de texto por recorte; no localiza texto en una página completa, requiere un detector previo.
- Los bloques largos se comprimen a un cuadrado de 224x224 y la salida se trunca a 62 caracteres.
- Los títulos de Manga109 son mayoritariamente de los años 1970 a 2010; se espera menor precisión en rotulación inusual, efectos de sonido manuscritos, furigana muy pequeño y estilos alejados del entrenamiento.
- Los furigana no se transcriben por separado; el modelo reproduce el texto principal tal como está anotado en Manga109-s.
- El vocabulario carece de algunos caracteres (la model card se interrumpe en este punto); conviene validar la cobertura sobre el corpus objetivo.
- Riesgo de alucinación en recortes con ruido, tramado denso o texto parcialmente cortado.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones de Manga109-s para los datos de entrenamiento y citar la procedencia.
- Solo japonés; no soporta otros idiomas ni texto horizontal en alfabetos latinos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/tiny-manga-ocr-small
- Modelo hermano: https://huggingface.co/tinylens/tiny-manga-ocr-base
- Demo en navegador: https://huggingface.co/spaces/tinylens/tiny-manga-ocr
- Modelo de referencia: https://huggingface.co/kha-white/manga-ocr-base
- Detector de texto para cómics: https://huggingface.co/ogkalu/comic-text-and-bubble-detector
- Modelo base del codificador: https://huggingface.co/timm/convnext_atto.d2_in1k
- Dataset Manga109-s: https://huggingface.co/datasets/hal-utokyo/Manga109-s
- Código de datos, entrenamiento, evaluación y exportación: https://github.com/DenDen047/agent-earning/tree/main/manga_ocr
