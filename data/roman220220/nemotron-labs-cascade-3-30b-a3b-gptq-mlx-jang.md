# roman220220/Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang es una conversión cuantizada en formato MLX del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario roman220220. El modelo base es un mixture-of-experts (MoE) de 30 000 millones de parámetros totales con aproximadamente 3000 millones activos por token, diseñado específicamente para coding agéntico: ingeniería de software, uso de terminal y llamadas a herramientas. Su arquitectura híbrida combina capas Mamba, capas de atención y capas de expertos, con una ventana de contexto de hasta 1 millón de tokens, y es un modelo exclusivamente de texto.

Esta build concreta aplica cuantización GPTQ con bits por componente (esquema JANG) y grupo de 64, produciendo pesos de 22,3 GB en safetensors para ejecutarse en Apple Silicon mediante MLX. La relevancia práctica es que permite ejecutar un MoE de 30B con contexto muy largo en Macs de 32 GB o más, manteniendo la calidad cerca del modelo BF16 (incremento de perplejidad inferior al 1 % en wikitext y código). Es una alternativa local-first para flujos de agentes de código sin salida de datos a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H híbrida: capas Mamba + atención + expertos (MoE) |
| Parametros totales | 30B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B por token |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | GPTQ JANG con bits por componente, grupo 64: 8 bits en atención, expertos compartidos y output head; 6 bits en capas Mamba y embeddings; 5 bits en expertos enrutados (up/down) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (misma que el modelo base) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base de NVIDIA emplea una arquitectura híbrida Nemotron H que intercala capas Mamba (state space model) con capas de atención y capas de expertos de tipo mixture-of-experts. Con 30B parámetros totales y unos 3B activos por token, el coste computacional por token es bajo en relación con el tamaño del modelo, lo que facilita el despliegue en hardware de consumo. La ventana de contexto alcanza 1 millón de tokens, lo que permite manejar repositorios completos o sesiones agénticas largas.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El modelo base está orientado a agentic coding, tool use y uso de terminal, según los tags y la descripción del autor de la conversión. La cuantización se realizó con GPTQ y el esquema JANG (bits por componente) con grupo de 64, calibrando con 64 secuencias de 512 tokens (mitad wikitext-2 train, mitad código Python). El pipeline de cuantización está disponible en el repositorio quant-ternary del autor.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think); se puede desactivar pasando `enable_thinking: false` en `chat_template_kwargs`.
- Coding agéntico: ingeniería de software, edición de código, uso de terminal.
- Tool calling y function calling.
- Razonamiento multi-paso orientado a agentes.
- Contexto de hasta 1M tokens, adecuado para repositorios y conversaciones largas.
- Exclusivamente texto: sin capacidades de visión, audio ni multimodalidad.
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Agente de código local en macOS: con 22,3 GB de pesos y contexto de 1M tokens, se puede usar como agente que analiza un repositorio completo, propone parches y ejecuta comandos en terminal sin salida de datos a la nube.
- Asistente de programación en IDE con tool calling: el modelo puede invocar funciones (leer ficheros, ejecutar tests, consultar documentación) mediante function calling, integrándose en flujos de edición asistida.
- Automatización de tareas de terminal: dado su entrenamiento en terminal use, puede generar y encadenar comandos de shell para tareas de mantenimiento, scripts de build o diagnóstico de sistemas.
- Revisión de código en pipelines de CI: ejecutado mediante `mlx_lm.server` con API compatible con OpenAI, puede insertarse en un pipeline para generar resúmenes de cambios, detectar bugs o proponer tests.
- Chat técnico de contexto largo: la ventana de 1M tokens permite conversaciones multi-turno con documentación extensa o historiales de incidencias completos.
- Prototipado de agentes multi-paso en investigación: al ser un MoE con 3B activos y modo de pensamiento, es útil para experimentar con razonamiento multi-paso y planificación en local.
- Servidor local compatible con OpenAI: `mlx_lm.server` expone una API que permite conectar herramientas existentes (clientes de chat, agentes, scripts) sin modificar el código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta build cuantizada. El autor proporciona métricas de fidelidad frente al modelo BF16 en MLX, con 20 × 512 tokens de wikitext-2 test y código de la biblioteca estándar de Python:

| Texto | PPL BF16 | PPL esta build | KL | Mismo token top |
|---|---|---|---|---|
| wikitext | 6.404 | 6.463 (+0,9 %) | 0,039 | 91,2 % |
| code | 3.742 | 3.761 (+0,5 %) | 0,027 | 94,1 % |

El autor indica que la build resolvió dos problemas aritméticos pequeños, corrigió un bug off-by-one e hizo una llamada a herramienta correcta, pero lo describe como smoke test y no como benchmark. Las puntuaciones de NVIDIA corresponden al modelo BF16. La velocidad en Mac no está medida.

## Requisitos de hardware

- VRAM/unified memory estimada: 22,3 GB de pesos; ajustado en Macs de 32 GB (macOS permite por defecto que la GPU use aproximadamente tres cuartas partes de la memoria) y cómodo desde 48 GB.
- Existe una build alternativa de 17 GB para Macs de 24 GB, con un aumento de perplejidad del 7-8 %: `Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang-small`.
- Hardware objetivo: Apple Silicon (MLX). No está pensada para GPUs NVIDIA/AMD.
- Despliegue: `mlx-lm` (librería `mlx_lm.server`), y la app LLMTray para macOS con API compatible con OpenAI.
- Latencia y throughput: no medidos por el autor.
- Para GGUF existen builds comunitarias enlazadas desde la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (BF16, NVIDIA) | 30B totales / ~3B activos | 1M | safetensors | OpenMDW 1.1 | Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang (esta build) | 30B totales / ~3B activos | 1M | safetensors MLX, 22,3 GB | OpenMDW 1.1 | Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang-small | 30B totales / ~3B activos | 1M | safetensors MLX, 17 GB | OpenMDW 1.1 | Hugging Face |
| Builds GGUF comunitarias del mismo base | 30B totales / ~3B activos | 1M | GGUF | OpenMDW 1.1 | Hugging Face (búsqueda por base_model) |

No se dispone de comparativas de rendimiento frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de terceros: IPSupport LLC no entrenó el modelo y no ofrece garantía alguna; el usuario es responsable de evaluar el modelo y cumplir la licencia del base.
- La licencia OpenMDW 1.1 es la del modelo base; conviene revisar sus términos antes de uso comercial.
- No hay benchmarks estándar publicados para esta build; las métricas de fidelidad son de perplejidad y KL sobre dos dominios concretos.
- La velocidad de inferencia en Mac no está medida.
- Modelo solo de texto: no soporta visión ni audio.
- Idiomas soportados no disponibles; no se puede asumir buen rendimiento fuera del inglés sin evaluación.
- Riesgo de alucinación y sesgos: no documentados en la model card; deben evaluarse antes de producción.
- El modo de pensamiento añade latencia; puede desactivarse con `enable_thinking: false`.
- En Macs de 32 GB el margen de memoria es estrecho; para 24 GB hay que usar la build small con mayor pérdida de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build small para 24 GB: https://huggingface.co/roman220220/Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang-small
- Builds GGUF comunitarias: https://huggingface.co/models?other=base_model:quantized:nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Pipeline de cuantización: https://github.com/rromenskyi/quant-ternary/tree/main/nemotron-extreme-quant
- LLMTray: https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
- Repositorio LLMTray: https://github.com/ipsupport-llc/llmtray
