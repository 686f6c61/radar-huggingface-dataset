# Xylolabs/kanana-2-3b-instruct-MLX-6bit

## Resumen
`Xylolabs/kanana-2-3b-instruct-MLX-6bit` es una cuantización de 6 bits en formato MLX del modelo `kakaocorp/kanana-2-3b-instruct`, publicado por Xylolabs el 21 de diciembre de 2026. Se trata de una versión de inferencia optimizada para Apple Silicon mediante la librería `mlx-lm`, que reduce el tamaño de los pesos a 2,58 GB frente al original en BF16. El modelo subyacente pertenece a la serie Kanana-2 SLM de Kakao, una familia de modelos de lenguaje pequeños (3B, 1,3B y 0,9B) entrenados desde cero en TPU y ajustados con supervisión y refuerzo para tareas de instrucción y razonamiento.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 3B parámetros con contexto nativo de 32K tokens en ordenadores Apple Silicon con memoria unificada modesta, manteniendo una fidelidad de distribución cercana al modelo original (KL medio de 0,00652 y acuerdo Top-1 del 95,89% sobre los conjuntos de evaluación publicados por el autor de la cuantización). La arquitectura del modelo base es un transformer denso con atención de ventana deslizante en un esquema híbrido 3:1, y la licencia es la Kanana Open License, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención de ventana deslizante (SWA) híbrida 3:1, según la model card del modelo base |
| Parametros totales | 3B (según denominación del modelo base); recuento de parámetros de esta cuantización no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32.768 tokens de forma nativa |
| Tipos de cuantizacion | MLX 6 bits (esta versión); el autor publica también 8, 4 y 3 bits |
| Idiomas soportados | No disponible (la model card del base menciona eficiencia mejorada en tokenización coreana, pero no lista idiomas oficiales) |
| Licencia | Kanana Open License (licencia "other" con nombre `kanana-open-license`) |
| Formato de pesos | Safetensors en formato MLX, 2,58 GB |
| Librería | mlx |
| Pipeline | text-generation |
| Relación con el base | Cuantizado a partir de `kakaocorp/kanana-2-3b-instruct` (commit `6a5d788996`) |

## Arquitectura y entrenamiento
El modelo base `kanana-2-3b-instruct` fue preentrenado desde cero por Kakao en clústeres TPU y posteriormente sometido a ajuste supervisado (SFT) y aprendizaje por refuerzo (RL) para mejorar el seguimiento de instrucciones y el razonamiento. La serie Kanana-2 incluye variantes de 3B, 1,3B y 0,9B; la variante de 1,3B se obtiene mediante un pipeline de poda en cascada y destilación desde el modelo de 3B. La arquitectura emplea atención de ventana deslizante con un diseño híbrido 3:1 entre capas de ventana deslizante y capas de atención completa, con tamaño de ventana de 1024 tokens. En las capas de atención completa se aplica YaRN y en las capas SWA se mantiene RoPE, lo que permite preservar contexto de largo alcance reduciendo el uso de KV-cache hasta un 72,7% a 32K tokens frente a un modelo solo de atención completa. El tokenizador Kanana-2 mejora la eficiencia de tokenización en coreano en más de un 30% respecto a la generación anterior.

Esta versión concreta no ha sido reentrenada: es una cuantización de 6 bits en MLX generada por Xylolabs a partir de los pesos BF16 del modelo instruct. El autor publica métricas de fidelidad medida sobre 80 fragmentos de WikiText-2, 35 conversaciones sintéticas y 39 fragmentos de prosa reservados, a 512 tokens y usando el modelo BF16 como referencia en una GPU NVIDIA H200. No se dispone de información sobre el método exacto de cuantización aplicado (por ejemplo, si se usa GPTQ, group size o calibración específica).

## Capacidades
- Generación de texto en modo conversacional e instruccional, con ajuste supervisado y RL sobre el modelo base.
- Razonamiento y seguimiento de instrucciones, según la model card del modelo base.
- Contexto largo nativo de hasta 32.768 tokens, lo que permite mantener conversaciones y documentos extensos.
- Eficiencia mejorada en tokenización coreana (más del 30% respecto a la generación previa), aunque la lista oficial de idiomas no está disponible.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de pensamiento explícito en la información disponible.
- Ejecución optimizada para Apple Silicon mediante MLX y `mlx-lm`.

