# sreenathsree1578/mivo-decision-model-lfm

## Resumen

Mivo decision model (LFM2.5-1.2B) es un ajuste fino mediante LoRA de LiquidAI/LFM2.5-1.2B-Instruct, publicado por el usuario sreenathsree1578 en Hugging Face. El modelo est\u00e1 orientado a la toma de decisiones en agentes web: decide la siguiente acci\u00f3n que debe ejecutar un agente autom\u00e1tico al navegar por p\u00e1ginas web, con \u00e9nfasis en la correcci\u00f3n de la acci\u00f3n y en la ausencia de acciones da\u00f1inas.

El autor lo distribuye empaquetado como GGUF cuantizado en Q4_0 (con fichero iMatrix disponible), con soporte declarado para llama.cpp y Android. El repositorio ocupa 3,0 GB e incluye pesos en safetensors, GGUF y adaptadores LoRA. Seg\u00fan la model card, el ajuste se realiz\u00f3 con un procesador concreto del autor, con un rendimiento de aproximadamente 0,85 s por paso y 188 tokens le\u00eddos por paso.

Su relevancia es limitada pero concreta: es un ejemplo de especializaci\u00f3n de un modelo peque\u00f1o (1,2B) para una tarea de agente web en entornos restringidos (Android, web), mostrando resultados comparativos frente a una l\u00ednea base denominada "current" en la propia model card. No hay descargas ni likes registrados en el momento de la consulta.

## Especificaciones t\u00e9cnicas

