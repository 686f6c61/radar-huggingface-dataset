# yunjae-won/CRISP-Qwen3-4B-Negative-4B

## Resumen

CRISP-Qwen3-4B-Negative-4B es un ajuste fino (finetune) del modelo Qwen3-4B desarrollado por el usuario yunjae-won, publicado en Hugging Face el 22 de diciembre de 2026. Forma parte de la colección CRISP (Contrastive Rewards from Instruction-Steered Policies) y se asocia al articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027).

El modelo se entrena mediante destilacion contrastiva de conocimiento para tareas de matematicas: la recompensa compara Qwen3-14B bajo un prompt matematico estandar frente a una politica de referencia Qwen3-4B "negativamente dirigida" (steered) que recibe instrucciones de producir una solucion incorrecta sin reconocer el error. El estudiante es Qwen3-4B, con 4.022.468.096 parametros segun los metadatos del Hub.

Su relevancia es metodologica: propone usar profesores "peores pero fiables" como senal negativa en destilacion contrastiva, en lugar de depender unicamente de profesores mas fuertes. El checkpoint publicado (step-50) alcanza un Accuracy@12 medio del 26,71% en un conjunto de benchmarks matematicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B; detalles internos no disponibles) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B |
| Metodo de entrenamiento | Destilacion contrastiva (CRISP), variante Negative (4B) |
| Politicas de recompensa | Qwen3-14B (numerador) / Qwen3-4B negativamente dirigida (denominador) |
| Coeficiente KL (beta) | 1 |
| Pasos de entrenamiento | 50 |
| Checkpoint publicado | step-50 (main); tags cada 10 pasos de step-10 a step-50 |
| Dataset de entrenamiento | yunjae-won/openthoughts_math_30k_opsd_split |
| Tamano del repositorio | 40,2 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B (transformer denso de 4.022 millones de parametros) y se ajusta mediante un procedimiento de destilacion contrastiva denominado CRISP. En la variante "Negative (4B)", la funcion de recompensa compara la salida de Qwen3-14B bajo un prompt matematico estandar con la de una politica de referencia Qwen3-4B que ha sido dirigida negativamente: se le pide explicitamente que genere una solucion incorrecta sin admitir el error. Esta referencia actua como "peor profesor fiable" para construir la senal contrastiva.

El entrenamiento utiliza el split de matematicas de OpenThoughts (30.000 ejemplos, segun el nombre del dataset), con un coeficiente de penalizacion KL de 1 y 50 pasos de optimizacion. Se publican checkpoints intermedios cada 10 pasos (step-10 a step-50), siendo step-50 el checkpoint reportado en la Figura 7 del articulo y el que apunta la rama main. No se dispone de informacion sobre el numero total de tokens procesados, la composicion completa del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional en el pipeline text-generation.
- Razonamiento matematico: el entrenamiento se centra en problemas de competicion (AMC23, AIME24, AIME25, HMMT25), con evaluacion en modo sin thinking.
- Destilacion de conocimiento: el modelo esta disenado como estudiante en un esquema de destilacion contrastiva.
- Compatibilidad con text-generation-inference y endpoints compatibles (segun los tags del Hub).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el modelo base Qwen3-4B lo soporta, pero no se documenta para este finetune.
- Modo thinking: la evaluacion reportada se realizo con thinking desactivado; no se documenta el comportamiento con etiquetas think activas.

## Casos de uso

- Evaluacion de metodos de destilacion contrastiva: el modelo sirve como referencia reproducible para investigar el uso de profesores negativos fiables en destilacion, comparando checkpoints step-10 a step-50 con el mismo protocolo de evaluacion (Accuracy@12, temperatura 1.0, top-p 1.0, 16.384 tokens nuevos).
- Generacion de soluciones matematicas de competicion: adecuado para problemas de tipo AMC/AIME/HMMT, donde el modelo ha sido entrenado y evaluado especificamente con datos de OpenThoughts math.
- Investigacion en alineacion y recompensas: la variante Negative (4B) permite estudiar como una politica negativamente dirigida influye en la senal de recompensa y en el comportamiento final del estudiante.
- Fine-tuning posterior en dominios matematicos: al estar basado en Qwen3-4B y usar formato transformers/safetensors, puede actuar como punto de partida para ajustes adicionales en tareas cuantitativas.
- Experimentos de ablacion sobre coeficiente KL y pasos de entrenamiento: la disponibilidad de checkpoints cada 10 pasos facilita analizar la evolucion de la precision a lo largo del entrenamiento.
- Integracion en pipelines de investigacion con TGI: los tags text-generation-inference y endpoints_compatible permiten desplegarlo en infraestructura de inferencia estandar para experimentos reproducibles.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los siguientes:

| Metrica | Valor |
|---|---|
| Mean Accuracy@12 (step 50) | 26,71% |
| Conjunto de evaluacion | AMC23, AIME24, AIME25, HMMT25 February, HMMT25 November (media) |
| Protocolo | Thinking desactivado, 12 completions por problema, temperatura 1.0, top-p 1.0, sin top-k, limite de 16.384 tokens nuevos |

No se han publicado resultados desglosados por benchmark ni comparaciones numericas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 8-9 GB solo para pesos, mas KV cache y overhead; en la practica se recomienda al menos 16 GB para contextos moderados.
- Cuantizacion a 8 bits: aproximadamente 4-5 GB de pesos; cuantizacion a 4 bits: aproximadamente 2,5-3 GB de pesos (estimaciones basadas en el numero de parametros; no se publican cuantizaciones oficiales).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con TGI; RTX 4090 o RTX 3090 para inferencia en una sola GPU con cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion 4 bits, y en tarjetas de 16 GB o mas en fp16.
- Opciones de despliegue: transformers, text-generation-inference (tags del Hub); llama.cpp, Ollama y vLLM no estan documentados para este modelo, aunque al ser safetensors de Qwen3-4B son tecnicamente conversionables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Negative-4B | 4.022 M | no disponible | Accuracy@12 medio 26,71% en math | no disponible | Hugging Face (yunjae-won) |
| Qwen3-4B (base) | 4.000 M aprox. | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (Qwen) |
| Qwen3-14B (profesor) | 14.000 M aprox. | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (Qwen) |

No se dispone de datos suficientes en la informacion proporcionada para comparar el rendimiento de este finetune con alternativas de la misma categoria (por ejemplo, otros finetunes matematicos de Qwen3-4B). Los datos de Qwen3-4B y Qwen3-14B se incluyen solo como referencia de la familia base.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue en produccion.
- Idiomas no documentados: no hay informacion sobre el soporte multilingue de este finetune.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el entrenamiento en matematicas no garantiza correccion en otros dominios.
- Contexto: la longitud de contexto no esta documentada en esta ficha; la evaluacion uso un limite de 16.384 tokens nuevos, lo que sugiere capacidad de generacion larga, pero no confirma la ventana total.
- Ambito limitado: el ajuste se realizo sobre un split de matematicas de 30.000 ejemplos y 50 pasos; el modelo puede degradar capacidades generales del Qwen3-4B original fuera de tareas matematicas.
- Checkpoint principal: main apunta a step-50; los checkpoints intermedios (step-10 a step-50) pueden presentar comportamiento distinto y no deben mezclarse en evaluaciones sin documentarlo.
- Repositorio de 40,2 GB: el almacenamiento incluye multiples checkpoints; descargar solo la rama necesaria.
- Sin datos de despliegue: no se documentan latencias, throughput ni cuantizaciones oficiales, por lo que las estimaciones de hardware son aproximadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-4B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-4B/tree/step-50
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Articulo: https://arxiv.org/abs/2612.15491
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
