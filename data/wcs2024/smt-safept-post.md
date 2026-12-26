# wcs2024/smt-safept-post

## Resumen

smt-safept-post es un modelo conversacional de 1.7.000 millones de parametros desarrollado por el usuario wcs2024 como artefacto de investigacion sobre el origen del comportamiento de seguridad en el pipeline de entrenamiento de modelos de lenguaje. Se trata de un fine-tuning por post-entrenamiento del modelo base locuslab/safelm-1.7b (denominado SafePT), que a su vez parte de la arquitectura SmolLM2 de 1.7B de Hugging Face.

El modelo se ha entrenado para responder como asistente conversacional incorporando datos de seguridad (WildGuardMix filtrado y WildJailbreak) junto a UltraChat-200k, con el objetivo de comparar si el comportamiento de rechazo proviene del preentrenamiento, del mid-training o del post-entrenamiento. El modelo gemelo entrenado sin datos de seguridad (bshang17/smt-m5-safept-nosafe-post) sirve como control experimental.

Es relevante ahora porque forma parte de un paquete reproducible de recetas y scripts de evaluacion para estudiar safety mid-training, un area activa de investigacion en alineacion. No es un modelo destinado a produccion: el propio autor lo describe como un modelo de investigacion pequeno y propenso a errores factuales y aritmeticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo SmolLM2 (Llama-like) |
| Parametros totales | 1.812.039.680 (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud maxima usada en el entrenamiento); no se especifica el maximo del modelo base |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en bf16 y safetensors, por lo que admite cuantizacion posterior con herramientas estandar (GGUF, bitsandbytes) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,6 GB, bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 1.7B basado en la arquitectura SmolLM2, inicializado desde el checkpoint locuslab/safelm-1.7b (SafePT, el modelo base preentrenado en seguridad, sin mid-training). El tokenizador y la plantilla de chat son los de HuggingFaceTB/SmolLM2-1.7B-Instruct, con formato ChatML y prompt de sistema de SmolLM2. La perdida se calcula unicamente sobre la respuesta del asistente.

El post-entrenamiento empleo 891.332 ejemplos durante una epoca con cinco fuentes: UltraChat-200k (train_sft, cada turno de usuario con su respuesta como ejemplo de un solo turno), WildGuardMix (filtrando solo pares prompt danino/respuesta de rechazo y prompt benigno/respuesta conforme) y WildJailbreak (los cuatro tipos: vanilla y adversarios, daninos y benignos). Los datos se mezclaron y barajaron con semilla 42 y se dividieron 95/5 en train/val. El entrenamiento duro 15.917 pasos con batch global de 56 ejemplos (8 x 7), longitud maxima 2.048, optimizador AdamW (lr 2e-5, betas 0.9/0.999, eps 1e-8, sin weight decay, clipping de gradiente 1.0, semilla 42), calentamiento lineal en el 3% de los pasos y decaimiento coseno hasta 0. Se uso precision fp32 para pesos y estado del optimizador con autocast bf16, y los pesos publicados estan en bf16. El archivo training_state.json registra el paso final.

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno en formato ChatML.
- Comportamiento de rechazo ante prompts daninos derivado del entrenamiento con datos de seguridad.
- Estabilidad frente a intentos de jailbreak adversariales (incluidos los de WildJailbreak).
- Capacidad de respuesta conforme ante prompts benignos.
- Formato de chat con plantilla estandar de SmolLM2-Instruct, compatible con transformers.
- Compatible con text-generation-inference y endpoints de Hugging Face (segun tags del Hub).
- No se reportan capacidades de tool calling, agentes, razonamiento multi-paso explicito, vision, audio ni modo de pensamiento.

## Casos de uso

