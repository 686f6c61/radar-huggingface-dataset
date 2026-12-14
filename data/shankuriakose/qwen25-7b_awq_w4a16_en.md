# shankuriakose/qwen25-7b_awq_w4a16_en

## Resumen

`qwen25-7b_awq_w4a16_en` es una cuantización de solo pesos AWQ W4A16 del modelo Qwen/Qwen2.5-7B-Instruct, publicada por el usuario shankuriakose. El resultado es un checkpoint de 4 bits en pesos con activaciones de 16 bits, generado con la herramienta `llm-compressor` (modificador AWQModifier) y empaquetado en el formato `compressed-tensors`, lo que permite su carga directa en vLLM y en el ecosistema transformers.

El propósito declarado es de investigación: forma parte de una parrilla experimental que estudia si la cuantización afecta de forma distinta a entradas con code-switching hindi-inglés frente a hindi monolingüe. La calibración se realizó exclusivamente con texto en inglés de dominio general, 512 muestras de hasta 2048 tokens cada una, lo que condiciona el comportamiento del modelo en otros idiomas.

Se trata de un artefacto de investigación, no de un modelo ajustado ni evaluado para producción. No hay benchmarks publicados, ni métricas de degradación frente al modelo base, ni evaluación de la calidad en hindi o en code-switching. El repositorio ocupa 5,6 GB y la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), pesos cuantizados AWQ W4A16 |
| Parámetros totales | no disponible (el recuento del repo no está verificado; el modelo base es Qwen2.5-7B-Instruct) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 32 768 tokens nativos, ampliable) |
| Tipos de cuantización | W4A16 (pesos 4 bits, activaciones 16 bits), esquema AWQ; calibración en bfloat16 |
| Idiomas soportados | no disponible (calibrado solo con inglés; el modelo base es multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-7B-Instruct, un transformer decoder-only de la familia Qwen2.5 con atención por grupos de consultas (GQA) y RoPE. Sobre él se aplicó una cuantización de solo pesos AWQ (Activation-aware Weight Quantization) a 4 bits, dejando las activaciones en 16 bits. El proceso se ejecutó con `llm-compressor` 0.14.0.1 mediante el modificador `AWQModifier`, con objetivo en todas las capas `Linear` excepto `lm_head`, carga en `torch.bfloat16` y 512 muestras de calibración de hasta 2048 tokens, todas en inglés de dominio general.

No hubo entrenamiento adicional ni ajuste fino: es una transformación de pesos. No se documentan datos de RLHF o DPO específicos de esta versión, más allá del alineamiento heredado del modelo base. Las versiones de librerías declaradas (transformers 5.17.0, torch 2.13.0, compressed-tensors 0.19.0) son las empleadas en la generación del checkpoint y conviene respetarlas para reproducibilidad.

## Capacidades

- Generación de texto conversacional y de dominio general, heredadas del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y matemáticas a nivel de modelo de 7B, sujeto a la posible degradación por cuantización de 4 bits.
- Generación de código, con soporte del modelo base para múltiples lenguajes de programación.
- Soporte de tool calling / function calling heredado del modelo base (no verificado en esta versión cuantizada).
- Capacidad multilingüe del modelo base, aunque la calibración solo en inglés puede degradar el rendimiento en otros idiomas.
- Capacidad de operar con entradas de code-switching hindi-inglés, que es precisamente el objeto de estudio del autor; no hay evaluación publicada de su calidad en ese escenario.

## Casos de uso

- Investigación sobre cuantización y multilingüismo: sirve como celda de control en estudios que comparan el efecto de AWQ en entradas monolingües frente a code-switched, gracias a su receta de calibración documentada y reproducible.
- Despliegue de bajo coste en inglés: al ser W4A16, reduce el espacio de pesos y permite servir un modelo de 7B en GPUs con menos VRAM, adecuado para prototipos en inglés.
- Reproducción de experimentos: las versiones de librerías y los parámetros de calibración están declarados, lo que facilita replicar el pipeline con `llm-compressor`.
- Generación de texto conversacional en inglés: uso como chatbot de dominio general en entornos de prueba donde la licencia Apache 2.0 es un requisito.
- Evaluación comparativa de formatos de cuantización: útil para contrastar AWQ W4A16 frente a GPTQ, GGUF u otras variantes sobre el mismo modelo base.
- Integración en vLLM para pruebas de throughput: al cargarse directamente en vLLM, permite medir latencia y rendimiento de una cuantización de 4 bits en pipelines de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay métricas de MMLU, HumanEval, GSM8K ni evaluaciones de degradación frente al modelo base, ni tampoco resultados en hindi o code-switching.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos de 4 bits, el checkpoint ocupa 5,6 GB en disco; en memoria se requiere espacio adicional para activaciones, caché KV y overhead del runtime. No se dispone de cifras medidas en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del checkpoint, cabe en GPUs de consumo con al menos 8-12 GB de VRAM, aunque no hay confirmación del autor.
- ¿Cabe en GPU de consumo? Probablemente sí en tarjetas con 12 GB o más, pero no está verificado.
- Opciones de despliegue: vLLM (documentado en la model card), transformers con `compressed-tensors`, y potencialmente TGI por los tags `text-generation-inference` y `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b_awq_w4a16_en | ~7B (base) | no disponible | AWQ W4A16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32 768 tokens (base) | FP16/BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones AWQ/GPTQ de Qwen2.5-7B | ~7B | según base | AWQ/GPTQ 4 bits | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo evaluado ni ajustado para producción.
- La calibración se hizo solo con inglés, lo que puede degradar el rendimiento en hindi, code-switching y otros idiomas pese a que el modelo base es multilingüe.
- No hay benchmarks publicados que cuantifiquen la pérdida de calidad frente al modelo base.
- Riesgo de alucinación inherente al modelo base, potencialmente amplificado por la cuantización de 4 bits.
- Sesgos heredados del corpus de entrenamiento de Qwen2.5, no documentados en esta ficha.
- Las versiones de librerías declaradas son muy específicas (transformers 5.17.0, torch 2.13.0); incompatibilidades pueden impedir la carga correcta.
- El recuento de parámetros del repo no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shankuriakose/qwen25-7b_awq_w4a16_en
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio llm-compressor: https://github.com/vllm-project/llm-compressor
- Repositorio compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Repositorio vLLM: https://github.com/vllm-project/vllm
