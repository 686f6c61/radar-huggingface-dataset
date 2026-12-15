# shankuriakose/llama31-8b_gptq_w4a16_hi-en

## Resumen

`llama31-8b_gptq_w4a16_hi-en` es una cuantización weight-only GPTQ en esquema W4A16 (pesos en 4 bits, activaciones en 16 bits) del modelo `meta-llama/Llama-3.1-8B-Instruct` de Meta, publicada por el usuario `shankuriakose`. El proceso de cuantización se realizó con la librería `llm-compressor` (modificador `GPTQModifier`) usando 512 muestras de calibración de hasta 2048 tokens cada una, tomadas de texto general en hindi e inglés en proporción 50/50.

El modelo no es un ajuste fino ni una variante entrenada para una tarea concreta: es un artefacto de investigación diseñado para estudiar si la cuantización afecta de forma distinta a entradas con code-switching hindi-inglés frente a hindi monolingüe. La model card indica explícitamente que no está optimizado ni evaluado para uso en producción.

Su relevancia radica en que permite reproducir experimentos de cuantización sobre un modelo base ampliamente conocido (Llama 3.1 8B Instruct, 8.000 millones de parámetros, contexto de 128.000 tokens según la ficha oficial de Meta) en un escenario multilingüe poco habitual en las recetas de cuantización estándar, que suelen calibrar con datos mayoritariamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado con GPTQ weight-only |
| Parametros totales | 8.000 millones (heredados del modelo base `meta-llama/Llama-3.1-8B-Instruct`; el recuento del repo no está verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (según el modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | GPTQ W4A16 (pesos 4 bits, activaciones 16 bits), formato `compressed-tensors` |
| Idiomas soportados | No disponible en la model card; la calibración se hizo con hindi e inglés 50/50 |
| Licencia | Llama 3.1 Community License (`llama3.1`) |
| Formato de pesos | Safetensors (repo de 5,7 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y ventana de contexto de 128.000 tokens. Sobre ese modelo base no se ha realizado ningún entrenamiento adicional; únicamente se ha aplicado una cuantización post-entrenamiento mediante `GPTQModifier` de `llm-compressor` en versión 0.14.0.1, con `compressed-tensors` 0.19.0.

Los detalles de la receta son: esquema W4A16, objetivos de cuantización todas las capas `Linear` excepto `lm_head`, 512 muestras de calibración de hasta 2048 tokens cada una, condición de calibración `hi_en` (hindi-inglés), y carga del modelo en `torch.bfloat16` antes de cuantizar. El entorno de ejecución utilizado fue Python 3.10.22, `transformers` 5.17.0, `torch` 2.13.0, `datasets` 5.2.0 y `accelerate` 1.15.0. No se documenta el dataset concreto de calibración más allá de la descripción "texto general de dominio hindi e inglés".

## Capacidades

- Generación de texto autoregresiva en inglés e hindi, heredada del modelo base Llama 3.1 8B Instruct.
- Razonamiento, matemáticas y generación de código, en la medida en que las conserva el modelo base tras la cuantización (no se han publicado evaluaciones específicas para esta variante).
- Soporte de conversación multi-turno mediante plantilla de chat de Llama 3.1 Instruct.
- Capacidad de procesar entradas con code-switching hindi-inglés, que es el foco declarado del experimento.
- Ventana de contexto larga (128.000 tokens) heredada del modelo base.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito en esta variante cuantizada; estas capacidades existen en el modelo base pero no han sido verificadas tras la cuantización.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Investigación sobre cuantización multilingüe: el modelo sirve como celda experimental para comparar el impacto de W4A16 en entradas hindi-inglés con code-switching frente a hindi monolingüe, usando el mismo modelo base como referencia sin cuantizar.
- Evaluación de degradación por cuantización en tareas de generación de texto: permite medir perplejidad y calidad de generación antes y después de cuantizar con una receta reproducible (`llm-compressor` 0.14.0.1).
- Prototipado de asistentes conversacionales en hindi-inglés: al ser un checkpoint de 5,7 GB, puede desplegarse en GPUs de consumo para pruebas de conversación multi-turno con contexto largo.
- Despliegue con vLLM en entornos de investigación: la model card proporciona un ejemplo directo de carga con `vllm.LLM`, lo que facilita integrarlo en pipelines de evaluación automatizada.
- Generación de código y texto en inglés en entornos con restricciones de VRAM: la cuantización W4A16 reduce el espacio de pesos respecto al modelo en bf16, permitiendo ejecutarlo en GPUs de 8-12 GB.
- Estudio de robustez frente a code-switching: útil para analizar si la cuantización introduce sesgos adicionales en la comprensión de mezclas de idiomas en aplicaciones de atención al cliente o transcripción.
- Referencia para calibrar futuras cuantizaciones: la receta con 512 muestras de hindi-inglés sirve como plantilla para otros experimentos de cuantización en idiomas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para los pesos en W4A16, más overhead de activaciones y KV cache; el repo ocupa 5,7 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para contexto moderado; para contextos largos (decenas de miles de tokens) se recomienda 16 GB o más.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares, siempre que el backend soporte el formato `compressed-tensors` con GPTQ W4A16.
- Opciones de despliegue: vLLM (ejemplo oficial en la model card), transformers con `compressed-tensors`; no se documenta compatibilidad con llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shankuriakose/llama31-8b_gptq_w4a16_hi-en` | 8B (base) | 128.000 | GPTQ W4A16, calibración hindi-inglés | Llama 3.1 Community | Hugging Face (0 descargas) |
| `meta-llama/Llama-3.1-8B-Instruct` | 8B | 128.000 | Sin cuantizar (bf16/fp16) | Llama 3.1 Community | Hugging Face (oficial) |
| Variantes GPTQ W4A16 estándar de Llama 3.1 8B Instruct | 8B | 128.000 | GPTQ W4A16, calibración mayoritariamente inglesa | Llama 3.1 Community | Hugging Face (múltiples autores) |

La diferencia principal frente al modelo base y frente a otras cuantizaciones GPTQ de Llama 3.1 8B es la condición de calibración (`hi_en` 50/50), orientada a preservar el comportamiento en hindi-inglés. No se dispone de datos comparativos de rendimiento entre estas variantes.

## Limitaciones y advertencias

- La model card declara explícitamente que es un artefacto de investigación, no ajustado ni evaluado para uso en producción.
- No se han publicado evaluaciones de calidad tras la cuantización; se desconoce la degradación real en tareas de razonamiento, código o matemáticas.
- La cuantización W4A16 puede introducir errores adicionales en idiomas de bajos recursos y en entradas con code-switching, que es precisamente lo que el experimento pretende medir.
- No se documentan sesgos específicos, pero hereda los sesgos del modelo base Llama 3.1 8B Instruct.
- Riesgo de alucinación presente, como en cualquier modelo de 8B; no hay evaluación específica para esta variante.
- La licencia Llama 3.1 Community impone restricciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; es necesario revisar el archivo `LICENSE` del repo.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de mantenimiento ni de soporte por parte del autor.
- La compatibilidad con backends distintos de vLLM y transformers no está documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shankuriakose/llama31-8b_gptq_w4a16_hi-en
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Librería `llm-compressor`: https://github.com/vllm-project/llm-compressor
- Librería `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
