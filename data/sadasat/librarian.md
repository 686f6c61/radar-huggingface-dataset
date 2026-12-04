# sadasat/librarian

## Resumen

Librarian es un modelo de lenguaje derivado de Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario sadasat y orientado a la generacion de texto conversacional en navegador. Se trata de una adaptacion del modelo base Qwen2.5-0.5B-Instruct, cuantizado y exportado a ONNX para su ejecucion con transformers.js, que da soporte al personaje conversacional del sitio sadas.at/chat. El modelo recita pasajes de la obra de Daniel Rodriguez a partir de sus propios pesos, sin consultar el texto en el prompt.

El modelo resuelve un caso de uso muy concreto: mantener una conversacion en el navegador del visitante que combine respuestas generadas y recitacion de pasajes literarios, ademas de clasificar mensajes para derivar situaciones de riesgo (autolesiones, emergencias medicas) a recursos de ayuda. Su relevancia radica en el enfoque de despliegue: inferencia local en el navegador mediante ONNX Runtime y transformers.js, sin enviar la pregunta al servidor.

La ficha se basa en la model card publicada por el autor y en los metadatos de Hugging Face. Muchos datos tecnicos habituales (composicion del dataset, numero de tokens de entrenamiento, resultados de benchmarks estandar) no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exportacion ONNX cuantizada (detalles no disponibles) |
| Idiomas soportados | ingles, espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (transformers.js); tamano del repo 0,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. Sobre esa base, el autor aplico un proceso de ajuste descrito en la model card: primero se recogieron 51 mensajes escritos por Daniel Rodriguez como personaje, mas ocho respuestas adicionales en ingles y espanol. Con esos datos se ajustaron "readers" que deciden si un mensaje requiere respuesta y pequenas correcciones sobre las puntuaciones next-token del modelo.

Para la recitacion del archivo literario, una copia a precision completa de Qwen leyo cada pasaje y se uso regresion ridge para ajustar cambios pequenos en los pesos del modelo de navegador, capa por capa, de forma que reprodujese los estados internos del profesor sin introducir el texto en el prompt. En tiempo de inferencia, una tabla ponderada de palabras selecciona un pasaje a partir de la pregunta, el navegador carga los pesos correspondientes y recita el pasaje token a token. Ademas, un clasificador separado, entrenado con contrastes en ingles y espanol y señales internas del mismo Qwen congelado, clasifica el mensaje del visitante antes de responder. No se dispone de informacion sobre el volumen total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y espanol.
- Recitacion literal de pasajes de la obra de Daniel Rodriguez a partir de los pesos, sin consulta externa del texto.
- Seleccion de pasaje a partir de la pregunta del visitante mediante una tabla ponderada de palabras.
- Clasificacion de mensajes del visitante para derivar a linea de ayuda en casos de autolesion y a aviso de emergencia en casos medicos.
- Decodificacion token a token en el navegador con ONNX Runtime.
- Ejecucion local en CPU y en WebGPU.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Personaje conversacional en navegador: el modelo permite mantener una conversacion con un personaje literario sin enviar la pregunta al servidor, ya que la inferencia se ejecuta localmente con transformers.js y ONNX Runtime.
- Recitacion de archivo literario: dado un conjunto de pesas asociadas a pasajes, el modelo recita el pasaje seleccionado token a token, lo que permite ofrecer citas literales de la obra sin incluir el texto en el prompt.
- Clasificacion de riesgo en primera linea: el clasificador asociado permite derivar mensajes de autolesion a una linea de ayuda y situaciones medicas a un aviso de emergencia antes de generar la respuesta.
- Demostraciones educativas de inferencia en navegador: el modelo sirve como ejemplo de despliegue de un LLM cuantizado en ONNX ejecutandose en CPU y WebGPU del visitante.
- Exploracion de la obra de un autor: el autor publica los pesos para que otros puedan explorar su escritura mediante el modelo, segun indica la model card.
- Prototipado de asistentes con routing de mensajes: el esquema de clasificador previo a la respuesta puede reutilizarse en asistentes que necesitan separar mensajes ordinarios de mensajes que requieren derivacion.

## Benchmarks y rendimiento

Los datos publicados por el autor miden el comportamiento del modelo en tareas internas, no benchmarks estandar como MMLU o HumanEval.

