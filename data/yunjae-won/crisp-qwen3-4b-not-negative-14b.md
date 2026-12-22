# yunjae-won/CRISP-Qwen3-4B-Not-Negative-14B

## Resumen

CRISP-Qwen3-4B-Not-Negative-14B es un ajuste fino (finetune) del modelo Qwen3-4B de Alibaba, desarrollado por el usuario yunjae-won, que aplica destilacion contrastiva de conocimiento usando Qwen3-14B como profesor. El objetivo es mejorar la capacidad de razonamiento matematico del estudiante de 4.000 millones de parametros mediante una recompensa que compara las probabilidades de log-token del profesor bajo una instruccion de razonamiento riguroso frente a las de un prompt estandar de matematicas.

El modelo se enmarca en el metodo CRISP (Contrastive Rewards from Instruction-Steered Policies), descrito en el paper "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027). Se entrena sobre un split de 30.000 ejemplos de OpenThoughts math, con un coeficiente KL de 10 y 50 pasos de entrenamiento, y reporta una Accuracy@12 media del 25,11 % en el checkpoint final.

Es relevante porque demuestra que un modelo pequeno (4B) puede beneficiarse de senales de un profesor mas grande (14B) sin necesidad de generar datos sinteticos masivos, usando unicamente la divergencia entre distribuciones de tokens bajo dos prompts distintos. El checkpoint publicado corresponde al paso 50 y se distribuye en formato safetensors para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B |
| Tamano del repositorio | 24,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B, un transformer decoder-only denso de aproximadamente 4.022 millones de parametros. No se introduce ninguna modificacion arquitectonica: el ajuste es puramente de pesos mediante destilacion.

El entrenamiento emplea el metodo Not-Negative (14B) de CRISP. Se usa Qwen3-14B como profesor y se compara la probabilidad de log-token del profesor cuando se le pide razonamiento valido y riguroso frente a la del mismo profesor bajo el prompt estandar de matematicas. La recompensa se construye a partir de esa diferencia, y el estudiante Qwen3-4B se optimiza con un coeficiente KL (beta) de 10 durante 50 pasos sobre el split `openthoughts_math_30k_opsd_split` del dataset OpenThoughts math. No se menciona el uso de RLHF ni DPO en la informacion disponible.

Los checkpoints se publican cada 10 pasos (step-10 a step-50), y la rama `main` apunta a step-50. El paper reporta que este checkpoint alcanza una Accuracy@12 media del 25,11 % en el paso 50.

## Capacidades

- Generacion de texto conversacional en formato instruct (pipeline text-generation, tag conversational).
- Razonamiento matematico reforzado mediante destilacion contrastiva, orientado a problemas de competicion (AMC23, AIME24, AIME25, HMMT25).
- Razonamiento paso a paso con modo thinking, aunque la evaluacion reportada se realizo con el thinking desactivado.
- Generacion de codigo y conocimiento general heredados del modelo base Qwen3-4B (no verificados especificamente en la model card).
- Soporte multilingue heredado de Qwen3-4B, si bien los idiomas concretos no estan listados en la informacion proporcionada.
- No se documenta soporte explicito de tool calling, function calling ni uso como agente en la informacion disponible.

## Casos de uso

- Resolucion de problemas de matematicas de competicion: el modelo esta optimizado para problemas tipo AMC, AIME y HMMT, donde la destilacion contrastiva mejora la precision del razonamiento paso a paso respecto al base Qwen3-4B. Se usaria con sampling multiple (por ejemplo, 12 completions) y agregacion por mayoria.
- Tutoria matematica interactiva: al ser un modelo conversacional de 4B, puede desplegarse en entornos con recursos limitados para explicar soluciones paso a paso a estudiantes, manteniendo el formato instruct.
- Generacion de cadenas de razonamiento para datasets de entrenamiento: el modelo produce trazas de razonamiento etiquetadas como think que pueden filtrarse y reutilizarse para destilar otros modelos o construir datasets sinteticos de matematicas.
- Evaluacion comparativa de metodos de destilacion: al publicar checkpoints intermedios (step-10 a step-50), sirve como referencia reproducible para investigar el efecto del coeficiente KL y del numero de pasos en la destilacion contrastiva.
- Inferencia en hardware de consumo: con 4B parametros en safetensors, es viable cuantizarlo a 4 u 8 bits y ejecutarlo en GPUs consumer para prototipos de razonamiento matematico sin depender de APIs externas.
- Componente en pipelines de verificacion matematica: puede integrarse como generador de candidatos en un sistema de self-consistency o reward modeling, donde se generan varias soluciones y un verificador externo selecciona la correcta.

## Benchmarks y rendimiento

La unica metrica reportada en la informacion disponible es la Accuracy@12 media del 25,11 % en el paso 50, promediada sobre AMC23, AIME24, AIME25, HMMT25 February y HMMT25 November. La evaluacion se realizo con thinking desactivado, 12 completions por problema, temperatura 1,0, top-p 1,0, sin corte top-k y un limite de 16.384 tokens nuevos.

| Metrica | Valor |
|---|---|
| Accuracy@12 media (step-50) | 25,11 % |
| Benchmarks incluidos | AMC23, AIME24, AIME25, HMMT25 Feb, HMMT25 Nov |
| Configuracion de evaluacion | thinking off, 12 samples, T=1.0, top-p=1.0, 16.384 tokens max |

No se han publicado resultados desglosados por benchmark ni comparativas numericas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB de pesos, viable en GPUs de 8 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2,5-3 GB de pesos, viable en GPUs de 6-8 GB.
- GPUs recomendadas: A100 40GB, H100, L40S para produccion; RTX 4090, RTX 3090 y RTX 4080 para inferencia en FP16; RTX 3060 12GB o superiores para cuantizacion 4/8 bits.
- Cabe en GPU consumer: si, en RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090 y equivalentes, especialmente con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp y Ollama si se generan pesos GGUF (no se proporcionan conversiones oficiales en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Not-Negative-14B | 4,02 B | no disponible | Accuracy@12 25,11 % (media 5 benchmarks) | no disponible | Hugging Face (yunjae-won) |
| Qwen3-4B (base) | 4,02 B | no disponible | no disponible en esta ficha | no disponible | Hugging Face (Qwen) |
| Qwen3-14B (profesor) | 14 B (aproximado) | no disponible | no disponible en esta ficha | no disponible | Hugging Face (Qwen) |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otras alternativas de la misma categoria (por ejemplo, otros modelos matematicos de 4B como Qwen2.5-Math-7B o DeepSeek-Math). La comparativa se limita al modelo base y al profesor utilizados en el propio metodo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar de Qwen3-4B, es previsible que arrastre los sesgos del modelo base, pero no hay evidencia especifica.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; el ajuste en matematicas no elimina la posibilidad de generar razonamientos plausibles pero incorrectos.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: la licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar el uso comercial sin consultar el repositorio original.
- El modelo se ha entrenado solo 50 pasos sobre 30.000 ejemplos, por lo que el ajuste es limitado y puede no generalizar fuera del dominio matematico.
- La evaluacion reportada usa thinking desactivado; el rendimiento con thinking activado no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El paper asociado (arXiv:2612.15491) esta marcado como ICLR 2027, lo que sugiere que la informacion puede ser preliminar o no revisada de forma independiente.
- El tamano del repositorio (24,1 GB) es notablemente superior al de los pesos en FP16 (aproximadamente 8 GB), probablemente por incluir multiples checkpoints; conviene verificar que rama se descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Not-Negative-14B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Not-Negative-14B/tree/step-50
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Paper: https://arxiv.org/abs/2612.15491
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
