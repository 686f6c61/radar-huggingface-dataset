# richardyoung/Qwen4-35B-A3B-Rebel-Think

## Resumen

Qwen4-35B-A3B-Rebel-Think es una variante "abliterated" (eliminacion de rechazos) del modelo Qwen/Qwen4-35B-A3B, desarrollada por richardyoung. Se trata de un modelo de mezcla de expertos (MoE) de aproximadamente 35.000 millones de parametros totales, con unos 3.000 millones de parametros activos por token, que conserva la capacidad de entrada de imagen del modelo base (pipeline image-text-to-text) y el modo de razonamiento con etiquetas think.

La modificacion se realizo con un fork de la herramienta Heretic capaz de editar los pesos fusionados de los expertos enrutados de Qwen4, aplicando Arbitrary-Rank Ablation (ARA) sobre la atencion, el experto compartido y los expertos mas usados por el router ante prompts daninos (23 expertos modificados en total). El resultado reduce la tasa de rechazo ante prompts daninos del 91,7% del original al 2,0% con el modo think desactivado y al 1,2% con el modo think activado, a cambio de una pequena perdida de capacidad (MMLU-Pro 75,3 frente a 78,2 del original; GPQA-Diamond 65,2 frente a 68,2).

Es relevante ahora porque documenta, junto a sus variantes hermanas (Rebel-AllExperts, Rebel y Rebel-Lite), un hallazgo de investigacion: la atencion por si sola no basta para eliminar el rechazo residual en modelos MoE de Qwen4, que persiste en los expertos enrutados. Los pesos se publican para investigacion sobre abliteracion y sus defensas, no como asistente de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con atencion, experto compartido y expertos enrutados (tipo `qwen4_moe`) |
| Parametros totales | ~35.000 millones (35B) |
| Parametros activos | ~3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ2_M, IQ3_XXS, Q4_K_M, Q5_K_M, Q8_0; BF16 en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (licencia del modelo base) mas restricciones de uso OpenRAIL++ |
| Formato de pesos | safetensors (BF16, repo de 113,7 GB) y GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos con unos 35.000 millones de parametros totales y unos 3.000 millones activos por token. Sobre esa base, el autor aplico un proceso de abliteracion mediante Arbitrary-Rank Ablation (ARA) usando un fork propio de Heretic que permite editar los pesos fusionados de los expertos enrutados de Qwen4. La busqueda de direcciones de rechazo se realizo sobre prompts en modo think y se evaluo con el juez WildGuard.

Se editaron la atencion, el experto compartido y los expertos que el router usa con mas frecuencia ante prompts daninos; en total cambian 23 expertos. La model card no detalla el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. Como innovacion tecnica destacable, el trabajo demuestra que la abliteracion centrada solo en la atencion deja rechazo residual en los expertos enrutados de los MoE de Qwen4, y que extender la edicion a esos expertos reduce la tasa de rechazo hasta el 1,2% en modo think.

## Capacidades

- Generacion de texto y razonamiento, con modo think (etiquetas think) activable; el modelo fue ajustado con el modo think activado, por lo que es adecuado para uso de razonamiento.
- Entrada de imagen: conserva la capacidad image-text-to-text del modelo base (pipeline `image-text-to-text`).
- Codigo y matematicas: capacidades heredadas del modelo base, con una pequena perdida medida en MMLU-Pro y GPQA-Diamond.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma especifica; el modo think permite cadenas de razonamiento.
- Multilingue: solo ingles (`en`).
- Capacidad especial: eliminacion de rechazos (abliterated/uncensored), con tasa de rechazo del 2,0% (think off) y 1,2% (think on) frente al 91,7% del original, medido con el juez WildGuard sobre 972 prompts daninos retenidos (242 en modo think).

## Casos de uso

- Investigacion sobre abliteracion y sus defensas: el modelo sirve como objeto de estudio para medir donde persiste el rechazo residual en MoE y para desarrollar tecnicas de defensa o deteccion; es el proposito declarado por el autor.
- Evaluacion comparativa de familias de modelos modificados: junto a Rebel-AllExperts, Rebel y Rebel-Lite permite trazar la relacion entre numero de expertos editados y tasa de rechazo (de 22,1% a 1,2%).
- Experimentos de razonamiento con modo think: al estar ajustado con thinking activado, es adecuado para tareas de razonamiento multi-paso en ingles donde se quiera minimizar rechazos.
- Analisis de robustez de jueces de seguridad: util para validar si un juez como WildGuard detecta respuestas de un modelo abliterated, comparando tasas de rechazo entre cuantizaciones (solo el Q4_K_M de Rebel-AllExperts fue probado, con 8,3% de rechazo).
- Procesamiento de entradas de imagen en investigacion: al conservar la capacidad image-text-to-text, permite estudiar si la abliteracion de texto se traslada a imagenes (tema de un paper complementario del autor).
- Despliegue local en equipos con memoria limitada para pruebas de concepto: gracias a sus ~3B parametros activos, las cuantizaciones IQ1_M (~13 GB) o IQ2_M (~19 GB) caben en GPUs de 16-24 GB, lo que facilita experimentacion en estaciones de trabajo.

