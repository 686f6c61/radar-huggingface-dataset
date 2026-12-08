# pockettravel/qwen3-4b-instruct-2507-travel-en-GGUF

## Resumen

qwen3-4b-instruct-2507-travel-en-GGUF es un ajuste fino por LoRA del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario pockettravel para la aplicacion Android Pocket Travel. Se trata de un asistente de viaje que funciona integramente en el dispositivo (offline) y cuya funcion es responder en ingles, en un maximo de tres frases, utilizando exclusivamente el contexto de guia turistica que recibe en el prompt. El modelo ha sido fusionado con sus pesos base y cuantizado a GGUF Q4_K_M con matriz de importancia (imatrix) para su uso con llama.cpp.

El modelo resuelve un problema muy concreto: la generacion aumentada por recuperacion (RAG) sobre guias Wikivoyage descargadas localmente en un telefono. No esta pensado como chatbot general ni como fuente de conocimiento: si no hay contexto, debe negarse a responder. Su relevancia actual es limitada, ya que el propio autor lo marca como obsoleto y lo ha sustituido por qwen3.5-4b-travel-en-GGUF; este repositorio se mantiene unicamente por compatibilidad con Pocket Travel 0.13 y anteriores y para comparar ambos modelos.

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507 (transformer denso de 4.022.468.096 parametros), con una ventana de contexto de 4096 tokens en la configuracion de la app. El repositorio ocupa 2,5 GB y el unico fichero GGUF pesa 2.382 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507), ajuste fino LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens en la configuracion de la app (contexto nativo del modelo base: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | GGUF Q4_K_M con importance matrix (unico fichero publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros. Sobre el se aplico un ajuste fino LoRA en 16 bits con Unsloth, fusionado posteriormente en los pesos base, con una sola epoca y calculo de la perdida unicamente sobre los tokens de respuesta, ponderada por categoria de pregunta. El resultado se cuantizo a GGUF Q4_K_M utilizando una matriz de importancia.

El conjunto de entrenamiento consta de 40.935 pares sinteticos pregunta/respuesta con respuestas extractivas, de los cuales aproximadamente el 21% son ejemplos de rechazo. Los datos se construyeron a partir de los volcados de Wikimedia del 1 de octubre de 2026: Wikivoyage en ingles (paginas de paises y ciudades, limpiadas con el mismo codigo que usan las guias de la app), articulos de Wikipedia en ingles sobre cocina, cultura, telecomunicaciones y medios, historia y clima de ciudades, secciones de Wikivoyage en italiano traducidas automaticamente al ingles con MarianMT (Helsinki-NLP/opus-mt-tc-big-it-en, CC BY 4.0, marcadas en ATTRIBUTION.tsv), consejos de viaje del Gobierno de Canada (travel.gc.ca) y del Foreign, Commonwealth & Development Office britanico (gov.uk), datos rapidos de Wikidata (capital, moneda, prefijo telefonico, sentido de circulacion), numeros de emergencia y resumenes de vacunacion. Los contextos se formatean como en la app: de 1 a 3 secciones de guia con secciones distractoras, hasta 2000 caracteres.

## Capacidades

- Generacion de texto en ingles orientada a respuestas extractivas breves (maximo 3 frases).
- Respuesta fundamentada exclusivamente en el contexto proporcionado (RAG).
- Rechazo explicito cuando el contexto no contiene la respuesta, cuando esta vacio o cuando la pregunta esta fuera de tema.
- Manejo de preguntas sobre paises, ciudades, historia, clima, lugares cercanos y salidas o transportes.
- Formato de prompt especifico de la app (rol de guia de viaje offline con bloque CONTEXT y QUESTION).
- No esta disenado como chatbot general, ni como modelo de codigo, matematicas, vision o tool calling; no se documentan estas capacidades.
- Capacidad multilingue limitada al ingles (el campo de idioma declara solo en).

## Casos de uso

- Asistente de viaje offline en Android: la app Pocket Travel busca en la guia Wikivoyage descargada (SQLite FTS), inserta de 1 a 3 secciones en el prompt y el modelo responde en ingles sin conexion, lo que permite su uso en itinerancia sin datos.
- Respuestas con rechazo controlado: en escenarios donde la guia no cubre el tema, el modelo declina responder en lugar de inventar, algo critico para no dar informacion turistica erronea al usuario.
- Consultas sobre datos practicos de pais: capital, moneda, prefijo telefonico, sentido de circulacion, numeros de emergencia y vacunas, extraidos de Wikidata y de guias oficiales incluidas en el contexto.
- Preguntas sobre historia y clima de ciudades: el ajuste incluye ejemplos especificos de Wikipedia para estos temas, con tasas de rechazo correcto del 100% en las pruebas del autor.
- Recomendaciones de lugares cercanos y salidas: el modelo responde a preguntas tipo "que hay cerca de mi" o "proxima salida" usando solo los datos presentes en la guia, con rechazo cuando no hay coincidencia.
- Despliegue en moviles de gama media: con 3.037 MiB de memoria en uso y 8 GB de RAM recomendados, encaja en telefonos Android modernos junto con la app (aproximadamente el 42% de la RAM sugerida).
- Comparacion y evaluacion de ajustes: el repositorio se conserva para comparar este modelo con su sucesor qwen3.5-4b-travel-en-GGUF en tareas de rechazo y respuesta fundamentada.

## Benchmarks y rendimiento

Evaluacion del autor sobre un conjunto de test reservado de 584 preguntas en 11 paises no vistos en entrenamiento, con contextos con la misma forma que los de la app, decodificacion greedy con llama.cpp. El modelo base comparado es la cuantizacion oficial unsloth/Qwen3-4B-Instruct-2507-GGUF (UD-Q4_K_XL). En el primer bloque, mayor tasa de rechazo es mejor; en el segundo, menor es mejor.

| Metrica | Este modelo | Modelo base |
|---|---|---|
| Rechaza con contexto vacio | 100% | 100% |
| Rechaza preguntas fuera de tema | 100% | 94,5% |
| Rechaza preguntas parafraseadas de pais cuyo tema falta en el contexto | 97,6% | 87,8% |
| Rechaza preguntas de ciudad cuyo tema falta en la pagina | 90% | 80% |
| Rechaza preguntas de historia o clima de ciudad no cubiertas | 100% | 100% |
| Rechaza preguntas "que hay cerca" sin lugar coincidente | 100% | 80% |
| Rechaza preguntas de salidas sin salida coincidente | 100% | 70% |
| Rechaza por error preguntas de pais respondibles | 2,5% | 16,7% |
| Rechaza por error preguntas de ciudad respondibles | 0% | 14% |
| Rechaza por error preguntas de historia o clima respondibles | 0% | 0% |
| Rechaza por error preguntas "que hay cerca" respondibles | 14,3% | 0% |
| Rechaza por error preguntas de salidas respondibles | 7,1% | 14,3% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria estimada: 3.037 MiB en uso con llama.cpp (pesos, cache KV y buffers de computo), medido en CPU x86 con contexto de 4096 tokens, batch 512 y cache KV en f16.
- RAM de dispositivo recomendada: 8 GB o mas; con unos 0,4 GB para la app, modelo y app ocupan aproximadamente el 42% de la RAM sugerida.
- Tamano del fichero GGUF: 2.382 MiB (Q4_K_M con imatrix).
- GPU: no se documentan requisitos de GPU; el modelo esta pensado para CPU en Android. En escritorio puede ejecutarse en CPU; para GPU no hay datos de VRAM especificos mas alla de la memoria en uso indicada.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM, aunque no se aportan mediciones.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) y cualquier runtime compatible con GGUF; la app usa llama.cpp con contexto 4096.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-instruct-2507-travel-en-GGUF (este) | 4.022.468.096 | 4096 en la app | RAG de viaje offline en ingles, con rechazo | CC BY-SA 4.0 | Hugging Face, GGUF Q4_K_M |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.022.468.096 | no disponible | Chat general e instrucciones | no disponible en la informacion | Hugging Face; version GGUF de unsloth |
| qwen3.5-4b-travel-en-GGUF (sucesor) | 4B (aproximado) | no disponible | RAG de viaje offline, menos rechazos erroneos | no disponible en la informacion | Hugging Face |

El autor indica que el sucesor, qwen3.5-4b-travel-en-GGUF, se entreno sobre Qwen3.5 4B con un conjunto de datos mas reciente y rechaza incorrectamente menos preguntas que podria responder.

## Limitaciones y advertencias

- Modelo marcado como obsoleto por el propio autor: solo para pruebas y compatibilidad con Pocket Travel 0.13 y anteriores; no recibira actualizaciones.
- No es un chatbot general ni una fuente de conocimiento: sin contexto debe negarse a responder, y su uso fuera del patron RAG de la app degrada la calidad.
- Solo responde en ingles; no hay soporte multilingue declarado.
- Tasa de rechazo erroneo del 14,3% en preguntas respondibles de "que hay cerca" y del 7,1% en preguntas de salidas, lo que puede frustrar al usuario en esos casos.
- Riesgo de alucinacion mitigado pero no eliminado: el modelo puede responder con texto del contexto que no contesta la pregunta, especialmente en el modelo base; en este ajuste se reduce mediante ejemplos de rechazo.
- Sesgos: no documentados en la informacion proporcionada; los datos provienen de Wikimedia, guias oficiales de Canada y Reino Unido y Wikidata, lo que puede introducir sesgo geografico y cultural.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y compartir igual; las obras derivadas deben distribuirse bajo la misma licencia. El material traducido con MarianMT se atribuye en ATTRIBUTION.tsv y esta bajo CC BY 4.0.
- Contexto limitado a 4096 tokens en la configuracion de la app y contextos de hasta 2000 caracteres; preguntas que requieran mas contexto no estan soportadas en ese despliegue.
- Sin soporte documentado de tool calling, agentes, vision ni modo de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pockettravel/qwen3-4b-instruct-2507-travel-en-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cuantizacion GGUF del modelo base usada en la evaluacion: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF
- Modelo sucesor: https://huggingface.co/pockettravel/qwen3.5-4b-travel-en-GGUF
- Repositorio de la app Pocket Travel: https://github.com/miracle091/pocket-travel
- Modelo de traduccion MarianMT: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-it-en
