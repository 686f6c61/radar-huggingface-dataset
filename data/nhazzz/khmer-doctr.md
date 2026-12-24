# nhaZzz/khmer-doctr

## Resumen

khmer-doctr es un reconocedor de texto manuscrito en jemer (khmer) desarrollado por el usuario nhaZzz en el marco del curso de vision por computador de CADT. Se trata de un modelo CRNN (red convolucional recurrente) construido con la libreria docTR, formado por un extractor de caracteristicas VGG16 con normalizacion por lotes, una capa BiLSTM y decodificacion CTC voraz. Lee una linea de texto por imagen, no paginas completas.

El modelo resuelve el problema del reconocimiento de escritura manuscrita en jemer, un idioma con alfabeto complejo y escasez de modelos publicos especializados. Se entreno desde cero sobre 12.614 lineas verificadas procedentes de cuatro fuentes, alcanzando un CER del 10,00 % en validacion y del 11,79 % en test con decodificacion voraz. El checkpoint ocupa 63 MB y el repositorio 0,1 GB, lo que facilita su despliegue en entornos con recursos limitados.

Su relevancia actual es acotada pero concreta: es un modelo pequeno, de licencia MIT y con pesos publicados, orientado a un nicho linguistico poco cubierto. No obstante, el repositorio registra cero descargas y cero likes en el momento de la consulta, y la documentacion disponible no incluye informacion sobre parametros totales ni arquitectura de despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN: VGG16-BN como extractor de caracteristicas, BiLSTM y perdida CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen con `input_shape=(3, 64, 128)` y `max_length=166` caracteres de salida |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | jemer (km) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`), checkpoint `doctr_scratch_best.pth` de 63 MB |

## Arquitectura y entrenamiento

El modelo sigue el esquema `doctr.models.crnn_vgg16_bn`: un extractor VGG16 con normalizacion por lotes, seguido de una BiLSTM y entrenado con perdida CTC y decodificacion CTC voraz. El preprocesado convierte la linea a escala de grises, aplica autocontraste con recorte del 1 %, redimensiona a altura 64 manteniendo la relacion de aspecto (ancho recortado entre 32 y 1280), rellena con blanco a la derecha hasta un multiplo de 4, replica a tres canales y normaliza. El texto se normaliza a NFC, se eliminan caracteres de ancho cero y se colapsan espacios. Todos estos ajustes se leen desde el checkpoint.

El entrenamiento se realizo desde cero sobre 12.614 lineas verificadas de jemer: 1.606 del split de entrenamiento de la clase, 3.915 de Laysopanha (palabras y lineas cortas), 4.202 de SoyVitou y 2.891 de Thareah. Se descartaron 274 imagenes de Laysopanha sin etiqueta de las 4.189 disponibles. No se usaron los splits de validacion y test de la clase. Se empleo AdamW con schedule coseno one-cycle (10 % de warm-up), tasa de aprendizaje 1e-3, weight decay 1e-4, recorte de gradiente 5, batch 32, hasta 80 epocas con paciencia de early stopping 12, semilla 42 y aumento de datos ligero (rotacion, shear, escala, brillo/contraste, desenfoque y ruido). La ejecucion duro 66 epocas, unas 3,8 horas en una GPU Kaggle T4, con mejor CER de validacion en la epoca 54.

Como alternativa se probo la misma arquitectura partiendo de los pesos preentrenados de docTR, con peores resultados (CER de validacion 13,17 % y de test 15,93 % con decodificacion voraz), por lo que solo el modelo desde cero se integro en la demo. El notebook tambien evaluo una busqueda por haces con un modelo de lenguaje de 5-gramas de caracteres (alpha 0,6, beta 2,0, entrenado solo con las etiquetas de entrenamiento), que obtuvo CER de validacion 7,26 % y de test 8,27 %, aunque la demo usa decodificacion voraz.

## Capacidades

- Reconocimiento de texto manuscrito en jemer, una linea de texto por imagen.
- Salida de texto normalizado en NFC, sin caracteres de ancho cero y con espacios colapsados.
- Reconocimiento de palabras cortas y lineas cortas, gracias a la incorporacion de los datos de Laysopanha.
- Decodificacion CTC voraz por defecto; el notebook documenta ademas una variante con busqueda por haces y modelo de 5-gramas de caracteres.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento extendido.
- No tiene capacidad de vision general (clasificacion, deteccion, VQA) ni de audio.
- Capacidad multilingue limitada al jemer; el CER en contenido mixto (15,71 % en test) indica un manejo peor de lineas con mezcla de escrituras.

## Casos de uso

- Digitalizacion de manuscritos historicos en jemer: el modelo reconoce lineas manuscritas y puede encadenarse con un detector de lineas de docTR para procesar documentos completos, segmentando la pagina en lineas y pasando cada una al reconocedor.
- Transcripcion de formularios y registros administrativos manuscritos: con 63 MB de checkpoint y entrada fija de altura 64, puede desplegarse en CPU o en GPU de gama baja para procesar lotes de registros escaneados en entornos con presupuesto limitado.
- Anotacion asistida de corpus jemer: el CER de validacion del 10,00 % y el de test del 11,79 % permiten usar el modelo como primera pasada de transcripcion y corregir manualmente los errores, reduciendo el coste frente a la transcripcion desde cero.
- Investigacion en OCR de escrituras de baja representacion: al estar entrenado desde cero y con la configuracion documentada (semilla 42, hiperparametros, aumento de datos), sirve como linea base reproducible para comparar arquitecturas en jemer.
- Integracion en pipelines de docTR: al usar la libreria `doctr` y publicar el reconocedor con su vocabulario y preprocesado en el checkpoint, puede registrarse como reconocedor alternativo de docTR sin reentrenamiento.
- Extraccion de lineas cortas y palabras sueltas: los datos de Laysopanha aportan ejemplos de palabras y lineas cortas, por lo que es adecuado para reconocer etiquetas, titulos o campos breves en formularios y fichas.
- Prototipado educativo: el proyecto nace de un curso universitario y su notebook y scripts de evaluacion (`python -m khmer_ocr.evaluate`) facilitan su uso como ejemplo didactico de CRNN con CTC.

## Benchmarks y rendimiento

Resultados con decodificacion voraz, inferencia imagen a imagen, evaluados con `khmer_ocr.metrics`:

| Split | n | CER | WER | CER jemer | CER mixto |
|---|---|---|---|---|---|
| val | 194 | 10,00 % | 63,69 % | 9,96 % | no disponible |
| test | 217 | 11,79 % | 73,99 % | 11,75 % | 15,71 % |

El notebook reporta 9,90 % en validacion y 11,89 % en test porque decodifica en lotes rellenados hasta la linea mas ancha; el modelo es ligeramente sensible a ese relleno. Las cifras de la tabla proceden de la evaluacion sobre una sola imagen cada vez, igual que en la demo.

Variantes evaluadas segun la informacion disponible:

| Configuracion | CER val | CER test |
|---|---|---|
| Desde cero, decodificacion voraz | 10,00 % | 11,79 % |
| Desde cero, busqueda por haces con 5-gramas de caracteres | 7,26 % | 8,27 % |
| Pesos preentrenados de docTR, decodificacion voraz | 13,17 % | 15,93 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un checkpoint de 63 MB en PyTorch en float32 el peso ronda los 250 MB, por lo que la inferencia imagen a imagen es viable en GPU de gama baja o incluso en CPU.
- GPU de entrenamiento documentada: una T4 de Kaggle, con 66 epocas en unas 3,8 horas.
- GPU recomendadas para inferencia: no disponible; por tamano del checkpoint es razonable en cualquier GPU con al menos 1-2 GB de VRAM, aunque no se han publicado mediciones.
- Cabe en GPU de consumo: si, por el tamano del checkpoint (63 MB) y la entrada de altura 64, aunque no hay datos de rendimiento publicados.
- Opciones de despliegue: libreria `doctr` y el paquete del proyecto `khmer_ocr` (`python -m khmer_ocr.evaluate --model doctr --split val`), con descarga automatica de pesos via `khmer_ocr.hub` en `models/doctr/weights/` o en `DOCTR_DIR`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo CRNN.
- Latencia y throughput: no disponibles; solo se conoce la duracion del entrenamiento y que la inferencia del demo es imagen a imagen.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | CER jemer | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| khmer-doctr (este modelo) | CRNN VGG16-BN + BiLSTM + CTC | no disponible | linea de imagen, `max_length` 166 | val 10,00 % / test 11,79 % | MIT | Hugging Face, 0 descargas |
| docTR CRNN preentrenado | CRNN (pesos preentrenados de docTR) | no disponible | linea de imagen | val 13,17 % / test 15,93 % | no disponible | pesos publicados por docTR |
| docTR KVQA / otros reconocedores de docTR | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos de OCR en jemer en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Lee una sola linea de texto por imagen; no realiza deteccion ni segmentacion de lineas, por lo que requiere un detector previo en documentos de varias lineas.
- El CER en contenido mixto (15,71 % en test) es notablemente peor que en jemer puro (11,75 %), lo que indica degradacion en lineas con mezcla de escrituras.
- El WER es alto (63,69 % en validacion y 73,99 % en test), muy por encima del CER, lo que sugiere errores que afectan a palabras completas.
- Sensibilidad al relleno en lotes: el notebook obtiene cifras ligeramente distintas de la evaluacion imagen a imagen.
- El modelo de lenguaje de 5-gramas mejora el CER (7,26 % val, 8,27 % test) pero no esta integrado en la demo; la demo usa decodificacion voraz.
- El notebook `notebooks/doctr_khmer_from_scratch_kaggle.ipynb` corresponde a una ejecucion anterior a 32 px y no a la version de 64 px publicada.
- El entrenamiento excluyo 274 imagenes de Laysopanha sin etiqueta y no uso los splits de validacion y test de la clase, lo que puede limitar la representatividad de la evaluacion.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion, pero no existen garantias de idoneidad en produccion.
- Sesgos conocidos: no disponibles. Dado el tamano del corpus (12.614 lineas de cuatro fuentes), la generalizacion a otras manos, estilos o calidades de escaneo no esta verificada.
- Riesgo de alucinacion: propio de los modelos CTC, puede emitir transcripciones plausibles pero incorrectas en lineas borrosas o con ruido; no se han publicado tasas de error especificas por tipo de degradacion.
- Adopcion practica muy baja: cero descargas y cero likes en el momento de la consulta, sin comunidad de mantenimiento documentada.

## Enlaces

- Hugging Face: https://huggingface.co/nhaZzz/khmer-doctr
- Repositorio GitHub del proyecto: mencionado en la model card (carpeta `models/doctr`, clave de registro `doctr`), pero sin URL completa disponible en la informacion proporcionada.
- Notebook de entrenamiento: `notebooks/doctr_khmer_from_scratch_kaggle.ipynb` (dentro del repositorio del proyecto, sin URL publica disponible).
- Documentacion de docTR (libreria utilizada): no disponible en la informacion proporcionada.
