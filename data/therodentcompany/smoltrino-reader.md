# therodentcompany/smoltrino-reader

## Resumen

smoltrino-reader es una version podada y cuantizada del modelo smoltrino, derivada a su vez de FermionResearch/Neutrino-2, publicada por therodentcompany. Ocupa 2,6 GB en disco y esta especializada en una unica tarea: responder preguntas a partir de texto proporcionado en el contexto y abstenerse cuando la respuesta no aparece en dicho texto. No es un chatbot general: el proceso de poda elimino practicamente toda su capacidad matematica y de programacion, asi como aproximadamente la mitad de su conocimiento enciclopedico.

El modelo conserva la arquitectura de mezcla de expertos (MoE) de Neutrino-2, pero con 1.486 de sus 3.072 expertos eliminados por completo (el 62,7 % de las unidades de experto) y sin reentrenamiento posterior. Los pesos restantes son identicos bit a bit a los originales. Requiere un motor propietario del autor, smolcore 0.5.0, y solo funciona en Linux con GPU NVIDIA y Python 3.11 o superior.

Su relevancia radica en el compromiso entre tamano y rendimiento en tareas de lectura comprensiva con abstención: obtiene un 67,95 % de respuestas correctas en MuSiQue (2.000 preguntas), a 0,45 puntos de Neutrino-2 (4,80 GB) y por delante de Qwen3.5-4B (66,2 %) y Bonsai 2 9B (64,8 %), con un tamano de 2,60 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) podada, derivada de FermionResearch/Neutrino-2 |
| Parametros totales | no disponible (1.486 de 3.072 expertos eliminados; 62,7 % de unidades de experto podadas) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona textos de mas de 3.400 tokens sin confirmar) |
| Tipos de cuantizacion | no disponible (relacion base_model_relation: quantized) |
| Idiomas soportados | no disponible |
| Licencia | Fermion Community License 1.1 |
| Formato de pesos | .ncut3 (formato propietario de smolcore) |

## Arquitectura y entrenamiento

smoltrino-reader parte de smoltrino, que a su vez es una variante de Neutrino-2 de Fermion Research. La arquitectura es de mezcla de expertos: el proceso de poda elimino 1.486 de los 3.072 expertos de Neutrino-2, lo que supone el 62,7 % de todas las unidades de experto. No hubo reentrenamiento ni ajuste fino tras la poda; los pesos conservados son identicos bit a bit a los del modelo de partida. El autor selecciono el archivo final entre tres candidatos evaluandolos con el mismo conjunto de preguntas utilizado para reportar resultados, lo que puede introducir un ligero sesgo optimista en las cifras publicadas.

La poda se guio por un metodo de puntuacion de textos que, segun el autor, no esta confirmado para textos de mas de 3.400 tokens. El resultado es un modelo de 2,60 GB cuyo comportamiento se ha degradado severamente en tareas fuera de la lectura comprensiva: MMLU-Pro cae de 77,7 % a 38,7 %, MATH-500 de 96,0 % a 2,0 % y HumanEval+ de 87,0 % a 0,0 % respecto a smoltrino (3,77 GB).

## Capacidades

