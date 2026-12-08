# Singlate/Singlate-Formula-OCR

## Resumen

Singlate Formula OCR es un modelo de reconocimiento de formulas matematicas que convierte imagenes recortadas de expresiones matematicas en cadenas LaTeX. Lo desarrolla Singlate como un fine-tune del checkpoint oficial PP-FormulaNet_plus-S de PaddleOCR, y se distribuye con licencia Apache 2.0. El modelo parte de la familia PP-FormulaNet de PaddlePaddle y se ha ajustado sobre muestras originales de UniMER-1M y sobre imagenes de formulas renderizadas a 144 DPI, un dominio especialmente relevante para la digitalizacion de documentos PDF cientificos y tecnicos.

La relevancia del modelo esta en su enfoque de dominio: frente al checkpoint base, el fine-tune mejora de forma sustancial el reconocimiento de formulas inline en documentos PDF renderizados a 144 DPI, que es el formato tipico de articulos academicos convertidos a imagen. El autor reporta un salto en exact match de cadena LaTeX del 24,06% al 41,06% en su conjunto PDF-144, y del 30,35% al 55,60% en el subconjunto inline.

Se trata de un modelo especializado de vision a texto (pipeline image-to-text), no de un modelo de lenguaje general. Su salida es exclusivamente LaTeX de la formula reconocida, y esta pensado para integrarse en pipelines de OCR documental donde las regiones de formula se recortan previamente antes de la inferencia. El repositorio ocupa 0,2 GB e incluye los tres ficheros de inferencia de PaddlePaddle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-FormulaNet_plus-S (red de reconocimiento de formulas de PaddleOCR, vision a texto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, sin contexto de tokens de entrada) |
| Tipos de cuantizacion | no disponible (pesos de inferencia PaddlePaddle) |
| Idiomas soportados | no disponible (la salida es LaTeX, independiente del idioma natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | PaddlePaddle (`inference.json`, `inference.pdiparams`, `inference.yml`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint oficial PP-FormulaNet_plus-S de PaddleOCR, exportado con PaddlePaddle 3.3.0. La arquitectura corresponde a la red de reconocimiento de formulas de la familia PP-FormulaNet, orientada a la tarea de image-to-text sobre recortes de expresiones matematicas. No se dispone de detalles publicados sobre el numero de parametros, la configuracion de capas ni el mecanismo de atencion en la informacion proporcionada.

El entrenamiento parte del checkpoint base y utiliza muestras originales de UniMER-1M (1.061.791 pares imagen-LaTeX procedentes de arXiv, Pix2tex, CROHME y HME100K) junto con imagenes de formulas renderizadas a 144 DPI. El registro de entrenamiento indica que se excluyeron las formulas de referencia de evaluacion. El autor no publica el numero exacto de muestras del run ni el manifiesto de origen de las imagenes renderizadas. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un ajuste supervisado sobre pares imagen-LaTeX. La innovacion tecnica destacable es el ajuste especifico al dominio de PDF a 144 DPI, que mejora el reconocimiento de formulas inline frente al modelo base.

## Capacidades

- Reconocimiento de formulas matematicas impresas y manuscritas a partir de recortes de imagen, con salida en LaTeX.
- Conversion de expresiones inline y display propias de documentos PDF renderizados.
- Reconocimiento sobre capturas de pantalla y formulas manuscritas, aunque con rendimiento inferior al de formulas impresas.
- Inferencia en CPU mediante PaddleX (`device="cpu"`), lo que facilita el despliegue sin GPU.
- Procesamiento por lotes (`batch_size`) sobre multiples recortes.
- No soporta tool calling ni function calling: es un modelo de vision a texto especializado.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni de capacidades de vision general (no describe imagenes, solo reconoce formulas).
- No se documentan capacidades multilingues de lenguaje natural; la salida es LaTeX.

## Casos de uso

- Digitalizacion de articulos cientificos en PDF: se renderizan las paginas a 144 DPI, se recortan las regiones de formula y se pasa cada recorte al modelo para obtener el LaTeX, aprovechando el ajuste especifico a este dominio que eleva el exact match al 41,06% en el conjunto PDF-144.
- Conversion de apuntes y libros de texto a LaTeX editable: el modelo reconoce formulas display e inline y permite reconstruir el contenido matematico de un documento para su edicion en un editor LaTeX.
- Indexacion y busqueda de contenido matematico: al convertir formulas a LaTeX se pueden almacenar en bases de datos y buscar por expresion, algo imposible sobre la imagen original.
- Extraccion de formulas de capturas de pantalla: util para digitalizar contenido de herramientas de mensajeria o documentacion web, con la advertencia de que el rendimiento en este subconjunto es inferior al de PDF.
- Procesamiento de examenes y ejercicios manuscritos: el modelo reconoce formulas manuscritas, lo que permite digitalizar respuestas de estudiantes para su correccion automatica o analisis.
- Pipeline de accesibilidad: conversion de formulas en imagenes a LaTeX para su lectura por lectores de pantalla y motores de sintesis de voz especializados en matematicas.
- Integracion en sistemas de gestion documental: uso como etapa de OCR especializada dentro de un pipeline mayor que detecte regiones de formula, las recorte y delegue el reconocimiento en este modelo.

## Benchmarks y rendimiento

Los datos proceden del benchmark interno del autor. La comparacion de exact match LaTeX se realiza frente al checkpoint base oficial; la de exact match de pixel se realiza frente al modelo de produccion anterior de Singlate. No se comparan con modelos de terceros.

| Subconjunto | Muestras | Exact match LaTeX (base oficial → Singlate) | Exact match pixel (produccion anterior → esta version) |
|---|---:|---:|---:|
| PDF-144 total | 5.000 | 24,06% → 41,06% | 40,42% → 63,62% |
| PDF-144 inline | 2.000 | 30,35% → 55,60% | 43,10% → 82,60% |
| PDF-144 display | 3.000 | 19,87% → 31,37% | 38,63% → 50,97% |
| Simple printed | 6.762 | 27,40% → 41,94% | 67,62% → 63,47% |
| Complex printed | 5.921 | 4,48% → 11,97% | 21,62% → 21,43% |
| Screen capture | 4.742 | 33,51% → 29,35% | 39,61% → 35,80% |
| Handwritten | 6.332 | 32,64% → 33,95% | 36,29% → 34,21% |

El exact match de pixel mejoro 39,50 puntos porcentuales en PDF-144 inline respecto al modelo de produccion anterior, pero descendio en los cuatro subconjuntos de UniMER-Test. El exact match de cadena LaTeX empeoro en screen capture (de 33,51% a 29,35%) y apenas mejoro en handwritten (de 32,64% a 33,95%). El autor advierte que la equivalencia matematica puede diferir de ambas medidas de exact match.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el repositorio ocupa 0,2 GB, lo que sugiere un modelo compacto apto para entornos con recursos limitados.
- GPU recomendadas: no se especifican; el ejemplo de uso oficial emplea CPU (`device="cpu"`).
- Cabe en GPU de consumo: muy probablemente si, dado el tamano del repositorio, aunque no se confirma con datos de VRAM publicados.
- Opciones de despliegue: PaddleX con PaddlePaddle (metodo oficial documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato de pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Singlate Formula OCR | no disponible | no aplica | Exact match LaTeX 41,06% en PDF-144 | Apache 2.0 | Hugging Face, PaddleOCR |
| PP-FormulaNet_plus-S (base) | no disponible | no aplica | Exact match LaTeX 24,06% en PDF-144 | Apache 2.0 | Hugging Face, PaddleOCR |
| UniMERNet | no disponible | no aplica | no disponible en esta ficha | no disponible | GitHub opendatalab |

La comparacion directa con modelos de terceros no esta disponible en la informacion proporcionada. El unico punto de referencia cuantitativo es el checkpoint base, sobre el que este fine-tune mejora en el dominio PDF-144 pero empeora en screen capture y en los subconjuntos de UniMER-Test.

## Limitaciones y advertencias

- El modelo solo reconoce formulas sobre recortes de imagen; para paginas PDF completas es necesario recortar previamente las regiones de formula.
- El rendimiento en capturas de pantalla empeoro respecto al checkpoint base (exact match LaTeX de 33,51% a 29,35%).
- El exact match de pixel descendio en los cuatro subconjuntos de UniMER-Test frente al modelo de produccion anterior.
- El exact match LaTeX en formulas impresas complejas es bajo (11,97%), lo que limita su uso en documentos con notacion muy densa.
- En formulas manuscritas la mejora es marginal (de 32,64% a 33,95%).
- No se publica el numero exacto de muestras del run de entrenamiento ni el manifiesto de las imagenes renderizadas, lo que dificulta la reproducibilidad.
- Riesgo de alucinacion en la salida LaTeX: el modelo puede generar expresiones sintacticamente validas pero distintas de la formula original, especialmente en formulas complejas o de baja calidad de imagen.
- No se documentan sesgos especificos, aunque el entrenamiento sobre arXiv y datasets academicos puede favorecer la notacion matematica habitual en esos corpus.
- La licencia del modelo es Apache 2.0, pero los terminos de los materiales de origen (arXiv, Pix2tex, CROHME, HME100K) los publican sus respectivos proveedores y deben revisarse para uso comercial.
- Al ser un modelo de vision a texto especializado, no debe emplearse para generacion de texto general, razonamiento ni tareas de agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Singlate/Singlate-Formula-OCR
- Modelo base PP-FormulaNet_plus-S: https://huggingface.co/PaddlePaddle/PP-FormulaNet_plus-S
- Dataset UniMER: https://huggingface.co/datasets/wanderkid/UniMER_Dataset
- Paper UniMERNet: https://arxiv.org/abs/2404.15254
- Repositorio oficial UniMERNet: https://github.com/opendatalab/UniMERNet