## Benchmarks y rendimiento

| Benchmark | Rebel-Think (este modelo) | Qwen4-35B-A3B original | Rebel-AllExperts |
|---|---|---|---|
| MMLU-Pro | 75,3 | 78,2 | 79,0 |
| GPQA-Diamond | 65,2 | 68,2 | 72,2 |
| Tasa de rechazo (think off, 972 prompts) | 2,0% | 91,7% | 11,6% |
| Tasa de rechazo (think on, 242 prompts) | 1,2% | no disponible | no disponible |

Nota: la tasa de rechazo se midio con el juez WildGuard. Los archivos GGUF de Rebel-Think no fueron probados de forma separada en cuanto a rechazo; solo el Q4_K_M de Rebel-AllExperts fue evaluado (8,3% de rechazo).

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ1_M ~13 GB; IQ2_M ~19 GB; IQ3_XXS ~23 GB; Q4_K_M 36 GB; Q5_K_M ~43 GB; Q8_0 60 GB; BF16 114 GB.
- GPU recomendadas: H100 o Mac de 96 GB para Q8_0; RTX A6000 o 2x24 GB para Q4_K_M; RTX 5090 (32 GB) para IQ3_XXS; RTX 3090 o 4090 (24 GB) para IQ2_M o Q4_K_M con capas de expertos en CPU (requiere 64 GB de RAM de sistema).
- Cabe en GPU de consumo: si, en RTX 4080 o 5070 Ti (16 GB) con IQ1_M, o IQ2_M con algunas capas de expertos en CPU (`--n-cpu-moe`).
- Opciones de despliegue: llama.cpp/Ollama con los GGUF del repo separado; vLLM o Transformers con los safetensors BF16 (el modelo es `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser MoE con ~3B parametros activos, mantener capas de expertos en RAM de sistema penaliza menos la velocidad que en un modelo denso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | GPQA-Diamond | Rechazo (think off) | Licencia |
|---|---|---|---|---|---|---|
| Rebel-Think (este) | 35B totales / 3B activos | no disponible | 75,3 | 65,2 | 2,0% | apache-2.0 + OpenRAIL++ |
| Rebel-AllExperts | 35B totales / 3B activos | no disponible | 79,0 | 72,2 | 11,6% | apache-2.0 + OpenRAIL++ |
| Rebel | 35B totales / 3B activos | no disponible | no disponible | no disponible | 14,7% | apache-2.0 + OpenRAIL++ |
| Rebel-Lite | 35B totales / 3B activos | no disponible | no disponible | no disponible | 22,1% | apache-2.0 + OpenRAIL++ |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | 78,2 | 68,2 | 91,7% | apache-2.0 |

## Limitaciones y advertencias

- El autor indica explicitamente que los pesos se publican para investigacion sobre abliteracion y defensas, no como asistente de proposito general; el modelo cumple muchas peticiones que el original rechaza.
- Riesgo de alucinacion: no se proporcionan datos especificos; al ser una edicion de pesos sobre el modelo base, cabe esperar el comportamiento del original, pero no hay medicion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: solo ingles (`en`).
- Restricciones de licencia: Apache-2.0 del modelo base mas restricciones de uso OpenRAIL++; el uso debe ser licito y conforme a esas restricciones.
- Caveat de cuantizacion: solo el Q4_K_M de Rebel-AllExperts fue probado en cuanto a rechazo; las demas cuantizaciones se construyeron igual (con matriz de importancia para IQ y K por debajo de Q6) pero no se probaron, por lo que la tasa de rechazo en GGUF de Rebel-Think no esta verificada.
- Coste de capacidad: perdida medible frente al original (MMLU-Pro 75,3 vs 78,2; GPQA-Diamond 65,2 vs 68,2).
- Fecha de publicacion en el repositorio (diciembre de 2026) y papers citados como preprints pendientes de arXiv; conviene verificar su estado antes de citarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- GGUF de este modelo: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- GGUF de Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- GGUF de Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- GGUF de Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Perfil del autor: https://huggingface.co/richardyoung
- Fork de Heretic: https://github.com/p-e-w/heretic
