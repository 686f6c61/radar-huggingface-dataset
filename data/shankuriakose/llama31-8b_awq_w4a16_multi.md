# shankuriakose/llama31-8b_awq_w4a16_multi

## Resumen

`shankuriakose/llama31-8b_awq_w4a16_multi` es una cuantización weight-only AWQ en esquema W4A16 (pesos en 4 bits, activaciones en 16 bits) del modelo `meta-llama/Llama-3.1-8B-Instruct` de Meta. El autor la ha generado con la herramienta `llm-compressor` (receta `oneshot` con `AWQModifier`) y la publica como artefacto de investigación, no como modelo ajustado ni evaluado para producción.

El interés específico del artefacto es su calibración: 512 muestras de hasta 2048 tokens con reparto equitativo entre inglés, hindi, bengalí y suajili. Forma parte de una rejilla experimental que estudia si la cuantización afecta de forma distinta a entradas con code-switching hindi-inglés frente a hindi monolingüe. El repositorio ocupa 5,7 GB y se distribuye en formato `safetensors` con la librería `compressed-tensors`, compatible con `transformers` y con vLLM.

Al derivar de Llama 3.1 8B Instruct, hereda la arquitectura transformer densa, la ventana de contexto de 128 000 tokens y la licencia Llama 3.1 Community License del modelo base. No hay métricas de evaluación publicadas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.1 8B Instruct) |
| Parametros totales | 8 000 millones (modelo base; el recuento del repo no está verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | AWQ weight-only W4A16 (pesos 4 bits, activaciones 16 bits); calibración en `torch.bfloat16` |
| Idiomas soportados | No disponible en la model card; la calibración cubrió inglés, hindi, bengalí y suajili a partes iguales |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | `safetensors` con `compressed-tensors` |

Detalles adicionales de la receta: modificador `AWQModifier`, objetivos `Linear` con `lm_head` en la lista de exclusión, 512 muestras de calibración de hasta 2048 tokens, condición de calibración `multilingual`. Versiones declaradas: Python 3.10.22, llmcompressor 0.14.0.1, compressed-tensors 0.19.0, transformers 5.17.0, torch 2.13.0, datasets 5.2.0, accelerate 1.15.0.

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del checkpoint `meta-llama/Llama-3.1-8B-Instruct`, que a su vez es un transformer decoder-only denso de 8 000 millones de parámetros con atención agrupada por consultas (GQA) y ventana de contexto de 128 000 tokens. No se ha realizado ajuste fino adicional: la única transformación respecto al base es la cuantización AWQ de pesos a 4 bits, dejando las activaciones en 16 bits.

El procedimiento de cuantización se ejecutó con `llm-compressor` en modo `oneshot` usando `AWQModifier`, con 512 muestras de calibración de hasta 2048 tokens cada una, extraídas de texto general multilingüe con reparto equitativo entre inglés, hindi, bengalí y suajili. Las capas lineales se cuantizaron excepto `lm_head`. El modelo se cargó en `bfloat16` durante el proceso. No se documenta en la información disponible el dataset exacto de calibración, ni el número de tokens de entrenamiento del modelo base, ni si hubo RLHF o DPO en su construcción original.

## Capacidades

- Generación de texto conversacional en inglés y en los idiomas cubiertos por el modelo base (Llama 3.1 8B Instruct soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).
- Razonamiento de un solo turno y multi-turno, con instrucciones en formato chat.
- Generación de código y matemáticas básicas, heredadas del modelo base Instruct.
- Soporte de tool calling y function calling, heredado de Llama 3.1 8B Instruct.
- Capacidad de agentes y razonamiento multi-paso, limitada por el tamaño del modelo base.
- Procesamiento de entradas con code-switching hindi-inglés, que es el foco declarado del experimento de calibración.
- No soporta visión, audio ni modo de razonamiento extendido (no es un modelo multimodal ni de razonamiento explícito).

## Casos de uso

- Investigación sobre cuantización y multilingüismo: el artefacto sirve para comparar el comportamiento de un modelo W4A16 calibrado en cuatro idiomas frente a cuantizaciones calibradas solo en inglés, midiendo degradación en entradas con code-switching hindi-inglés. Es su propósito declarado.
- Evaluación de pipelines de cuantización AWQ: permite reproducir la receta `llm-compressor` `oneshot` con `AWQModifier`, los hiperparámetros (512 muestras, 2048 tokens, `lm_head` excluido) y las versiones de librería documentadas.
- Despliegue experimental con vLLM: el modelo se carga directamente con `LLM(model="<repo id>")` y sirve como punto de partida para medir throughput y latencia de un 8B en W4A16 en GPUs con poca VRAM.
- Generación de texto conversacional en inglés en entornos con memoria limitada: al ocupar 5,7 GB en disco y reducir los pesos a 4 bits, cabe en GPUs de consumo de gama media-alta donde un 8B en `bfloat16` no cabría.
- Pruebas de robustez multilingüe en hindi y bengalí: el modelo puede usarse para comparar respuestas monolingües frente a mezcladas, aunque sin métricas publicadas de referencia.
- Prototipado de asistentes con tool calling: al heredar las capacidades de Llama 3.1 8B Instruct, permite probar integraciones de function calling en un entorno cuantizado antes de decidir si se necesita el modelo completo en `bfloat16`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de evaluación específica de code-switching, y declara explícitamente que el artefacto no está evaluado para uso en producción.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,7 GB en disco en W4A16; con overhead de activaciones y caché KV, se estima un consumo de aproximadamente 6-8 GB para contextos cortos, aunque el dato exacto no está publicado.
- GPU recomendadas: para el modelo base sin cuantizar se recomienda una GPU de 16-24 GB (RTX 4090, A10, L4); en W4A16 el modelo puede caber en GPUs de 8-12 GB, como RTX 3080/4070 o T4, siempre que el contexto no sea muy largo.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más de VRAM en cuantización W4A16, con la salvedad de que la longitud de contexto de 128 000 tokens exige mucha más memoria para la caché KV.
- Opciones de despliegue: vLLM (documentado en la model card), `transformers` con `compressed-tensors`, y TGI (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`). No se documenta soporte de llama.cpp ni Ollama, ya que el formato es `safetensors` con `compressed-tensors`, no GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shankuriakose/llama31-8b_awq_w4a16_multi | 8B | 128 000 tokens | AWQ W4A16 | Llama 3.1 Community | Hugging Face, 0 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128 000 tokens | `bfloat16` sin cuantizar | Llama 3.1 Community | Hugging Face, modelo oficial |
| Cuantizaciones AWQ/GPTQ de Llama 3.1 8B Instruct (varios autores) | 8B | 128 000 tokens | W4A16, W8A8, etc. | Llama 3.1 Community | Hugging Face, ecosistema amplio |
| Llama 3.1 8B Instruct en GGUF (llama.cpp) | 8B | 128 000 tokens | Q4_K_M, Q5_K_M, etc. | Llama 3.1 Community | Hugging Face, ecosistema amplio |

La diferencia principal frente a otras cuantizaciones de Llama 3.1 8B Instruct es la calibración multilingüe con reparto equitativo entre inglés, hindi, bengalí y suajili, y su carácter de artefacto de investigación. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente que no está ajustado ni evaluado para uso en producción.
- Sin métricas de evaluación: no hay benchmarks publicados que permitan estimar la pérdida de calidad frente al modelo base en `bfloat16`.
- Sesgos conocidos: no documentados en la información disponible; se heredan los sesgos del modelo base Llama 3.1 8B Instruct.
- Riesgo de alucinación: presente, como en cualquier modelo de 8B; la cuantización W4A16 puede incrementarlo en tareas sensibles a la precisión numérica.
- Limitaciones de idioma: la calibración cubre inglés, hindi, bengalí y suajili, pero la model card no declara la lista de idiomas soportados; el modelo base soporta oficialmente ocho idiomas.
- Restricciones de licencia: Llama 3.1 Community License; el uso comercial está permitido con condiciones (incluida la cláusula de usuarios mensuales activos superior a 700 millones), y se deben cumplir los requisitos de atribución "Built with Llama".
- Compatibilidad de versiones: la receta se generó con versiones muy concretas de `llmcompressor`, `compressed-tensors`, `transformers` y `torch`; cargar el modelo con versiones distintas puede requerir ajustes.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que el artefacto haya sido validado por terceros.
- Contexto largo: aunque el modelo base soporta 128 000 tokens, la calibración se hizo con muestras de hasta 2048 tokens, por lo que el comportamiento más allá de esa longitud no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shankuriakose/llama31-8b_awq_w4a16_multi
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio de llm-compressor: no disponible en la información proporcionada
- Paper de AWQ: no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
