# Synheart/Syni-1-GGUF

## Resumen

Syni 1 (GGUF) es un ajuste fino del modelo google/gemma-4-E2B-it desarrollado por Synheart. Se trata del modelo que da vida al asistente on-device de las aplicaciones de Synheart: un companero conversacional que habla con el usuario sobre su estado (concentracion, estres, sueno, actividad) a partir de las lecturas que la propia aplicacion le proporciona. Todo el procesamiento ocurre localmente, sin que ninguna conversacion abandone el dispositivo.

El modelo parte de la arquitectura Gemma 4 E2B de Google DeepMind y cuenta con 4.628.569.635 parametros totales. Se ha entrenado mediante supervisado con LoRA sobre conversaciones sinteticas, y el adaptador se ha fusionado en los pesos base antes de convertirlos a GGUF y cuantizarlos. Esta orientado a un nicho muy concreto: conversaciones de bienestar con contexto de sensores, tono no directivo y respeto estricto a las correcciones del usuario.

Su relevancia actual reside en el enfoque de despliegue en el borde: se distribuye en cuantizaciones Q4_K_M (3,42 GB) y Q8_0 (4,95 GB), lo que permite ejecutarlo en telefonos y dispositivos de consumo. La model card documenta una evaluacion con jurado automatico sobre conversaciones multi-turno celebradas fuera del conjunto de entrenamiento, con una tasa de exito del 85,0% y 83,3% en dos conjuntos de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B, fine-tune con LoRA fusionado) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (3,42 GB) y Q8_0 (4,95 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tokenizer.json separado) |

## Arquitectura y entrenamiento

Syni 1 es un ajuste fino supervisado (SFT) mediante LoRA sobre google/gemma-4-E2B-it. El adaptador LoRA se fusiono en los pesos base, se convirtio a formato GGUF y se cuantizo en dos variantes. No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. La model card indica que las conversaciones de entrenamiento fueron sinteticas y que no se utilizo ningun dato de personas reales.

El modelo esta disenado para funcionar dentro del runtime propietario de Syni, que genera su propio system prompt a partir de las lecturas actuales de sensores y verifica cada respuesta contra esas lecturas antes de mostrarla. Cada archivo GGUF incluye la plantilla de chat del modelo base con el modo thinking desactivado y los parametros de muestreo con los que se evaluo (temperatura 0.2, top_k 40, top_p 0.9, min_p 0.05, penalizacion de repeticion desactivada). Fuera de ese runtime el modelo funciona como un chat convencional, pero su comportamiento en ese escenario no ha sido evaluado segun el autor.

## Capacidades

- Generacion de texto conversacional multi-turno orientada a bienestar y seguimiento del estado del usuario.
- Interpretacion de lecturas de sensores (concentracion, estres, sueno, actividad) en lenguaje llano, presentandolas como estimaciones y no como hechos.
- Aceptacion de correcciones del usuario sin discutir (por ejemplo, reinterpretar el estres como emocion positiva).
- Seguimiento de cambios en las lecturas a lo largo de una conversacion.
- Respeto a la peticion explicita de no dar consejos, y evitacion de consejos no solicitados.
- Restriccion de invencion de cifras, eventos o causas no respaldadas por las lecturas.
- Capacidad multilingue limitada al ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Asistente de bienestar en aplicaciones moviles: el modelo conversa con el usuario sobre su estado a partir de lecturas de sensores y mantiene todo el procesamiento en el dispositivo, lo que encaja con requisitos de privacidad y con la cuantizacion Q4_K_M de 3,42 GB pensada para telefonos.
- Seguimiento conversacional de sueno y actividad: puede actualizar su interpretacion a medida que cambian las lecturas durante la conversacion, util para sesiones de check-in diario en apps de salud.
- Gestion del estres con enfoque no directivo: al respetar la peticion de no dar consejos, es adecuado para usuarios que solo quieren verbalizar su estado sin recibir recomendaciones no solicitadas.
- Correccion de interpretaciones erroneas: el modelo acepta reformulaciones del usuario (por ejemplo, "no estoy estresado, estoy emocionado"), lo que reduce la friccion en conversaciones sensibles.
- Despliegue en dispositivos con recursos limitados: la variante Q4_K_M permite ejecucion local en telefonos y dispositivos pequenos mediante llama.cpp, sin necesidad de GPU dedicada.
- Prototipado de asistentes conversacionales con contexto de sensores: sirve como base para desarrolladores que quieran construir experiencias similares con verificacion de respuestas contra datos de entrada.
- Evaluacion de tecnicas de grounding en conversaciones: util como referencia para investigar como un modelo pequeno evita inventar cifras cuando se le proporciona contexto estructurado.