## Casos de uso
- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto ejecutándose íntegramente en memoria unificada de un Apple Silicon, sin depender de servicios en la nube.
- Procesamiento de documentos largos en local: con 32K tokens de ventana y atención de ventana deslizante que reduce el KV-cache, es adecuado para resumir, extraer información o responder preguntas sobre contratos, informes o artículos extensos en un portátil.
- Prototipado rápido de aplicaciones de IA en macOS: el flujo `mlx_lm.generate` permite integrar el modelo en scripts y herramientas de desarrollo con una instalación mínima (`pip install -U mlx-lm`).
- Generación de texto en aplicaciones de escritorio con requisitos de privacidad: al ejecutarse en local, evita el envío de datos a terceros, útil en entornos con restricciones de confidencialidad.
- Evaluación comparativa de cuantizaciones: el autor publica tablas de divergencia KL y acuerdo Top-1 frente al modelo BF16, lo que permite a investigadores medir el impacto de la cuantización de 6 bits en sus propias tareas.
- Despliegue en entornos con memoria limitada: con 2,58 GB de pesos en formato MLX, el modelo cabe en equipos Apple Silicon de gama media y alta, y el autor ofrece variantes de 4 y 3 bits para configuraciones más restrictivas.

## Benchmarks y rendimiento
La model card del autor de la cuantización publica métricas de fidelidad frente al modelo BF16 de referencia, medidas sobre WikiText-2 (80 fragmentos), chat sintético (35 fragmentos) y prosa reservada (39 fragmentos) a 512 tokens:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,38 GB | 0,00296 | 0,00297 | 0,00296 | 0,00296 | 97,42% |
| Xylolabs MLX 6-bit (esta) | 2,58 GB | 0,00645 | 0,00659 | 0,00651 | 0,00652 | 95,89% |
| Xylolabs MLX 4-bit | 1,99 GB | 0,04280 | 0,05182 | 0,04911 | 0,04791 | 88,79% |
| Xylolabs MLX 3-bit | 1,59 GB | 0,20069 | 0,22717 | 0,20392 | 0,21059 | 77,03% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM/memoria estimada para inferencia: los pesos de esta cuantización ocupan 2,58 GB; con el KV-cache y overhead de ejecución, se recomienda al menos 4 GB de memoria unificada para contexto corto y más para contexto de 32K tokens.
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (series M1, M2, M3, M4); no se recomienda para GPU NVIDIA directamente (las métricas de fidelidad del autor se midieron en una NVIDIA H200, pero el despliegue de la cuantización MLX es para Apple Silicon).
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada de 8 GB o superior; no se documenta compatibilidad con GPU de consumo NVIDIA para este formato concreto.
- Opciones de despliegue: `mlx-lm` (recomendada por el autor), con el comando `mlx_lm.generate --model Xylolabs/kanana-2-3b-instruct-MLX-6bit --prompt "Hello"`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/kanana-2-3b-instruct-MLX-6bit (esta) | 3B | 32.768 | MLX 6-bit, safetensors | Kanana Open License | Hugging Face |
| Xylolabs/kanana-2-3b-instruct-MLX-8bit | 3B | 32.768 | MLX 8-bit, 3,38 GB | Kanana Open License | Hugging Face |
| Xylolabs/kanana-2-3b-instruct-MLX-4bit | 3B | 32.768 | MLX 4-bit, 1,99 GB | Kanana Open License | Hugging Face |
| kakaocorp/kanana-2-3b-instruct (base BF16) | 3B | 32.768 | BF16 original | Kanana Open License | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias
- La cuantización de 6 bits introduce una divergencia de distribución medible frente al modelo BF16 (KL medio de 0,00652 y Top-1 del 95,89% sobre los conjuntos evaluados); en tareas sensibles a errores podría degradar la calidad.
- La model card del modelo base no lista idiomas oficiales; aunque se menciona una mejora de tokenización en coreano, el comportamiento multilingüe no está documentado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de pensamiento, por lo que no es adecuado para pipelines que requieran esas capacidades sin verificación previa.
- La licencia Kanana Open License impone el cumplimiento de las leyes aplicables y de las directrices de IA responsable de Kakao, que se extienden a cualquiera que reciba los archivos; es necesario revisar los términos antes de un uso comercial.
- Riesgo de alucinación no cuantificado en la información disponible.
- El despliegue está orientado a Apple Silicon mediante MLX; no hay documentación de soporte en otras plataformas para esta cuantización.
- El alcance del recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La cuantización de 3 bits, aunque publicada, está destinada a entornos con memoria limitada según el autor, con una degradación significativa (Top-1 del 77,03%).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-6bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/kanana-2-3b-instruct-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Cuantización MLX 8-bit: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-8bit
- Cuantización MLX 4-bit: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-4bit
- Cuantización MLX 3-bit: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-3bit
- Tabla de benchmarks completa: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-6bit/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-6bit/blob/main/accuracy-by-size.csv
- Blog de Kakao sobre Kanana-2 SLM: https://tech.kakao.com/posts/826
- Colección Kanana-2 SLM en Hugging Face: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Directrices de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
