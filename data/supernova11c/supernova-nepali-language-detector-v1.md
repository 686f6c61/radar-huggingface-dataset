# Supernova11c/Supernova-Nepali-Language-Detector-V1

## Resumen

Supernova Nepali Language Detector V1 es un sistema de identificacion de idioma desarrollado por el autor independiente Supernova11c (bajo la etiqueta Supernova). A diferencia de los detectores basados en redes neuronales, este modelo no emplea pesos preentrenados ni inferencia neuronal: segun su model card, funciona mediante huellas linguisticas deterministas, estadisticas de vocabulario, analisis de escritura Unicode y puntuacion calibrada. El repositorio incluye artefactos como `detector.py`, `language_data.pkl`, `runtime.pkl` y `word_counts.pkl`, y distribuye una libreria de Python (`supernova-lang`) para su uso.

El modelo cubre cuatro idiomas declarados (nepali, hindi, sanscrito e ingles) y ademas contempla categorias de salida como nepali en alfabeto latino, texto mixto y desconocido. Esta orientacion hacia el contexto linguistico del sur de Asia lo hace relevante para aplicaciones que procesan texto devanagari y mezclas de codigos (code-switching) entre nepali, hindi e ingles, un escenario frecuente en redes sociales y atencion al cliente en Nepal y el norte de la India.

La ficha se basa exclusivamente en la informacion disponible en el repositorio de Hugging Face. No se han publicado detalles sobre tamano de parametros, contexto, datos de entrenamiento ni resultados de benchmarks; el repositorio ocupa 0.0 GB, lo que es coherente con un sistema basado en tablas y heuristicas en lugar de pesos de red neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Determinista basada en huellas linguisticas, estadisticas de vocabulario y analisis Unicode/escritura (sin redes neuronales ni pesos preentrenados) |
| Parametros totales | no disponible (no aplica: no usa pesos neuronales) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | ne (nepali), hi (hindi), sa (sanscrito), en (ingles); ademas nepali latin, mixto y desconocido |
| Licencia | supernova-horizon (licencia propia, etiquetada como "other") |
| Formato de pesos | no disponible; artefactos `.pkl` (`language_data.pkl`, `runtime.pkl`, `word_counts.pkl`) y codigo Python (`detector.py`) |

## Arquitectura y entrenamiento

Segun la model card, el detector no utiliza redes neuronales ni pesos preentrenados. Su funcionamiento se basa en huellas linguisticas deterministas, estadisticas de vocabulario, analisis de escritura Unicode y puntuacion calibrada. El repositorio distribuye ficheros serializados con Python (`language_data.pkl`, `runtime.pkl`, `word_counts.pkl`) junto con el modulo `detector.py`, que expone funciones como `detect_final_language`. La salida incluye idioma detectado, puntuacion de confianza y escritura detectada.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta un proceso de calibracion mas alla de la mencion generica a "puntuacion calibrada". El ejemplo de la model card muestra pruebas con un modelo fastText externo (`facebook/fasttext-language-identification`) como referencia comparativa, lo que sugiere que el autor evaluo su detector frente a fastText, pero no se publican resultados numericos de esa comparacion.

## Capacidades

- Identificacion de idioma entre nepali, hindi, sanscrito e ingles.
- Deteccion de nepali escrito en alfabeto latino (romanizacion).
- Clasificacion de texto mixto (code-switching nepali/ingles, nepali latin/hindi latin).
- Etiquetado de entradas como desconocidas cuando no se reconoce el idioma.
- Deteccion de la escritura utilizada (por ejemplo, devanagari) ademas del idioma.
- Devuelve una puntuacion de confianza junto con la etiqueta de idioma.
- Uso mediante libreria Python (`supernova-lang`) o mediante descarga directa de artefactos desde Hugging Face Hub.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente; es exclusivamente un clasificador de idioma.

## Casos de uso

