# Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g128

## Resumen

Qwen4-35B-A3B-HyperQwen-int4-g128 es una conversión cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Pentium95. Se trata de un checkpoint HyperQwen en su variante `-v2m`, diseñado específicamente para ejecutarse en una única tarjeta gráfica de 24 GB con arquitectura SM86 (por ejemplo, RTX 3090 o RTX 4090). La particularidad de esta versión es que los expertos enrutados del componente MoE se almacenan en int4 GPTQ con grupo de 128, en lugar de NVFP4.

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales de imagen-texto, tal como indica su pipeline `image-text-to-text`. La conversión HyperQwen preserva las capas densas y la cabeza LM en int8, los embeddings en NVFP4, la torre de visión en bf16 y añade una tabla PLE de n-gramas en FP8, además de un sidecar int4 para las proyecciones GDN.

La relevancia de esta ficha radica en que permite desplegar un modelo MoE multimodal de 35B parámetros totales en hardware de consumo de gama alta, a costa de una ligera degradación de calidad (NLL de 1,9111 frente a 1,8991 de la variante NVFP4). Es una opción interesante para investigadores y desarrolladores que necesitan probar modelos multimodales grandes sin acceso a GPUs de centro de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto) con capas densas, torre de visión y capa MTP |
| Parámetros totales | 35B (según nombre del modelo base) |
| Parámetros activos | 3B (según nombre del modelo base, no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int4 GPTQ grupo 128 (expertos), int8 (capas densas y LM head), NVFP4 (embeddings), FP8 (tabla PLE), bf16 (torre de visión), int4 sidecar (proyecciones GDN) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (checkpoint HyperQwen, presumiblemente safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token, combinada con un codificador visual para tareas de imagen-texto. La conversión HyperQwen mantiene la estructura del modelo original e introduce varias optimizaciones de precisión mixta: los expertos enrutados se cuantizan a int4 GPTQ con grupo de 128 usando GPTQModel 7.14 en modo simétrico sin act-order, calibrado con enrutamiento real sobre un corpus mixto que incluye páginas de documentos como imágenes, conversaciones agénticas, prosa y código. Las capas densas y la cabeza LM se mantienen en int8, los embeddings en NVFP4, y se añade una tabla PLE de n-gramas en FP8 junto con un sidecar int4 para las proyecciones GDN.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni si el modelo base empleó RLHF o DPO. La model card indica que la conversión fue realizada con el script `qwen4/scripts/int4_experts.py` y que tanto la model card como el código fueron escritos por una IA (Claude) y revisados y probados por un humano.

## Capacidades

- Generación de texto y razonamiento multimodal imagen-texto, según el pipeline declarado `image-text-to-text`.
- Procesamiento de imágenes mediante torre de visión en bf16.
- Razonamiento multi-paso y modo agéntico, dado que el corpus de calibración incluyó conversaciones agénticas.
- Generación de código, con calibración específica sobre código.
- Capacidad de decodificación con capa MTP (multi-token prediction) del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de modelos multimodales en hardware de consumo: permite cargar un MoE de 35B con visión en una única GPU de 24 GB, lo que facilita la experimentación académica sin clústeres.
- Procesamiento de documentos escaneados: la calibración incluyó páginas de documentos como imágenes, por lo que el modelo es adecuado para tareas de extracción y comprensión de documentos visuales.
- Asistentes conversacionales multi-turno: el formato de chat agéntico usado en la calibración sugiere buen comportamiento en diálogos con herramientas.
- Generación de código asistida: la calibración sobre código permite su uso en autocompletado y revisión de código en entornos con GPUs de 24 GB.
- Prototipado de agentes autónomos: la capa MTP y el entrenamiento con conversaciones agénticas lo hacen apto para pipelines de razonamiento multi-paso.
- Investigación en cuantización: sirve como referencia para comparar la calidad de int4 GPTQ frente a NVFP4 en expertos MoE (NLL 1,9111 frente a 1,8991).
- Despliegue en estaciones de trabajo con RTX 3090/4090 para tareas de visión y texto combinados sin infraestructura de centro de datos.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| NLL por token (conjunto mixto de evaluación) | 1,9111 (frente a 1,8991 de la variante NVFP4) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: cabe en una GPU de 24 GB (SM86), según la model card; los expertos ocupan 15,5 GiB en int4 GPTQ.
- GPU recomendadas: tarjetas SM86 de 24 GB, como RTX 3090 o RTX 4090. No se especifican A100 ni H100, aunque podrían funcionar con el parche adecuado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 de 24 GB.
- Opciones de despliegue: requiere el parche `moe-int4-experts` de HyperQwen (`INT4_PB_WO`, Marlin WNA16) y el PR de syv-ai/HyperQwen. El servicio se lanza con `MODE=mtp MODEL=<directorio> bash qwen4/serve.sh`. Para imágenes hay que añadir `--no-language-model-only` al final; sin ello se omite la torre de visión.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HyperQwen-int4-g128 | 35B totales / 3B activos | no disponible | int4 GPTQ g128 + int8 + NVFP4 | Apache-2.0 | Hugging Face (Pentium95) |
| Qwen4-35B-A3B-HyperQwen NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 + int8 | Apache-2.0 | Hugging Face (HyperQwen) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | bf16 | Apache-2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- La cuantización int4 GPTQ introduce una degradación medible de calidad: NLL de 1,9111 frente a 1,8991 de la variante NVFP4.
- Requiere un parche específico (`moe-int4-experts`) y un PR de HyperQwen; no funciona con vLLM, llama.cpp u Ollama estándar sin adaptaciones.
- La torre de visión se omite si no se pasa `--no-language-model-only`, lo que puede provocar fallos silenciosos en tareas de imagen.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación comunitaria independiente.
- La model card fue escrita por una IA y revisada por un humano; conviene verificar el comportamiento en producción.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos.
- Licencia Apache-2.0 permite uso comercial, pero el parche de serving debe cumplir su propia licencia.
- El checkpoint está fechado en 2026-12-10 y usa pesos MTP de Qwen de 2026-12-07; la reproducibilidad depende de esas versiones.

## Enlaces

- Hugging Face: https://huggingface.co/Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g128
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio HyperQwen: https://github.com/syv-ai/HyperQwen