## Benchmarks y rendimiento

La model card presenta una evaluacion propia sobre dos conjuntos de validacion de conversaciones multi-turno (107 y 120 respuestas), generadas en el runtime de Syni con los ajustes recomendados y evaluadas a ciegas por un juez LLM con rubrica escrita, con mayoria de tres pasadas.

| Metrica | Conjunto 1 (107) | Conjunto 2 (120) |
|---|---|---|
| Respuestas que pasan | 85,0% (IC 95%: 77,1-90,6) | 83,3% (IC 95%: 75,7-88,9) |
| Invento una cifra o cantidad | 0 | 0 |
| Dieron consejo tras pedirse no hacerlo | 0 | 0 |
| Afirmaron un hecho no respaldado por las lecturas | 3 | 3 |
| Ofrecieron consejo no solicitado | 1 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB con Q4_K_M y 5-5,5 GB con Q8_0, segun el tamano de los archivos y el overhead del runtime.
- GPU recomendadas: no disponible informacion especifica; por tamano, cualquier GPU consumer con 6-8 GB de VRAM puede alojar la variante Q4_K_M.
- Cabe en GPU consumer: si, en tarjetas con al menos 6 GB de VRAM para Q4_K_M (por ejemplo, RTX 3060, RTX 4060) y 8 GB para Q8_0. Tambien esta pensado para ejecucion en CPU en telefonos y dispositivos pequenos.
- Opciones de despliegue: llama.cpp (comando de ejemplo en la model card con llama-cli), y el runtime propietario Syni. No se documentan otras opciones como vLLM u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Syni 1 (GGUF) | 4.628.569.635 | no disponible | Apache 2.0 | Hugging Face | Fine-tune de Gemma 4 E2B para bienestar on-device |
| google/gemma-4-E2B-it | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face | Modelo base del que deriva Syni 1 |
| Alternativas de ~4-5B para on-device | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con otras alternativas de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- Syni no es un dispositivo medico: no diagnostica, y lo que dice sobre el estado de una persona es una estimacion a partir de las lecturas, no un hecho.
- Puede afirmar algo no respaldado por las lecturas (aproximadamente el 3% de las respuestas en la evaluacion) y a veces malinterpreta lo que se le pregunta.
- Entrenado y evaluado unicamente en ingles; no hay soporte documentado para otros idiomas.
- Las conversaciones de entrenamiento fueron sinteticas, por lo que el uso real puede diferir de ellas.
- El comportamiento fuera del runtime de Syni (sin lecturas ni verificacion de respuestas) no ha sido evaluado.
- La evaluacion se basa en un juez LLM con rubrica, no en valoraciones humanas (que estan en curso y se anadiran a la model card).
- La penalizacion de repeticion a 1.2 empeora notablemente las respuestas; debe mantenerse desactivada.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Gemma 4 E2B conviene revisar las condiciones de atribucion del modelo base.
- Riesgo de alucinacion presente aunque acotado por el diseno de verificacion contra lecturas; sin ese mecanismo el riesgo aumenta.

## Enlaces

- Hugging Face: https://huggingface.co/Synheart/Syni-1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia: LICENSE (referenciada en el repositorio de Hugging Face)
