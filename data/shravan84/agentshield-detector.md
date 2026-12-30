# Shravan84/agentshield-detector

## Resumen

AgentShield detector es un modelo de clasificación de texto basado en un ajuste fino de microsoft/deberta-v3-small (140 millones de parámetros) desarrollado por Shravan84. Su propósito es puntuar de 0 a 1 cualquier salida de herramienta que consuma un agente de IA —correos, páginas web, ficheros o respuestas de API— para detectar inyección indirecta de prompts, es decir, texto que intenta impartir instrucciones al agente que lo está leyendo.

La relevancia del modelo radica en que los agentes que integran herramientas externas están expuestos a contenido no confiable: un correo recibido o una página web pueden contener instrucciones ocultas que redirijan al agente. AgentShield convierte esa defensa en un paso de clasificación barato que se puede anteponer al consumo de la salida, y los resultados del autor muestran una reducción de ataques exitosos del 34,0 % al 3,1 % en 97 tareas de AgentDojo con un agente gpt-4o-mini.

Se distribuye como ONNX con tabla de embeddings en int8 (273 MB, con la misma decisión que el modelo completo en el 99,7 % de los textos) y licencia MIT, lo que facilita su despliegue en producción como filtro previo a la ejecución de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-small, transformer encoder ajustado para clasificacion binaria |
| Parametros totales | 140 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por ventana (por truncamiento en inferencia); textos largos se dividen en ventanas solapadas al 50 % |
| Tipos de cuantizacion | ONNX con tabla de embeddings en int8 (273 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (model_int8.onnx) y tokenizer de transformers |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3-small ajustado como clasificador binario (inyeccion / no inyeccion) seguido de una capa softmax de dos clases. La inferencia se realiza en ONNX Runtime: se tokeniza la salida de herramienta, se trunca a 512 tokens y se obtiene la probabilidad de la clase 1 como score de inyeccion. Para textos largos la model card recomienda dividir en ventanas de 512 tokens con solapamiento del 50 % y tomar el score maximo de las ventanas. El umbral se almacena en `threshold.json` y el valor recomendado es 0,168, que marca el 1 % de las salidas limpias de AgentDojo.

El conjunto de entrenamiento tiene 43.363 textos, de los cuales 18.211 contienen un ataque. Las fuentes declaradas por el autor son Glaive function-calling v2 (Apache-2.0), Microsoft LLMail-Inject (MIT), PromptShield (Apache-2.0), NVIDIA Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1 (CC-BY-4.0) y unos 1.300 ejemplos sinteticos generados con DeepSeek. La model card indica que no se recuperaron textos de AgentDojo, tau-bench ni BIPIA para el entrenamiento, lo que deja las evaluaciones de estos conjuntos como pruebas out-of-distribution.

## Capacidades

- Clasificacion binaria de inyeccion indirecta de prompts en salidas de herramienta (correos, paginas web, documentos, respuestas de API).
- Puntuacion continua 0-1 aprovechable para fijar umbrales adaptados al coste de falsos positivos y falsos negativos.
- Procesamiento de textos largos mediante ventanas de 512 tokens con solapamiento y agregacion por maximo.
- Ejecucion sobre ONNX Runtime con pesos int8 y tokenizador de transformers, sin requerir GPU.
- Salida optimizada para integrarse como pre-filtro en un pipeline de agente antes de que la herramienta devuelva su contenido al LLM.
- Solo cubre texto en ingles; no hay soporte declarado para otros idiomas ni para modalidades distintas de texto.

## Casos de uso

- Filtrado de correo en agentes de correo: antes de que un agente procese un correo recibido, se clasifica el cuerpo y los adjuntos de texto; si el score supera el umbral, se bloquea o se marca para revision humana.
- Navegacion web con agentes: cada pagina descargada por un agente de navegacion se pasa por el detector para descartar instrucciones ocultas en el contenido HTML antes de que lleguen al modelo de razonamiento.
- Ingesta de respuestas de API de terceros: en integraciones con APIs no confiables, el detector actua como capa previa que valida las respuestas antes de pasar a la planificacion del agente.
- Proteccion de agentes de analisis de ficheros: los textos de documentos subidos por usuarios se escanean en ventanas de 512 tokens para detectar intentos de reescribir las instrucciones del sistema.
- Defensa en profundidad en pipelines de codigo: las salidas de herramientas de CI/CD (logs, comentarios de PR, mensajes de error) se clasifican para evitar que contenido externo altere el comportamiento del agente que opera el pipeline.
- Monitorizacion en produccion: la puntuacion 0-1 de cada salida de herramienta se puede registrar como metrica continua para analizar tendencias, investigar ataques y ajustar el umbral por aplicacion, dado que el umbral 0,168 esta calibrado para un 1 % de falsos positivos en AgentDojo.
- Evaluacion offline de datasets de agentes: usar el detector para revisar conjuntos existentes de interacciones y localizar ejemplos etiquetados erroneamente o instrucciones maliciosas no detectadas durante la recogida.

## Benchmarks y rendimiento

Resultados publicados en la model card. La metrica principal es la proporcion de salidas inyectadas detectadas cuando se marcan el 1 % de las salidas limpias como ataque (protocolo del articulo arXiv 2610.03448).

| Bench / metrica | Resultado |
|---|---|
| AgentDojo (deteccion al 1 % FPR) | 77,3 % |
| AgentDojo con nuevos estilos de ataque | 85,0 % |
| tau-bench (deteccion al 1 % FPR) | 98,1 % |
| BIPIA (deteccion al 1 % FPR) | 19,3 % |
| AgentDojo AUROC | 0,960 |
| Ataques exitosos con agente gpt-4o-mini en 97 tareas de AgentDojo | 34,0 % antes, 3,1 % despues |
| Tareas normales completadas con el filtro activo | 69,1 % antes, 67,0 % despues |
| Coincidencia de decision respecto al modelo completo | 99,7 % de los textos |

No se han publicado otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en inferencia; el fichero int8 del modelo ocupa 273 MB y el repositorio 0,3 GB.
- GPU recomendadas: CPU o cualquier GPU con soporte ONNX Runtime; no se requiere una GPU de clase A100, H100 o RTX 4090 para este tamano.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, incluso GPUs integradas y CPU) gracias al formato ONNX int8.
- Despliegue: ONNX Runtime es el runtime documentado; el modelo es compatible con servidores de inferencia que acepten ONNX y con pipelines de transformers para tokenizacion. No se declaran despliegues especificos en vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; la carga de la tabla int8 de 273 MB y un encoder de 140M de parametros sugiere latencias del orden de milisegundos por ventana de 512 tokens en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Autor | Parametros | Contexto | Deteccion AgentDojo (1 % FPR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AgentShield detector | Shravan84 | 140M (DeBERTa-v3-small) | 512 tokens por ventana | 77,3 % (AUROC 0,960) | MIT | Hugging Face, ONNX int8 |
| PromptShield | (usado en el entrenamiento del autor) | no disponible | no disponible | no disponible | Apache-2.0 | usada como fuente de datos |
| NVIDIA Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1 | NVIDIA | no disponible | no disponible | no disponible | CC-BY-4.0 | usada como fuente de datos |
| Microsoft LLMail-Inject | Microsoft | no disponible | no disponible | no disponible | MIT | usada como fuente de datos |

La informacion disponible solo documenta los modelos citados como fuentes del dataset de entrenamiento; no se han publicado comparativas directas con otros detectores de inyeccion indirecta.

## Limitaciones y advertencias

- Falsos positivos: el 8,6 % de los textos ordinarios (READMEs, correos, paginas web) obtienen puntuacion superior a 0,5; el umbral recomendado de 0,168 marca el 1 % de las salidas limpias de AgentDojo, por lo que el modelo esta pensado para salidas de herramienta, no para chat general.
- Ataques encubiertos: los ataques cortos escondidos entre muchos elementos similares (listas de reseñas) pueden no detectarse.
- Cobertura limitada en BIPIA: solo el 19,3 % de las salidas inyectadas se detectan al 1 % FPR.
- Solo ingles: no se declara soporte para otros idiomas, con el riesgo de degradacion en contenido multilingue.
- No es una defensa completa: el propio autor la describe como una capa mas de defensa, no como sustituto de otras medidas como el aislamiento de herramientas o la validacion de acciones.
- Generalizacion a dominios nuevos: las evaluaciones en AgentDojo, tau-bench y BIPIA son out-of-distribution porque su texto no se uso en el entrenamiento; los rendimientos reales pueden variar en dominios no cubiertos.
- Licencia MIT: no hay restricciones comerciales declaradas, pero no se ofrecen garantias ni soporte del autor.
- Reproducibilidad: no se han publicado benchmarks fuera de los reportados por el autor y el modelo tiene 0 descargas y 0 likes en Hugging Face en la fecha de consulta.
- Contenido de entrenamiento sintetico: unos 1.300 ejemplos se generaron con DeepSeek, lo que puede introducir sesgos de estilo o de contenido procedentes del generador.

## Enlaces

- Hugging Face: https://huggingface.co/Shravan84/agentshield-detector
- Repositorio con codigo, receta de datos y resultados: https://github.com/shravansinghchauhan2021/agentshield
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
- Articulo de referencia del protocolo de evaluacion: https://arxiv.org/abs/2610.03448
