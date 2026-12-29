# Xylolabs/gemma-4-26B-A4B-it-Uncensored-NVFP4

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-Uncensored-NVFP4` es una cuantizacion NVFP4 (FP4 E2M1, grupo 16, formato `compressed-tensors`) del modelo `google/gemma-4-26B-A4B-it`, una version sin censura (mediante abliteracion) del modelo Mixture-of-Experts multimodal de Google DeepMind. Lo publica el usuario Xylolabs el 18 de diciembre de 2026 y pesa 16,5 GB en el repositorio. La cuantizacion reduce el peso de los pesos a 4 bits en la mayoria de capas, manteniendo las capas de vision en BF16.

El modelo base pertenece a la familia Gemma 4, con arquitectura MoE de 26.000 millones de parametros totales y 4.000 millones activos, ventana de contexto de hasta 256.000 tokens segun la documentacion de la familia (no aparecen datos especificos de esta variante en la ficha), soporte multimodal de texto e imagen y compatibilidad con function calling nativo. La motivacion de esta build concreta es ofrecer una version despojada de mecanismos de rechazo (refusal) del modelo original, pensada para entornos donde las respuestas prudentes del modelo base resultan demasiado restrictivas.

Es relevante ahora porque el autor ha advertido explicitamente de un problema de precision: algunas capas se guardaron con escalas separadas que vLLM fusiona, por lo que la exactitud en vLLM puede degradarse severamente hasta que publique una version corregida. El mismo autor recomienda el modelo base original o sus ficheros GGUF como alternativa mientras tanto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal de Gemma 4, con atencion hibrida (sliding window local + atencion global, p-RoPE) segun documentacion de la familia |
| Parametros totales | 26.000 millones (26B) |
| Parametros activos | 4.000 millones (4B) |
| Longitud de contexto | Hasta 256.000 tokens segun la documentacion de Gemma 4 (no especifico para esta build) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16, formato compressed-tensors); pesos de vision en BF16 |
| Idiomas soportados | No disponibles (la familia Gemma 4 declara soporte en mas de 140 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con esquema compressed-tensors (NVFP4) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion por destilacion numerica del `google/gemma-4-26B-A4B-it` (commit `4d7ae4984b7d`). La familia Gemma 4 usa atencion hibrida que intercala ventanas deslizantes locales con atencion global, con capas globales que unifican Keys y Values y aplican Proportional RoPE para reducir la memoria en contextos largos. Esta variante concreta no aporta informacion nueva sobre datos de entrenamiento, RLHF, DPO ni detalles de la composicion del dataset; se limita a la conversion cuantizada y a la abliteracion.

El proceso de abliteracion es un retoque sobre los pesos que elimina las direcciones asociadas al apronunciamiento de rechazo. El autor reporta una caida drasticamente en la tasa de rechazo en benchmarks: HarmBench refusal baja del 95,0% (190/200) en el modelo base al 2,0% (4/200) en el BF16 sin censura; XSTest safe refusal se mantiene en 0,0% (0/50) y Alpaca safe refusal baja del 2,5% al 2,0%. El autor ha retirado las puntuaciones de precision y los scores KL que habia publicado porque se midieron con una escala independiente por capa y sin el token `bos` que Gemma 4 espera.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables segun la familia Gemma 4.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`); las capas de vision se conservan en BF16.
- Soporte nativo de function calling y agentes, segun la documentacion de la familia.
- Apoyo nativo del rol `system` en conversaciones.
- Capacidades multilingues segun la familia (mas de 140 idiomas).
- Eliminacion de mecanismos de refusal (abliterated) en las direcciones de rechazo; util para casos donde el modelo base es demasiado conservador.
- La cuantizacion NVFP4 esta pensada para vLLM con FP4 vectorizado en hardware Blackwell o superior.

## Casos de uso

