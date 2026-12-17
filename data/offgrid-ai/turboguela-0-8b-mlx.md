# offgrid-ai/turboguela-0.8b-mlx

## Resumen

Turbogüela 0.8B (MLX 4-bit) es una conversión cuantizada a 4 bits en formato MLX del modelo Turbogüela 0.8B, publicada por el usuario offgrid-ai. Se trata de un derivado del modelo base Qwen/Qwen3.5-0.8B de la familia Qwen, orientado específicamente a la inferencia en Apple Silicon mediante la librería MLX de Apple.

El modelo resuelve el problema de ejecutar un LLM de 0.8B parámetros en hardware Apple (chips M1/M2/M3/M4) con un consumo de memoria reducido gracias a la cuantización de 4 bits, manteniendo la licencia permisiva Apache 2.0 del modelo original. Es relevante para desarrolladores que quieren desplegar modelos ligeros en local en macOS sin depender de CUDA ni de infraestructura en la nube.

El repositorio ocupa 0.4 GB y contiene pesos en formato safetensors compatibles con MLX. La model card remite al repositorio principal de Turbogüela 0.8B para la ficha completa, los números de rendimiento y la licencia detallada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B; detalles no disponibles) |
| Parámetros totales | 0.8B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3.5-0.8B, un transformer de la familia Qwen 3.5 desarrollada por el equipo Qwen. No se dispone en la información proporcionada de detalles sobre el número de capas, dimensiones de atención, mecanismos de atención (lineal o completa), ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO).

La innovación técnica destacable de esta publicación concreta es la conversión a MLX en cuantización de 4 bits, que permite ejecutar el modelo en Apple Silicon con la librería MLX de Apple. No se documentan otras innovaciones específicas de esta conversión.

## Capacidades

- Generación de texto en modelos de 0.8B parámetros (capacidades concretas no documentadas en la información disponible).
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Inferencia local en macOS: ejecutar el modelo en un Mac con chip Apple Silicon mediante `mlx_lm.generate`, aprovechando la cuantización de 4 bits para reducir el uso de memoria.
- Prototipado rápido en portátiles Apple: usar el modelo como base para experimentos de generación de texto sin necesidad de GPU NVIDIA ni servicios en la nube.
- Aplicaciones de escritorio en macOS: integrar el modelo en apps nativas que requieran generación de texto offline con un footprint de memoria reducido.
- Educación y aprendizaje: estudiar el flujo de conversión de modelos Qwen a MLX 4-bit y el uso de la librería MLX en entornos docentes.
- Pruebas de pipelines MLX: validar herramientas de cuantización y despliegue en Apple Silicon antes de escalar a modelos mayores.
- Evaluación comparativa de cuantizaciones: comparar el rendimiento de la versión 4-bit MLX frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0.4 GB en disco; el modelo de 0.8B en 4 bits requiere aproximadamente 0.5-1 GB de memoria unificada en Apple Silicon (estimación orientativa, no confirmada en la información).
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No aplica a GPU NVIDIA/AMD porque MLX es específico de Apple Silicon.
- Cabe en hardware de consumo: sí, en cualquier Mac con chip de la serie M.
- Opciones de despliegue: MLX (`mlx_lm.generate`), según la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Turbogüela 0.8B (MLX 4-bit) | 0.8B (sin verificar) | no disponible | Apache 2.0 | safetensors MLX | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0.8B | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Turbogüela 0.8B (repo principal) | 0.8B | no disponible | Apache 2.0 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- La model card de este repositorio es mínima y remite al repositorio principal para la ficha completa; faltan datos de contexto, idiomas y capacidades.
- La cuantización de 4 bits puede degradar la calidad de generación respecto al modelo en precisión completa; no se documenta el impacto.
- Riesgo de alucinación: no documentado, pero es un riesgo habitual en modelos de 0.8B.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no se documentan restricciones adicionales.
- El formato MLX es específico de Apple Silicon; no es directamente portable a CUDA ni a otros backends sin conversión.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso o validación.

## Enlaces

- Hugging Face: https://huggingface.co/offgrid-ai/turboguela-0.8b-mlx
- Repositorio principal de Turbogüela 0.8B: https://huggingface.co/offgrid-ai/turboguela-0.8b
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
