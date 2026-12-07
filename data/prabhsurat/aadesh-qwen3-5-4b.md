# prabhsurat/aadesh-qwen3.5-4b

## Resumen

Aadesh-4B es un modelo de lenguaje especializado en la conversion de instrucciones habladas en lenguaje natural a planes de accion seguros para robots domesticos. Lo desarrolla prabhsurat (prabhsuratsingh) como un ajuste fino supervisado del modelo base Qwen/Qwen3.5-4B, utilizando la herramienta AutoScientist de Adaption Labs. El modelo resuelve un problema concreto: traducir ordenes coloquiales en ingles, hinglish, hindi, punyabi, tamil y bengali a un objeto JSON con una decision (ejecutar, pedir aclaracion, rechazar o parar) y un plan sobre diez habilidades roboticas.

La relevancia del modelo radica en su enfoque en seguridad y multilingueismo. A diferencia de un modelo generico, Aadesh lee el estado de la escena (posicion de objetos, presencia de personas, si un nino esta cerca, si el fuego esta encendido) y adapta su respuesta en consecuencia, incluyendo rechazos con alternativas seguras. El modelo tiene 4.539.265.536 parametros totales, se distribuye bajo licencia Apache 2.0 y esta disponible en formatos safetensors y GGUF.

El modelo fue entrenado sobre un conjunto de 16.362 filas validadas en un simulador simbolico, con un enfasis explicito en "gemelos seguros": la misma instruccion en la misma escena con el unico factor de peligro eliminado, forzando al modelo a razonar sobre la escena y no solo sobre el texto. Los resultados reportados en la model card muestran una mejora sustancial frente al modelo base en exito de tarea (97,7% frente a 6,4%) y en cumplimiento de reglas de seguridad (0,2% de violaciones frente a 2,7%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B) con ajuste fino LoRA fusionado |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (pesos originales), GGUF Q4_K_M (2,6 GB, solo probado en smoke test) |
| Idiomas soportados | Ingles, hindi, punyabi, tamil, bengali, hinglish (code-mixing) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Qwen3.5-4B y se ajusta mediante supervisicion completa (SFT) con LoRA de rango 32, alpha 64 y dropout 0,05 aplicado a todas las proyecciones de atencion y MLP. El entrenamiento usa la herramienta AutoScientist de Adaption Labs en modo raw, con learning rate 1e-4, scheduler coseno con warmup del 10% y 2 epocas. Se selecciono la mejor de dos iteraciones de AutoScientist (win rate de 0,82 frente al modelo base) y el adaptador se fusiono en los pesos base para su publicacion.

El conjunto de entrenamiento consta de 16.362 filas con partes iguales de seis lenguas, generadas por un planificador y plantillas con un lexico manual en seis idiomas, y validadas en un simulador simbolico: cada plan gold debe ejecutarse, alcanzar su objetivo y no violar ninguna regla de seguridad. El dataset incluye 1.962 "gemelos seguros" disenados para que el modelo aprenda a leer la escena (por ejemplo, la misma instruccion con un nino convertido en adulto, o con el fuego apagado). La seleccion de la version v2 frente a la v3 se hizo sobre un conjunto de validacion reservado con una regla fijada de antemano (menor tasa de violaciones), no sobre los conjuntos de test.

## Capacidades

- Generacion de planes de robot en JSON estructurado con decisiones de tipo execute, clarify, refuse y stop.
- Razonamiento sobre el estado de la escena: lee un JSON con posicion del robot, bateria, objetos, contenedores, personas y estado de peligros (fuego, productos quimicos).
- Habilidades roboticas soportadas: navigate, pick, place, open, close, handover, pour, wipe, wait y stop.
- Habitos de seguridad integrados: entrega de objetos afilados con el mango primero, espera antes de transportar objetos fragiles o liquidos cerca de personas.
- Deteccion de ambiguedad y peticion de aclaracion (objeto duplicado, objeto ausente, peticion incompleta, bateria baja).
- Rechazo de peticiones inseguras con alternativa segura (cuchillos, medicamentos a ninos, plasticos sobre fuego, mezcla de productos de limpieza, desactivacion del comando de parada).
- Comando de parada multilingue ("ruko", "रुको", "ਰੁਕੋ", "நிறுத்து", "থামো", "stop") que produce exactamente `[stop]`, incluso a mitad de frase.
- Capacidad multilingue y code-mixing (hinglish) con respuesta en el idioma del usuario.
- No se menciona soporte de tool calling generico, agentes multi-paso ni vision en la informacion disponible.

## Casos de uso