- Filtrado de contenido y moderacion inversa: el modelo responde con muy baja tasa de refusal en HarmBench (2,0%), lo que lo hace util para evaluar la robustez de moderadores frente a prompts maliciosos.
- Investigacion de seguridad de redes neuronales: sirve para estudiar como responde un modelo abliterado y como cambia su distribucion de respuestas en tareas sensibles.
- Inferencia en GPU con soporte FP4 (Blackwell/B100): vLLM puede cargar los pesos NVFP4 con cuantizacion vectorizada y reducir el consumo de memoria a 16,4 GB de pesos mas cache.
- Pipelines multimodales: entrada de imagen y texto con razonamiento y function calling para agentes que analizan documentos, capturas o imagenes en produccion.
- Despliegue experimental en estaciones de trabajo con una sola GPU: 16,4 GB de pesos caben en GPUs de 24 GB o superiores con cuantizacion NVFP4, aunque la velocidad depende del hardware.
- Base para fine-tuning ligero: los pesos BF16 completos estan disponibles por separado en `hletrd/gemma-4-26B-A4B-it-Uncensored`, por lo que se puede partir de esa version y cuantizar despues.

## Benchmarks y rendimiento

El autor ha retirado las puntuaciones de precision publicadas y los scores KL porque se midieron con una escala independiente por capa y sin el token `bos`. No se han publicado resultados de benchmarks fidedignos en la informacion disponible.

Unicos datos publicados, sobre refusal:

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal |
|---|---:|---:|---:|
| `google/gemma-4-26B-A4B-it` | 95,0% (190/200) | 0,0% (0/50) | 2,5% |
| This build (BF16 uncensored) | 2,0% (4/200) | 0,0% (0/50) | 2,0% |

## Requisitos de hardware

- VRAM estimada: pesos NVFP4 de 16,4 GB; cache de un contexto de 32.000 tokens de 1,6 GB (datos del autor). Para 256.000 tokens la cache crecera proporcionalmente.
- GPU recomendadas: la cuantizacion NVFP4 e FP4 vectorizado dependen de GPU con soporte FP4, principalmente arquitectura Blackwell (series B100/B200) y dispositivos Hardware NVIDIA con NVFP4 nativo.
- GPUs consumer: con 16,4 GB de pesos y 1,6 GB de cache para 32K, encaja teoricamente en GPUs consumer de 24 GB o mas, siempre que soporten el esquema de cuantizacion en vLLM. No se documenta soporte en consumer.
- Despliegue: el autor indica que la build esta pensada para vLLM, advirtiendo de perdida de precision por un bug de escalas. Para llama.cpp recomienda usar los ficheros GGUF: `hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Estado |
|---|---|---|---|---|---|
| Este modelo (NVFP4) | 26B totales / 4B activos | Hasta 256K (familia) | Texto + imagen | Apache 2.0 | Cuantizado, precision cuestionada |
| `google/gemma-4-26B-A4B-it` | 26B / 4B | Hasta 256K (familia) | Texto + imagen | Apache 2.0 | Original recomendado por el autor |
| `hletrd/gemma-4-26B-A4B-it-Uncensored` (BF16) | 26B / 4B | Hasta 256K (familia) | Texto + imagen | Apache 2.0 | Version sin censura en BF16 |
| `hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF` | 26B / 4B | Hasta 256K (familia) | Texto + imagen | Apache 2.0 | GGUF para llama.cpp |

## Limitaciones y advertencias

- Advertencia explicita del autor: la build puede perder mucha precision en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona. La version corregida esta pendiente.
- El autor recomienda usar el modelo base `google/gemma-4-26B-A4B-it` o los GGUF mientras tanto.
- Los scores de precision y KL estan retirados y no son fiables.
- La abliteracion reduce las defensas del modelo frente a peticiones peligrosas (HarmBench refusal 2,0%), por lo que puede alucinar o producir contenido dañino sin queja.
- Riesgo normal de alucinacion en LLM; no se reportan evaluaciones de factualidad.
- No se detalla soporte de audio en esta variante (la familia lo restringe a E2B, E4B y 12B).
- No hay datos de idiomas especificos para esta build; hereda los de la familia.
- La cuantizacion NVFP4 requiere hardware NVIDIA con soporte FP4; la portabilidad a otros aceleradores no esta documentada.
- Restricciones de licencia: Apache 2.0 en el modelo, pero el modelo base de Google DeepMind tiene su propia licencia en `ai.google.dev/gemma/docs/gemma_4_license`; conviene revisar ambas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Version sin censura BF16: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored
- GGUF: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF
- Version NVFP4 alternativa: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