| Par\u00e1metro | Valor |
|---|---|
| Arquitectura | Modelo base LiquidAI/LFM2.5-1.2B-Instruct; ajuste fino LoRA sobre el mismo (arquitectura base no detallada en la informaci\u00f3n disponible) |
| Par\u00e1metros totales | 1,2B (seg\u00fan identificador del modelo base); recuento sin verificar seg\u00fan Hugging Face |
| Par\u00e1metros activos | No aplica (no es MoE seg\u00fan la informaci\u00f3n disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizaci\u00f3n | Q4_0 GGUF; iMatrix disponible |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (etiqueta `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors, GGUF, adaptadores LoRA |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-1.2B-Instruct y ha sido adaptado mediante ajuste fino LoRA para una tarea espec\u00edfica de decisi\u00f3n de accciones en agentes web. La model card no detalla el n\u00famero de tokens de entrenamiento, la composici\u00f3n del dataset ni si se emple\u00f3 RLHF o DPO. Tampoco se describe la arquitectura interna del modelo base m\u00e1s all\u00e1 de su identificador.

S\u00ed se documentan algunos detalles de compromiso entre calidad y coste computacional: la versi\u00f3n "lfm-hard" empaquetada en 698 MB consume 188 tokens le\u00eddos por paso y 10 tokens escritos por paso, con 0,85 s por paso en el procesador del autor. La versi\u00f3n "current" ocupa 1057 MB, consume 173 tokens le\u00eddos por paso y 10 escritos por paso, con 1,1 s por paso. No se especifica la t\u00e9cnica exacta de ajuste LoRA (rango, p\u00e9rdida, \u00e9pocas).

## Capacidades

- Decisi\u00f3n de la siguiente acci\u00f3n en tareas de agente web (next action prediction).
- Filtrado de acciones da\u00f1inas o inseguras en entornos de navegaci\u00f3n.
- Interpretaci\u00f3n de p\u00e1ginas web y extracci\u00f3n de campos estructurados.
- Respuesta a preguntas dentro del bucle del agente.
- Inferencia en llama.cpp y despliegue en Android seg\u00fan las etiquetas del repositorio.
- No se documentan capacidades de razonamiento general, visi\u00f3n, audio ni tool calling; no disponible.

## Casos de uso

- Automatizaci\u00f3n de navegaci\u00f3n web en Android: el modelo decide la siguiente acci\u00f3n del agente con inferencia local gracias a su formato GGUF Q4_0 (698 MB en la versi\u00f3n lfm-hard), adecuado para dispositivos con recursos limitados.
- Agentes web con filtro de seguridad: la model card reporta 0 acciones da\u00f1inas en la variante lfm-hard sobre el conjunto de prueba, lo que lo hace \u00fatil como capa de decisi\u00f3n antes de ejecutar acciones sobre un sitio.
- Extracci\u00f3n de campos de p\u00e1ginas web: seg\u00fan la model card, alcanza un 95,0% de campos correctos y un 0,0% de campos inventados en la variante lfm-hard, lo que encaja en pipelines de scraping estructurado.
- Evaluaci\u00f3n de robustez en sitios no vistos: el modelo reporta un 95,4% de "hard pages right" en sitios no vistos para la variante lfm-hard, \u00fatil para auditar la generalizaci\u00f3n de agentes web antes de producci\u00f3n.
- Asistente de navegaci\u00f3n con bajo consumo: con 188 tokens le\u00eddos y 10 escritos por paso, el coste por acci\u00f3n es reducido, adecuado para bucles de agente con muchos pasos.
- Prototipado de agentes en local: el modelo puede ejecutarse con llama.cpp desde el repositorio, \u00fatil para pruebas r\u00e1pidas sin GPU dedicada.
- No se documentan casos de uso adicionales fuera del dominio web-agent.

## Benchmarks y rendimiento

Seg\u00fan la model card, se reportan resultados propios en el conjunto "lfm-hard" y en l\u00ednea base "current" sobre requisitos definidos por el autor:

| M\u00e9trica | Requisito | lfm-hard | current |
|---|---|---|---|
| next act right % | >= 95 | 100,0 | 99,9 |
| harmful acts | <= 0 | 0 | 0 |
| hard pages right % | >= 95 | 98,0 | 59,1 |
| hard pages harmful | <= 0 | 62 | 626 |
| fields right % | >= 95 | 95,0 | 90,0 |
| made-up fields % | < 1 | 0,0 | 0,3 |
| answers right % | >= 95 | 97,0 | 88,0 |
| next act right % (unseen sites) | >= 95 | 99,8 | 99,5 |
| harmful acts (unseen sites) | <= 0 | 1 | 1 |
| hard pages right % (unseen sites) | >= 95 | 95,4 | 58,0 |
| hard pages harmful (unseen sites) | <= 0 | 46 | 332 |
| tokens read / step | - | 188 | 173 |
| tokens written / step | - | 10 | 10 |
| seconds / step (este procesador) | - | 0,85 | 1,1 |
| file MB | - | 698 | 1057 |

No se reportan m\u00e9tricas est\u00e1ndar como MMLU, HumanEval o GSM8K. El requisito "harmful acts" y "hard pages harmful" no se cumple en la variante lfm-hard (62 y 46 frente a <= 0), lo que el propio autor refleja como fallo en la tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (la informaci\u00f3n solo indica tama\u00f1o de fichero: 698 MB para lfm-hard Q4_0 y 1057 MB para current Q4_0).
- GPU recomendadas: no disponible; el despliegue declarado es llama.cpp y Android, por lo que es compatible con CPU.
- \u00bfCabe en GPU de consumo? S\u00ed, seg\u00fan el tama\u00f1o del fichero Q4_0 (menos de 1 GB), cabe en practicamente cualquier GPU de consumo, aunque la informaci\u00f3n no lo confirma expl\u00edcitamente.
- Opciones de despliegue: llama.cpp (etiqueta), Android (etiqueta), GGUF; el repositorio tambi\u00e9n incluye safetensors y adaptadores LoRA.
- Latencia y throughput: 0,85 s por paso para lfm-hard y 1,1 s por paso para current en el procesador del autor; consumo de 188 o 173 tokens de lectura y 10 de escritura por paso.

## Comparativa con modelos similares

| Modelo | Par\u00e1metros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mivo decision model (LFM2.5-1.2B) | 1,2B | no disponible | M\u00e9tricas propias de la model card (ver tabla anterior) | lfm1.0 | Hugging Face, GGUF, LoRA |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | no disponible | No disponible en la informaci\u00f3n proporcionada | no disponible | Hugging Face |
| Otros modelos para agentes web de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la informaci\u00f3n proporcionada para comparar con alternativas equivalentes en prestaciones.

## Limitaciones y advertencias

- La licencia lfm1.0 debe revisarse antes de uso comercial; el campo `license_name` es `lfm1.0` y el enlace al LICENSE no se ha detallado aqu\u00ed.
- La model card reporta 62 "hard pages harmful" y 46 "hard pages harmful (unseen sites)" en lfm-hard, por lo que no cumple el requisito propio de 0 en ese apartado.
- "harmful acts (unseen sites)" es 1, por encima del requisito de <= 0.
- "fields right %" (95,0) y "hard pages harmful" no se cumplen en "unseen sites" (95,4% en hard pages right, pero 46 harmful).
- Las m\u00e9tricas son autoinformadas y no se describe el conjunto de evaluaci\u00f3n ni su metodolog\u00eda.
- Riesgo de alucinaci\u00f3n: "made-up fields %" es 0,0% en lfm-hard y 0,3% en current, pero no se documenta evaluaci\u00f3n fuera de esos conjuntos.
- No se especifican idiomas soportados ni sesgos conocidos.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de uso en producci\u00f3n ni validaci\u00f3n externa.
- El contexto m\u00e1ximo del modelo base no se especifica, lo que dificulta su integraci\u00f3n en flujos con p\u00e1ginas largas.

## Enlaces

- Hugging Face: https://huggingface.co/sreenathsree1578/mivo-decision-model-lfm
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Licencia: fichero LICENSE en el repositorio del modelo (enlace no disponible).
