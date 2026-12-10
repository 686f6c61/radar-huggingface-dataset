# reaperdoesntknow/Qemma-sft

## Resumen

Qemma-sft es un modelo experimental de generacion de texto creado por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division) que fusiona a nivel de pesos dos modelos existentes: el cuerpo y MLP de Gemma-3 (1B) de Google y el mecanismo de atencion de Qwen3-0.6B de Alibaba. No se trata de un modelo entrenado desde cero ni de una simple adaptacion mediante LoRA o adaptadores, sino de una fusion estructural en la que las cabezas de atencion de Qwen se reagrupan y proyectan para encajar en el tamano oculto de Gemma (1152 dimensiones, 4 cabezas de 256 dimensiones). Posteriormente el modelo se somete a un ajuste supervisado (SFT) para razonamiento paso a paso.

El modelo parte de una base de aproximadamente 1B parametros (hereda la arquitectura de Gemma-3 1B: 26 capas, hidden 1152, MLP 6912) y utiliza el tokenizador y la plantilla de chat de Gemma-3. El entrenamiento combina datos Alpaca, el dataset OpenO1-SFT y un conjunto de razonamiento STEM (Jackrong/gpt-oss-120b-reasoning-STEM-5K), con un total de pasos relativamente bajo (en torno a 1.152 pasos repartidos en warm-start, preentrenamiento adicional y SFT).

Su relevancia es fundamentalmente de investigacion: demuestra una tecnica de fusion heterogenea entre dos familias de modelos con tokenizadores y geometrias distintas, y se publica bajo la licencia Open Software License 3.0 (OSL-3.0). No obstante, el modelo es muy pequeno, esta solo en ingles, no dispone de benchmarks publicados y su model card incluye un marco teorico propio (Discrepancy Calculus) sin validacion externa, por lo que debe tratarse como un artefacto de experimentacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: cuerpo/MLP de Gemma-3 (26 capas, hidden 1152, MLP 6912) con atencion estilo Qwen3 reagrupada a 4 cabezas de 256 dimensiones |
| Parametros totales | Aproximadamente 1B (heredados de la base Gemma-3 1B; no se especifica cifra exacta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | Ingles (en) |
| Licencia | OSL-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors (via transformers); tamano del repo 28,1 GB |
| Tokenizador | Gemma-3 (con chat_template.jinja) |
| Framework de entrenamiento | TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0, Datasets 4.4.1, Tokenizers 0.22.1 |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido a nivel de pesos. Se toma el backbone de Gemma-3 1B (26 capas, hidden size 1152, MLP de 6912) y se sustituye su mecanismo de atencion por uno de estilo Qwen3, reagrupado para encajar en la configuracion de 4 cabezas de 256 dimensiones de Gemma. Las proyecciones se alinean al tamano oculto de Gemma. El tokenizador y la plantilla de chat son los de Gemma-3, lo que implica que el modelo espera el formato de conversacion de Gemma. Esta fusion heterogenea (distintas familias, distintos tokenizadores) es el aspecto tecnicamente mas singular del modelo.

El entrenamiento se realizo en cuatro fases con TRL: aproximadamente 512 pasos de warm-start con datos estilo Alpaca; 256 pasos de preentrenamiento adicional sobre O1-OPEN/OpenO1-SFT; 128 pasos de SFT con Jackrong/gpt-oss-120b-reasoning-STEM-5K (razonamiento STEM); y 256 pasos de SFT con OpenO1-SFT. No se documentan el numero total de tokens, la composicion exacta del dataset, ni si hubo RLHF o DPO. La model card menciona el marco "Discrepancy Calculus" (operador de discrepancia, jump sets, ghost imprinting) como justificacion teorica, pero no aporta metricas que lo respalden.

## Capacidades

- Generacion de texto e instrucciones en ingles (instruction following).
- Razonamiento paso a paso (stepwise reasoning) tras el SFT, orientado a problemas de tipo STEM.
- Analisis y ayuda general, segun la seccion de uso previsto de la model card.
- Base para ajuste adicional (SFT o RLHF) por parte de investigadores.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso autonomo: no documentado.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (modo thinking, vision, audio): no documentadas; el modelo es solo texto.
- Capacidad de contexto largo: no documentada.

## Casos de uso

- Investigacion sobre fusion de modelos: el caso mas solido es estudiar como se comporta una fusion a nivel de pesos entre Gemma y Qwen, comparando la calidad frente a cada base por separado en tareas controladas.
- Experimentos de destilacion y SFT: sirve como punto de partida para que investigadores apliquen sus propios datasets de instrucciones y midan el efecto del ajuste sobre una arquitectura hibrida.
- Generacion de texto en ingles para prototipos: util en demos y pruebas de concepto donde se necesita un modelo pequeno (~1B) que quepa en una sola GPU y responda a instrucciones simples.
- Razonamiento STEM de juguete: el SFT con el dataset de razonamiento STEM permite probar respuestas paso a paso en problemas matematicos o cientificos sencillos, siempre con verificacion humana.
- Evaluacion de tecnicas de alineacion de proyecciones: permite a ingenieros estudiar como se alinean dimensiones ocultas y cabezas de atencion entre dos familias de modelos distintas.
- Base para comparativas academicas: util como linea base en papers que comparen estrategias de model merging (weight averaging, frankenmerging, adaptadores) frente a fusiones estructurales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ningun otro conjunto de evaluacion, ni comparaciones cuantitativas con los modelos base (Gemma-3 1B, Qwen3-0.6B).

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, un modelo de ~1B parametros requiere aproximadamente 2 GB para los pesos, mas overhead de activaciones y cache KV; en la practica, entre 3 y 5 GB segun longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). El modelo es lo bastante pequeno para ejecutarse en GPUs de consumo.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 8 GB o mas; tambien puede ejecutarse en CPU (el entrenamiento se realizo en PyTorch 2.8.0+cpu, lo que sugiere viabilidad en CPU para inferencia lenta).
- Opciones de despliegue: transformers (AutoModelForCausalLM), text-generation-inference (el tag endpoints_compatible lo indica), y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no publicados). vLLM es probablemente compatible al ser una arquitectura transformers, aunque no esta verificado.
- Latencia y throughput: no disponibles. Al ser un modelo de ~1B, se espera throughput alto en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qemma-sft | ~1B | no disponible | en | OSL-3.0 | Hugging Face (2.169 descargas) |
| Gemma-3 1B (base) | ~1B | no disponible en esta ficha | multilingue | Gemma Terms of Use | Hugging Face (oficial Google) |
| Qwen3-0.6B (base) | 0,6B | no disponible en esta ficha | multilingue | Apache 2.0 | Hugging Face (oficial Alibaba) |
| Qwen3-1.7B (referencia de la misma familia) | 1,7B | no disponible en esta ficha | multilingue | Apache 2.0 | Hugging Face (oficial Alibaba) |

