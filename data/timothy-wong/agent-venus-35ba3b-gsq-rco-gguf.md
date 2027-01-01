# Timothy-Wong/Agent-Venus-35BA3B-GSQ-RCO-GGUF

## Resumen

Agent-Venus-35BA3B-GSQ-RCO-GGUF es una cuantización independiente en formato GGUF del modelo Agent Venus 35BA3B de inclusionAI, publicada por el usuario Timothy-Wong. Se trata de un tier IQ3_XXS mixto de precisión (3,24999114 bits por peso contados sobre 34.529.047.680 pesos), generado con una combinación de reconstrucción de pesos GSQ y búsqueda de asignación de formatos por RCO. El resultado son 911 tensores verificados distribuidos en un fichero principal de 15,54 GB, más una tabla n-gram BF16 separada (40,96 GB) y un proyector de visión BF16 (0,90 GB).

El modelo base es un Mixture-of-Experts multimodal con capacidades de tool use y un bloque MTP para decodificación especulativa. La relevancia de esta publicación es doble: por un lado, permite ejecutar un modelo de 35B de parámetros totales y 3B activos en hardware muy limitado gracias a la cuantización agresiva; por otro, documenta de forma inusualmente detallada la metodología de cuantización, los criterios de evaluación (KL sobre top-64 frente al profesor BF16) y las limitaciones del proceso.

