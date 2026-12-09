# RuVI-AI/inix-qwen3.5-4b-distill

## Resumen

inix-qwen3.5-4b-distill es un adaptador LoRA de tipo SFT (supervised fine-tuning) desarrollado por RuVI-AI sobre el modelo base unsloth/Qwen3.5-4B. No se trata de un modelo completo, sino de un adaptador PEFT que debe combinarse con el modelo base para su uso. El autor lo describe como un "modelo interno" para un producto o proyecto denominado "inix 4b", orientado a mejorar la generacion de codigo y la finalizacion de respuestas en tareas de programacion.

El adaptador se entrena sobre tres datasets publicos de Hugging Face, todos ellos centrados en generacion de codigo, depuracion y trazas de razonamiento: Fable-Kawaii-3D-ThreeJS (escenas 3D con Three.js), Fable-5.1-Max-Reasoning-Filtered-10000x (razonamiento filtrado) y fable-5-coding-and-debugging-traces (trazas de codigo y depuracion). El objetivo declarado es reducir las respuestas truncadas o sin codigo y aumentar la tasa de finalizacion de codigo en evaluaciones Pass@1.

Con solo 38 descargas y 0 likes en el momento de la consulta, se trata de un adaptador de nicho con escasa validacion externa. Su relevancia actual es limitada: sirve como ejemplo de fine-tuning ligero con Unsloth/TRL sobre un modelo Qwen de 4B y muestra una mejora medible en benchmarks internos, pero carece de documentacion sobre idiomas, cuantizacion o despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder (modelo base Qwen3.5-4B) |
| Parametros totales | no disponible (el adaptador LoRA ocupa 0.4 GB en el repo; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye mediante LoRA (Low-Rank Adaptation) sobre el modelo base unsloth/Qwen3.5-4B, un transformer decoder de 4.000 millones de parametros. El entrenamiento se realiza con SFT (supervised fine-tuning) usando las librerias TRL y Unsloth, segun los tags del repositorio. El repositorio solo contiene los pesos del adaptador (0.4 GB), no los pesos fusionados del modelo completo.

Los datos de entrenamiento provienen de tres datasets publicos: liumindmind/Fable-Kawaii-3D-ThreeJS, MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x y greghavens/fable-5-coding-and-debugging-traces. No se especifica el numero de tokens, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan hiperparametros de entrenamiento (rank del LoRA, alpha, learning rate, epocas). No se declara ninguna innovacion tecnica adicional mas alla del uso de Unsloth para acelerar el fine-tuning.

## Capacidades

- Generacion de texto conversacional y finalizacion de codigo, segun el pipeline text-generation.
- Generacion de codigo y depuracion, dado el enfasis de los datasets de entrenamiento en trazas de codigo y debugging.
- Razonamiento de varios pasos, segun el dataset de razonamiento filtrado (Fable-5.1-Max-Reasoning).
- Generacion de escenas 3D con Three.js, segun el dataset Fable-Kawaii-3D-ThreeJS.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no documentado explicitamente, aunque el dataset de razonamiento sugiere cierta capacidad.
- Capacidades multilingues: solo se declara ingles (en); no hay evidencia de soporte en castellano.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Generacion de codigo en pipelines de desarrollo: el adaptador mejora la tasa de finalizacion de codigo (76% frente a 62% del base) y reduce las respuestas truncadas, por lo que puede integrarse en asistentes de autocompletado o generacion de fragmentos en editores.
- Depuracion asistida: entrenado con trazas de debugging, puede recibir un error y un fragmento de codigo y proponer una correccion paso a paso.
- Generacion de escenas Three.js: util para prototipado rapido de escenas 3D en JavaScript a partir de descripciones en lenguaje natural.
- Razonamiento filtrado de calidad: el dataset de razonamiento filtrado permite usarlo en tareas de explicacion paso a paso de problemas tecnicos, aunque sin garantias de precision.
- Educacion en programacion: puede generar ejemplos de codigo comentados y explicaciones de errores comunes para entornos de aprendizaje.
- Prototipado interno de producto: al ser un "modelo interno" para inix 4b, encaja en flujos de experimentacion donde se necesita un modelo pequeno (4B) con licencia Apache 2.0 y bajo coste de inferencia.
- Evaluacion comparativa de tecnicas de fine-tuning: sirve como referencia para estudiar el impacto de LoRA + SFT con Unsloth sobre un modelo Qwen de 4B.

## Benchmarks y rendimiento

La model card reporta una evaluacion interna con n = 100 y temperatura T = 0.6:

| Metrica | Qwen3.5-4B (base) | inix-qwen3.5-4b-distill | Delta |
|---|---|---|---|
| Overall Pass@1 | 19.0% (19/100) | 29.0% (29/100) | +10.0 pp |
| Answered Pass@1 (excl. no-code) | 30.65% (19/62) | 38.16% (29/76) | +7.51 pp |
| Code Completion Rate | 62.0% (62/100) | 76.0% (76/100) | +14.0 pp |
| No-Code / Truncated | 38 | 24 | -14 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son una evaluacion interna del autor sin metodologia detallada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al tratarse de un adaptador sobre un modelo de 4B, la VRAM depende del modelo base y de la cuantizacion elegida; en FP16 el modelo base ronda los 8 GB, en 8 bits unos 4 GB y en 4 bits unos 2-3 GB (estimaciones generales, no confirmadas por el autor).
- GPU recomendadas: no especificadas. Por tamano, cabria en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter A100/H100 para mayor throughput.
- Cabe en consumer GPU: probablemente si, en funcion de la cuantizacion del modelo base, aunque no hay confirmacion oficial.
- Opciones de despliegue: el adaptador es compatible con transformers y PEFT; para produccion habria que fusionar el adaptador con el modelo base y desplegar con vLLM, TGI, llama.cpp u Ollama, aunque no se documenta compatibilidad explicita con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| inix-qwen3.5-4b-distill | 4B (base) + LoRA | no disponible | apache-2.0 | Hugging Face (38 descargas) | Adaptador SFT sobre Qwen3.5-4B |
| Qwen3.5-4B (base) | 4B | no disponible | no disponible | Hugging Face | Modelo base sin fine-tuning |
| Qwen2.5-Coder-7B | 7B | 32k (tipico) | apache-2.0 | Hugging Face | Referencia en generacion de codigo, mayor tamano |
| CodeLlama-7B | 7B | 16k | llama2 (uso comercial restringido) | Hugging Face | Alternativa clasica en codigo |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base unsloth/Qwen3.5-4B y aplicar el adaptador con PEFT.
- Solo se declara soporte de ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- La evaluacion es interna (n = 100, sin metodologia detallada) y no ha sido replicada por terceros; los resultados deben tomarse con cautela.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de razonamiento complejo o codigo de gran extension.
- No se documentan sesgos conocidos, pero al entrenarse sobre datasets publicos de tematica especifica (Three.js, trazas de codigo) puede presentar sesgo hacia esos dominios.
- La licencia Apache 2.0 permite uso comercial, pero el autor lo describe como "modelo interno", lo que sugiere que no esta pensado para distribucion publica ni soporte.
- Escasa traccion (38 descargas, 0 likes) y ausencia de documentacion sobre cuantizacion, contexto o hiperparametros de entrenamiento.
- No se especifica la longitud de contexto efectiva tras el fine-tuning; podria diferir de la del modelo base.
- No hay garantias de mantenimiento ni actualizaciones del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/RuVI-AI/inix-qwen3.5-4b-distill
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Dataset Fable-Kawaii-3D-ThreeJS: https://huggingface.co/datasets/liumindmind/Fable-Kawaii-3D-ThreeJS
- Dataset Fable-5.1-Max-Reasoning-Filtered-10000x: https://huggingface.co/datasets/MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x
- Dataset fable-5-coding-and-debugging-traces: https://huggingface.co/datasets/greghavens/fable-5-coding-and-debugging-traces
- Libreria PEFT: https://huggingface.co/docs/peft
- Libreria TRL: https://huggingface.co/docs/trl
- Unsloth: https://github.com/unslothai/unsloth
