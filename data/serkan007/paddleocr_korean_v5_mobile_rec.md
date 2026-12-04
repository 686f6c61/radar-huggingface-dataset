# Serkan007/PaddleOCR_korean_v5_mobile_rec

## Resumen

PaddleOCR_korean_v5_mobile_rec (identificado en la model card como korean_PP-OCRv5_mobile_rec) es un modelo de reconocimiento de lineas de texto (text line recognition) perteneciente a la familia PP-OCRv5 del equipo PaddleOCR, desarrollado sobre el framework PaddlePaddle. Es la variante "mobile" especializada en la deteccion y transcripcion de texto en coreano, pensada para entornos con recursos computacionales limitados sin renunciar a una precision competitiva.

El modelo resuelve el problema de convertir imagenes de lineas de texto en cadenas de caracteres, formando parte del pipeline PP-OCRv5 que encadena modulos de clasificacion de orientacion, correccion de curvatura, deteccion de texto y reconocimiento. Su variante mobile lo hace adecuado para despliegues en CPU, dispositivos edge y servicios de OCR de alta concurrencia donde el coste por inferencia es critico.

La relevancia actual radica en la demanda de OCR multilingue de calidad para idiomas no latinos: el coreano presenta desafios especificos (silabas compuestas, jamo, mezcla con caracteres latinos y hanja) que los modelos genericos no cubren bien. Este modelo reporta un 88,0 % de precision en su dataset de evaluacion coreano, con una metrica estricta a nivel de linea completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN + red de reconocimiento de lineas de texto (familia PP-OCRv5, variante mobile); backbone exacto no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision OCR, no autoregresivo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, ko |
| Licencia | apache-2.0 |
| Formato de pesos | pesos PaddlePaddle (inferencia via libreria PaddleOCR); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Por la denominacion y la familia a la que pertenece (PP-OCRv5_rec, variante mobile), se trata de un reconocedor de lineas de texto basado en redes convolucionales con un cabezal de decodificacion CTC o similar, optimizado para reducir el coste computacional respecto a la variante server. El modelo forma parte del pipeline PP-OCRv5, que incluye modulos opcionales de clasificacion de orientacion de documento, correccion de curvatura (unwarping) y clasificacion de orientacion de linea de texto, ademas del detector y el reconocedor.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de ajuste fino supervisado o preferencias. La metrica reportada (88,0 % de precision en el dataset coreano) se calcula con criterio estricto: si cualquier caracter, incluida la puntuacion, es incorrecto en una linea, la linea entera se marca como erronea. Esta metrica es mas conservadora que las basadas en caracter o palabra y refleja mejor el rendimiento en produccion.

## Capacidades

- Reconocimiento de lineas de texto en imagenes, devolviendo la cadena transcrita y una puntuacion de confianza por linea.
- Soporte de coreano como idioma principal de especializacion, con cobertura declarada tambien de ingles y chino.
- Integracion en el pipeline PP-OCRv5 completo: deteccion de texto, clasificacion de orientacion de linea y reconocimiento end-to-end.
- Procesamiento por lotes (batch) mediante la API `TextRecognition` de PaddleOCR.
- Salida estructurada en JSON con coordenadas de cajas, textos reconocidos y scores.
- Capacidad de guardar visualizaciones del resultado sobre la imagen original.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo (image-to-text).
- No dispone de modo thinking, vision general ni audio.

## Casos de uso

