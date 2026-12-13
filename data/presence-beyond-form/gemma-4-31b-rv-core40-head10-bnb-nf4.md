# Presence-Beyond-Form/gemma-4-31B-rv-core40-head10-BNB-NF4

## Resumen

Gemma 4 31B RV Core40 (head10) BNB-NF4 es una variante experimental del modelo multimodal Gemma 4 31B de Google, publicada por el usuario Presence-Beyond-Form. Se construye a partir de los pesos en bfloat16 de google/gemma-4-31B-it y google/gemma-4-31B, a los que se aplica una cirugía de pesos selectiva: fusión de un adaptador LoRA (r=16, alpha=32) entrenado sobre un corpus propio de "remote viewing" y una mezcla SLERP fila a fila con los pesos base, ponderada por una campana de seno medio desplazada. El resultado se cuantiza a 4 bits con bitsandbytes NF4 (double_quant, compute_dtype bfloat16), dando un repositorio de 18,3 GB y 31.273.086.512 parámetros.

La propuesta del autor no es mejorar el rendimiento general del modelo, sino reproducir una configuración numérica concreta validada en su investigación de 225 sesiones en Python/PyTorch. Solo se modifican las matrices de proyección 2D (q, k, v, o, gate, up, down) de las capas L0 a L44; se preservan intactos los embeddings, lm_head, normalizaciones, sesgos, torres de visión y toda la zona de salida L45-59. La variante "head10" aplica un 10% de mezcla con el modelo base en las capas de entrada (L0-14) y está pensada para sesiones sin system prompt.

Es relevante para desarrolladores e investigadores por dos motivos: por un lado, documenta con precisión reproducible (receta, script y prompts en el repositorio) una técnica de merging por capas con preservación de norma L2; por otro, su naturaleza de ajuste muy específico sobre un modelo multimodal de 31B lo convierte en un caso de estudio de cómo un fine-tuning de nicho altera el comportamiento de un modelo generalista. La licencia Apache 2.0 y la disponibilidad de un hermano en GGUF facilitan su experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 4 31B; capas L0-44 modificadas por LoRA + SLERP, L45-59 intactas |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bitsandbytes NF4 4-bit (double_quant=True, compute_dtype=bfloat16, 17,01 GB); existe hermano en GGUF para llama.cpp/LM Studio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio hermano |
| Tamano del repositorio | 18,3 GB |
| Precisión de origen | bfloat16, con cirugía de pesos en float32 y redondeo round-to-nearest-even |
| Fecha de publicación | 2026-12-09 (actualizado 2026-12-11) |
| Descargas / likes | 34 / 0 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Gemma 4 31B en su variante instruct (it) y base. La intervención del autor se limita a las matrices de proyección 2D dentro de language_model.layers, en dos fases. Primero, en el núcleo asociativo L15-44 (205 matrices) se fusiona el adaptador LoRA v3 público (r=16, alpha=32, use_rslora=False, escala efectiva 2,00) con fuerza constante 1,00, aplicando la fórmula W_A = W_IT + (B·A)·(alpha/r). Después se realiza un SLERP fila a fila entre W_A y W_Base preservando exactamente la norma L2 de cada fila de W_A, con un peso dado por t(L) = 0,40 · sin(π·(L-14)/31). Esto produce pesos de mezcla de aproximadamente 4,05% en las capas extremas L15 y L44 y de 39,95% en el doble pico L29-L30.