- Generacion de texto orientada a preguntas y respuestas sobre documentos proporcionados en el contexto.
- Deteccion de preguntas sin respuesta en el texto suministrado: el modelo esta disenado para indicar explicitamente cuando la respuesta no figura en la fuente.
- Razonamiento de tipo extractivo y multi-salto sobre el texto de entrada (evaluado con MuSiQue).
- Capacidad de abstenerse ante preguntas imposibles en mundos ficticios: 99,3 % de acierto en 2.000 preguntas de "made-up worlds".
- Capacidades muy reducidas de conocimiento general, matematicas y programacion (ver la seccion de benchmarks; no es un modelo generalista).
- Soporte de tool calling, agentes y modo de razonamiento explicito: no disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Busqueda documental con abstención: el modelo responde preguntas sobre fragmentos de politicas internas, manuales o contratos e indica cuando la informacion no esta en el texto, reduciendo respuestas inventadas en entornos donde la precision importa.
- Atencion al cliente basada en base de conocimiento: se le pasa el articulo o la ficha relevante y responde preguntas frecuentes; su tasa de abstención en preguntas sin respuesta (81,9 % en MuSiQue) permite derivar a un humano cuando no hay cobertura.
- QA sobre documentos legales o normativos: util para extraer respuestas literales o inferencias de uno o dos saltos de un reglamento o pliego, con la garantia de que el modelo no complete con conocimiento previo.
- Verificacion de contenido de informes: contrastar afirmaciones contra el texto de un informe tecnico o financiero y obtener "no aparece en el documento" cuando corresponda.
- Extraccion de informacion structurada en pipelines de lectura: al ser un modelo pequeno (2,6 GB) e inferir a unos 118 tokens por segundo en una RTX 3080, puede desplegarse en servidores modestos para resumir o responder sobre lotes de documentos.
- Sistemas RAG con control de alucinacion: combinar un recuperador de documentos con este modelo como lector; la combinacion de contexto recuperado y tendencia a la abstención reduce las respuestas no fundamentadas.
- Evaluacion de calidad de corpus de preguntas y respuestas: comprobar si una respuesta candidata esta respaldada por el texto fuente en tareas de curacion de datos.

## Benchmarks y rendimiento

Resultados publicados por el autor. En ambos conjuntos, la mitad de las preguntas no son respondibles desde el texto, de modo que abstenerse siempre daria un 50 %.

| Respuestas correctas, % | smoltrino-reader (2,60 GB) | smoltrino (3,77 GB) | Neutrino-2 (4,80 GB) | Qwen3.5-4B (2,59 GB) | Bonsai 2 9B (2,56 GB) |
|---|---|---|---|---|---|
| MuSiQue, 2.000 preguntas | 67,95 | 68,45 | 68,40 | 66,2 | 64,8 |
| Mundos inventados, 2.000 preguntas | 99,3 | no ejecutado | 99,5 | no puntuado | no puntuado |

Comparaciones estadisticas reportadas: frente a Neutrino-2 la diferencia de -0,45 puntos en MuSiQue queda dentro del intervalo de confianza del 95 % (-1,85 a +0,95). Frente a Qwen3.5-4B hay +1,75 puntos, pero con p = 0,07. Frente a Bonsai 2 9B hay +3,15 puntos con p = 0,002, antes de corregir por comparaciones multiples.

Capacidades perdidas con la poda, comparadas con smoltrino en la misma tarjeta (RTX 3080, smolcore 0.5.0):

| Respuestas correctas, % | smoltrino-reader (2,60 GB) | smoltrino (3,77 GB) |
|---|---|---|
| Conocimiento: MMLU-Pro, 300 preguntas | 38,7 | 77,7 |
| Matematicas: MATH-500, 100 preguntas | 2,0 | 96,0 |
| Programacion: HumanEval+, 100 tareas | 0,0 | 87,0 |
| Seguimiento de instrucciones: IFEval, 150 prompts | 76,7 | 90,0 |

Tasa de abstención en MuSiQue para preguntas sin respuesta: 81,9 % frente al 85,7 % de Neutrino-2.

## Requisitos de hardware

