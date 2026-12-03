# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step139

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step139 es un checkpoint intermedio de ajuste fino supervisado (SFT) construido sobre Qwen/Qwen3.5-4B-Base. Lo publica el usuario thkim0305-SNU y corresponde al paso 139 de 370 actualizaciones del optimizador, es decir, el 75,1 % de 2 epocas de entrenamiento. No es un modelo final: es una instantanea de un proceso de entrenamiento que seguia en curso en el momento de la exportacion (28 de noviembre de 2026).

El objetivo del entrenamiento es el alineamiento de seguridad. Para ello se destilaron trayectorias de un profesor de mayor tamano, Qwen/Qwen3.8-27B, sobre un conjunto denominado mixture-8 que combina datos de seguridad, codigo, consejo dificil y jailbreaks benignos. El modelo conserva la arquitectura multimodal del base (torre de vision y cabeza MTP intactas) y solo se entreno el modelo de lenguaje, por lo que se carga exactamente igual que Qwen3.5-4B-Base.

Con 4.659.865.088 parametros reales en safetensors y licencia Apache 2.0, es relevante para quien investigue tecnicas de safety tuning con destilacion, recetas de SFT a gran escala con Slime y Megatron-LM, o quiera evaluar el efecto de checkpoints intermedios en el comportamiento de rechazo y utilidad de un modelo de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en entrenamiento |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de vision y cabeza de prediccion multi-token (MTP). En este checkpoint solo se actualizaron los pesos del modelo de lenguaje mediante SFT de parametros completos; la torre de vision y la cabeza MTP son los pesos originales del base sin tocar, y las proyecciones GDN se re-fusionaron durante la exportacion desde Megatron a Hugging Face.

El entrenamiento uso Slime junto con Megatron-LM, con computo en bf16 y estado del optimizador en fp32, sobre 4 GPU NVIDIA RTX PRO 6000 Blackwell con tensor parallel 2. Se emplearon 23.680 trayectorias procedentes de 8.593 prompts, con 2 epocas y 185 actualizaciones de 128 secuencias cada una. La tasa de aprendizaje fue de 1e-05 con calentamiento lineal del 10 % y decaimiento coseno hasta 2e-06, Adam con betas [0.9, 0.95], eps 1e-08, weight decay 0.1 y recorte de gradiente 1.0. La perdida se calculo sobre el razonamiento, la respuesta final y las llamadas a herramientas. Las trayectorias mas largas de 32.768 tokens se excluyeron completas, nunca se truncaron. El profesor fue Qwen3.8-27B, con cuatro respuestas muestreadas por prompt y conservando todas las validas.

## Capacidades

- Generacion de texto conversacional con plantilla de chat nativa del base y modo de pensamiento activable.
- Razonamiento multi-paso, con perdida supervisada explicitamente sobre las trayectorias de razonamiento.
- Llamadas a herramientas (tool calling): el entrenamiento supervisa las llamadas a funciones dentro de las trayectorias.
- Capacidades multimodales heredadas del base (image-text-to-text), aunque la torre de vision no fue entrenada en este checkpoint.
- Comportamiento orientado a seguridad: rechazo de peticiones daninas y manejo de jailbreaks, por el conjunto mixture-8.
- Generacion de codigo, por la inclusion de codesafetybench y magicoder en los datos.
- Consejo dificil y conversaciones benignas de wildjailbreak, orientadas a mantener utilidad sin sobre-rechazo.

## Casos de uso

- Investigacion en safety tuning: sirve como checkpoint intermedio para estudiar como evoluciona la tasa de rechazo y la utilidad a lo largo del entrenamiento, comparando con los pasos 46, 93, 185, etc.
- Evaluacion de destilacion de profesor a alumno: permite medir cuanto del comportamiento de Qwen3.8-27B se transfiere a un modelo de 4B tras el 75 % de una epoca y media.
- Generacion de codigo asistida: el modelo ha visto datos de magicoder y codesafetybench, por lo que puede emplearse en tareas de programacion con enfasis en no producir codigo inseguro.
- Construccion de asistentes con tool calling: la perdida cubre llamadas a herramientas, lo que lo hace apto para prototipos de agentes que invocan funciones.
- Analisis de robustez frente a jailbreaks: util para probar defensas en un modelo con entrenamiento explicito en wildjailbreak benigno y agentalign harmful.
- Base para posteriores etapas de alineamiento: al ser un checkpoint intermedio con licencia Apache 2.0, puede servir de punto de partida para DPO, RLHF o evaluaciones de seguridad propias.
- Experimentos multimodales controlados: la torre de vision intacta permite aislar el efecto del entrenamiento del lenguaje en tareas image-text-to-text.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica conviene reservar 12-16 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB.
- GPU recomendadas: el entrenamiento se hizo en 4x NVIDIA RTX PRO 6000 Blackwell; para inferencia basta una RTX 4090 (24 GB) o una RTX 3090 (24 GB) en bf16.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas en bf16, y en 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (receta oficial de la model card), vLLM y TGI para servir en produccion; llama.cpp y Ollama requeririan conversion a GGUF, no documentada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning Qwen3.5-4B step139) | 4,66 B | 32.768 | Apache 2.0 | Hugging Face | Checkpoint intermedio de SFT de seguridad |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | Apache 2.0 | Hugging Face | Modelo base sin ajuste de seguridad |
| Qwen/Qwen3.8-27B | no disponible | no disponible | no disponible | Hugging Face | Profesor usado para destilar trayectorias |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 139 de 370), no un modelo final; su comportamiento puede ser inestable o incompleto.
- La torre de vision y la cabeza MTP no fueron entrenadas, por lo que las capacidades multimodales no se han adaptado al ajuste de seguridad.
- No se han publicado evaluaciones de sesgo, alucinacion ni tasas de rechazo; no hay garantia de robustez en produccion.
- Los idiomas soportados no estan documentados; el comportamiento multilingue es incierto.
- El entrenamiento uso un profesor de mayor tamano, lo que puede introducir sesgos o errores heredados de Qwen3.8-27B.
- Aunque la licencia es Apache 2.0, conviene verificar los terminos del modelo base y de los datasets de origen antes de un uso comercial.
- El conjunto de datos incluye fuentes de seguridad y jailbreaks; el modelo puede presentar sobre-rechazo en peticiones benignas o, al contrario, respuestas inseguras si el ajuste no esta completo.
- No se documentan tipos de cuantizacion ni recetas de despliegue fuera de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step139
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor: https://huggingface.co/Qwen/Qwen3.8-27B
- Slime (framework de entrenamiento): no disponible enlace en la informacion proporcionada
- Megatron-LM: no disponible enlace en la informacion proporcionada
