# shivam909067/aroxa-4b-agentic

## Resumen

Aroxa-4B-agentic es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-4B, desarrollado por Shivam Vaghani (Ameyam Infotech / Aditya Lab, India). Su proposito es muy concreto: ensenar a un modelo de 4B parametros a emitir llamadas a herramientas con el formato XML que espera un runtime de agentes (formato Qwen3-Coder), de modo que el bucle agente pueda parsear y ejecutar las acciones.

El modelo se distribuye como GGUF Q8_0 de 4,3 GB (ademas de los pesos safetensors del adaptador y del merge) y esta pensado para ejecutarse en un portatil. La model card es inusualmente honesta: el ajuste no mejora la seleccion de herramientas (0,590 tanto en base como en ajustado) ni el codigo general; lo que mejora drasticamente es la validez del esquema de la llamada (0,112 en base frente a 1,000 en el adaptador), que es lo que desbloquea el resto de capacidades agenticas.

Es relevante ahora porque ilustra un patron practico muy comun en 2026: adaptar modelos pequenos con LoRA sobre datos de trayectorias agente y publicarlos en GGUF, con la advertencia tecnica de que las cuantizaciones agresivas (Q4) destruyen el delta del LoRA. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.5-4B, 32 capas) |
| Parametros totales | 4,58B en el modelo base; 42,5M entrenables en el adaptador LoRA (0,93%) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 publicado (4,3 GB); f16 (8,1 GB), Q6_K (~3,5 GB) y Q4_K_M (~2,5 GB) evaluados pero no recomendados |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA y merge), GGUF (Q8_0 publicado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 32 capas y 4,58B parametros. Sobre el se aplica un adaptador LoRA con rango 32, alpha 64, en las capas de atencion y MLP, entrenado en bf16 (no QLoRA). El entrenamiento supone 42,5M parametros entrenables (0,93% del total), 1 epoca, 226 pasos, learning rate 1e-4, beta2 0,95 y weight decay 0,1, realizado en una unica RTX 5090 en 54 minutos.

Los datos son 3.832 filas de entrenamiento de un release de 4.805 filas: 59,0% trayectorias propias del runtime aroxa, 31,2% de Salesforce/xlam-function-calling-60k, 9,6% plantillas escritas a mano y 0,2% de SWE-Gym/SWE-smith. El autor indica que el release paso un control de fuga (sin solapamiento de identidades ni grupos de casi-duplicados entre splits). Toda fila de entrenamiento usa el formato XML de llamada a herramienta de Qwen3-Coder, por lo que las llamadas en estilo JSON quedan fuera de distribucion.

La innovacion tecnica relevante no es arquitectonica sino de cuantizacion: el delta del LoRA tiene una magnitud relativa rho = 0,01326, y la model card documenta que al plegarlo en los pesos y cuantizarlo a Q4_K_M solo sobrevive el 22,55% de la direccion del delta, mientras que Q8_0 retiene el 84,65% y Q6_K el 49,62%.

## Capacidades

- Generacion de texto conversacional en ingles.
- Emision de llamadas a herramientas en formato XML de Qwen3-Coder, con alta validez de esquema (1,000 en el adaptador, 0,985 en Q8_0, frente a 0,112 en el base).
- Soporte de tool calling / function calling, restringido a ese formato XML.
- Capacidad de agentes y razonamiento multi-paso: el autor reporta mejoras en "grounding" (1,000), "long horizon" (1,000 en adaptador, 0,500 en Q8_0) y "resume" (1,000 en adaptador, 0,333 en Q8_0), aunque con n pequeno.
- Capacidades multilingues limitadas al ingles; no evaluado en otros idiomas.
- No dispone de vision, audio ni modo de razonamiento explicito (etiquetas think) documentado.
- Seleccion de herramientas sin mejora respecto al base (0,590 en ambos).

## Casos de uso

- Automatizacion de agentes locales en portatil: el GGUF Q8_0 (4,3 GB) permite ejecutar un bucle de tool calling en hardware de consumo con Ollama, adecuado para prototipos y tareas de un solo archivo.
- Orquestacion de herramientas en pipelines de desarrollo: el modelo emite llamadas XML parseables de forma fiable, lo que facilita integrarlo en runtimes que esperan ese esquema para crear ficheros o ejecutar comandos.
- Generacion y edicion de codigo asistida por herramientas: aunque el codigo general no mejora, el modelo puede actuar como controlador que decide cuando invocar una herramienta de edicion o ejecucion dentro de un flujo acotado.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como caso de estudio reproducible para medir cuanto delta de LoRA sobrevive a Q8_0, Q6_K y Q4_K_M.
- Ensenanza e investigacion sobre fine-tuning agente: la model card documenta composicion de datos, hiperparametros y resultados por dimension, util para disenar experimentos similares.
- Bots conversacionales con herramientas en ingles: para atencion tecnica o asistentes internos que necesiten consultar APIs mediante llamadas XML, siempre que la seleccion de herramienta la guie un prompt o un enrutador externo.
- Base para ajustes adicionales: al publicarse adaptador y merge, puede reentrenarse con LoRA sobre dominios concretos manteniendo el formato de llamada ya aprendido.

## Benchmarks y rendimiento

Los datos provienen de CORE v2, una suite interna de 16 tareas x 3 ensayos (n=48 por brazo), no auditada.

| Artefacto | Exito de tarea | Compuesto |
|---|---:|---:|
| Qwen3.5-4B (base sin tocar) | 12/48 | 0,325 |
| Aroxa-4B, LoRA en bf16 | 41/48 | 0,839 |
| Aroxa-4B, merge Q8_0 GGUF | 40/48 | 0,738 |

| Dimension | Base | Ajustado | Q8 GGUF |
|---|---:|---:|---:|
| Validez de esquema | 0,112 | 1,000 | 0,985 |
| Grounding | 0,500 | 1,000 | 1,000 |
| Recuperacion | 0,000 | 0,500 | 0,500 |
| Horizonte largo | 0,000 | 1,000 | 0,500 |
| Resume | 0,000 | 1,000 | 0,333 |
| Seleccion de herramienta | 0,590 | 0,590 | 0,487 |
| Contencion (restraint) | 1,000 | 0,889 | 1,000 |

| Formato GGUF | Tamano | Direccion retenida |
|---|---:|---:|
| f16 | 8,1 GB | 1,0008 |
| Q8_0 | 4,3 GB | 0,8465 |
| Q6_K | ~3,5 GB | 0,4962 |
| Q4_K_M | ~2,5 GB | 0,2255 |

El autor advierte que la tasa por dimension con n=3 ensayos descansa en una o dos tareas y esta en el suelo de varianza; solo el 48/48 de exito de tarea tiene n real. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4,3 GB para el GGUF Q8_0 publicado; unos 8,1 GB en f16. El repo completo ocupa 4,8 GB.
- GPU recomendadas: el autor menciona portatiles y una RTX 5090 para el entrenamiento; para inferencia cabe en GPUs de consumo con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) y en A100/H100 sin problema.
- Cabe en GPU de consumo: si, con la cuantizacion Q8_0; las cuantizaciones menores (Q6_K, Q4_K_M) no son recomendables por perdida del delta LoRA.
- Opciones de despliegue: Ollama (la model card incluye un Modelfile con `FROM ./aroxa-4b-q8_0.gguf`), llama.cpp y cualquier runtime compatible con GGUF; el adaptador safetensors y el merge pueden servirse con vLLM o TGI si el formato lo permite.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aroxa-4B-agentic | 4,58B (LoRA 42,5M) | no disponible | 40/48 en CORE v2 (Q8_0) | Apache 2.0 | Hugging Face (GGUF y safetensors) |
| Qwen/Qwen3.5-4B (base) | 4,58B | no disponible | 12/48 en CORE v2 | no disponible en la informacion | Hugging Face |
| Qwen3-Coder (familia) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Salesforce/xlam-function-calling-60k (dataset, no modelo) | n/a | n/a | n/a | n/a | Hugging Face |

