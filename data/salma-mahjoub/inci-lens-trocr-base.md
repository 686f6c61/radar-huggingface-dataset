# salma-mahjoub/inci-lens-trocr-base

## Resumen

`inci-lens-trocr-base` es un modelo de reconocimiento optico de caracteres (OCR) especializado en listas de ingredientes cosmeticos (nomenclatura INCI), desarrollado por Salma Mahjoub. Se trata de un fine-tuning de `microsoft/trocr-base-printed`, un modelo vision-encoder-decoder de 333,9 millones de parametros, entrenado para leer una unica linea de texto a partir de una fotografia recortada de la lista de ingredientes de un producto cosmetico o capilar (por ejemplo, `SODIUM LAURETH SULFATE`).

El modelo forma parte del proyecto de investigacion inci-lens, cuyo objetivo es leer listas de ingredientes desde fotos y describir cada componente. No procesa la imagen completa: requiere que las lineas se hayan detectado y enderezado previamente (el proyecto utiliza RapidOCR para ello). Es relevante porque aborda un dominio muy concreto y poco cubierto por los OCR genericos, con un modelo ligero (1,3 GB) y licencia MIT que puede ejecutarse en una unica GPU T4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR, transformer encoder de vision + decoder de texto) |
| Parametros totales | 333.921.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generacion con `max_length` de 128 tokens en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles, frances (alfabeto latino, nomenclatura INCI) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR (Li et al., Microsoft, arXiv:2109.10282): un encoder de vision tipo transformer procesa la imagen de una linea de texto y un decoder autorregresivo genera la transcripcion. El checkpoint base es `microsoft/trocr-base-printed`, fine-tuneado para el dominio de listas de ingredientes.

El entrenamiento se realizo sobre 30.000 lineas sinteticas de nivel "hard" (colores variados, curvatura, inclinacion, brillo, desenfoque, baja resolucion, ruido y compresion JPEG). Los textos provienen de listas reales de Open Beauty Facts (ODbL) y del glosario oficial de nombres de ingredientes de la UE; los productos de las fotos de evaluacion quedaron excluidos. Se entrenaron 3 epocas con batch 8, tasa de aprendizaje 3e-5 y precision mixta en una unica GPU Kaggle T4. En validacion sobre lineas sinteticas se obtuvo CER 0,039 y WER 0,099, aunque el autor advierte que esta cifra no mide la calidad sobre fotos reales. Un intento de fine-tuning adicional con 544 lineas reales transcritas a mano no mejoro los resultados.

## Capacidades

- Reconocimiento de texto linea a linea en fotografias de listas de ingredientes cosmeticos (nombres INCI en alfabeto latino).
- Transcripcion en ingles y frances.
- Integracion en un pipeline OCR completo junto a un detector de lista (`inci-lens-list-detector`) y RapidOCR para localizar y enderezar lineas.
- Generacion de texto con beam search (el proyecto recomienda beam de 4 y un limite de longitud proporcional al ancho de la linea para evitar repeticiones infinitas).
- No soporta tool calling, agentes, razonamiento multi-paso, vision general ni audio: es un OCR de dominio especifico.

## Casos de uso

- Digitalizacion de etiquetas en apps de cosmetica: el modelo transcribe linea a linea la lista de ingredientes de una foto recortada, permitiendo construir una base de datos estructurada de productos.
- Analisis de formulaciones para investigacion: extraer automaticamente los ingredientes de fotografias de envases para estudios de composicion o comparativas entre productos.
- Control de calidad en comercio electronico: verificar que la lista de ingredientes mostrada en una ficha coincide con la del envase fotografiado.
- Accesibilidad: convertir en texto legible la lista de ingredientes de un envase para personas con discapacidad visual, siempre que la foto sea nitida y bien iluminada.
- Alimentacion de un asistente de descripcion de ingredientes: el texto transcrito se pasa a la siguiente etapa del pipeline inci-lens, que describe cada componente.
- Catalogacion de inventario en tiendas: fotografiar productos y extraer sus listas INCI para indexarlos en un catalogo interno.
- Deteccion de ingredientes en estudios de mercado: procesar lotes de fotos de productos para analizar la presencia de ingredientes concretos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 80 fotos de test anotadas a mano, con la lista recortada y las lineas detectadas mediante RapidOCR, beam search 4 y limite de longitud:

