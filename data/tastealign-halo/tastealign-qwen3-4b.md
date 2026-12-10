# tastealign-halo/TasteAlign-Qwen3-4B

## Resumen

TasteAlign-Qwen3-4B es un ajuste fino de Qwen/Qwen3-4B-Instruct-2507 orientado a una tarea muy concreta: mantener el seguimiento de preferencias alimentarias dentro de una conversacion. El modelo intenta recordar de quien es cada preferencia, que restricciones han caducado, que ha cambiado, que ingrediente oculto infringe una norma y cuando una peticion del usuario entra en conflicto con una regla estricta. Lo publica el usuario tastealign-halo bajo licencia Apache 2.0.

El modelo parte de la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parametros totales y un repositorio de 8,1 GB en safetensors. El ajuste se realizo con LoRA (r=32, 2 epocas, semilla 42) sobre 2.977 conversaciones sinteticas generadas por openai/gpt-oss-120b mas 400 filas de HuggingFaceH4/ultrachat_200k, y los pesos LoRA se fusionaron en el modelo final.

Su relevancia es acotada pero clara: demuestra que un ajuste fino pequeno y barato sobre un modelo de 4B puede mejorar de forma medible una tarea de razonamiento con reglas y estado conversacional. Pasa del 12,7% al 53,8% de acierto en el conjunto de test de 600 items respecto al modelo base, aunque sigue sin ser apto para decisiones de alergias. El modelo es solo en ingles y su entrenamiento es sintetico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite cuantizaciones habituales GGUF/AWQ, no confirmadas para este ajuste) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, sin modificaciones estructurales: el ajuste se aplico como LoRA con rango 32 durante 2 epocas con semilla 42 y posteriormente se fusiono en los pesos base. El conjunto de entrenamiento combina 2.977 conversaciones sinteticas generadas por un modelo profesor (openai/gpt-oss-120b) centradas en preferencias alimentarias, reglas estrictas e ingredientes ocultos, mas 400 filas de HuggingFaceH4/ultrachat_200k para preservar capacidad conversacional general.

Se probo una etapa adicional de SMPO (preferencia) sobre el modelo ajustado, pero obtuvo peor resultado en validacion (49,9% frente a 53,6%), por lo que se descarto. No se documenta el numero total de tokens de entrenamiento ni la composicion exacta del dataset sintetico mas alla de la cifra de conversaciones.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Seguimiento de preferencias por persona dentro de una conversacion (de quien es cada preferencia).
- Deteccion de preferencias caducadas o modificadas a lo largo del dialogo.
- Identificacion de ingredientes ocultos que infringen una restriccion declarada.
- Deteccion de conflictos entre una peticion del usuario y una regla estricta (hard rule).
- Razonamiento con reglas explicitas proporcionadas en el prompt de sistema.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- No se documenta modo thinking ni etiquetas think en la model card.

## Casos de uso

- Asistente de planificacion de menus personalizados: el modelo puede mantener en contexto las preferencias de varios comensales y recordar de quien es cada restriccion al proponer recetas, aprovechando su entrenamiento especifico en seguimiento de preferencias.
- Filtrado de recetas por restricciones declaradas: se le puede pedir que revise una lista de ingredientes y senale cuales entran en conflicto con una regla dada, tarea para la que fue ajustado explicitamente.
- Revision de listas de la compra: el modelo detecta ingredientes ocultos que podrian infringir una preferencia (por ejemplo, derivados lacteos en productos procesados), aunque con las limitaciones de seguridad indicadas.
- Gestion de cambios de preferencia en conversaciones largas: util en prototipos de asistentes culinarios donde el usuario modifica sus restricciones a mitad de dialogo y el sistema debe actualizar el estado.
- Evaluacion de sistemas de reglas conversacionales: sirve como banco de pruebas para comparar estrategias de prompting frente a ajuste fino en tareas de razonamiento con reglas.
- Prototipado de asistentes de nutricion con supervision humana: adecuado para entornos de investigacion o demo donde un humano valida las respuestas, nunca para decisiones de alergias.
- Generacion de dialogos sinteticos etiquetados: puede emplearse para producir ejemplos de conversaciones con conflictos de reglas que alimenten otros pipelines de datos.

## Benchmarks y rendimiento

Resultados publicados en la model card (proporcion de items superados, 3 semillas, prompt de sistema `format` por defecto salvo indicacion):

| Modelo | Test set (600 items) | Gold set (77 items) |
|---|---:|---:|
| Modelo base | 12,7% | 29,4% |
| Modelo base con prompt de reglas largas | 38,3% | 38,5% |
| TasteAlign-Qwen3-4B | 53,8% | 42,4% |

Tasa de violacion de reglas estrictas en el test set: 21,4% para TasteAlign-Qwen3-4B, 24,1% para el modelo base y 27,4% para el modelo base con prompt de reglas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB solo para pesos, mas overhead de KV cache; en la practica se recomienda 10-12 GB.
- VRAM estimada en cuantizacion 8 bits: en torno a 4-5 GB; en 4 bits, en torno a 2,5-3 GB (estimaciones para el tamano de 4B, no verificadas para este ajuste concreto).
- GPU recomendadas: A100 o H100 para despliegue de produccion con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para uso individual en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion, y en 12 GB o mas en precision completa.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversion a GGUF), o transformers con safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TasteAlign-Qwen3-4B | 4,02B | no disponible | 53,8% test / 42,4% gold | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | 12,7% test / 29,4% gold | Apache 2.0 | Hugging Face |
| Modelo base con prompt de reglas largas | 4,02B | no disponible | 38,3% test / 38,5% gold | Apache 2.0 | via prompting |

No se dispone de datos de otros ajustes finos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es seguro para decisiones de alergias: aproximadamente una de cada cinco respuestas en el test set infringe una regla estricta.
- Es menos seguro que el modelo base en ingredientes ocultos (49% frente a 54%) y en preferencias actualizadas (86% frente a 91%).
- Aplica con mas frecuencia reglas que no deberian aplicarse (del 3,2% al 15,3%) y enuncia reglas estrictas que nadie proporciono (del 9,0% al 20,1%).
- La mejora sobre el prompt de reglas en el gold set es pequena y el conjunto de 77 items es demasiado reducido para confirmarla.
- Solo ingles.
- Los datos de entrenamiento son sinteticos, lo que puede introducir sesgos y artefactos del modelo profesor.
- Riesgo de alucinacion en la invencion de reglas o ingredientes no presentes en el contexto.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones de seguridad desaconsejan su uso en produccion sin supervision en dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tastealign-halo/TasteAlign-Qwen3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset auxiliar: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