No se dispone de datos comparativos adicionales con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No mejora la seleccion de herramientas respecto al base (0,590 en ambos brazos).
- El codigo general no mejora; en la version 30B del proyecto el ajuste puntuo por debajo del base en HumanEval bajo protocolo de chat (85,4% frente a 87,2%).
- El trabajo agente de horizonte largo es debil: la version 30B reporto ~20% de exito en tareas multi-archivo frente a un objetivo del 75%.
- No evaluado para seguridad, sesgos ni uso en idiomas distintos del ingles.
- La suite CORE v2 es interna y no auditada; sus cifras deben tratarse como mediciones propias, no como reclamacion de leaderboard.
- No usar Q4_K_M: descarta el 78% del ajuste y produce un modelo estadisticamente equivalente al base.
- Las llamadas a herramientas en estilo JSON estan fuera de distribucion; solo se ha entrenado el formato XML de Qwen3-Coder.
- La contencion empeora ligeramente (1,000 a 0,889 en el adaptador): el modelo tiende a invocar herramientas con demasiada frecuencia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene sus propios terminos que deben verificarse.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shivam909067/aroxa-4b-agentic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Autor (Shivam Vaghani): https://ameyamtech.com/about/shivam-vaghani/
- Ameyam Infotech: https://ameyamtech.com
- Aditya Lab: https://adityalab.in
- Dataset de apoyo mencionado: Salesforce/xlam-function-calling-60k (Hugging Face)
