# Remidesbois/poneglyph-lightonocr2-1b-bubble-fr

## Resumen

Poneglyph LightOnOCR-2 1B bubble FR es un modelo de reconocimiento optico de caracteres (OCR) especializado en la transcripcion de bocadillos de manga en frances. Lo desarrolla Remidesbois como un ajuste fino supervisado del modelo vision-lenguaje LightOnOCR-2 1B de LightOn, y su tarea concreta es convertir una imagen recortada de un solo bocadillo en una linea de texto. No realiza deteccion ni recorte de bocadillos: esas etapas deben resolverse aguas arriba.

El modelo parte de `lightonai/LightOnOCR-2-1B-base` (aproximadamente 1.005 millones de parametros, es decir, 1B) y se entrena directamente desde esa base, sin reutilizar pesos de ajustes previos. La adaptacion se hace con adaptadores LoRA/DoRA sobre proyecciones de atencion, MLP y `lm_head`, sin cambios arquitectonicos respecto al modelo original. La ventana de contexto efectiva para generacion esta limitada a 128 tokens y la imagen de entrada tiene un borde maximo de 700 px.

Su relevancia actual es practica: sobre un conjunto de test retenido de 1.128 recortes con separacion estricta por pagina alcanza un 0,329 % de CER, un 1,200 % de WER y un 93,00 % de coincidencia exacta, sin salidas en blanco, multilinea ni truncadas por limite de tokens. Es una pieza util para digitalizar manga frances dentro de un pipeline OCR por etapas, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text) basada en LightOnOCR-2 1B, transformer con adaptadores LoRA/DoRA |
| Parametros totales | 1.005.647.872 (1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | secuencia maxima de entrenamiento de 768 tokens; generacion maxima de 128 tokens |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia recomendada en BF16) |
| Idiomas soportados | frances (fr) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos: pipeline `image-text-to-text`, tamano del repositorio 32,8 GB, borde maximo de imagen 700 px, atencion SDPA, optimizador fused AdamW, `fix_mistral_regex` activado.

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del LightOnOCR-2 1B base: un modelo vision-lenguaje que recibe una imagen y una instruccion de texto y genera la transcripcion. El ajuste fino se realiza con LoRA/DoRA de rango 65 y alpha 130 sobre las proyecciones de atencion, las capas MLP y la cabeza `lm_head`, en precision BF16 y con atencion SDPA. No hay modificaciones estructurales respecto a la base, por lo que la ganancia proviene exclusivamente del ajuste de los adaptadores.

El entrenamiento usa la receta `rtx3090-base-dora-v5`, archivada en `training_recipe.json`. La secuencia maxima es de 768 tokens, la generacion maxima de 128 y la reduccion de perdida es por token. Se conservan transcripciones de un solo caracter en los datos de entrenamiento. El dataset son recortes de bocadillos de manga frances con separacion estricta a nivel de pagina entre train y test; el conjunto de test retenido contiene 1.128 recortes de 129 paginas. El tamano del conjunto de entrenamiento no se indica en los archivos disponibles, y la tasa de aprendizaje, el numero de epocas y el tamano de batch efectivo figuran como `null` en la receta.

## Capacidades

- Transcripcion OCR de un unico bocadillo de manga frances recortado, devolviendo una sola linea de texto.
- Entrada multimodal imagen-texto mediante `AutoProcessor` y `AutoModelForImageTextToText` de transformers.
- Generacion determinista recomendada (`do_sample=False`) con un maximo de 128 tokens nuevos.
- Soporte de plantilla de chat (`apply_chat_template`) con el prompt de entrenamiento en frances.
- Manejo de transcripciones muy cortas, incluidos caracteres sueltos, al haberse conservado en el entrenamiento.
- No soporta deteccion ni salida de bounding boxes: el recorte debe hacerse aguas arriba.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni vision generalista.

## Casos de uso