- Digitalizacion de documentos coreanos: extraccion de texto de escaneos, facturas y formularios en coreano, usando el reconocedor dentro del pipeline PP-OCRv5 con deteccion y clasificacion de orientacion activadas.
- Procesamiento de imagenes de movil en apps de traduccion o accesibilidad: al ser variante mobile, puede ejecutarse en CPU o GPU de gama baja, permitiendo OCR en tiempo real sobre capturas de camara.
- Indexacion y busqueda de archivos escaneados: transcripcion masiva de PDFs e imagenes para alimentar motores de busqueda o sistemas RAG, con la ventana de contexto irrelevante porque el modelo procesa linea a linea.
- Automatizacion de back office: extraccion de datos de recibos, tickets y documentos administrativos coreanos en pipelines ETL, con salida JSON estructurada que se puede volcar a bases de datos.
- Moderacion y analisis de contenido visual: deteccion de texto en imagenes subidas por usuarios (por ejemplo, en foros o marketplaces) para filtrado o clasificacion.
- Digitalizacion de material educativo y libros: reconocimiento de lineas de texto en escaneos de libros de texto coreanos, con el modulo de unwarping para paginas curvadas.
- Sistemas de traduccion asistida por imagen: combinacion del OCR con un modelo de traduccion para ofrecer traduccion de carteles o menus en coreano.

## Benchmarks y rendimiento

| Modelo | Dataset | Precision (%) |
|---|---|---|
| korean_PP-OCRv5_mobile_rec | Dataset coreano (criterio estricto a nivel de linea) | 88,0 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo OCR. Tampoco se ofrecen comparaciones numericas con otros reconocedores coreanos.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; por ser variante mobile, se espera un consumo reducido, pero no se confirma cifra.
- GPU recomendadas: no se especifican; el modelo puede ejecutarse en CPU (instalacion de PaddlePaddle CPU) y en GPU con CUDA 11.8 o 12.6 segun la model card.
- Compatibilidad con GPU de consumo: previsiblemente si, al ser variante mobile, aunque no se aportan datos de VRAM ni latencia.
- Opciones de despliegue: PaddleOCR (libreria oficial), PaddlePaddle como runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Precision reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| korean_PP-OCRv5_mobile_rec | Reconocedor OCR mobile | en, zh, ko | 88,0 % (dataset coreano) | apache-2.0 | Hugging Face |
| PP-OCRv5_server_rec | Reconocedor OCR server | no disponible en la informacion | no disponible | apache-2.0 (familia PaddleOCR) | Hugging Face / PaddleOCR |
| Otras variantes PP-OCRv5_rec | Reconocedor OCR | no disponible | no disponible | apache-2.0 (familia PaddleOCR) | Hugging Face / PaddleOCR |

No se dispone de datos numericos de modelos alternativos de OCR coreano (por ejemplo, Tesseract o EasyOCR) en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- La metrica de precision se calcula a nivel de linea completa con criterio estricto; un solo caracter erroneo invalida la linea, por lo que el rendimiento percibido en texto libre puede ser inferior al 88 % reportado.
- El modelo esta especializado en coreano; su rendimiento en otros idiomas (en, zh) puede ser limitado y no se documenta.
- No se detalla el dataset de entrenamiento ni su composicion, lo que impide evaluar sesgos de dominio (manuscrito, tipografias, ruido, baja resolucion).
- Riesgo de alucinacion o sustitucion de caracteres en imagenes de baja calidad, tipografias decorativas o texto manuscrito; no se cuantifica.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los pesos y del runtime PaddlePaddle en el contexto de despliegue.
- Dependencia del ecosistema PaddlePaddle y PaddleOCR; la integracion con otros runtimes no esta documentada.
- El repositorio tiene un tamano declarado de 0.0 GB y solo 7 descargas, lo que sugiere que los pesos podrian no estar completamente alojados o que el modelo es muy reciente; conviene verificar la disponibilidad real de los artefactos antes de integrarlo en produccion.
- No se proporcionan datos de latencia, throughput ni consumo de memoria, imprescindibles para dimensionar un despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Serkan007/PaddleOCR_korean_v5_mobile_rec
- Documentacion de PaddleOCR (reconocimiento de texto): https://paddlepaddle.github.io/PaddleOCR/latest/en/version3.x/module_usage/text_recognition.html
- Instalacion de PaddlePaddle: https://www.paddlepaddle.org.cn/en/install/quick
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