Conviene destacar que, en la fecha de esta ficha, los binarios del modelo están en proceso de transferencia y la model card indica que los ficheros de metodología y evaluación ya están disponibles. Asimismo, el autor señala que el release no cuenta con el respaldo de ISTA-DASLab, cuyos trabajos se usan únicamente como referencia de convención de tiers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (arquitectura qwen4exp en llama.cpp), multimodal con proyector de visión y bloque MTP |
| Parametros totales | 34.529.047.680 pesos (35BA3B) |
| Parametros activos | 3B (según la nomenclatura del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF mixto, tier IQ3_XXS de 3,24999114 bpw contados; formatos GGML individuales variables por tensor |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tabla n-gram BF16 separada y proyector de visión BF16 separado |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un Transformer Mixture-of-Experts de 35B de parámetros totales con 3B activos, etiquetado en el runtime llama.cpp como `qwen4exp`. Incorpora un bloque de Multi-Token Prediction (MTP) fijado y un módulo de visión separado que se carga mediante el proyector `mmproj`. El modelo soporta tool use y decodificación especulativa con borradores MTP. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni métodos de alineación como RLHF o DPO del modelo base en la información proporcionada.

El proceso de cuantización de este release combina dos técnicas. Primero, GSQ (Weight Reconstruction Quantization) en diez pasos: se construyen candidatos GGML nativos desde los pesos BF16 originales y se reajustan las escalas de bloque representables sobre las activaciones del profesor BF16, evaluando los pares gate/up de los expertos sobre el producto SwiGLU. Segundo, RCO (Rate-Constrained Optimization): partiendo del mapa de formatos publicado por ISTA para el tier IQ3_XXS, se ejecutan 256 iteraciones contra la KL del profesor de Venus, con una fila de agente de 1.024 tokens por iteración, tomando 161 decisiones sobre 201 tensores buscables y modificando 35 decisiones que afectan a 47 tensores. Los episodios de calibración son tareas mock guionizadas basadas en ocho estilos de benchmarks de agentes; el holdout de 32 filas usa fixtures separados. El autor indica además que una metodología revisada (ajuste conjunto de códigos y escalas contra salidas de expertos enrutados) está en evaluación, pero no ha producido un GGUF cualificado: el objetivo de 0,15 nats de KL a 3,25 bpw sigue sin alcanzarse.

## Capacidades

- Generación de texto con ventana de contexto no especificada en la información disponible.
- Visión: preguntas sobre imágenes mediante el proyector `mmproj-Agent-Venus-35BA3B-BF16.gguf` cargado con `--mmproj`. Se verificó con una pregunta sintética sobre una imagen en color.
- Tool use / function calling, según las etiquetas del modelo y el entrenamiento de calibración con episodios de agente.
- Razonamiento multi-paso orientado a agentes, evaluado con tareas guionizadas de estilo benchmark de agentes.
- Decodificación especulativa con MTP (`--spec-type draft-mtp`); en pruebas cortas aceptó 19 de 31 tokens borrador en dos prompts.
- Tabla n-gram BF16 separada para PLE (`--ple`), fuera de los pesos cuantizados.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no confirmado en la información proporcionada.

## Casos de uso

- Agentes locales con tool calling en estaciones de trabajo: la cuantización de 15,54 GB permite ejecutar un MoE de 35B con 3B activos en una GPU de consumo, manteniendo las capacidades de uso de herramientas del modelo base.
- Asistente de visión en local: cargando el proyector `mmproj` de 0,90 GB junto al fichero principal se obtiene un asistente multimodal de 16,4 GB totales, adecuado para preguntas sobre imágenes en entornos sin acceso a API.
- Investigación sobre cuantización: el release incluye `tensor-allocation.txt`, `evaluation.json` y una descripción completa de la metodología GSQ-RCO, lo que lo convierte en referencia reproducible para estudiar cuantización mixta de MoE a 3,25 bpw.
- Servidores ligeros con llama-server: la pareja `llama-server -m ... --ple ...` ofrece un endpoint HTTP con decodificación especulativa MTP, apropiado para prototipos de agentes con latencia baja.
- Despliegue en máquinas con VRAM limitada: los 15,54 GB del fichero principal caben en GPUs de 24 GB (RTX 3090/4090) con margen, o incluso en GPUs de 16 GB mediante offload del KV cache o memoria unificada.
- Generación de código asistida en pipelines internos: el soporte de tool use y el formato llama.cpp facilitan la integración en herramientas de desarrollo sin exponer datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica una métrica propia de fidelidad de cuantización: KL (nats) frente al profesor BF16 de Venus, medida sobre los top-64 tokens del profesor más un bucket para el resto, con 32 filas de holdout y 1.023 predicciones por fila.

| Candidato Venus en el mismo holdout | KL (nats) |
|---|---:|
| Asignación de formatos publicada por ISTA, aplicada al banco de candidatos de Venus | 0,90170 |
| Export RCO final de Venus, tier IQ3_XXS | 0,78522 |

El modelo publicado reduce la KL un 12,9% y mejora 30 de las 32 filas. El autor advierte que esta métrica no es KL de vocabulario completo y no mide éxito en tareas de los benchmarks oficiales de Venus o Qwen4. Los smoke tests nativos pasaron generación de texto y una pregunta sintética sobre imagen; MTP aceptó 19 de 31 tokens borrador en dos prompts cortos y una continuación greedy difirió con MTP activado. No se midió la concordancia top-1 en todo el holdout.

## Requisitos de hardware

- Fichero principal: 15,54 GB en disco. Dado que los pesos cuantizados ocupan aproximadamente 14 GB, se recomienda una GPU con al menos 16 GB de VRAM; con contexto amplio, 24 GB es el objetivo cómodo.
- Tabla n-gram PLE separada: 40,96 GB en disco con `--ple`. No está claro cuánta de esa tabla debe residir en VRAM; en CPU funciona según el autor, que indica que la evaluación se hizo con el runtime CPU nativo.
- Proyector de visión: 0,90 GB adicionales con `--mmproj`.
- GPUs recomendadas: RTX 3090/4090 (24 GB) o RTX 4080/5080 (16 GB) para inferencia de texto; A100/H100 si se quiere contexto largo o throughput elevado. En GPUs de 16 GB puede requerirse offload parcial de capas.
- Opciones de despliegue: llama.cpp y llama-server, con los flags `--ple`, `--mmproj` y `--spec-type draft-mtp`; es necesario un runtime compatible con la arquitectura `qwen4exp` y las tablas PLE divididas. No se mencionan soporte en vLLM, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles. La decodificación especulativa con MTP está soportada y podría mejorar el throughput, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este release (Agent Venus 35BA3B GSQ-RCO IQ3_XXS) | 35B totales / 3B activos | No disponible | KL 0,78522 nats sobre el holdout propio a 3,25 bpw | Apache 2.0 | Binarios en transferencia en la fecha de la ficha |
| Agent Venus 35BA3B (base BF16) | 35B totales / 3B activos | No disponible | Profesor de referencia, sin números publicados en la información disponible | No indicada en la información disponible | Disponible en inclusionAI |
| ISTA-DASLab Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | No disponible | Referencia en convención de tiers; KL 0,90170 nats aplicada al banco de Venus | No indicada en la información disponible | Disponible en ISTA-DASLab |

No se dispone de suficientes datos sobre parámetros de contexto, benchmarks de tarea ni licencias de los modelos comparables para una comparativa más completa.

## Limitaciones y advertencias

- Estado del release: los binarios del modelo están en proceso de transferencia según la model card; los ficheros de metodología y evaluación están disponibles, pero el GGUF principal podría no ser descargable en el momento de la consulta.
- No respaldo de ISTA-DASLab: el nombre de tier sigue la convención de ISTA, pero el release no es un checkpoint de ISTA ni cuenta con su aval.
- Métrica limitada: la KL publicada se calcula sobre los top-64 tokens del profesor, no sobre el vocabulario completo, y no mide éxito en tareas. El autor reconoce que el objetivo de 0,15 nats sigue sin cumplirse.
- Riesgo de alucinación y degradación: una cuantización a 3,25 bpw puede introducir errores que no se detectan en una métrica de KL parcial; no hay evaluación de concordancia top-1 completa.
- MTP no determinista: en pruebas cortas, una continuación greedy difirió con MTP activado.
- Requisitos de runtime: hace falta una build de llama.cpp compatible con `qwen4exp` y tablas PLE divididas; el flag `--ple` y el fichero n-gram de 40,96 GB son obligatorios en el ejemplo publicado.
- Idiomas y sesgos: no hay información sobre idiomas soportados, sesgos conocidos ni evaluaciones de seguridad.
- Licencia: Apache 2.0 según las etiquetas, pero la model card no detalla restricciones adicionales del modelo base; conviene verificar la licencia del modelo original antes de uso comercial.
- Calibración sintética: los episodios de calibración son tareas mock guionizadas, no datos reales de usuario.

## Enlaces

- Hugging Face: https://huggingface.co/Timothy-Wong/Agent-Venus-35BA3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Revisión BF16 de origen: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/tree/f9604f120965577fa23fd3197cc1bd4ceaa011bd
- Release de referencia ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Convención de tiers ISTA (README): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/blob/5b8788d17dd22efd7ba0b78c05ac2d02ce35a121/README.md
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Asignación de tensores: `tensor-allocation.txt` (en el repositorio)
- Resumen de evaluación: `evaluation.json` (en el repositorio)
