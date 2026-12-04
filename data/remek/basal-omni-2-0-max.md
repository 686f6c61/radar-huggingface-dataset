# Remek/basal-omni-2.0-max

## Resumen

basal-omni-2.0-max es un modelo de decisión tipada desarrollado por Remek, construido mediante ajuste fino supervisado sobre google/gemma-4-12B-it. A diferencia de un modelo generativo convencional, no redacta respuestas: lee un estado (un mensaje, un documento, pasajes recuperados, una traza de agente o una página web en JSON) y responde a una pregunta tipada sobre él, devolviendo una probabilidad calibrada para cada opción permitida en un único forward pass, sin generar texto. Las opciones soportadas son `choice`, sí/no `noul`, `score` y, en el motor basal, `multi`, `act` y `tool`.

El modelo es la variante grande de la familia basal-omni 2.0, sucesora de basal-omni-1.1-max, y cuenta con hermanos menores: basal-omni-2.0-mini (Gemma 4 E4B) y basal-omni-2.0-nano (Gemma 4 E2B). Incorpora lectura bidireccional del estado hasta 4.096 tokens de prompt y mantiene la misma API y tipos de pregunta que la versión anterior, lo que facilita la migración.

Su relevancia radica en que convierte tareas de clasificación, enrutamiento, abstención y evaluación en decisiones acotadas con incertidumbre cuantificada, lo que permite umbrales de automatización con tasas de error auditables. Está orientado a los idiomas polaco e inglés y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma4_unified), ajuste fino supervisado sobre google/gemma-4-12B-it |
| Parametros totales | 11.959.730.224 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | lectura bidireccional hasta 4.096 tokens de prompt |
| Tipos de cuantizacion | no disponible (los resultados publicados usan bf16) |
| Idiomas soportados | pl, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer decoder-only de aproximadamente 12.000 millones de parámetros, y se ajusta mediante supervisión para emitir decisiones tipadas en lugar de texto libre. La innovación central es el modo de decisión: el estado se lee en ambas direcciones hasta 4.096 tokens de prompt, y la salida es una distribución calibrada sobre las opciones permitidas, garantizando que la respuesta nunca cae fuera del conjunto definido por el usuario. El motor basal 3.0.2 aplica además umbrales por tipo de pregunta recogidos en un fichero `CALIBRATION.json`, que permite certificar decisiones automáticas a un objetivo de error dado.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación publicada se realizó con el motor basal 3.0.2 (build 1bd1bba2) en modo `--mode fast`, bf16, sobre una NVIDIA RTX PRO 6000 Blackwell Max-Q, comparando contra basal-omni-1.1-max leído de la misma forma y en el mismo hardware.

## Capacidades

- Decisión tipada con salida de probabilidad calibrada por opción: `choice`, sí/no `noul` y `score`; en el motor basal también `multi`, `act` y `tool`.
- Lectura bidireccional del estado hasta 4.096 tokens de prompt en una sola pasada.
- Enrutamiento y clasificación sobre mensajes, documentos, pasajes recuperados y páginas web en JSON.
- Evaluación de trazas de agente y verificación de acciones (`action`, `judge`).
- Abstención calibrada (`abstain`): el modelo puede derivar a una persona cuando la confianza no alcanza el umbral.
- Decisión sobre contratos y reglas (`contract`, `rules`).
- Soporte multilingüe limitado a polaco e inglés.
- Integración con el motor de inferencia basal, con API compatible con endpoints.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo decide a qué cola o departamento corresponde un mensaje mediante preguntas `choice`, con probabilidad calibrada que permite derivar a humano los casos dudosos.
- Moderación y verificación de respuestas en pipelines RAG: usando preguntas `noul` sobre pasajes recuperados, se comprueba si una afirmación está respaldada por el contexto antes de mostrarla.
- Evaluación automática de respuestas de otros modelos (judge): la categoría `judge` obtiene 0,932 en Werdykt 2.0, adecuada para puntuar salidas con umbrales de confianza.
- Clasificación de documentos financieros y contractuales: tareas como financialphrasebank (0,963) y contractnli (0,810) muestran buen rendimiento en etiquetado de cláusulas y sentimiento financiero.
- Control de agentes multi-paso: las preguntas `act` y `tool` permiten seleccionar la siguiente acción o herramienta a partir de la traza del agente, con probabilidad asociada.
- Verificación de hechos en documentos largos: la categoría `long documents` (0,740) y el corpus EN (0,734) permiten decidir sobre afirmaciones en textos extensos.
- Enrutamiento de soporte técnico en inglés y polaco: el rendimiento por idioma es equilibrado (0,844 en polaco y 0,843 en inglés en Werdykt 2.0).

## Benchmarks y rendimiento

Resultados publicados con el motor basal 3.0.2, bf16, en una NVIDIA RTX PRO 6000 Blackwell Max-Q, comparados con basal-omni-1.1-max:

