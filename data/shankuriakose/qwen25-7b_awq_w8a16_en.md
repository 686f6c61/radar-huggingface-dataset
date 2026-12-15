# shankuriakose/qwen25-7b_awq_w8a16_en

## Resumen

`shankuriakose/qwen25-7b_awq_w8a16_en` es una cuantización weight-only AWQ en esquema W8A16 (pesos en 8 bits, activaciones en 16 bits) del modelo Qwen/Qwen2.5-7B-Instruct, publicada por el usuario shankuriakose. El artefacto forma parte de una rejilla de investigación que estudia si la cuantización afecta de forma diferente a entradas con code-switching hindi-inglés frente a hindi monolingüe. La calibración se realizó exclusivamente con texto general en inglés (512 muestras de hasta 2048 tokens).

El modelo base, Qwen2.5-7B-Instruct, es un transformer decoder-only de 7.000 millones de parámetros con 128.000 tokens de contexto nativo, entrenado por Alibaba Qwen con soporte multilingüe y capacidad de tool calling. Esta versión cuantizada reduce el peso en disco a 8,8 GB y está pensada para inferencia en vLLM.

Es relevante como artefacto de investigación sobre el impacto de la cuantización en escenarios multilingües y de code-switching, no como modelo listo para producción: el propio autor lo describe como "research artefact, not tuned or evaluated for production use" y no reporta evaluaciones de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7B (heredados de Qwen/Qwen2.5-7B-Instruct; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | AWQ weight-only, esquema W8A16 (pesos int8, activaciones bf16/fp16) |
| Idiomas soportados | No disponible en la ficha del repositorio; hereda el multilingüismo del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con compressed-tensors y vLLM) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer decoder-only de Qwen2.5-7B-Instruct, con atención completa estándar, RoPE y tokenizador multilingüe. No se ha reentrenado ningún peso: la única transformación es la cuantización post-entrenamiento.

La cuantización se aplicó con `llm-compressor` 0.14.0.1 mediante el pipeline `oneshot` y el modificador `AWQModifier`, con esquema W8A16 sobre todas las capas `Linear` excepto `lm_head` (ignorado). La calibración usó 512 muestras de hasta 2048 tokens de texto general en inglés, cargando el modelo en `torch.bfloat16`. El resto de versiones del entorno: compressed-tensors 0.19.0, transformers 5.17.0, torch 2.13.0, datasets 5.2.0, accelerate 1.15.0, Python 3.10.22. La elección de calibración solo en inglés es intencionada: forma parte del diseño experimental para comparar el efecto de la cuantización sobre entradas code-switched hindi-inglés frente a hindi monolingüe.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen2.5-7B-Instruct.
- Generación de código y matemáticas (capacidades del modelo base; no evaluadas en esta versión cuantizada).
- Soporte de tool calling / function calling (heredado del modelo base Instruct).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base).
- Multilingüismo (heredado del modelo base; la ficha del repositorio no declara lista de idiomas).
- Contexto largo de hasta 128.000 tokens (heredado del modelo base).
- Capacidades de visión o audio: no disponibles.
- Modo "thinking" explícito: no disponible en Qwen2.5.

## Casos de uso

- Investigación sobre cuantización y code-switching: el propósito declarado del artefacto es comparar el rendimiento de esta celda (calibrada en inglés) frente a otras celdas de la rejilla (por ejemplo, calibradas en hindi) sobre entradas hindi-inglés. Se usaría como punto de comparación en experimentos controlados.
- Evaluación de degradación por cuantización: comparar las salidas de esta versión W8A16 con el modelo base en bf16 sobre un conjunto de prompts en inglés, hindi e hindi-inglés, midiendo perplejidad o exactitud en tareas cerradas.
- Prototipado de inferencia con vLLM: el repositorio incluye un snippet mínimo de uso con `vllm.LLM`, útil para validar pipelines de despliegue con pesos comprimidos en entornos de laboratorio.
- Generación de texto en inglés en entornos con VRAM limitada: al ocupar 8,8 GB en disco, puede cargarse en GPUs de 16-24 GB para experimentos de generación de texto general en inglés.
- Servicio de chat experimental con tool calling: el modelo base soporta function calling, por lo que puede usarse en prototipos de asistentes con herramientas, siempre que se acepte la ausencia de evaluación de calidad de esta versión cuantizada.
- Banco de pruebas para comparar backends: útil para contrastar el comportamiento de compressed-tensors/vLLM frente a otras rutas de cuantización (GPTQ, GGUF) sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta métricas de calidad, perplejidad ni comparativas frente al modelo base en bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB para los pesos en W8A16, más overhead de activaciones y KV cache. Con contexto largo (hasta 128.000 tokens) el KV cache puede dominar el consumo y requerir decenas de GB adicionales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para contexto largo; RTX 4090 (24 GB) suficiente para contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs de 16 GB o más para contextos cortos o moderados.
- Opciones de despliegue: vLLM (snippet incluido en la model card); también debería funcionar con transformers y compressed-tensors. No se menciona soporte para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| shankuriakose/qwen25-7b_awq_w8a16_en | 7B | 128.000 | AWQ W8A16, calibrado en inglés | Apache 2.0 | Artefacto de investigación, sin evaluación publicada |
| Qwen/Qwen2.5-7B-Instruct | 7B | 128.000 | bf16 original | Apache 2.0 | Modelo base de referencia, con benchmarks oficiales |
| Qwen/Qwen2.5-7B-Instruct-AWQ | 7B | 128.000 | AWQ W4A16 | Apache 2.0 | Cuantización oficial de Qwen, mayor compresión (4 bits) |
| Qwen/Qwen2.5-7B-Instruct-GPTQ-Int8 | 7B | 128.000 | GPTQ 8 bits | Apache 2.0 | Alternativa de cuantización oficial en 8 bits |

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no está ajustado ni evaluado para uso en producción.
- Sin benchmarks: no hay métricas que cuantifiquen la pérdida de calidad respecto al modelo base en bf16.
- Calibración solo en inglés: el comportamiento sobre hindi, hindi-inglés u otros idiomas puede degradarse de forma no medida; es precisamente la hipótesis que el artefacto pretende estudiar.
- Riesgo de alucinación: heredado del modelo base; no se ha evaluado el efecto de la cuantización sobre la tasa de alucinación.
- Sesgos: heredados de los datos de entrenamiento de Qwen2.5-7B-Instruct; no se reportan análisis específicos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías de calidad para producción.
- Soporte de despliegue limitado: la model card solo documenta vLLM; no se confirma compatibilidad con llama.cpp, Ollama o TGI.
- Recuento de parámetros sin verificar: el tamaño real de los pesos debe comprobarse en el repositorio (8,8 GB en disco).
- Sin descargas ni likes: el repositorio no tiene uso documentado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shankuriakose/qwen25-7b_awq_w8a16_en
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Herramienta de cuantización (llm-compressor): https://github.com/vllm-project/llm-compressor
- Librería compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