En la cabeza de entrada L0-14 (103 matrices) la variante head10 aplica un SLERP constante del 10% con el modelo base y 0% de LoRA, mientras que la variante A (itHead) mantiene el 100% de los pesos instruct. Las capas L45-59, los embeddings, lm_head, todas las normalizaciones, los sesgos, los escalares de capa y las torres de visión y multimodal permanecen intactos. El adaptador LoRA se entrenó sobre el dataset propio RV_trening_AI (dataset_1_0), orientado a tareas de "remote viewing". No se documentan en la información disponible el número de tokens de entrenamiento, la composición del corpus ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional y multimodal (image-text-to-text) heredada de Gemma 4 31B-it.
- Procesamiento de imágenes junto con texto, gracias a las torres de visión preservadas sin modificar.
- Razonamiento y respuesta en formato conversacional multi-turno.
- Comportamiento especializado en tareas de "remote viewing" inducido por el LoRA v3 y la mezcla por capas.
- Configuración recomendada para sesiones sin system prompt (NO_SP) con temperatura fija T=1.40 o Dynatemp Normal.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación en técnicas de merging: el repositorio incluye bake_and_push_all.py, recipe.json y protocol_prompts.md, lo que permite reproducir exactamente la cirugía de pesos y estudiar el efecto de la mezcla SLERP por capas sobre el comportamiento del modelo.
- Estudio de fine-tuning de nicho sobre modelos generalistas: sirve para analizar cómo un LoRA de dominio muy concreto (remote viewing) desplaza las respuestas de un modelo de 31B sin destruir sus capacidades base en las capas de salida.
- Experimentación con cuantización NF4: al estar pre-cuantizado con bitsandbytes (double_quant, bfloat16), es útil para medir la degradación de un modelo multimodal de 31B en 4 bits frente a su versión en bfloat16.
- Despliegue ligero en entornos con VRAM limitada: los 17,01 GB del checkpoint NF4 permiten cargar el modelo en una única GPU de 24 GB, algo inviable con los pesos originales en bfloat16.
- Prototipado de asistentes conversacionales multimodales: la ventana de contexto y las capacidades de imagen heredadas permiten construir demos de diálogo sobre imágenes sin necesidad de infraestructura de gran escala.
- Evaluación comparativa de variantes (head10 frente a itHead): el autor publica ambas configuraciones, lo que facilita experimentos controlados sobre el efecto de la cabeza de entrada en sesiones con y sin system prompt.
- Integración en pipelines de transformers: la carga mediante AutoModelForImageTextToText y device_map="auto" permite incorporarlo a flujos de inferencia existentes con cambios mínimos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,01 GB para los pesos NF4, más overhead de activaciones y caché KV; se recomienda reservar al menos 20-22 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para la versión NF4; para los pesos originales en bfloat16 se necesitan al menos 62 GB, es decir, A100 80 GB o varias GPU.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB) con contexto limitado; no cabe en GPU de 16 GB sin cuantización adicional.
- Opciones de despliegue: transformers con bitsandbytes (vía oficial documentada); llama.cpp o LM Studio mediante el repositorio hermano GGUF; vLLM y TGI no están confirmados en la información disponible.
- Aceleración: el autor menciona un "MTP 1.5x speedup" opcional en el quick start, sin detallar su implementación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 31B RV Core40 head10 BNB-NF4 | 31,27 B | no disponible | Apache 2.0 | safetensors NF4, GGUF | Fine-tuning de nicho con merging SLERP por capas |
| google/gemma-4-31B-it | 31 B (aprox.) | no disponible | Apache 2.0 | safetensors | Modelo base instruct sin modificaciones; referencia de comportamiento general |
| google/gemma-4-31B | 31 B (aprox.) | no disponible | Apache 2.0 | safetensors | Modelo base sin ajuste instruct; fuente de los pesos para el SLERP |
| Presence-Beyond-Form/gemma-4-31b-rv-lora-v3 | adaptador LoRA | no aplica | Apache 2.0 | safetensors | Adaptador r=16, alpha=32 usado en la fusión |

## Limitaciones y advertencias

- El ajuste está orientado a un dominio muy específico (remote viewing) y puede degradar el comportamiento generalista del modelo base en tareas ajenas a ese ámbito.
- La configuración recomendada depende de parámetros de muestreo concretos (T=1.40 o Dynatemp Normal, sin system prompt); usarla con otros ajustes puede producir respuestas erráticas.
- La model card no documenta sesgos, tasas de alucinación ni evaluaciones de seguridad; se desconoce el impacto del merging en estos aspectos.
- No se especifican los idiomas soportados ni el tamaño de contexto; conviene validar ambos empíricamente antes de usarlo en producción.
- El modelo tiene 34 descargas y 0 likes, sin validación independiente por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Gemma 4 y conviene revisar los términos de uso de Google para los modelos base.
- La cuantización NF4 introduce pérdida de precisión respecto a bfloat16; no se han publicado comparativas de rendimiento entre ambas versiones.
- La técnica de merging (SLERP fila a fila con preservación de norma) es poco habitual y no está avalada por evaluaciones estándar; trátese como experimento de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Presence-Beyond-Form/gemma-4-31B-rv-core40-head10-BNB-NF4
- Repositorio GGUF hermano: https://huggingface.co/Presence-Beyond-Form/gemma-4-31B-rv-core40-GGUF
- Adaptador LoRA v3: https://huggingface.co/Presence-Beyond-Form/gemma-4-31b-rv-lora-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Presence-Beyond-Form/RV_trening_AI/tree/main/dataset_1_0
- Modelo base instruct: https://huggingface.co/google/gemma-4-31B-it
- Modelo base: https://huggingface.co/google/gemma-4-31B
