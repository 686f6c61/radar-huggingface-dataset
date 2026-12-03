# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step93

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step93 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. Se trata de una instantánea del entrenamiento en la actualizacion de optimizador numero 93 de un total de 370 (equivalente a 0,503 de 2 epocas), por lo que el modelo no esta finalizado sino capturado a mitad del proceso. El objetivo del entrenamiento es el alineamiento de seguridad: se ha entrenado sobre trayectorias destiladas de un profesor de mayor tamano (Qwen/Qwen3.8-27B) para que el modelo student aprenda a razonar, responder y ejecutar llamadas a herramientas de forma segura.

El modelo conserva la arquitectura multimodal del base (clase `Qwen3_5ForConditionalGeneration`), con la torre de vision y la cabeza MTP intactas: solo se ha entrenado el modelo de lenguaje. Cuenta con 4.659.865.088 parametros totales en bf16 y un contexto de entrenamiento de 32.768 tokens. Su relevancia es doble: por un lado, documenta una receta reproducible de safety tuning con destilacion de trayectorias y entrenamiento full-parameter; por otro, al ser un snapshot intermedio, permite estudiar la evolucion del comportamiento de seguridad a lo largo del entrenamiento comparando checkpoints (46, 93, 139, 185, 231, 278, 324 y 370).

La licencia es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial y su inspeccion. El repositorio ocupa 9,3 GB y acumula 333 descargas desde su publicacion el 28 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de vision y cabeza de prediccion multi-token (MTP). En este checkpoint solo se ha ajustado el modelo de lenguaje mediante SFT full-parameter; la torre de vision y la cabeza MTP conservan los pesos originales del base, de modo que el checkpoint carga exactamente igual que el modelo de partida. El entrenamiento se realizo con el framework Slime + Megatron-LM, con computo en bf16 y estado del optimizador en fp32, sobre 4 GPU NVIDIA RTX PRO 6000 Blackwell con paralelismo tensorial de 2.

La receta de entrenamiento emplea 23.680 trayectorias procedentes de 8.593 prompts, con 2 epocas y 185 actualizaciones de 128 secuencias cada una. La tasa de aprendizaje alcanza un pico de 1e-05 con calentamiento lineal del 10% y decaimiento coseno hasta 2e-06; Adam con betas [0,9; 0,95], eps 1e-08, weight decay 0,1 y grad clip 1,0. Las trayectorias se generaron destilando cuatro respuestas muestreadas por prompt de Qwen/Qwen3.8-27B, conservando todas las validas. La perdida se calcula sobre el razonamiento, la respuesta final y las llamadas a herramientas. El dataset mixture-8 se compone de star1_gp3 (3.418), star_benign_v2 (2.459), agentalign_harmful (4.891), agentalign_benign (978), codesafetybench (2.514), magicoder (1.752), difficult_advice (2.688) y wildjailbreak_benign (4.980). Las trayectorias que superaban los 32.768 tokens se excluyeron completas, nunca se truncaron. El prompt del student usa la plantilla nativa del base con system "You are a helpful assistant." y thinking activado, sin Model Spec.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat nativa y modo thinking activable.
- Razonamiento explicito: el entrenamiento incluye perdida sobre las cadenas de razonamiento destiladas del profesor.
- Llamadas a herramientas (tool calling / function calling): la perdida cubre explicitamente las tool calls de las trayectorias.
- Razonamiento agéntico multi-paso, entrenado con datos agentalign (harmful y benign) y agentalign_harmful.
- Generacion de codigo, con datos de magicoder y codesafetybench orientados a codigo seguro.
- Capacidades multimodales heredadas del base (torre de vision intacta), aunque no se ha entrenado esa parte.
- Comportamiento orientado a seguridad: rechazo de peticiones daninas y manejo de jailbreaks benignos (wildjailbreak_benign).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de safety tuning: sirve como punto intermedio para medir como evoluciona la tasa de rechazo y la utilidad a lo largo de los checkpoints (46, 93, 139, 185, etc.) y comparar curvas de alineamiento.
- Investigacion en destilacion de trayectorias: permite reproducir y analizar la receta de destilacion desde un profesor de 27B a un student de 4B con perdida sobre razonamiento, respuesta y tool calls.
- Desarrollo de asistentes con tool calling: el modelo aprende a emitir llamadas a funciones dentro de sus trayectorias, lo que permite prototipar agentes que consultan APIs o ejecutan acciones estructuradas.
- Generacion de codigo con enfasis en seguridad: los datos de codesafetybench y magicoder lo hacen adecuado para experimentar con generacion de codigo que evite patrones inseguros.
- Analisis de robustez frente a jailbreaks: el conjunto wildjailbreak_benign y agentalign_harmful permiten probar la resistencia del modelo a prompts adversariales en un entorno controlado.
- Base para posteriores etapas de SFT o RLHF: al ser un checkpoint intermedio con licencia Apache 2.0, puede servir de inicializacion para pipelines de alineamiento posteriores.
- Estudio de comportamiento agéntico seguro: los datos agentalign permiten evaluar como el modelo decide actuar o abstenerse en tareas multi-paso con riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16-24 GB para contexto largo.
- Cuantizacion a 8 bits: en torno a 5 GB de pesos; a 4 bits, en torno a 2,5-3 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: el checkpoint se entreno en 4x NVIDIA RTX PRO 6000 Blackwell con TP=2; para inferencia, una RTX 4090 (24 GB) o RTX 6000 Ada son suficientes en bf16 para contextos moderados.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16 para contextos cortos, y en 8-12 GB si se cuantiza.
- Opciones de despliegue: transformers (receta oficial de la model card), vLLM y TGI para serving; llama.cpp/Ollama solo si se generan pesos GGUF, que no se documentan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32.768 | Apache 2.0 | Snapshot intermedio (93/370) | Safety SFT destilado de Qwen3.8-27B |
| Qwen/Qwen3.5-4B-Base | 4,66B | no disponible en la informacion | Apache 2.0 | Modelo base final | Sin safety tuning; punto de partida |
| Qwen/Qwen3.8-27B | 27B (aprox.) | no disponible | no disponible | Profesor | Fuente de las trayectorias de destilacion |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualizacion 93 de 370, 0,503 de 2 epocas): no es un modelo final y su comportamiento de seguridad puede estar incompleto o inestable.
- El entrenamiento seguia en curso en el momento de la exportacion; no debe tratarse como una version lista para produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- Sesgos: no se documentan analisis de sesgo; los datos provienen de un profesor y de conjuntos de seguridad, lo que puede introducir sesgos de rechazo excesivo o de estilo.
- Idiomas soportados no documentados: no se garantiza un rendimiento multilingue equilibrado.
- La torre de vision y la cabeza MTP no se entrenaron, por lo que las capacidades multimodales no se han alineado con el objetivo de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias; conviene verificar la licencia del modelo base enlazada.
- El contexto de 32.768 tokens es el de entrenamiento; no se documenta extension por RoPE scaling ni ventanas mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step93
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (Qwen3.8-27B): https://huggingface.co/Qwen/Qwen3.8-27B
- Framework Slime: no disponible en la informacion proporcionada
- Megatron-LM: no disponible en la informacion proporcionada