| Medida | 14 fotos de desarrollo | 80 fotos de test |
|---|---|---|
| Character error rate (CER) | 0,265 | 0,305 |
| Word error rate (WER) | 0,506 | 0,554 |
| Ingredientes encontrados tal cual (F1) | 0,63 | 0,62 (precision 0,67, recall 0,58) |
| Ingredientes tras correccion con nombres oficiales (F1) | 0,64 | 0,65 (precision 0,70, recall 0,61) |

En las fotos de test, 59 elementos se sustituyeron por un nombre oficial y el 75 % de esas sustituciones fueron correctas. En resumen, se encuentran aproximadamente 6 de cada 10 ingredientes y 7 de cada 10 de los encontrados son correctos. Frente a `microsoft/trocr-small-printed` entrenado del mismo modo, el modelo grande obtiene CER 0,271 y F1 0,62 (comparacion solo en fotos de desarrollo), por lo que la mejora es marginal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 333,9 millones de parametros en precision completa el peso ocupa aproximadamente 1,3 GB, por lo que cabe holgadamente en GPUs consumer.
- GPU recomendadas: el entrenamiento se realizo en una Kaggle T4; para inferencia es suficiente una GPU consumer como RTX 3060 o superior.
- Cabe en GPU consumer: si, incluidas GPUs de gama media y baja con al menos 4 GB de VRAM.
- Opciones de despliegue: libreria `transformers` (TrOCRProcessor + VisionEncoderDecoderModel); el proyecto usa RapidOCR para la deteccion previa de lineas. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (fotos test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inci-lens-trocr-base | 333,9 M | no disponible | 0,305 | MIT | Hugging Face |
| microsoft/trocr-base-printed | 333,9 M | no disponible | no disponible (base sin fine-tuning) | MIT | Hugging Face |
| microsoft/trocr-small-printed (entrenado igual) | no disponible | no disponible | 0,271 (solo desarrollo) | MIT | Hugging Face |

El autor indica que el modelo pequeno entrenado del mismo modo obtiene resultados muy cercanos en desarrollo (CER 0,271 frente a 0,265 del base), lo que sugiere que el tamano mayor aporta poco en este dominio. No se dispone de comparativas con otros OCR especializados en INCI.

## Limitaciones y advertencias

- La lectura es buena en fotos nitidas y bien iluminadas, pero pobre en imagenes borrosas, pequenas, curvadas o arrugadas; algunas fotos apenas se leen.
- Solo lee lineas de texto INCI en alfabeto latino, no fotos completas, y espera un recorte alrededor de la lista.
- El fine-tuning con 544 lineas reales transcritas a mano no mejoro los resultados.
- Riesgo de alucinacion y repeticiones infinitas si no se aplica un limite de longitud proporcional al ancho de la linea.
- No debe usarse para tomar decisiones sobre alergias o salud: hay que verificar la etiqueta.
- Los resultados de benchmark son declarados por el autor y no estan verificados.
- Licencia MIT, sin restricciones conocidas para uso comercial; los textos de entrenamiento provienen de Open Beauty Facts (ODbL) y del glosario oficial de la UE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salma-mahjoub/inci-lens-trocr-base
- Repositorio del proyecto: https://github.com/salma-mahjoub/inci-lens
- Demo: https://huggingface.co/spaces/salma-mahjoub/inci-lens-demo
- Detector de lista: https://huggingface.co/salma-mahjoub/inci-lens-list-detector
- Modelo base: https://huggingface.co/microsoft/trocr-base-printed
- Paper TrOCR: https://arxiv.org/abs/2109.10282
- Open Beauty Facts: https://world.openbeautyfacts.com