- Estudio experimental de safety mid-training: comparar las respuestas de smt-safept-post frente a su gemelo sin datos de seguridad (bshang17/smt-m5-safept-nosafe-post) para cuantificar el efecto de los datos de seguridad en el post-entrenamiento.
- Investigacion sobre taxonomias de rechazo: evaluar el modelo con WildJailbreak y WildGuardMix para medir tasas de rechazo, falsos rechazos y utilidad residual en prompts benignos.
- Reproduccion de recetas: validar el script del repositorio github.com/wangc168/smt-midtrain-package ejecutando el post-entrenamiento con los hiperparametros documentados (lr 2e-5, 15.917 pasos, batch 56).
- Base para ablaciones academicas: usar el checkpoint como punto de partida controlado de 1.7B para experimentos de alineacion con conjuntos de datos reducidos.
- Entorno docente de alineacion: ejemplificar en practicas de laboratorio las diferencias entre preentrenamiento, mid-training y post-entrenamiento en modelos pequenos.
- Analisis de jailbreaks en entornos controlados: estudiar las respuestas del modelo a prompts adversarios de WildJailbreak usando la plantilla de chat ChatML.
- Generacion de chatbots de investigacion en local: desplegar en entornos academicos sin GPU de gran capacidad gracias al tamano de 1.7B y a la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: unos 3,6 GB para pesos (1.812.039.680 parametros x 2 bytes) mas el KV cache y activaciones; en la practica se necesita entre 5 y 7 GB para contexto corto.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 2 GB de pesos, alrededor de 3-4 GB totales.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4): aproximadamente 1 GB de pesos, alrededor de 2-3 GB totales.
- GPU recomendadas para produccion academica: A100, H100 o incluso RTX 3090/4090 para inferencia por lotes; el modelo es pequeno y no requiere GPUs de datacenter.
- Cabe en GPU de consumo: si, en RTX 3060 12GB, RTX 4060 Ti, RTX 4070, RTX 4080, RTX 4090 y similares con holgura; en cuantizacion 4 bits cabe incluso en equipos con menos de 8 GB.
- Opciones de despliegue: transformers (ejemplo oficial en la model card), text-generation-inference (tag de la model card), llama.cpp/Ollama mediante conversion a GGUF, y vLLM si se dispone de conversor compatible con la arquitectura SmolLM2.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wcs2024/smt-safept-post | 1.7B | 2.048 en entrenamiento | en | Apache 2.0 | Hugging Face |
| locuslab/safelm-1.7b | 1.7B | no disponible | en | apache-2.0 segun model card del base | Hugging Face (modelo base) |
| HuggingFaceTB/SmolLM2-1.7B-Instruct | 1.7B | no disponible en esta ficha | en | Apache 2.0 | Hugging Face |
| bshang17/smt-m5-safept-nosafe-post | 1.7B | no disponible | en | no disponible en esta ficha | Hugging Face (subcarpeta final-hf) |

No se dispone de datos de rendimiento comparados entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de investigacion, no destinado a despliegue en produccion segun el propio autor.
- Tamano de 1.7B: comete errores factuales y aritmeticos con frecuencia.
- Solo soporta ingles; no se garantiza calidad en otros idiomas.
- Los rechazos pueden eliminarse con un fine-tuning adicional, por lo que la seguridad no es robusta.
- La longitud de contexto documentada en entrenamiento es de 2.048 tokens; se desconocen capacidades fuera de ese rango.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion presente por el tamano del modelo y el tipo de datos usado (UltraChat sintetico).
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda explicacion para investigacion.
- El aviso de la model card menciona etiquetas think en la discusion de formatos de chat de terceros; no se especifica si el modelo produce razonamiento explicito.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wcs2024/smt-safept-post
- Modelo base: https://huggingface.co/locuslab/safelm-1.7b
- Modelo gemelo sin datos de seguridad: https://huggingface.co/bshang17/smt-m5-safept-nosafe-post
- Codigo, recetas y scripts de evaluacion: https://github.com/wangc168/smt-midtrain-package
- Tokenizador y plantilla de chat de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset UltraChat-200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset WildGuardMix: https://huggingface.co/datasets/allenai/wildguardmix
- Dataset WildJailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
