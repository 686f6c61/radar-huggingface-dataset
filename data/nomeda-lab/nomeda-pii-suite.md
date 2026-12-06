# nomeda-lab/nomeda-pii-suite

## Resumen

Nomeda PII Suite es un paquete multimodal de deteccion y redaccion de informacion personal (PII, personal identifiable information) desarrollado por Nomeda Labs. A diferencia de los grandes modelos generativos, se trata de un conjunto de modelos pequenos y especializados que cubren tres modalidades: texto, imagen y audio, con el arabe como idioma principal (tanto arabe estandar moderno como dialectos egipcio y del Golfo) y el ingles como secundario. El paquete completo suma aproximadamente 25 millones de parametros en pesos, con un router sin parametros que decide que rama ejecutar segun la entrada, de modo que las ramas no utilizadas no consumen computo.

El problema que resuelve es concreto: localizar datos personales (nombres, telefonos, correos, direcciones, documentos de identidad, datos financieros, secretos) y ocultarlos antes de que un texto, una captura de pantalla o una grabacion se comparta o procese. La rama de texto combina un modelo a nivel de caracter con una capa de reglas y sumas de verificacion; la rama de imagen usa deteccion de lineas de texto, OCR ligero y el modelo de texto para difuminar solo las lineas con PII; la rama de audio emplea un codificador Whisper-base congelado y un clasificador BiGRU para silenciar los tramos con datos personales.

Es relevante ahora porque la mayoria de herramientas de redaccion de PII estan centradas en ingles y en texto, mientras que esta cubre arabe dialectal, imagenes con texto rotado y audio, con un coste de inferencia muy bajo (entrenado en una sola GPU T4 de Kaggle) y licencia Apache 2.0. La contrapartida es que es un modelo pequeno, entrenado en gran parte con datos sinteticos, y el propio autor lo presenta como una ayuda a la redaccion y no como una garantia de cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto multimodal: CNN a nivel de caracter + BiGRU (texto); detector de lineas + CRNN CTC (OCR); detector de regiones CenterLite (imagen); codificador Whisper-base + BiGRU (audio) |
| Parametros totales | 24.976.183 |
| Parametros activos | no disponible (no es MoE; el router sin parametros activa solo la rama necesaria) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (estandar moderno, dialectos egipcio y del Golfo) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

Desglose de parametros por rama segun la model card:

| Rama | Modelo | Parametros |
|---|---|---|
| Texto | CNN a nivel de caracter + BiGRU + capa de reglas | 2,5 M |
| Imagen (principal, OCR) | Detector de lineas (1,6 M) + lector CRNN (1,5 M) | ~3,1 M |
| Imagen (respaldo) | Detector de regiones CenterLite con tiling multiescala | 1,6 M |
| Audio | Codificador Whisper-base + BiGRU | 20,8 M |

## Arquitectura y entrenamiento

La suite no es un transformer generativo, sino una coleccion de clasificadores y detectores especializados. La rama de texto usa un modelo a nivel de caracter (sin tokenizador) seguido de una BiGRU que etiqueta tokens con las categorias PERSON, PHONE, EMAIL, ADDRESS, NATIONAL_ID, DATE_PRIVATE, FINANCIAL, OTHER_ID y SECRET; sobre el modelo se aplica una capa de reglas y sumas de verificacion para identificadores estructurados, telefonos, correos y tarjetas. La rama de imagen principal detecta lineas de texto con tiling multiescala (para capturas grandes) y comprobacion automatica de rotacion (para tarjetas giradas), transcribe cada linea con un CRNN CTC diminuto y delega la decision de que difuminar en el modelo de texto, lo que evita difuminar etiquetas y texto ordinario que un detector puro no distingue de PII. La rama de audio extrae caracteristicas de un codificador Whisper-base congelado y clasifica fotogramas con una BiGRU para predecir tramos con PII.

El entrenamiento se realizo en una unica GPU T4 de Kaggle. El texto se entreno con conjuntos publicos de PII en arabe e ingles mas datos generados; las ramas de imagen y OCR usan exclusivamente datos sinteticos (capturas, tarjetas y formularios renderizados); el audio emplea voz arabe sintetizada con tramos de PII anotados. No se documentan en la informacion disponible detalles sobre numero de tokens, composicion exacta del dataset ni fases de RLHF o DPO.

## Capacidades

- Deteccion y redaccion de PII en texto con nueve categorias de etiqueta: PERSON, PHONE, EMAIL, ADDRESS, NATIONAL_ID, DATE_PRIVATE, FINANCIAL, OTHER_ID y SECRET.
- Redaccion de imagenes: difumina solo las lineas de texto que contienen PII, ademas de fotos y firmas, con soporte para tarjetas rotadas y capturas de pantalla grandes.
- Modo de imagen alternativo sin OCR (`ocr=False`) basado solo en deteccion de regiones.
- Deteccion de PII en audio por marca de tiempo y silenciado de los tramos afectados, generando una copia de audio con los tramos muteados.
- Soporte multilingue en arabe (estandar moderno, egipcio y del Golfo) e ingles.
- Salida estructurada: `Nomeda.redact` devuelve un diccionario con tipo de entrada, salida, hallazgos y ruta de salida; en imagenes cada hallazgo incluye caja, texto leido, confianza y etiquetas de PII.
- Router sin parametros que selecciona la rama segun la modalidad de la entrada.
- No dispone de generacion de texto, razonamiento general, codigo ni tool calling; su funcion es exclusivamente de clasificacion y redaccion.