- Digitalizacion de manga frances por etapas: un detector de bocadillos recorta cada globo y este modelo transcribe el texto; encaja porque su alcance esta disenado exactamente para un recorte por llamada.
- Creacion de corpus textuales para investigacion linguistica: permite convertir tomos completos en texto plano manteniendo la separacion por pagina, util para estudios de vocabulario o traduccion.
- Traduccion asistida de manga: la transcripcion limpia y de una sola linea alimenta despues un traductor automatico o un sistema de memoria de traduccion.
- Indexacion y busqueda full-text en bibliotecas de comics: al generar texto por bocadillo se puede construir un indice que permita buscar dialogos concretos dentro de una coleccion.
- Control de calidad editorial: comparar la transcripcion OCR con el texto original de un guion para detectar erratas o discrepancias antes de reimprimir.
- Accesibilidad: generar subtitulos o descripciones textuales de los dialogos para lectores con dificultades visuales o para versiones en audiolibro.
- Pipelines de bajo coste en GPU de consumo: su tamano de 1B y la recomendacion de BF16 en RTX 3090 lo hacen viable en estaciones de trabajo modestas para procesar lotes de paginas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Muestras de test | 1.128 recortes (129 paginas) |
| CER estricto | 0,329 % |
| WER estricto | 1,200 % |
| Coincidencia exacta | 93,00 % |
| Tasa de salidas en blanco | 0 % |
| Tasa de salidas multilinea | 0 % |
| Tasa de truncamiento por limite de tokens | 0 % |
| Longitud media de prediccion | 33,45 caracteres |
| Throughput de evaluacion | 38,67 muestras/s (29,17 s para 1.128 recortes; hardware no registrado) |
| Quality gate | `release_ready`, `quality_pass` y `speed_pass` en true |
| Umbrales del gate | CER inferior a 0,424 %; coincidencia exacta minima del 92,55 % |
| Bootstrap pareado por cluster de pagina frente al modelo Poneglyph previo (2.000 iteraciones) | delta de CER con IC 95 % [−0,099, +0,056] puntos porcentuales: ni mejor ni peor de forma estadisticamente significativa |

El gate de velocidad se supero mediante una excepcion explicita por ausencia de baseline de entrenamiento. No se publican metricas del modelo base sin ajustar sobre este conjunto de test, por lo que la mejora frente a `LightOnOCR-2-1B-base` no esta cuantificada en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 2 GB para los pesos de 1B, mas el coste del procesador de vision y las activaciones; una GPU de 8 GB es suficiente en la practica.
- GPU recomendadas: RTX 3090 (mencionada explicitamente por el autor), RTX 4090, A100 y H100 para lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16; en FP16 tambien es viable.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `device_map="auto"`; no se publica exportacion ONNX ni WebGPU para este modelo.
- Latencia y throughput: 38,67 muestras/s en la evaluacion registrada (hardware no indicado); el procesamiento es por recorte individual, no por pagina completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / generacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poneglyph LightOnOCR-2 1B bubble FR (este) | 1B | 768 tokens de secuencia, 128 de generacion | CER 0,329 %, EM 93,00 % en 1.128 recortes | apache-2.0 | Hugging Face, transformers |
| Poneglyph LightOnOCR-2 1B page FR | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face (variante de pagina completa con bounding boxes) |
| Poneglyph LightOnOCR-3 bubble FR | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face (incluye exportacion para navegador) |
| LightOnOCR-2-1B-base | 1B | no disponible | sin metricas publicadas en este repositorio para este test | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Solo procesa un unico bocadillo recortado por llamada; no detecta ni devuelve bounding boxes, por lo que necesita un detector aguas arriba.
- Entrenado exclusivamente para frances: el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Ventana de generacion de 128 tokens: los textos muy largos o paginas completas pueden truncarse, aunque en el test no se observo truncamiento.
- Borde maximo de imagen de 700 px: recortes de mayor resolucion deben redimensionarse, lo que puede degradar la transcripcion de tipografias pequenas.
- Riesgo de alucinacion inherente a los modelos generativos: puede producir texto plausible que no aparezca en la imagen, especialmente con recortes borrosos o ruidosos.
- No se han publicado metricas frente al modelo base sin ajustar ni frente a otros OCR de manga, por lo que la ventaja real frente a alternativas no esta cuantificada.
- El bootstrap pareado indica que no mejora de forma estadisticamente significativa al modelo Poneglyph previo, aunque tampoco empeora.
- La receta de entrenamiento tiene campos `null` (tasa de aprendizaje, epocas, batch efectivo), lo que dificulta la reproducibilidad exacta.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- No hay exportacion ONNX ni WebGPU para este modelo; para despliegue en navegador se remite a la variante LightOnOCR-3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-bubble-fr
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-2-1B-base
- Variante de pagina completa con bounding boxes: https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-page-fr
- Variante LightOnOCR-3 para bocadillos: https://huggingface.co/Remidesbois/poneglyph-lightonocr3-bubble-fr
- Receta de entrenamiento: https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-bubble-fr/blob/main/training_recipe.json
- Resultados de benchmark: https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-bubble-fr/blob/main/benchmark_test.json
- Quality gate: https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-bubble-fr/blob/main/quality_gate.json