| benchmark | basal-omni-2.0-max | basal-omni-1.1-max | diferencia (puntos, IC 95%) |
|---|---|---|---|
| Werdykt 2.0, macro (PL + EN, 5.000 items) | 0,843 (IC 0,834–0,852) | 0,819 | +2,44 [+1,56, +3,28] |
| Werdykt 2.0, polaco / inglés | 0,844 / 0,843 | 0,817 / 0,821 | — |
| PL decisions (test retenido, 7.081 items) | 0,937 | 0,944 | -0,73 [-1,40, -0,08] |
| PL general (3.079 items) | 0,804 | 0,802 | +0,26 [-0,81, +1,33] |
| PL-Real (300 documentos reales) | 0,960 | 0,977 | -1,67 [-4,33, +0,67] |
| EN external panel (10 tareas, 3.842 items) | 0,824 | 0,768 | +5,66 (media de tareas) |
| EN corpus test (1.479 items) | 0,734 | 0,721 | +1,28 [-0,54, +3,18] |

Cobertura con umbral de error del 1 %: 36,1 % de decisiones automatizadas con 0,49 % de error observado (con `--orders 2`: 34,1 % con 0,34 %). Con umbral del 5 %: 52,9 % con 3,53 % de error (con `--orders 2`: 81,8 % con 3,67 %).

Desglose por categoría en Werdykt 2.0 (500 items por categoría, 250 PL y 250 EN):

| categoría | basal-omni-2.0-max | basal-omni-1.1-max |
|---|---|---|
| retrieval | 0,988 | 0,970 |
| realdoc | 0,984 | 0,982 |
| routing | 0,984 | 0,984 |
| judge | 0,932 | 0,898 |
| action | 0,880 | 0,848 |
| abstain | 0,860 | 0,800 |
| score | 0,812 | 0,800 |
| contract | 0,780 | 0,748 |
| long documents | 0,740 | 0,738 |
| rules | 0,474 | 0,422 |

Panel externo en inglés por tarea: belebele 0,963; financialphrasebank 0,963; tabfact 0,883; winogrande 0,860; bbh 0,835; circa 0,813; contractnli 0,810; ragtruth 0,783; truthfulqa_binary 0,682; judgebench 0,650.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 24 GB solo para los pesos (11.959.730.224 parámetros × 2 bytes), más overhead de activaciones y del motor basal.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Max-Q (hardware de referencia de los benchmarks), A100 40/80 GB, H100.
- En GPU de consumo: cabe en tarjetas de 24 GB o más en cuantización de 8 bits o inferior; en bf16 requiere 32 GB o más. No se especifican cuantizaciones publicadas.
- Opciones de despliegue: motor basal 3.0.2 (referencia oficial) y librería transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modo `--orders 2` aproximadamente duplica el coste por pregunta respecto a una sola orden.

## Comparativa con modelos similares

| modelo | parámetros | contexto | Werdykt 2.0 macro | licencia | disponibilidad |
|---|---|---|---|---|---|
| basal-omni-2.0-max | 11.959.730.224 | 4.096 tokens (bidireccional) | 0,843 | apache-2.0 | Hugging Face |
| basal-omni-1.1-max | no disponible | no disponible | 0,819 | no disponible | Hugging Face |
| basal-omni-2.0-mini (Gemma 4 E4B) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| basal-omni-2.0-nano (Gemma 4 E2B) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos hermanos ni de comparaciones con modelos de decisión de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo responde a preguntas tipadas sobre las opciones permitidas; no es adecuado para tareas generativas.
- Idiomas limitados a polaco e inglés; el rendimiento en otros idiomas no está evaluado.
- La categoría `rules` obtiene solo 0,474, muy por debajo del resto; no es fiable para decisiones basadas en reglas complejas.
- En PL decisions, PL-Real y truthfulqa_binary rinde ligeramente peor que basal-omni-1.1-max, con intervalos que en algunos casos cruzan cero.
- La calibración depende del fichero `CALIBRATION.json` y de los umbrales por tipo de pregunta; un tipo sin umbral certificado se deriva a una persona.
- Los resultados publicados se obtuvieron con el motor basal 3.0.2 en hardware concreto; el rendimiento puede variar con otras implementaciones.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser un modelo de decisión, el riesgo se traslada a decisiones mal calibradas más que a texto inventado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones heredadas del modelo base google/gemma-4-12B-it.

## Enlaces

- Hugging Face: https://huggingface.co/Remek/basal-omni-2.0-max
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- basal-omni-1.1-max: https://huggingface.co/Remek/basal-omni-1.1-max
- basal-omni-2.0-mini: https://huggingface.co/Remek/basal-omni-2.0-mini
- basal-omni-2.0-nano: https://huggingface.co/Remek/basal-omni-2.0-nano
- Repositorio del motor basal: https://github.com/rkinas/basal
- Sitio web: https://basal.si5.pl/
