# unamed12/reasoning-sft_cbhint_cs1.3k__plus__mc_bs16_lr5e-7_hf

## Resumen

`unamed12/reasoning-sft_cbhint_cs1.3k__plus__mc_bs16_lr5e-7_hf` es un ajuste fino completo (full fine-tuning) del modelo `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, publicado por el usuario `unamed12` en Hugging Face. El modelo conserva la arquitectura Qwen2 del modelo base, con 1.777.088.000 parametros totales y un repositorio de 3,6 GB en formato safetensors. La licencia declarada es "other", heredada de las condiciones del modelo base, y los idiomas soportados no estan especificados en la informacion disponible.

El ajuste se ha realizado con Llama-Factory sobre el dataset `dmmc_dapo_m5k_code_blueprint_hint_r11p5b_thinking_correct_no_suffix.correct_max4096_1344`, un conjunto orientado a razonamiento con pistas de "blueprint" de codigo y modo thinking. El entrenamiento empleo una tasa de aprendizaje de 5e-07, batch total de 16, una epoca, optimizador AdamW fused y scheduler coseno con warmup del 10 %, sobre dos dispositivos GPU.

La relevancia de esta ficha es limitada: se trata de un experimento de investigacion con 0 descargas y 0 likes, sin model card completada (el autor deja "More information needed" en descripcion, usos previstos y datos de entrenamiento) y sin resultados de benchmarks declarados. Es util como referencia para quien quiera reproducir o evaluar ajustes de razonamiento sobre destilados de DeepSeek-R1 en tamano 1.5B, pero no esta listo para produccion sin validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el nombre del dataset sugiere max4096, pero no se confirma para el modelo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estandar, no declarada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Tamano del repositorio | 3,6 GB |
| Framework de entrenamiento | Llama-Factory (full fine-tuning), Transformers 4.57.0, PyTorch 2.8.0+cu128 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 1.777 millones de parametros, obtenido por ajuste fino completo del destilado `DeepSeek-R1-Distill-Qwen-1.5B`. El ajuste se realizo con Llama-Factory en modo `full`, es decir, actualizando todos los pesos y no mediante LoRA o adaptadores. El dataset de entrenamiento es `dmmc_dapo_m5k_code_blueprint_hint_r11p5b_thinking_correct_no_suffix.correct_max4096_1344`, cuyo nombre indica ejemplos de razonamiento con pistas de codigo ("code blueprint hint") y modo thinking, con longitud maxima de 4096 tokens y 1344 ejemplos.

Los hiperparametros registrados son: learning rate 5e-07, train batch size 4, eval batch size 8, gradient accumulation 2 (batch total 16), una epoca, optimizador AdamW fused con betas (0.9, 0.999) y epsilon 1e-08, scheduler coseno con warmup ratio 0.1, semilla 42 y entrenamiento distribuido en 2 GPU. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; el nombre del dataset sugiere datos derivados de DAPO, pero no se confirma en la model card. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en formato chat, segun los tags `conversational` y `text-generation`.
- Razonamiento en modo thinking, heredado del destilado de DeepSeek-R1 y reforzado por el dataset de ajuste (el nombre del dataset incluye `thinking`).
- Razonamiento asistido por pistas de codigo ("blueprint hint"), segun la denominacion del dataset de entrenamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modo thinking del modelo base sugiere capacidad de cadenas de razonamiento, pero no hay confirmacion en la model card.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (vision, audio): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Evaluacion de ajustes de razonamiento en tamano pequeno: el modelo sirve como punto de comparacion frente al destilado original `DeepSeek-R1-Distill-Qwen-1.5B` para medir el efecto de un SFT con pistas de codigo y modo thinking sobre tareas de razonamiento.
- Investigacion reproducible de recetas de entrenamiento: los hiperparametros completos (lr 5e-07, batch 16, una epoca, scheduler coseno) permiten replicar el experimento con Llama-Factory y comparar variantes del dataset.
- Generacion de codigo asistida por pistas: el dataset de entrenamiento incluye "code blueprint hint", por lo que el modelo puede emplearse en prototipos donde se proporciona un esquema o plano de codigo y se pide completarlo, siempre con validacion humana.
- Experimentos de destilacion y razonamiento en entornos con recursos limitados: con 1.777 millones de parametros, cabe en GPU de consumo y permite iterar rapidamente sobre tecnicas de SFT antes de escalar a modelos mayores.
- Base para cuantizacion y despliegue local: al estar en safetensors y ser compatible con transformers y text-generation-inference, puede convertirse a GGUF y probarse en llama.cpp u Ollama para prototipos de escritorio.
- Analisis de cadenas de razonamiento (modo thinking): util en investigacion sobre como los modelos destilados de R1 estructuran su razonamiento cuando se ajustan con datos especificos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index declarado por el autor contiene una entrada (`reasoning-sft_cbhint_cs1.3k+mc_bs16_lr5e-7`) con la lista `results` vacia, por lo que no hay metricas oficiales que reportar.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5-4 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica, unos 5-6 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2-2,5 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): alrededor de 1,2-1,5 GB de pesos, apta para GPU de consumo de 6-8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); A100 y H100 son sobredimensionadas para este tamano y solo se justifican para entrenamiento o serving de alto throughput.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores en fp16 y en tarjetas de 4-6 GB con cuantizacion 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y conversiones estandar a GGUF para llama.cpp u Ollama (no declaradas por el autor, pero viables por la arquitectura Qwen2).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| unamed12/reasoning-sft_cbhint_cs1.3k__plus__mc_bs16_lr5e-7_hf | 1.777 M | no disponible | other | Ajuste fino completo sobre DeepSeek-R1-Distill-Qwen-1.5B; sin benchmarks ni model card completa |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.777 M | no disponible en esta ficha | MIT (segun el modelo base original; verificar en su repositorio) | Modelo base oficial; publicado con benchmarks por DeepSeek |
| Qwen2.5-1.5B | aproximadamente 1.5B | 32.768 tokens (segun documentacion de Qwen2.5, verificar) | Apache 2.0 (segun Qwen2.5, verificar) | Alternativa generalista de mismo orden de tamano, sin modo thinking nativo |
| Llama-3.2-1B | aproximadamente 1.2B | 128.000 tokens (segun documentacion de Llama 3.2, verificar) | Llama 3.2 Community License | Alternativa generalista de mismo orden de tamano |

Nota: los datos de los modelos comparables provienen de conocimiento general y deben verificarse en sus repositorios oficiales; la informacion proporcionada solo cubre el modelo de esta ficha y su base declarada.

## Limitaciones y advertencias

- Model card incompleta: el autor deja "More information needed" en descripcion, usos previstos y datos de entrenamiento, por lo que no hay documentacion fiable de sesgos, dominio de entrenamiento ni comportamiento esperado.
- Sin benchmarks: no existen metricas publicadas que respalden mejoras sobre el modelo base; cualquier afirmacion de rendimiento requiere evaluacion propia.
- Riesgo de alucinacion: como todo modelo de 1.777 millones de parametros ajustado con SFT, puede generar contenido plausible pero incorrecto, especialmente en tareas fuera del dominio del dataset de ajuste.
- Licencia "other": las condiciones exactas no estan detalladas en la informacion disponible; antes de uso comercial debe revisarse la licencia del modelo base y la del ajuste.
- Idiomas no declarados: no se puede asumir un soporte multilingue solido; el modelo base Qwen2 tiene cobertura multilingue, pero el ajuste SFT puede haber desplazado el comportamiento hacia el idioma del dataset.
- Longitud de contexto no confirmada: aunque el nombre del dataset menciona max4096, no hay confirmacion de la ventana efectiva del modelo ajustado.
- Reputacion del repositorio: 0 descargas y 0 likes, sin validacion de la comunidad; no es un artefacto listo para produccion sin pruebas exhaustivas.
- Modo thinking: si se usa en produccion, deben gestionarse las etiquetas think en el parseo de la salida, ya que el modelo puede emitir cadenas de razonamiento intercaladas con la respuesta final.

## Enlaces

- Hugging Face: https://huggingface.co/unamed12/reasoning-sft_cbhint_cs1.3k__plus__mc_bs16_lr5e-7_hf
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de DeepSeek-R1 (referencia del destilado): https://github.com/deepseek-ai/DeepSeek-R1
- Llama-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
