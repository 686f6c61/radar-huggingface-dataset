# pythonWsr/seart-s1

## Resumen

Seart S1 es un modelo de lenguaje de tipo TinyLM y nivel de caracteres, entrenado desde cero por el autor pythonWsr (con publicacion atribuida a Beijing Jima Zhilian Technology Center). Con aproximadamente 2,53 millones de parametros, 5 capas, dimension de modelo 192, 4 cabezas de atencion y dimension de feed-forward de 768, esta disenado para generacion de texto en chino a nivel de caracter. Su contexto maximo es de 128 caracteres y su vocabulario es un vocabulario de caracteres definido en `checkpoint/vocab.json`.

El modelo resuelve un problema muy acotado: ofrecer un modelo conversacional gratuito y ejecutable en CPU, sin depender de ningun modelo base preentrenado ni de GPU. La variante S1Flash reutiliza exactamente los mismos pesos (`checkpoint/ckpt.pt`) y solo cambia el system prompt y la estrategia de inferencia (con cache KV) para adoptar una personalidad de chat rapida. El entrenamiento se realizo durante 1848 pasos sobre un corpus formado por semillas escritas a mano y texto sintetizado por programas.

Es relevante ahora como ejemplo extremo de modelo minimo, reproducible y autoentrenado, util para experimentar con arquitecturas transformer a nivel de caracter y para despliegues en entornos sin acelerador. No debe confundirse con S2/S2Pro, que son modelos de tool calling basados en Qwen3-0.6B y se publican en un repositorio separado (`seart-s2-0.6b`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer TinyLM, 5 capas, d_model 192, 4 cabezas, d_ff 768 |
| Parametros totales | Aproximadamente 2,53 M (2.53M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 caracteres |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en `ckpt.pt` de PyTorch) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint (`checkpoint/ckpt.pt`), con estado de entrenamiento, modelo y optimizador |

## Arquitectura y entrenamiento

Seart S1 es un transformer de tipo TinyLM a nivel de caracter, con 5 capas, dimension de modelo de 192, 4 cabezas de atencion y dimension de feed-forward de 768. El tokenizador es un `CharTokenizer` que opera sobre un vocabulario de caracteres almacenado en `checkpoint/vocab.json`. La longitud de contexto es de 128 caracteres, lo que limita la generacion a continuaciones cortas.

El modelo se entreno desde cero sin usar ningun modelo base preentrenado, durante 1848 pasos, sobre un corpus compuesto por semillas escritas manualmente y texto generado sinteticamente por programas. No se documenta en la model card el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. El checkpoint distribuido incluye el estado del optimizador, lo que permite reanudar el entrenamiento. La variante S1Flash no dispone de pesos propios: reutiliza `ckpt.pt` y aplica un system prompt de chat rapido junto con cache KV en el worker de inferencia.

## Capacidades

- Generacion de texto en chino a nivel de caracter, orientada a continuacion de textos.
- Continuacion de texto a partir de un inicio en chino (modo S1 base).
- Conversacion simple y respuestas de seguimiento mediante system prompt en modo S1Flash.
- Escritura basica y traduccion, segun la model card.
- Ejecucion en CPU sin GPU ni dependencias de modelos base.
- Servicio mediante worker persistente (`seart_worker.py`) con protocolo JSON por stdin/stdout.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes.
- No soporta vision, audio ni otras modalidades.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Generacion de continuaciones de texto en chino para prototipos: el modelo puede completar inicios de frase en aplicaciones de demostracion gracias a su contexto de 128 caracteres y su ejecucion en CPU.
- Chat de acompanamiento en entornos sin GPU: S1Flash permite mantener intercambios conversacionales simples en dispositivos de bajos recursos, usando el mismo checkpoint que S1.
- Experimentacion academica con transformers a nivel de caracter: el codigo (`model.py`, `inference.py`) y el checkpoint permiten estudiar el entrenamiento desde cero de un TinyLM con 1848 pasos documentados.
- Pruebas de integracion de workers persistentes: `seart_worker.py` expone el modelo mediante un protocolo JSON por stdin/stdout, util para validar arquitecturas de servicio ligeras.
- Generacion de texto sintetico de apoyo en pipelines de datos: el modelo puede producir continuaciones cortas en chino para aumentar corpus de prueba en tareas de baja exigencia.
- Educacion y demostraciones de inferencia autoregresiva: su tamano (2,53 M de parametros) permite inspeccionar el proceso de decodificacion y el uso de cache KV en un entorno controlado.
- Pruebas de personalidad mediante system prompt: S1Flash demuestra como un mismo conjunto de pesos puede comportarse de forma distinta cambiando solo el prompt de sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para ejecutarse en CPU y, con 2,53 M de parametros, su huella de memoria es muy reducida.
- GPU recomendadas: no disponible; no se requiere GPU.
- Cabe en GPU de consumo: si, aunque no es necesario; el modelo puede ejecutarse integramente en CPU.
- Opciones de despliegue: inferencia directa con PyTorch (`s1/inference.py`) y worker persistente `seart_worker.py` con protocolo JSON por stdin/stdout. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la model card indica que S1Flash es mas rapido gracias al cache KV, sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada. Como referencia dentro del mismo autor, S2/S2Pro son modelos de tool calling basados en Qwen3-0.6B publicados en otro repositorio (`seart-s2-0.6b`), con un orden de magnitud mayor de parametros y capacidades distintas; no se incluyen sus pesos en este repositorio.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Seart S1 / S1Flash | Aproximadamente 2,53 M | 128 caracteres | Apache-2.0 | Hugging Face (`pythonWsr/seart-s1`) |
| Seart S2 / S2Pro | No disponible en esta ficha (base Qwen3-0.6B) | No disponible | No disponible | Hugging Face (`pythonWsr/seart-s2-0.6b`) |
| Alternativas de TinyLM a nivel de caracter | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Capacidad muy limitada: al ser un modelo a nivel de caracter de 2,53 M de parametros, no realiza问答 abierto de dominio general, razonamiento multi-paso ni generacion de codigo.
- Contexto de solo 128 caracteres, insuficiente para conversaciones largas o documentos.
- Solo soporta chino; no se documenta soporte multilingue.
- Riesgo elevado de alucinacion y de respuestas factualmente incorrectas, especialmente en S1Flash, cuya model card advierte que la precision factual es limitada.
- El entrenamiento se basa en semillas escritas a mano y texto sintetico, lo que puede introducir sesgos y artefactos del generador sintetico.
- No dispone de tool calling, agentes ni modalidades adicionales.
- La licencia Apache-2.0 permite uso comercial, modificacion y redistribucion, con las obligaciones habituales de atribucion y aviso de cambios.
- La model card indica que el copyright pertenece al autor original y que la cuenta solo协助 subida y alojamiento; conviene revisar `UPLOAD_NOTICE.md` antes de reutilizarlo.
- El repositorio tiene un tamano de 0.0 GB segun Hugging Face, lo que sugiere que los pesos pueden no estar presentes o son extremadamente pequenos; verificar la disponibilidad real de `checkpoint/ckpt.pt` antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/pythonWsr/seart-s1
- Repositorio S2/S2Pro: https://huggingface.co/pythonWsr/seart-s2-0.6b
- Aviso de subida: ./UPLOAD_NOTICE.md (relativo al repositorio)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