- Enrutamiento de atencion al cliente: clasificar los mensajes entrantes como nepali, hindi o ingles para dirigirlos al agente o cola adecuada, usando la etiqueta y la confianza devueltas por `detect`.
- Moderacion de contenido en redes sociales nepalesas: identificar publicaciones en nepali latin o mixtas (nepali + ingles), frecuentes en plataformas donde los usuarios romanizan el texto.
- Preprocesamiento de pipelines NLP: asignar el idioma a cada documento antes de aplicar un modelo especifico (por ejemplo, un modelo de resumen en hindi frente a uno en nepali).
- Analisis de resenas de producto: separar opiniones en nepali, hindi e ingles en plataformas de comercio electronico del sur de Asia para agregar sentiment por idioma.
- Filtrado de corpus para investigacion linguistica: detectar y separar fragmentos en sanscrito (incluido texto vedico con diacriticos) de fragmentos en nepali o hindi dentro de colecciones documentales.
- Normalizacion de datos de formularios: detectar el idioma de campos de texto libre con numeros devanagari y simbolos monetarios (por ejemplo, fechas y cantidades en nepali) antes de almacenarlos.
- Clasificacion ligera en el borde: al no requerir GPU ni pesos neuronales, puede ejecutarse en entornos con recursos muy limitados para etiquetar idioma en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye ejemplos de casos de prueba adversariales (texto mixto, sanscrito vedico, cadenas de caracteres sin sentido, codigo con texto en nepali) con la etiqueta esperada, pero no presenta metricas agregadas de precision, recall o F1, ni comparaciones numericas con fastText.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el sistema no usa pesos neuronales ni aceleracion GPU.
- GPU recomendadas: no aplica; la inferencia se ejecuta en CPU.
- Cabe en cualquier equipo capaz de ejecutar Python, incluidos portatiles de gama baja y entornos sin GPU.
- Opciones de despliegue: instalacion via `pip install supernova-lang` o descarga de artefactos con `huggingface_hub`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de sistema.
- Latencia y throughput estimados: no disponibles; al ser un detector basado en heuristicas y tablas, se espera una latencia muy baja por consulta, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Supernova Nepali Language Detector V1 | Determinista (heuristicas) | ne, hi, sa, en + mixto/desconocido | no aplica | no aplica | supernova-horizon | Hugging Face, 50 descargas |
| fastText language identification (facebook) | Red neuronal ligera | ~176 idiomas | no disponible | no aplica | licencia de fastText (ver repositorio) | Hugging Face |
| CLD3 (Google) | Red neuronal ligera | ~80 idiomas | no disponible | no aplica | licencia de Chromium | Repositorio de Chromium |
| langdetect (Python) | Basado en n-gramas y naive Bayes | ~55 idiomas | no aplica | no aplica | Apache 2.0 | PyPI |

La comparativa se limita a caracteristicas generales; no se dispone de datos de rendimiento comparado entre estas herramientas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un sistema basado en estadisticas de vocabulario, puede favorecer las variantes y registros mejor representados en sus tablas internas.
- Riesgo de clasificacion erronea en textos muy cortos o ambiguos (por ejemplo, una sola palabra compartida entre nepali e hindi) y en cadenas sin sentido, como reflejan los propios casos de prueba del autor.
- El sanscrito y el hindi comparten escritura devanagari; la distincion depende de vocabulario y estadisticas, lo que puede fallar en textos tecnicos o modernos.
- La cobertura se limita a cuatro idiomas declarados mas las categorias latin/mixto/desconocido; no es un detector multilingue general.
- La licencia "supernova-horizon" es propia y esta etiquetada como "other"; no se detallan en la informacion disponible las condiciones para uso comercial, por lo que debe revisarse el fichero LICENSE antes de integrarlo en produccion.
- No hay informacion sobre mantenimiento, versionado ni historial de cambios mas alla de las fechas de creacion (2026-08-16) y actualizacion (2026-10-17) del repositorio.
- El repositorio tiene un tamano de 0.0 GB y solo 50 descargas y 1 like, lo que indica una adopcion muy limitada y poca validacion externa.
- Al no usar pesos neuronales, no se beneficia de mejoras por fine-tuning; su comportamiento depende de las tablas y heuristicas incluidas en los ficheros `.pkl`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Supernova11c/Supernova-Nepali-Language-Detector-V1
- Modelo fastText de referencia citado en la model card: https://huggingface.co/facebook/fasttext-language-identification
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo independientes ni demos adicionales.
