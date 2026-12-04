# YashDT/qwen2.5-3b-toolrl-sft-seed0

## Resumen

Qwen2.5-3B tool calling (seed 0) es un adaptador LoRA para el modelo base Qwen2.5-3B-Instruct, publicado por el usuario YashDT en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un ajuste fino supervisado (SFT) orientado especificamente a la llamada de herramientas (tool calling y function calling). Forma parte de un experimento comparativo entre SFT y GRPO (Group Relative Policy Optimization) sobre la mezcla de datos de entrenamiento de ToolRL.

El adaptador se entrena sobre la revision `aa8e725` de Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros con una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 en la familia Qwen2.5). El objetivo del autor es evaluar si el ajuste supervisado basta para mejorar la precision en la generacion de llamadas a funciones frente a tecnicas de refuerzo, midiendo sobre benchmarks como API-Bank y BFCL v4.

El modelo es relevante para desarrolladores que necesitan un adaptador ligero (0,3 GB en el repositorio) que pueda cargarse sobre Qwen2.5-3B-Instruct con PEFT y desplegarse en hardware modesto. Su licencia qwen-research limita el uso a investigacion y evaluacion no comercial, lo que condiciona su aplicacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 3.000 millones (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos del modelo base (no confirmado en la ficha del adaptador) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el adaptador se entrena en BF16 |
| Idiomas soportados | no disponibles en la ficha del adaptador; el modelo base Qwen2.5 soporta multilingue (ingles, chino y otros) |
| Licencia | qwen-research (Qwen Research License Agreement), uso limitado a investigacion no comercial |
| Formato de pesos | safetensors (adaptador LoRA en formato PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only con atencion causal estandar, RoPE y capas de atencion y MLP convencionales. El ajuste fino emplea LoRA con rango 32, alpha 64 y dropout 0,05, aplicado a las proyecciones de atencion y MLP, en precision BF16. El entrenamiento consta de 410 pasos sobre 3.276 filas o prompts de la mezcla de ToolRL, compuesta por los conjuntos ToolACE, xLAM y Hammer.

Se trata de un brazo de SFT (arm `qwen_sft`, seed 0) dentro de una comparacion con GRPO. La innovacion metodologica no reside en la arquitectura, sino en el protocolo experimental: evaluar la eficacia del ajuste supervisado frente al aprendizaje por refuerzo en la tarea de tool calling, con curvas de entrenamiento registradas en W&B y evaluaciones sobre API-Bank y BFCL v4. El formato de llamada a herramientas es el nativo del modelo: etiquetas tool_call con un objeto JSON en su interior.

## Capacidades

- Generacion de llamadas a funciones y herramientas en formato nativo (etiquetas tool_call con JSON).
- Razonamiento multi-paso orientado a la seleccion y parametrizacion de herramientas.
- Generacion de texto y conversacion multi-turno heredada del modelo base Qwen2.5-3B-Instruct.
- Capacidad de codigo y matematicas basica del modelo base (no reforzada especificamente en este adaptador).
- Soporte multilingue heredado del modelo base (no documentado en la ficha del adaptador).
- Integracion con pipelines de agentes mediante function calling.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Agentes de automatizacion de APIs: el adaptador genera llamadas JSON estructuradas a funciones, lo que permite conectarlo a herramientas externas (clima, bases de datos, servicios REST) en flujos de agentes con validacion de esquema.
- Evaluacion comparativa de metodos de entrenamiento: util como brazo de referencia SFT frente a variantes GRPO en experimentos academicos sobre tool calling, con resultados reproducibles en `results/`.
- Prototipado de asistentes con function calling en hardware de consumo: al ser un adaptador de 0,3 GB sobre un modelo de 3B, puede cargarse en una GPU consumer para pruebas rapidas de integracion.
- Extraccion estructurada de parametros: dado un enunciado en lenguaje natural, el modelo emite la llamada con los argumentos correctos, util para convertir texto libre en acciones ejecutables.
- Enrutamiento de consultas a herramientas internas: en un backend, el modelo decide que funcion invocar segun la intencion del usuario, reduciendo logica condicional manual.
- Investigacion sobre generalizacion de tool calling: los resultados en BFCL Non-Live AST y Live permiten estudiar el rendimiento en escenarios sinteticos frente a reales.
- Base para experimentos de RL posterior: el adaptador SFT puede servir como punto de partida (initial policy) para un entrenamiento GRPO adicional.

## Benchmarks y rendimiento

Resultados del unico run de entrenamiento (seed 0), decodificacion greedy, precision en porcentaje:

| Benchmark | Puntuacion |
|---|---|
| Validacion local, exact match (363 items) | 80,99 |
| API-Bank, estricto (597 items) | 68,34 |
| API-Bank, valores normalizados | 71,02 |
| BFCL v4 single-turn, agrupado (3.641 items) | 68,11 |
| BFCL Non-Live AST | 66,12 |
| BFCL Live | 63,43 |

No se proporcionan resultados del modelo base sin adaptador ni de las variantes GRPO en la informacion disponible, por lo que no es posible cuantificar la mejora atribuible al ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, el modelo base de 3B requiere aproximadamente 6-7 GB; con cuantizacion de 8 bits, unos 4 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones estandar, no confirmadas en la ficha).
- GPU recomendadas: A100 o H100 para evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en BF16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en BF16 y en tarjetas de 6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers + PEFT (metodo documentado por el autor), vLLM y TGI con soporte de adaptadores LoRA, llama.cpp y Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-3B SFT) | 3B + LoRA r32 | 32.768 (base) | Tool calling via SFT | qwen-research (no comercial) | Hugging Face, 18 descargas |
| Qwen2.5-3B-Instruct (base) | 3B | 32.768 | Instruccion general | qwen-research | Hugging Face, ampliamente usado |
| Variantes GRPO del mismo autor | 3B + LoRA | 32.768 | Tool calling via RL | qwen-research | Repositorio del autor (no verificadas aqui) |
| Otros adaptadores de tool calling sobre modelos de 3B | 3B + LoRA | variable | SFT/RL | variable | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Licencia qwen-research: uso limitado a investigacion y evaluacion no comercial; no apto para produccion comercial sin autorizacion.
- Resultados basados en un unico seed de entrenamiento, lo que limita la significancia estadistica de las cifras.
- El adaptador no incluye los pesos del modelo base; requiere descargar Qwen2.5-3B-Instruct por separado.
- Riesgo de alucinacion en la generacion de argumentos JSON, especialmente con esquemas de funciones complejos o no vistos en entrenamiento.
- El conjunto de entrenamiento (3.276 filas) es reducido, lo que puede provocar sobreajuste a los dominios de ToolACE, xLAM y Hammer.
- Idiomas soportados no documentados en la ficha del adaptador; el rendimiento fuera del ingles no esta verificado.
- No se documentan sesgos especificos; hereda los del modelo base Qwen2.5-3B-Instruct.
- El rendimiento en BFCL Live (63,43) es notablemente inferior al de validacion local (80,99), lo que sugiere menor generalizacion a escenarios reales.
- No se han publicado resultados del modelo base sin adaptador, por lo que no se puede aislar la contribucion del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/YashDT/qwen2.5-3b-toolrl-sft-seed0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio de codigo y resultados: https://github.com/YashDThapliyal/ministral-toolrl
- Blog del autor: https://yashdthapliyal.com/blog/ministral-toolrl.html
- Informe W&B: https://forge.coreweave.com/wandb/yashdt4321-university-of-california-berkeley/ministral-toolrl/reports/ministral-toolrl-SFT-vs-GRPO-for-tool-calling--VmlldzoxODM5MzkxNw
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
