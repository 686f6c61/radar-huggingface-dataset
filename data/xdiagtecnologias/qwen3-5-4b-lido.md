# XdiagTecnologias/qwen3.5-4b-lido

## Resumen

Qwen3.5 4B lido es un adaptador LoRA (PEFT) publicado por XdiagTecnologias sobre el modelo base Qwen/Qwen3.5-4B, especializado en protocolos clínicos y directrices terapéuticas (PCDT) del Sistema Único de Saúde (SUS) de Brasil. El objetivo es mejorar la respuesta a preguntas en portugués brasileño sobre documentos normativos sanitarios, tanto en formato abierto como de verdadero/falso. El autor lo describe como "lido" (bien leído) tras un entrenamiento continuado sobre 17.279 textos públicos que suman 62,5 millones de tokens.

El adaptador se entrenó con LoRA de rango 48 en todas las capas lineales, ventanas de 1.024 tokens y una sola época, sobre una RTX 3080 Ti a 180 W. El repositorio (0,4 GB) contiene únicamente el adaptador y la model card; no se publican datos de pacientes ni informes clínicos. La licencia es Apache 2.0, heredada del modelo base.

La relevancia actual es doble: por un lado, muestra un caso de ajuste eficiente (LoRA) para dominio regulatorio sanitario con evaluación anti-atajo (split de test de PCDT-QA no visto en entrenamiento); por otro, el propio autor advierte que es un modelo de investigación y que la versión en uso hoy es "S5-nano lido", no esta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (solo adaptador; base 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con ventanas de 1.024 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues (pt), variante brasileña |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 48 aplicado a todas las capas lineales del modelo base Qwen/Qwen3.5-4B (transformer, 4B parámetros). El entrenamiento consistió en lectura continuada (continued pre-training) de 17.279 textos públicos del "paquete A": PCDT y otros protocolos del SUS, con un total de 62,5 millones de tokens. Se usaron ventanas de 1.024 tokens, una única época y una RTX 3080 Ti a 180 W. No se menciona RLHF, DPO ni decodificación especulativa.

La evaluación se diseñó para evitar atajos: se utiliza el split de test de PCDT-QA que el modelo nunca vio, y las respuestas abiertas se puntúan con Claude Opus 5.5 como juez. El autor reporta estudios internos del proyecto (E23, E28, E29) que documentan tanto las mejoras como una regresión en anamnesis clínica.

## Capacidades

- Respuesta a preguntas en portugués brasileño sobre protocolos clínicos y directrices terapéuticas del SUS (PCDT).
- Evaluación en formato verdadero/falso sobre contenido normativo sanitario.
- Respuestas abiertas en texto sobre los mismos documentos.
- Conocimiento inducido mediante lectura continuada (no es un ajuste instructivo general).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al portugués brasileño según la model card.

## Casos de uso

- Consulta de protocolos PCDT en atención primaria: un profesional sanitario formula una pregunta en portugués sobre un protocolo concreto y el adaptador responde con el contenido del documento, aprovechando que el entrenamiento cubrió 62,5 millones de tokens de PCDT y protocolos SUS.
- Verificación de afirmaciones clínicas (verdadero/falso): útil para validar enunciados sobre dosis, criterios de inclusión o flujos de derivación definidos en los protocolos, con una precisión reportada del 68,1 % frente al 59,8 % del base.
- Formación y repaso de residentes: generación de respuestas abiertas sobre directrices terapéuticas para estudio, con la advertencia de que la precisión en preguntas abiertas es del 61,4 %.
- Evaluación comparativa de adaptadores de dominio: sirve como referencia para medir el efecto de LoRA sobre un base de 4B en un corpus regulatorio cerrado, dado que el autor publica splits de test no vistos.
- Investigación en PLN clínico en portugués: base para experimentos de continued pre-training con LoRA de rango 48 sobre corpus sanitarios públicos.
- Prototipado de asistentes documentales internos: integrable como adaptador PEFT sobre Qwen3.5-4B en pipelines de consulta documental, siempre con revisión humana.

## Benchmarks y rendimiento

| Evaluacion | Base Qwen3.5-4B | Qwen3.5 4B lido | S5-nano lido (version en uso) |
|---|---|---|---|
| PCDT-QA verdadero/falso | 59,8 % | 68,1 % | 71,2 % (base 65,6 %) |
| PCDT-QA preguntas abiertas | 22,0 % | 61,4 % | 68,5 % (base 39,3 %) |
| Anamnesis clinica | 77,5 | 70,5 | No disponible |

Los datos provienen de los estudios E23 y E28 del proyecto (y E29 para anamnesis). Las respuestas abiertas se evaluaron con Claude Opus 5.5 como juez. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el adaptador pesa 0,4 GB y se carga sobre el base de 4B. Como referencia orientativa, un modelo de 4B en fp16 requiere del orden de 8-9 GB de VRAM, y en cuantización de 4 bits alrededor de 3-4 GB (estimación general, no publicada por el autor).
- GPU recomendadas: no disponible. El entrenamiento se realizó en una RTX 3080 Ti a 180 W, lo que indica que el ajuste LoRA cabe en una GPU de consumo de gama alta.
- Cabe en GPU de consumo: sí, según el equipo de entrenamiento (RTX 3080 Ti); no se detallan otras.
- Opciones de despliegue: librería PEFT (según el repositorio). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento PCDT-QA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5 4B lido (este) | Adaptador sobre 4B | No disponible | V/F 68,1 %; abiertas 61,4 % | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | V/F 59,8 %; abiertas 22,0 % | Apache 2.0 | Hugging Face |
| S5-nano lido (Maritaca AI) | No disponible | No disponible | V/F 71,2 %; abiertas 68,5 % | No disponible | No disponible |

El autor indica que S5-nano lido es la versión en uso y supera a este adaptador en preguntas abiertas (68,5 % frente a 61,4 %). No se dispone de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Regresión en anamnesis clínica: la lectura continuada empeoró la capacidad de toma de historia clínica del mismo modelo (70,5 frente a 77,5).
- Precisión limitada en preguntas abiertas (61,4 %), inferior a la versión S5-nano lido.
- Modelo de investigación: el autor declara explícitamente que no sustituye al examen ni al informe del médico.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado en la model card; al ser un adaptador de dominio cerrado, las respuestas fuera del corpus PCDT pueden degradarse.
- Limitación de idioma: solo portugués brasileño.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el adaptador deben cumplir las condiciones de Qwen/Qwen3.5-4B.
- Solo se publica el adaptador y la model card; no hay pantallas de ecografía, informes ni datos de pacientes.
- No se documentan cuantizaciones, contexto máximo de inferencia ni benchmarks generales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XdiagTecnologias/qwen3.5-4b-lido
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
