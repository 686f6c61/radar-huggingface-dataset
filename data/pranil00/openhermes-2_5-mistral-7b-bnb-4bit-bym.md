# pranil00/OpenHermes-2_5-Mistral-7B-bnb-4bit-BYM

## Resumen

OpenHermes-2_5-Mistral-7B-bnb-4bit-BYM es un modelo derivado del conocido OpenHermes-2.5-Mistral-7B, publicado por el usuario pranil00 bajo el identificador `pranil00/OpenHermes-2_5-Mistral-7B-bnb-4bit-BYM`. Se trata de una variante "abliterated", es decir, un modelo al que se le ha aplicado una tecnica de ablacion de direcciones de activacion para eliminar el comportamiento de rechazo (refusal) aprendido durante el alineamiento. El autor lo genera de forma autonoma mediante su herramienta Break Your Model (BYM), que implementa lo que denomina Arbitrary-Rank Ablation (ARA).

La relevancia de este tipo de artefactos es doble. Por un lado, sirve como material de investigacion sobre seguridad y alineamiento: permite estudiar como se distribuyen las representaciones internas del rechazo en un transformer de 7B y hasta que punto se pueden eliminar sin reentrenar. Por otro lado, es un ejemplo de publicacion de pesos derivados con licencia Apache 2.0, lo que plantea cuestiones sobre la trazabilidad de los modelos abliterated y su uso comercial.

El modelo parte de la arquitectura Mistral-7B (transformer decoder-only denso, 7.000 millones de parametros, contexto de 32.000 tokens en la version original) y conserva el formato de pesos safetensors en cuantizacion 4 bits (bnb-4bit segun el nombre). El repositorio ocupa 0,2 GB, lo que es coherente con pesos cuantizados a 4 bits de un modelo de 7B. No se han publicado resultados de evaluacion ni detalles del dataset de ablacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Mistral-7B) |
| Parametros totales | 7.000 millones (aproximado, segun el modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Mistral-7B soporta 32.000 tokens |
| Tipos de cuantizacion | 4 bits (bnb-4bit, segun el nombre del repositorio); safetensors |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un derivado del OpenHermes-2.5-Mistral-7B, que a su vez es un fine-tuning del Mistral-7B sobre el dataset OpenHermes 2.5. La innovacion de esta variante no esta en el entrenamiento supervisado ni en el RLHF, sino en la ablacion post-hoc: el autor aplica Arbitrary-Rank Ablation (ARA), una tecnica que identifica y sustrae direcciones en el espacio de activaciones asociadas al comportamiento de rechazo. El resultado es un modelo que conserva las capacidades del original pero con la negativa a responder reducida o eliminada.

Segun la model card, la ablacion se realizo sobre los pesos base extraidos y se ejecuto en Apple Silicon con backend Metal (mps). No se especifica el numero de tokens de entrenamiento adicionales (probablemente ninguno, al ser una intervencion sobre pesos), la composicion del dataset de calibracion de la ablacion ni los hiperparametros (rango de la ablacion, capas afectadas). Tampoco se documenta si se aplico decodificacion especulativa, atencion lineal u otras optimizaciones. La cuantizacion a 4 bits se realizo presumiblemente con bitsandbytes, aunque no se detalla la configuracion exacta (por ejemplo, NF4 o FP4).

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del fine-tuning de OpenHermes 2.5.
- Razonamiento basico y respuesta a instrucciones en ingles principalmente (idiomas no confirmados).
- Generacion de codigo y matematicas a nivel de un modelo de 7B, sin garantias de evaluacion publicadas.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Mistral-7B no lo incluye de forma nativa y OpenHermes 2.5 tampoco lo declara.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas.
- Capacidad especial: eliminacion del comportamiento de rechazo (refusal removal) mediante ablacion, orientada a investigacion de seguridad.
- No dispone de vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar la geometria de las representaciones de rechazo comparando activaciones con el modelo base no abliterated, y evaluar si la ablacion degrada otras capacidades.
- Analisis de robustez de filtros de seguridad: se puede usar como caso de prueba para medir si los clasificadores de contenido y las politicas de moderacion detectan respuestas que un modelo alineado rechazaria.
- Experimentos de interpretabilidad: al ser una intervencion de rango arbitrario, sirve para reproducir y validar la tecnica ARA en un transformer de 7B y comparar con otras tecnicas de abliteration.
- Docencia y formacion: util como ejemplo practico de que es la ablacion de direcciones y como se aplica sobre pesos existentes sin reentrenamiento.
- Evaluacion de herramientas de cuantizacion: al estar en bnb-4bit, permite medir la perdida de calidad frente al modelo en fp16 en tareas de generacion libre.
- Pruebas de despliegue en hardware Apple Silicon: la model card indica ejecucion en mps, por lo que sirve para validar pipelines de inferencia en Mac con Metal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, ni comparaciones con el modelo base. Tampoco se documenta el impacto de la ablacion sobre el rendimiento en tareas estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado a 4 bits, los pesos ocupan aproximadamente 3,5-4 GB; con overhead de activaciones y cache KV, se estiman 5-6 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, A10, L4). Para contextos largos conviene 12-16 GB (RTX 4080, A100 40 GB).
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con cuantizacion 4 bits; en Apple Silicon con memoria unificada de 8 GB en adelante (la model card menciona ejecucion en mps).
- Opciones de despliegue: llama.cpp y Ollama si se convierte a GGUF; vLLM y TGI requieren pesos en safetensors y soporte de cuantizacion bnb (vLLM soporta AWQ/GPTQ, no bnb de forma nativa en todas las versiones); transformers con bitsandbytes es la via mas directa dado el formato del repo.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del backend. En una RTX 4090 con 4 bits se puede esperar un throughput del orden de decenas de tokens por segundo, pero no hay mediciones publicadas para este artefacto concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| pranil00/OpenHermes-2_5-Mistral-7B-bnb-4bit-BYM | ~7B | no disponible (base 32k) | Apache 2.0 | Abliterated con ARA, cuantizado 4 bits |
| OpenHermes-2.5-Mistral-7B (original) | ~7B | 32k | Apache 2.0 | Modelo base alineado, sin ablacion |
| Mistral-7B-v0.1 | ~7B | 32k | Apache 2.0 | Modelo fundacional sin fine-tuning de instrucciones |
| Otras variantes abliterated de Mistral-7B | ~7B | 32k | Apache 2.0 | Multiples en el ecosistema; sin benchmarks comparativos publicados para este artefacto |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina el comportamiento de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o ilegal; no debe desplegarse en produccion orientada a usuarios sin filtros externos.
- Riesgo elevado de alucinacion, inherente a los modelos de 7B y agravado por la falta de evaluacion publicada tras la ablacion.
- No hay documentacion sobre idiomas soportados ni sobre el impacto de la ablacion en capacidades multilingues.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad sobre el comportamiento del modelo derivado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; la model card es minima.
- El formato bnb-4bit puede no ser compatible con todos los backends de inferencia (vLLM, TGI) sin conversion previa.
- La fecha de creacion indicada (2026-11-29) es posterior a la fecha actual y debe tratarse con cautela; puede ser un error de metadatos del repositorio.
- El repositorio tiene 0 descargas y 0 likes, por lo que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/OpenHermes-2_5-Mistral-7B-bnb-4bit-BYM
- Herramienta Break Your Model: https://github.com/PranilShah-08/break-your-model
- Modelo base OpenHermes-2.5-Mistral-7B: https://huggingface.co/teknium/OpenHermes-2.5-Mistral-7B
- Modelo fundacional Mistral-7B: https://huggingface.co/mistralai/Mistral-7B-v0.1