- VRAM estimada: en RTX 3080 con una conversacion y prompts cortos, la tarjeta completa uso 3,6 GB de memoria durante la inferencia (peso del archivo: 2,6 GB).
- GPUs recomendadas: el autor ha publicado mediciones en RTX 3080; cualquier GPU NVIDIA con al menos 4 GB de VRAM deberia poder ejecutarlo con smolcore, aunque no hay datos publicados para otras tarjetas.
- Cabe en GPU de consumo: si, con 3,6 GB medidos en RTX 3080.
- Opciones de despliegue: exclusivamente smolcore 0.5.0 (motor propietario del autor), sobre Linux, GPU NVIDIA y Python 3.11 o superior. No hay soporte publicado de vLLM, llama.cpp, Ollama ni TGI, dado que el formato de pesos es propio (.ncut3).
- Rendimiento observado: aproximadamente 118 tokens por segundo en RTX 3080 con una conversacion y prompts cortos.
- Arranque en frio: el primer inicio tardo 3 minutos en la maquina del autor, porque smolcore prepara optimizaciones para la GPU.
- Latencia: no disponible mas alla del dato de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tamano | MuSiQue (% correcto) | Mundos inventados (% correcto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smoltrino-reader | 2,60 GB | 67,95 | 99,3 | Fermion Community License 1.1 | Hugging Face, requiere smolcore |
| smoltrino | 3,77 GB | 68,45 | no ejecutado | no disponible | Hugging Face |
| Neutrino-2 | 4,80 GB | 68,40 | 99,5 | Fermion Community License 1.1 | Hugging Face |
| Qwen3.5-4B | 2,59 GB | 66,2 | no puntuado | no disponible | no disponible |
| Bonsai 2 9B | 2,56 GB | 64,8 | no puntuado | no disponible | no disponible |

## Limitaciones y advertencias

- No es un chatbot general: el autor advierte explicitamente de que no debe usarse como sustituto de smoltrino para tareas generales.
- Conocimiento general muy degradado: MMLU-Pro del 38,7 % frente al 77,7 % de smoltrino.
- Matematicas casi inexistentes: MATH-500 del 2,0 %.
- Programacion practicamente nula: HumanEval+ del 0,0 %; gran parte del codigo que genere no se ejecutara.
- El modelo no avisa de sus limitaciones: en preguntas de conocimiento o matematicas suele terminar con una respuesta incorrecta en lugar de abstenerse.
- Sesgo de seleccion: el archivo final se eligio entre tres candidatos evaluados con las mismas preguntas publicadas, por lo que los resultados en datos nuevos seran previsiblemente algo inferiores.
- Repeticiones: se observaron bucles de repeticion en 20 de 4.000 preguntas, algo que no ocurrio con Neutrino-2.
- Puede quedarse en bucles fuera de tareas de lectura, por ejemplo con "what is 17 times 23?" a temperatura 0.
- Menor tasa de abstención que Neutrino-2 en preguntas sin respuesta de MuSiQue (81,9 % frente a 85,7 %), lo que implica mas respuestas potencialmente no fundamentadas.
- Genera respuestas mas largas ("piensa mas") que Neutrino-2, con el coste de latencia asociado.
- El metodo de puntuacion usado para elegir la poda no esta validado para textos de mas de 3.400 tokens.
- Dependencia de un motor propietario (smolcore 0.5.0): el archivo .ncut3 no funciona con ningun otro runtime publicado.
- Solo Linux, GPU NVIDIA y Python 3.11+; sin soporte documentado para otros sistemas.
- Restricciones de licencia: Fermion Community License 1.1, la misma que Neutrino-2; revisar el archivo LICENSE.md y NOTICE antes de cualquier uso comercial.
- Relacion con Fermion Research: el modelo es trabajo independiente del autor y no esta respaldado por Fermion Research, aunque se apoye en Neutrino-2.
- Idiomas soportados no declarados: no hay informacion sobre el rendimiento en castellano u otros idiomas.
- Descargas y likes registrados en el momento de la consulta: 0 y 0; no hay validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/therodentcompany/smoltrino-reader
- Modelo base smoltrino: https://huggingface.co/therodentcompany/smoltrino
- Modelo base Neutrino-2: https://huggingface.co/FermionResearch/Neutrino-2
- Motor smolcore: https://github.com/therodentcompany/smolcore
- Licencia (LICENSE.md): https://huggingface.co/therodentcompany/smoltrino-reader/blob/main/LICENSE.md
- Aviso legal (NOTICE): https://huggingface.co/therodentcompany/smoltrino-reader/blob/main/NOTICE
