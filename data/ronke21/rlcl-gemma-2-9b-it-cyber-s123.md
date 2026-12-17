# ronke21/rlcl-gemma-2-9b-it-cyber-s123

## Resumen

`ronke21/rlcl-gemma-2-9b-it-cyber-s123` es un fine-tuning del modelo `google/gemma-2-9b-it` publicado por el usuario ronke21 en Hugging Face. Se trata de un ajuste mediante LoRA fusionado (tag `lora-merged`) orientado a un experimento de "rlcl" (probablemente *reinforcement learning with continual learning* o similar) sobre el dominio "cyber", con el objetivo declarado en los tags de estudiar *forgetting* (olvido catastrófico) durante el ajuste. El modelo tiene 9.241.705.984 parametros y se distribuye en formato safetensors para la libreria transformers.

El modelo hereda la arquitectura y las capacidades de Gemma 2 9B IT de Google: un transformer decoder-only con 9.200 millones de parametros, ventana de contexto de 8.192 tokens y entrenamiento con instrucciones. Al ser un derivado experimental de un unico autor, con 0 descargas y 0 likes en el momento de la consulta, debe considerarse un artefacto de investigacion mas que un modelo listo para produccion.

Su relevancia es limitada fuera del contexto del experimento concreto: sirve como caso de estudio de como un ajuste LoRA sobre Gemma 2 IT afecta al rendimiento en tareas generales (olvido) frente a la mejora en el dominio especifico ("cyber"). No hay model card detallada ni datos de evaluacion publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha (Gemma 2 base soporta 8.192 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible (hereda los de Gemma 2 IT, no declarados en la ficha) |
| Licencia | No disponible (acceso restringido/gated en Hugging Face) |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-2-9b-it |
| Tamano del repositorio | 18,5 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-9b-it`, un transformer decoder-only de 9.200 millones de parametros con atencion por ventanas alternada y atencion global, normalizacion RMSNorm y activaciones GeGLU, entrenado por Google con datos web, codigo y matematicas y posteriormente ajustado con instrucciones y preferencias (RLHF). La ficha del modelo derivado no aporta detalles adicionales sobre la arquitectura interna.

Sobre esa base, el autor ha aplicado un ajuste LoRA que posteriormente se ha fusionado en los pesos (`lora-merged`) mediante un procedimiento etiquetado como `rlcl` y orientado al dominio "cyber". Los tags `forgetting` y `rlcl` sugieren que el entrenamiento se diseno para medir o mitigar el olvido catastrófico al especializar el modelo en un dominio concreto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, hiperparametros del LoRA (rango, alpha, modulos objetivo) ni si se aplico RLHF o DPO adicional. Tampoco se documentan innovaciones tecnicas propias mas alla de la fusion del adaptador.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada de Gemma 2 IT.
- Razonamiento y respuesta a instrucciones en dominios generales (sujeto a posible degradacion por el ajuste).
- Generacion de codigo y matematicas basicas, capacidades propias de Gemma 2 9B IT.
- Especializacion declarada en dominio "cyber" (seguridad, redes o similar; no se detalla en la ficha).
- Soporte de tool calling / function calling: no documentado en la ficha; Gemma 2 IT no lo soporta de forma nativa.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no declaradas en la ficha; dependen del modelo base.
- Modo "thinking" o vision/audio: no disponible.

## Casos de uso

- Estudio de olvido catastrófico en fine-tuning: el modelo sirve como punto de comparacion frente a `google/gemma-2-9b-it` para medir cuanto rendimiento general se pierde tras el ajuste LoRA en dominio "cyber". Es su proposito principal segun los tags.
- Evaluacion de tecnicas RLCL: investigadores pueden reproducir el pipeline de ajuste y comparar curvas de olvido con otras variantes del mismo autor o de la literatura.
- Experimentos de especializacion en ciberseguridad: analisis de respuestas sobre conceptos de seguridad, redes o vulnerabilidades, siempre que se valide la calidad frente al modelo base.
- Banco de pruebas de robustez: al ser un ajuste agresivo sobre un modelo instruct, puede usarse para estudiar deriva de comportamiento y alucinaciones inducidas por el fine-tuning.
- Comparativa de adaptadores LoRA fusionados: util para medir el impacto de fusionar el adaptador en los pesos frente a mantenerlo separado.
- Docencia y formacion: ejemplo practico de como un fine-tuning de un solo autor puede degradar un modelo base y por que conviene evaluar antes de desplegar.

No se recomienda su uso en produccion sin una evaluacion exhaustiva previa, dado que no hay benchmarks publicados ni model card detallada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 18-19 GB para los pesos mas overhead de activaciones y KV cache; en la practica se recomienda una GPU de 24 GB o superior.
- Cuantizacion a 8 bits: alrededor de 10-11 GB de VRAM; cabe en RTX 3090/4090 (24 GB) con margen.
- Cuantizacion a 4 bits (si se genera GGUF/AWQ, no publicados): aproximadamente 6-7 GB; cabe en RTX 4070/4080 y en GPUs de 8-12 GB con contexto reducido.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 o RTX 3090 para uso local en bf16 con contexto moderado.
- Cabe en GPU consumer: si, en RTX 3090/4090 en bf16; en GPUs de 8-12 GB solo con cuantizacion agresiva no oficial.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas). El acceso es restringido (gated), por lo que hay que aceptar condiciones en Hugging Face antes de descargar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ronke21/rlcl-gemma-2-9b-it-cyber-s123 | 9,24 B | No disponible (base: 8.192) | Sin benchmarks publicados | No disponible (gated) | Hugging Face, acceso restringido |
| google/gemma-2-9b-it | 9,24 B | 8.192 tokens | Benchmarks publicados por Google (MMLU, GSM8K, HumanEval) | Gemma Terms of Use | Hugging Face, gated |
| Mistral 7B Instruct v0.3 | 7,24 B | 32.768 tokens | Benchmarks publicados por Mistral | Apache 2.0 | Hugging Face, abierto |
| Llama 3.1 8B Instruct | 8,03 B | 131.072 tokens | Benchmarks publicados por Meta | Llama 3.1 Community License | Hugging Face, gated |

Frente al modelo base, este derivado no aporta mejoras documentadas y anade una restriccion de acceso y una licencia no declarada. Frente a Mistral 7B y Llama 3.1 8B, pierde en contexto, licencia y transparencia, aunque su interes es experimental y no competitivo.

## Limitaciones y advertencias

- Licencia no disponible: al no estar declarada y ser acceso restringido, no se puede asumir uso comercial permitido; hay que consultar las condiciones de Hugging Face y las del modelo base Gemma.
- Acceso gated: requiere aceptar condiciones en Hugging Face antes de descargar, lo que complica la automatizacion de pipelines.
- Sin model card detallada: no se documentan datos de entrenamiento, hiperparametros del LoRA ni evaluacion, lo que impide reproducir el experimento con rigor.
- Riesgo de olvido catastrófico: el propio tag `forgetting` indica que el ajuste puede degradar capacidades generales del modelo base; no se cuantifica cuanto.
- Riesgo de alucinacion: cualquier fine-tuning agresivo sobre un modelo instruct puede aumentar las alucinaciones en dominios fuera del ajuste; no hay evaluacion al respecto.
- Idiomas no declarados: se desconoce si el ajuste ha degradado el multilingueismo del modelo base.
- Sin benchmarks: no hay evidencia publicada de mejora en el dominio "cyber" ni de regresion en tareas generales.
- 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Uso en produccion no recomendado sin evaluacion propia exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-2-9b-it-cyber-s123
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Documentacion de Gemma 2: https://ai.google.dev/gemma/docs/gemma-2
- Paper de Gemma 2: https://arxiv.org/abs/2408.00118
