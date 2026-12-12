# prithivMLmods/IteraCoder-4B-Adaptive-GGUF

## Resumen

IteraCoder-4B-Adaptive es un modelo multimodal de 4B parámetros desarrollado por IteraCompute, especializado en generación de código, tareas de ingeniería de software (SWE-agent) y uso estructurado de herramientas. Se construye mediante un ajuste fino de dos etapas sobre Qwen/Qwen3.5-4B (clase `Qwen3_5ForConditionalGeneration`), combinando un LoRA supervisado (r=32, alpha=64) con un pipeline ORPO monolítico sobre el dataset `IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO` (1.199 ventanas SFT y 505 pares contrastivos de eficiencia de longitud).

La variante GGUF aquí descrita, publicada por prithivMLmods, preserva íntegramente los 297 tensores de visión (`model.visual.*`, ViT de 24 bloques) y los 15 tensores de Multi-Token Prediction (`mtp.*`) para decodificación especulativa, manteniendo los 738 tensores del modelo original (8,68 GiB en BF16). El objetivo declarado del ajuste es que el modelo cierre pronto la etiqueta think en invocaciones de herramienta de un solo paso, reduciendo los tokens de razonamiento un 32,6 % en tareas de nivel "fast".

Es relevante porque ofrece un modelo compacto (4.326.350.848 parámetros) con licencia Apache 2.0, capacidades multimodales (image-text-to-text) y soporte de tool calling, empaquetado en múltiples cuantizaciones GGUF que van desde 2,08 GB (IQ3_XXS) hasta 8,67 GB (BF16), lo que permite su despliegue en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con ViT de 24 bloques y cabezas MTP |
| Parámetros totales | 4.326.350.848 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q4_0, Q4_1, Q4_K_M, Q4_K_S (además de NVFP4 y MXFP4 en el modelo base) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en safetensors BF16, NVFP4 y MXFP4) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y se ajusta mediante LoRA (r=32, alpha=64) en dos etapas: una fase de supervisión fina sobre 1.199 ventanas SFT y una fase ORPO (Odds Ratio Preference Optimization) monolítica con 505 pares contrastivos orientados a la eficiencia de longitud. Los deltas LoRA se fusionan directamente sobre los shards safetensors en las 200 proyecciones lineales del backbone de lenguaje, preservando bit a bit los 297 tensores visuales y los 15 tensores MTP (738 tensores totales, 8,68 GiB).

La innovación técnica principal es el uso de Multi-Token Prediction (MTP) integrado en los pesos para decodificación especulativa: en lugar de requerir un modelo draft separado, el propio modelo incluye cabezas adicionales que predicen varios tokens futuros en un único forward pass. Además, el ajuste ORPO enseña al modelo a cerrar la etiqueta think de forma temprana en invocaciones de herramienta inequívocas de un solo paso, lo que reduce el coste de razonamiento en tareas simples sin sacrificar precisión en tool use estructurado.

## Capacidades

- Generación de texto y razonamiento adaptativo con modo de razonamiento ("adaptive-reasoning") que ajusta la longitud del pensamiento según la complejidad de la tarea.
- Generación y edición de código, con especialización en tareas de ingeniería de software (swe-agent).
- Uso estructurado de herramientas y function calling, con una precisión declarada del 100 % en tool use estructurado.
- Razonamiento multi-paso para agentes.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, ViT de 24 bloques).
- Decodificación especulativa mediante cabezas MTP integradas.
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con text-generation-inference, llama.cpp, llama-cli y vLLM.

## Casos de uso

- Agentes de codificación autónomos: el modelo puede ejecutar bucles de razonamiento multi-paso con tool calling para resolver issues de repositorios, aprovechando su especialización swe-agent y su precisión declarada del 100 % en invocaciones estructuradas.
- Integración en pipelines de CI/CD: con function calling fiable, puede invocarse desde vLLM (`--tool-call-parser qwen3_xml --reasoning-parser qwen3`) para tareas de revisión, generación de parches o clasificación de fallos.
- Asistentes de desarrollo en local: las cuantizaciones de 2-3 GB (IQ3_XXS, Q3_K_S) permiten ejecutarlo con llama.cpp u Ollama en portátiles sin GPU dedicada de gran VRAM.
- Automatización de soporte técnico con contexto multimodal: al aceptar entrada imagen-texto, puede interpretar capturas de pantalla o diagramas junto con texto para diagnosticar problemas.
- Extracción estructurada de datos: su tool calling permite convertir texto libre o imágenes en llamadas a funciones con esquemas definidos, útil en pipelines de ingesta.
- Prototipado rápido de agentes: con licencia Apache 2.0 y pesos GGUF, sirve para validar arquitecturas de agentes antes de escalar a modelos mayores, gracias a su bajo requisito de hardware.
- Razonamiento eficiente en producción: el modo adaptive-reasoning reduce tokens de pensamiento en tareas simples (32,6 % menos en nivel fast), lo que abarata el coste por petición en cargas mixtas.

## Benchmarks y rendimiento

| Métrica | Antes del ajuste | Después del ajuste |
|---|---|---|
| Pass@1 global (36 tareas deterministas) | 41,7 % | 52,8 % (+11,1 pp) |
| Precisión nivel "fast" | 57,1 % | 85,7 % |
| Tokens think en nivel "fast" | referencia | −32,6 % |
| Precisión tool use estructurado | no disponible | 100 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1-2,9 GB con cuantizaciones de 3-4 bits (IQ3_XXS a Q4_K_M); unos 8,7 GB en BF16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM para cuantizaciones Q4; RTX 3060/4060 en adelante para mayor comodidad; A100/H100 solo necesarias para despliegues de alto throughput o BF16.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 4-8 GB de VRAM usando IQ4_XS o Q4_K_M.
- Opciones de despliegue: llama.cpp, llama-cli, Ollama, vLLM (con parsers qwen3_xml y qwen3), text-generation-inference y Transformers.
- Latencia y throughput estimados: no disponible; la decodificación especulativa vía MTP debería reducir la latencia frente a generación autoregresiva estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| IteraCoder-4B-Adaptive | 4,33B | no disponible | Apache 2.0 | Código, agentes, multimodal, MTP |
| Qwen3.5-4B (base) | ~4B | no disponible | no disponible | Modelo generalista multimodal |
| Alternativas de 4B para código | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en razonamiento complejo o contextos largos.
- El ajuste ORPO prioriza la brevedad del razonamiento en tareas simples; en tareas que requieren análisis profundo podría cerrar la etiqueta think antes de lo deseable.
- No se especifica la longitud de contexto soportada, lo que complica planificar despliegues con documentos largos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: ecosistema de validación muy reducido.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.5 del que deriva.
- Las cuantizaciones de 3 bits (IQ3_XXS, Q3_K_S) degradan la calidad; para producción se recomienda IQ4_XS o superior.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/IteraCoder-4B-Adaptive-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Pesos BF16: https://huggingface.co/prithivMLmods/IteraCoder-4B-Adaptive-GGUF/blob/main/IteraCoder-4B-Adaptive.BF16.gguf
- Pesos IQ4_XS (recomendado): https://huggingface.co/prithivMLmods/IteraCoder-4B-Adaptive-GGUF/blob/main/IteraCoder-4B-Adaptive.IQ4_XS.gguf
- Pesos Q4_K_M (recomendado): https://huggingface.co/prithivMLmods/IteraCoder-4B-Adaptive-GGUF/blob/main/IteraCoder-4B-Adaptive.Q4_K_M.gguf
