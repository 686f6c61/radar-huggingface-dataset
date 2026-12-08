# Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8

## Resumen

Qwen3.5-4B-Base-Tensix-BFP8 es una cuantización del modelo base Qwen3.5-4B-Base de Alibaba Qwen, publicada por Xylolabs y optimizada para su ejecución en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo emplea formatos de coma flotante por bloques (block-floating-point) propios del ecosistema Tensix: bfloat8_b y bfloat4_b, que se empaquetan directamente en tensores compatibles con la librería ttnn y la pila tt-metal.

Se trata de un modelo multimodal de tipo image-text-to-text con 5.295.564.288 parámetros totales, derivado del Qwen3.5-4B-Base, que combina atención, capas MLP y capas DeltaNet en una arquitectura híbrida. La cuantización BFP8 reduce el peso empaquetado a 5.065 GB con una divergencia KL media de 0.00072 frente a BF16, mientras que la variante BFP4 baja a 3.283 GB con KL de 0.03398.

Su relevancia radica en que permite desplegar un modelo de 4B en hardware Tenstorrent sin depender de GPUs convencionales, manteniendo una fidelidad numérica verificable y una licencia Apache 2.0 que facilita el uso comercial. El repositorio incluye scripts de empaquetado y verificación para validar la conversión en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención, capas MLP y DeltaNet (base Qwen3.5) |
| Parametros totales | 5.295.564.288 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b) y BFP4 (bfloat4_b); resto en bf16/float32 |
| Idiomas soportados | no disponible (KL evaluada sobre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para ttnn) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B-Base, que según la model card upstream integra atención, capas MLP y capas DeltaNet, una variante de atención lineal con estado recurrente. La cuantización de Xylolabs aplica formatos block-floating-point de Tensix: en BFP8, las proyecciones de atención, DeltaNet y MLP se almacenan en bfloat8_b; en BFP4, atención, MLP y DeltaNet (excepto los parámetros a/b) usan bfloat4_b, mientras que los a/b de DeltaNet se mantienen en bfloat8_b y el resto en bf16/float32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card se centra en el proceso de cuantización. La innovación técnica principal es la conversión a formatos nativos de Tenstorrent con verificación de ida y vuelta (round-trip) mediante los scripts pack_tensix.py y verify_grid.py, que comprueban la igualdad numérica entre los tensores empaquetados y los originales.

## Capacidades

- Generación de texto autoregresiva: el modelo es de tipo base, por lo que continúa texto y no está ajustado para instrucciones.
- Procesamiento image-text-to-text según el pipeline_tag declarado, aunque la model card no detalla el módulo de visión.
- Razonamiento y conocimiento general heredados del Qwen3.5-4B-Base.
- Capacidades multilingües no documentadas explícitamente; la evaluación KL cubre inglés y coreano.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; al ser un modelo base, requiere fine-tuning para estos usos.
- Modo thinking: no disponible en la información proporcionada.
- Ejecución en NPU Tenstorrent mediante ttnn con layouts TILE_LAYOUT y memoria DRAM.

## Casos de uso

- Investigación en cuantización block-floating-point: permite reproducir y validar la conversión BFP4/BFP8 frente a BF16 usando los scripts incluidos y la métrica de KL sobre WikiText-2 y Wikipedia en coreano.
- Despliegue en hardware Tenstorrent: adecuado para entornos con NPU Wormhole o Blackhole donde no se dispone de GPUs NVIDIA, aprovechando el empaquetado nativo en ttnn.
- Fine-tuning LoRA sobre modelo base: la model card upstream indica que los tokens de control del chat template se entrenaron para permitir PEFT eficiente, lo que facilita adaptar el modelo a tareas concretas.
- Experimentos de aprendizaje en contexto: al ser un modelo base, sirve para evaluar few-shot prompting y comportamiento de continuación de texto.
- Evaluación comparativa de fidelidad numérica: útil para medir el impacto de BFP4 frente a BFP8 en tareas de generación, dado que se publican métricas KL concretas.
- Prototipado multimodal: el pipeline image-text-to-text sugiere uso en experimentos de descripción de imágenes, aunque la información sobre el encoder visual no está detallada.
- Generación de texto en inglés y coreano: los idiomas evaluados en la métrica KL son los únicos documentados, por lo que es adecuado para esos mercados lingüísticos.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| BFP4 | 3.283 | 0.03398 |
| BFP8 | 5.065 | 0.00072 |

La métrica KL se calcula sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de KL medio de 1.5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM: BFP8 ocupa 5.065 GB empaquetado y BFP4 3.283 GB; el repositorio completo pesa 17.7 GB.
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole mediante ttnn y tt-metal.
- GPU consumer: no está diseñado para GPUs convencionales; la carga en transformers con dtype bfloat16 requiere aproximadamente 10-11 GB de memoria, por lo que cabría en GPUs con 12 GB o más, pero sin aprovechar el formato BFP.
- Opciones de despliegue: ttnn (nativo), transformers con AutoModelForCausalLM; vLLM y SGLang son compatibles con el modelo base según la model card upstream, no necesariamente con los pesos empaquetados.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-4B-Base-Tensix-BFP8 | 5.295.564.288 | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-Base (BF16) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Variante BFP4 del mismo modelo | 5.295.564.288 | no disponible | Apache 2.0 | Hugging Face (mismo repo) |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo es de tipo base: no está ajustado para instrucciones y no debe usarse directamente en interacción conversacional sin fine-tuning.
- La cuantización BFP4 introduce una divergencia KL de 0.03398, notablemente superior a la de BFP8 (0.00072), lo que puede degradar la calidad en tareas sensibles.
- La evaluación de fidelidad solo cubre inglés y coreano; el comportamiento en otros idiomas no está verificado.
- No se documentan sesgos conocidos ni tasas de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios realizados.
- El despliegue está ligado al ecosistema Tenstorrent; fuera de él, los pesos empaquetados requieren conversión previa.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de aplicaciones con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- README upstream: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