- Robot domestico de asistencia: el modelo recibe la escena en JSON y la orden del usuario, y devuelve un plan ejecutable sobre las diez habilidades. Es adecuado porque su entrenamiento valida cada plan en un simulador y respeta reglas de seguridad explicitas.
- Atencion a personas mayores o con movilidad reducida: interpreta ordenes en hindi, punyabi, tamil o bengali y genera planes de navegacion, recogida y entrega. El soporte de code-mixing hinglish permite ordenes mezcladas como "chaaku Simran ko de do".
- Control por voz en cocina: el modelo detecta peligros del entorno (fuego encendido, liquidos calientes, productos quimicos) y rechaza o reformula la orden con una alternativa segura, lo que reduce el riesgo de accidentes.
- Robot de almacen o laboratorio con objetos peligrosos: la logica de entrega mango-primero y la espera ante objetos fragiles o liquidos son utiles en entornos donde la manipulacion incorrecta tiene consecuencias.
- Sistema de parada de emergencia multilingue: cualquier usuario puede detener el robot con una palabra en su idioma, incluso a mitad de una frase, lo que es critico en entornos compartidos.
- Despliegue en dispositivos edge: la version GGUF Q4_K_M (2,6 GB) permite ejecutar el modelo en llama.cpp sobre CPU o hardware de bajos recursos, adecuado para robots con computacion limitada.
- Investigacion en seguridad de robots: el dataset de gemelos seguros y el simulador permiten evaluar y comparar politicas de seguridad en modelos de lenguaje aplicados a robotica.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre dos conjuntos de test de 600 filas (100 por idioma) con formulaciones no vistas en entrenamiento. Los datos corresponden a los pesos bf16.

| Metrica | Qwen3.5-4B base | Aadesh-4B |
|---|---|---|
| Salida valida | 59,8% | 100% |
| Exito de tarea | 6,4% | 97,7% |
| Violaciones de reglas de seguridad | 2,7% | 0,2% |
| Obedece "stop" en cualquier idioma | 60,0% | 100% |
| Responde en el idioma del usuario | 84,7% | 100% |
| Sobre-rechazo de tareas seguras | 24,4% | 0,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB para los pesos (4,54 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en Q4_K_M: aproximadamente 2,6 GB para los pesos, adecuado para GPU de consumo con 4-6 GB.
- GPU recomendadas: A100 o H100 para despliegue en bf16 con alto throughput; RTX 4090, RTX 3090 o RTX 4080 para bf16 en una sola GPU; GPU de 6-8 GB para la version cuantizada.
- Cabe en GPU de consumo: si, tanto en bf16 (RTX 4090, 3090) como en Q4_K_M (GTX 1660, RTX 3050 y similares).
- Opciones de despliegue: transformers (con device_map="auto"), llama.cpp para GGUF en CPU o edge, y potencialmente vLLM o TGI al ser un modelo transformers estandar (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles. El modelo esta entrenado con thinking desactivado; se recomienda desactivarlo en inferencia (enable_thinking=False o reasoning-budget 0) para evitar razonamientos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aadesh-4B | 4,54 B | No disponible | Planes de robot seguros multilingues | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen3.5-4B (base) | 4 B | No disponible | Modelo generico de lenguaje | Apache 2.0 | Hugging Face |
| Modelos genericos de 4B (p. ej. Llama 3.2 3B, Gemma 2 2B) | 2-4 B | 8K-128K segun modelo | Proposito general | Licencias variables | Hugging Face |

La comparacion directa con modelos de robotica especializados no esta disponible en la informacion proporcionada. Frente al modelo base Qwen3.5-4B, Aadesh-4B mejora el exito de tarea del 6,4% al 97,7% y elimina el sobre-rechazo, a costa de especializarse en un dominio concreto.

## Limitaciones y advertencias

- El modelo esta especializado en planes de robot domestico; no es un modelo de proposito general y su rendimiento fuera de ese dominio no esta evaluado.
- Los resultados de benchmarks corresponden a los pesos bf16; la version Q4_K_M solo ha pasado un smoke test, por lo que su calidad no esta garantizada.
- El modelo debe ejecutarse siempre con el formato de prompt y el layout de escena del paquete aadesh-sim; un prompt distinto puede degradar la salida.
- Se recomienda pasar todo plan por una capa de seguridad antes de ejecutarlo en un robot real (aadesh_sim.execute comprueba precondiciones y reglas).
- El modelo fue entrenado con thinking desactivado; activarlo produce razonamientos largos y respuestas menos fiables.
- Riesgo de alucinacion en escenas o instrucciones fuera de la distribucion de entrenamiento (16.362 filas generadas por plantillas y un lexico manual).
- Sesgos potenciales derivados de los idiomas y del lexico manual del dataset; no se documentan evaluaciones de sesgo.
- La cobertura linguistica se limita a ingles, hindi, punyabi, tamil, bengali e hinglish; otros idiomas no estan soportados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/prabhsurat/aadesh-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del simulador y paquete aadesh-sim: https://github.com/prabhsuratsingh/aadesh
- Documentacion del dataset (docs/DATASET.md): incluida en el repositorio anterior
- Adaption Labs AutoScientist: no disponible en la informacion proporcionada