No se dispone de datos de rendimiento comparativo (benchmarks) para Qemma-sft, por lo que la comparativa se limita a parametros, licencia e idioma. Frente a sus dos modelos base, Qemma-sft ofrece una licencia OSL-3.0 (copyleft) en lugar de las licencias permisivas de Qwen (Apache 2.0) o los terminos de Gemma, lo que puede ser un factor decisivo para uso comercial.

## Limitaciones y advertencias

- Riesgo de alucinacion: la propia model card advierte de que el modelo puede alucinar; no debe usarse para decisiones criticas de seguridad, medicas, legales o financieras.
- Solo ingles: el modelo esta entrenado y evaluado unicamente en ingles, sin capacidades multilingues documentadas.
- Sin benchmarks: no hay evidencia cuantitativa de calidad; no se puede afirmar que supere a sus modelos base en ninguna tarea.
- Licencia OSL-3.0: es una licencia copyleft que puede imponer obligaciones de distribucion del codigo fuente a quien la integre en productos; conviene revisarla antes de uso comercial.
- Marco teorico no validado: la "Discrepancy Calculus" y los conceptos asociados (jump sets, ghost imprinting) son propuestas del autor sin validacion independiente; no deben tomarse como garantia de comportamiento.
- Contexto no especificado: se desconoce la longitud de contexto efectiva, lo que limita su uso en tareas de contexto largo.
- Fusion heterogenea arriesgada: la combinacion de tokenizador de Gemma con atencion de Qwen puede producir comportamientos anomalos no documentados; requiere validacion exhaustiva antes de cualquier uso en produccion.
- Tamano reducido: con ~1B parametros, su capacidad de razonamiento complejo y conocimiento factual es limitada en comparacion con modelos mayores.
- Fecha de actualizacion futura: el repositorio muestra una fecha de actualizacion (2026-12-09) posterior a la de creacion, lo que sugiere posibles cambios no reflejados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-sft
- Modelo base Gemma-3 1B: https://huggingface.co/google/gemma-3-1b-it
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset OpenO1-SFT: https://huggingface.co/datasets/O1-OPEN/OpenO1-SFT
- Dataset Alpaca cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset de razonamiento STEM: https://huggingface.co/datasets/Jackrong/gpt-oss-120b-reasoning-STEM-5K
- Paper Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Paper Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Paper Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Repositorio TRL: https://github.com/huggingface/trl