## Casos de uso

- Anonimizacion de conversaciones de atencion al cliente en arabe: el modelo de texto etiqueta nombres y telefonos en transcripciones antes de almacenarlas o enviarlas a un proveedor externo, con cobertura de dialectos egipcio y del Golfo que los modelos centrados en arabe estandar suelen fallar.
- Redaccion de capturas de pantalla para soporte tecnico: la rama de imagen lee cada linea, aplica el modelo de texto y difumina solo las lineas con PII, de modo que el resto de la interfaz permanece legible en el ticket.
- Preparacion de imagenes de documentos de identidad: la deteccion de rotacion y el tiling multiescala permiten procesar tarjetas y formularios fotografiados en angulos poco habituales antes de compartirlos.
- Cumplimiento de privacidad en pipelines de datos: integrado como paso previo en un ETL, el paquete puede marcar y ocultar PII en lotes de texto e imagenes con un coste de inferencia minimo (25 M de parametros en total).
- Anonimizacion de grabaciones de llamadas: la rama de audio localiza por marca de tiempo los tramos con datos personales y genera una copia muteada, util para archivos de contact center o conjuntos de datos de voz.
- Enmascarado de registros financieros y secretos: las etiquetas FINANCIAL y SECRET permiten filtrar numeros de tarjeta, cuentas y cadenas sensibles en textos antes de registrarlos o compartirlos.
- Preprocesado para anotacion humana: los hallazgos con caja, texto y confianza sirven como propuesta inicial que un revisor valida, reduciendo el tiempo de etiquetado en proyectos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los 25 M de parametros en total (0,3 GB de repositorio) caben holgadamente en cualquier GPU consumer, incluso en CPU para las ramas de texto e imagen.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se realizo en una unica T4 de Kaggle, por lo que una T4, RTX 3060 o superior es suficiente. Para la rama de audio, el codificador Whisper-base congelado anade requisitos moderados pero sigue siendo ligero.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos unos pocos GB de VRAM; tambien es viable en CPU para texto e imagen.
- Opciones de despliegue: el paquete se distribuye como libreria Python (`pip install nomeda-pii-suite`, con extra `[speech]` para audio) y carga los pesos con `Nomeda.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientadas a modelos generativos y no aplican a este tipo de clasificadores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Modalidades | Licencia |
|---|---|---|---|---|---|
| Nomeda PII Suite | Suite de clasificacion y redaccion de PII | ~25 M | Arabe (MSA, egipcio, Golfo) e ingles | Texto, imagen, audio | Apache 2.0 |
| Microsoft Presidio | Framework de deteccion de PII con modelos y reglas | no disponible | Principalmente ingles y varios idiomas via modelos | Texto | MIT |
| spaCy NER (modelos de PII) | NER sobre transformer o CNN | Variable segun modelo | Multiples | Texto | MIT (spaCy) |
| Modelos NER arabes de Hugging Face | Clasificacion de tokens | Variable | Arabe | Texto | Variable |

La comparativa es cualitativa porque no se han publicado benchmarks de esta suite que permitan una comparacion numerica. Frente a Presidio y spaCy, la suite de Nomeda destaca por cubrir imagen y audio ademas de texto y por su enfoque en arabe dialectal, mientras que Presidio y spaCy tienen ecosistemas mas maduros y mayor documentacion en ingles.

## Limitaciones y advertencias

- Los modelos de imagen estan entrenados solo con datos sinteticos (capturas, tarjetas y formularios renderizados); el autor recomienda verificar los resultados sobre imagenes propias. El texto muy pequeno y las fuentes poco habituales son los casos mas dificiles.
- La precision en texto varia segun la fuente y el dialecto; los nombres raros, las direcciones y los secretos aleatorios son los casos mas propensos a fallo.
- Es una ayuda a la redaccion, no una garantia de cumplimiento: el autor recomienda revisar las salidas cuando la privacidad sea critica.
- Las licencias de algunos conjuntos de datos de origen usados para el modelo de texto varian; hay que comprobarlas antes de un uso comercial de datos derivados.
- Riesgo de alucinacion: como clasificador de etiquetas no genera texto libre, pero puede producir falsos positivos y falsos negativos en la deteccion, con el consiguiente riesgo de ocultar informacion no sensible o dejar PII sin redactar.
- Cobertura limitada a arabe e ingles; no se documenta soporte para otros idiomas.
- No se documentan sesgos especificos del modelo, aunque al entrenarse con datos publicos y sinteticos puede heredar sesgos de esas fuentes.
- La licencia Apache 2.0 permite uso comercial del modelo, pero las restricciones sobre los datos de origen deben evaluarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nomeda-lab/nomeda-pii-suite
- Organizacion en Hugging Face: https://huggingface.co/nomeda-lab
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios o demos adicionales.
