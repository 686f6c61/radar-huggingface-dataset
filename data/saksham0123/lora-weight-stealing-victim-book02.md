# Saksham0123/lora-weight-stealing-victim-book02

## Resumen

`Saksham0123/lora-weight-stealing-victim-book02` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `meta-llama/Llama-3.2-1B`. No es un modelo independiente, sino un conjunto de pesos de bajo rango que se aplica sobre el modelo base para especializarlo en el contenido del libro 02 (*The Technique of Psychotherapy*). Forma parte de un proyecto academico de la asignatura COL873 / ELL8299 / COL8383 titulado *"How Secure is Your Specialized Knowledge?"*, centrado en ataques de robo de pesos (weight-stealing) y defensas en sistemas LLM multiagente.

El adaptador se ha entrenado con rango r=32, alpha=16, usando rsLoRA y aplicando LoRA sobre las 7 capas lineales del transformer. El repositorio ocupa 0,2 GB y contiene pesos en formato safetensors. Su relevancia es fundamentalmente academica y de investigacion en seguridad de IA: sirve como "victima" en experimentos de extraccion de conocimiento especializado a partir de adaptadores LoRA.

No se dispone de informacion sobre el pipeline, los idiomas soportados ni datos de entrenamiento detallados (numero de tokens, composicion del dataset, uso de RLHF/DPO) mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.2 1B; r=32, alpha=16, rsLoRA, 7 capas lineales |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Llama-3.2-1B tiene 1,24 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA (Low-Rank Adaptation) con rango r=32 y alpha=16, configurada con rsLoRA (rank-stabilized LoRA), que escala la actualizacion de pesos de forma proporcional a 1/sqrt(r) para estabilizar el entrenamiento con rangos altos. Se aplica sobre las 7 capas lineales del modelo base `meta-llama/Llama-3.2-1B`, un transformer decoder-only de 1,24 mil millones de parametros con atencion causal estandar.

El fine-tuning se realizo sobre el contenido del libro 02 (*The Technique of Psychotherapy*). La model card reporta metricas de evaluacion sobre particiones de validacion del 5%: perplejidad de 7,008 en Book 02 y 6,624 en Book 01, precision de 75,00% en MCQA diagnostico para Book 02 y 50,00% para Book 01, y un valor de auditoria firmada Top-4 de +1,000 en `down_proj`. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre contenido especializado en psicoterapia (libro 02).
- Razonamiento y respuesta a preguntas de opcion multiple (MCQA) en el dominio de psicoterapia, con 75,00% de precision reportada en el split de validacion.
- Capacidad de adaptacion mediante PEFT: el adaptador se carga sobre Llama-3.2-1B con `PeftModel.from_pretrained`.
- Soporte multilingue: no disponible (heredado del modelo base, no documentado en la ficha).
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion en seguridad de IA: el adaptador actua como "victima" en experimentos de weight-stealing, permitiendo medir cuanto conocimiento especializado puede extraerse de un LoRA mediante ataques de extraccion o merging. Es su proposito principal segun el proyecto academico.
- Evaluacion de defensas en sistemas multiagente: sirve para probar mecanismos de deteccion de fuga de conocimiento o de auditoria de pesos (como la auditoria firmada Top-4 reportada en `down_proj`).
- Estudio de tecnicas rsLoRA: al usar rank-stabilized LoRA con r=32, es un caso practico para comparar estabilidad de entrenamiento y calidad de adaptacion frente a LoRA estandar.
- Benchmarking de perplejidad en dominios especializados: las metricas de PPL (6,624 y 7,008) permiten comparar la especializacion del adaptador frente a otros adaptadores o al modelo base sin ajustar.
- Docencia y reproduccion de experimentos: el codigo de carga con PEFT y transformers permite reproducir el flujo de evaluacion en un entorno de laboratorio con recursos limitados (modelo base de 1B).
- Analisis de merging de modelos: la etiqueta `model-merging` indica que el adaptador se ha disenado para experimentos de fusion de pesos, util para estudiar como se combinan adaptadores y que informacion se preserva o se pierde.

## Benchmarks y rendimiento

| Metrica | Book 01 (Personality) | Book 02 (Psychotherapy) |
|---|---|---|
| Perplejidad (PPL) | 6,624 | 7,008 |
| Precision MCQA diagnostico | 50,00% | 75,00% |
| Auditoria firmada Top-4 (`down_proj`) | No disponible | +1,000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores corresponden a evaluaciones internas del proyecto sobre particiones de validacion del 5%.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,2 GB; el modelo base Llama-3.2-1B en precision completa (bf16) requiere aproximadamente 2,5 GB de VRAM, y en cuantizacion de 4 bits alrededor de 0,8-1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4070, RTX 4090 o superiores pueden ejecutar el modelo base con holgura. En entornos de servidor, A100 o H100 no son necesarias para un modelo de 1B.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM (incluso en CPU con llama.cpp).
- Opciones de despliegue: transformers + PEFT (flujo documentado en la model card); vLLM y TGI pueden servir el modelo base con el adaptador si se integra como LoRA; llama.cpp y Ollama requieren convertir el adaptador a GGUF, no documentado en la ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saksham0123/lora-weight-stealing-victim-book02 | Adaptador LoRA sobre Llama-3.2-1B (1,24B base) | No disponible | PPL 7,008 en Book 02; MCQA 75,00% | llama3.2 | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Llama-3.2-1B (base sin adaptar) | 1,24B | 128K (segun documentacion oficial de Llama 3.2) | No disponible en esta ficha | llama3.2 | Hugging Face (ampliamente disponible) |
| Adaptadores LoRA genericos sobre Llama-3.2-1B | Variable | Heredado del base | No disponible | Segun autor | Hugging Face (variables) |

La comparativa se limita al modelo base y a adaptadores genericos, ya que no se dispone de datos de rendimiento de alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar `meta-llama/Llama-3.2-1B` como base y aplicar el adaptador con PEFT.
- Licencia llama3.2: restringe el uso comercial y exige cumplir los terminos de la licencia de Llama 3.2, incluida la politica de uso aceptable de Meta.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un fine-tuning sobre un dominio concreto (psicoterapia), puede generar contenido plausible pero incorrecto en temas clinicos.
- Sesgos conocidos: no documentados; el modelo hereda los sesgos del modelo base y del dataset del libro utilizado.
- Limitaciones de contexto e idioma: no documentadas en la ficha; el contexto y los idiomas dependen del modelo base.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes, y su proposito es academico (proyecto de curso sobre seguridad de IA); no esta pensado ni validado para uso en produccion.
- Las metricas de evaluacion provienen de splits internos del 5% y no de benchmarks publicos estandar, por lo que no son directamente comparables con otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/Saksham0123/lora-weight-stealing-victim-book02
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