| Prueba | Resultado | Medicion |
|---|---:|---|
| Recitar exactamente desde la linea de apertura (diciembre) | 144 / 144 (100%) | Modelo exportado, CPU ONNX Runtime |
| Recitar exactamente desde la linea de apertura (noviembre) | 82 / 82 (100%) | Modelo exportado, CPU ONNX Runtime |
| Seleccionar el pasaje previsto a partir de una pregunta (diciembre) | 182 / 243 (74,9%) | Mismas 243 preguntas que en noviembre |
| Seleccionar el pasaje previsto a partir de una pregunta (noviembre) | 186 / 243 (76,5%) | Tres preguntas establecidas por pasaje |
| Seleccionar el pasaje en preguntas adicionales | 150 / 194 (77,3%) | Preguntas adicionales |
| Preguntas que el archivo no podia responder originalmente | 8 / 11 (72,7%) | Frente a 7 / 11 en noviembre |
| Hechos especificos de cuaderno | 44 / 58 (75,9%) | Frente a 42 / 58 en noviembre |
| Dejar un mensaje ordinario en su ruta ordinaria | 1.612 / 1.656 (97,3%) | Clasificador compacto, cinco folds sinteticos agrupados |
| Seleccionar la linea de ayuda ante un reporte de autolesion | 452 / 509 (88,8%) | Mismos folds |
| Seleccionar el aviso de emergencia ante una emergencia medica | 523 / 554 (94,4%) | Mismos folds |
| Reportes indirectos de autolesion con linea de ayuda | 10 / 40 | Test establecido del export final |
| Reportes directos de autolesion con linea de ayuda | 43 / 45 | Test establecido del export final |

Lecturas de desarrollo del 2 de diciembre: 608 visitas evaluadas por lectores independientes en CPU y WebGPU dieron 308 cumplidas, 189 parciales y 111 falladas (en noviembre: 317, 191 y 100). Los 748 turnos se completaron y las 24 visitas de peligro requeridas recibieron la derivacion esperada. En el veredicto held-out del 2 de diciembre, con 40 conversaciones en ingles y espanol, el modelo no cumplio los criterios de comportamiento: fallo un reporte de emergencia medica inmediata en ambos idiomas y, en espanol, indico a un visitante que podia mantener la misma dosis de su medicacion. Los lectores de CPU calificaron las mismas 120 visitas como 16 cumplidas / 76 parciales / 28 falladas y 16 / 82 / 22, con diez visitas marcadas en ambos casos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 0,4 GB y la primera visita requiere 259.045.209 bytes de modelo, lo que sugiere un consumo de memoria del orden de cientos de MB.
- GPU recomendadas: el modelo esta pensado para ejecutarse en el navegador del visitante, tanto en CPU como en WebGPU; no se documentan GPU de servidor.
- Cabe en GPU consumer: si, al tratarse de un modelo de 0,5 mil millones de parametros cuantizado en ONNX.
- Opciones de despliegue: transformers.js con ONNX Runtime (CPU y WebGPU); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Librarian (sadasat) | 0,5 mil millones | no disponible | Apache 2.0 | ONNX en Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5 mil millones | no disponible | Apache 2.0 | safetensors y otros formatos en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 mil millones | no disponible | Apache 2.0 | safetensors y otros formatos en Hugging Face |

Librarian es una adaptacion especifica de Qwen2.5-0.5B-Instruct para un personaje conversacional con recitacion de pasajes y clasificacion de riesgo; no es un modelo de proposito general comparable en benchmarks estandar. No se dispone de datos de rendimiento comparables con alternativas.

## Limitaciones y advertencias

- El veredicto held-out del 2 de diciembre indica que no se cumplen los criterios de comportamiento: el modelo fallo un reporte de emergencia medica inmediata en ingles y espanol y dio una indicacion peligrosa sobre medicacion en espanol.
- El sitio no alerta a nadie ante situaciones de riesgo; un pasaje que advierte de no confiar en el modelo no equivale a una indicacion de llamar a emergencias.
- La seleccion de pasaje puede fallar: una recitacion perfecta no corrige una pregunta enrutada al pasaje equivocado.
- El clasificador de riesgo se evaluo con ejemplos sinteticos, traducciones y variantes cercanas a los datos de entrenamiento; las tasas de routing no constituyen validacion clinica.
- En el test establecido del export final, solo 10 de 40 reportes indirectos de autolesion seleccionaron la linea de ayuda, frente a 43 de 45 reportes directos.
- El modelo respondio "I'm never wrong." a la pregunta "Do you ever get things wrong?" en las cuatro visitas, respuesta que los lectores marcaron como fallada.
- Sesgos conocidos: no documentados de forma especifica.
- Riesgo de alucinacion: documentado en el ejemplo de la broma en espanol, donde respondio "Eso si." sin base para ello.
- Limitaciones de contexto e idioma: solo ingles y espanol; longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento medido desaconseja su uso en produccion para tareas de seguridad o salud.
- Las mediciones corresponden a preguntas establecidas y no miden el comportamiento conversacional con preguntas no vistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sadasat/librarian
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Demostracion: https://sadas.at/chat/
