# reaperdoesntknow/Symbiotic-1B

## Resumen

Symbiotic-1B es un modelo de lenguaje de 596 millones de parámetros publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC, Research Division) y construido como un fine-tuning del modelo base Qwen/Qwen3-0.6B. Se presenta como una arquitectura híbrida simbólico-transformer que combina el backbone rotatorio de Qwen con módulos simbólicos propios (ThoughtDynamicsLNN, CrystallineProcessor, LiquidThoughtProcessor, HelicalDNAProcessor) y una memoria episódica persistente de 2048 vectores simbólicos.

El modelo está orientado a razonamiento simbólico en entornos con recursos limitados, con énfasis en inferencia en CPU, agentes educativos con memoria y generación de explicaciones basadas en grafos. Su relevancia radica en explorar una vía alternativa al escalado puro de parámetros: añadir estructura simbólica y memoria externa a un transformer pequeño en lugar de aumentar el tamaño del modelo.

El repositorio tiene 2.804 descargas y 5 likes en Hugging Face, con un tamaño de 3,5 GB y licencia AFL-3.0. El autor lo enmarca en el marco teórico Discrepancy Calculus (DISC), una propuesta de análisis del gap entre el comportamiento esperado y el observado durante el entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida simbólico-transformer sobre backbone Qwen3 (rotary transformer) con módulos simbólicos adicionales |
| Parámetros totales | 596.049.920 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo incluye pesos en safetensors y PyTorch; no se documentan variantes GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors, PyTorch (model.bin), memoria simbólica en memory.pt |

## Arquitectura y entrenamiento

La model card describe el modelo como una arquitectura híbrida simbólico-transformer. El backbone es un transformer rotatorio derivado de Qwen3-0.6B, al que se añaden módulos simbólicos con dimensión simbólica de 1024: ThoughtDynamicsLNN, CrystallineProcessor (descrito como DNAConv GNN), LiquidThoughtProcessor y HelicalDNAProcessor. Incorpora además una memoria episódica persistente de 2048 vectores simbólicos con recuperación entrópica y contextual, y un modo "Dream Mode" de simulación simbólica mediante ThoughtGenerator.

El modelo se ha afinado a partir de Qwen/Qwen3-0.6B sobre el dataset 0xZee/dataset-CoT-Advanced-Calculus-268, un conjunto de chain-of-thought de cálculo avanzado. El tokenizador incluye tokens especiales propios como `<THM>`, `<LEM>` y `<D_IF>`, orientados a etiquetar pasos lógicos (teoremas, lemas, definiciones). No se documentan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicó RLHF o DPO. El autor enmarca el desarrollo en el marco Discrepancy Calculus, que trata las singularidades de entrenamiento (mesetas de pérdida, colapso de modos, olvido catastrófico) como señales estructurales en lugar de fallos a suavizar.

## Capacidades

- Generación de texto en inglés con razonamiento simbólico y chain-of-thought.
- Razonamiento matemático orientado a cálculo avanzado, con etiquetado lógico mediante tokens especiales.
- Memoria episódica persistente de 2048 vectores simbólicos con recuperación contextual y entrópica.
- Modo "Dream Mode" para simulación simbólica y generación de pensamientos mediante ThoughtGenerator.
- Generación de explicaciones basadas en grafos (CrystallineProcessor con DNAConv GNN).
- Planificación procedural y modelado matemático.
- Generación de código a pequeña escala (según usos previstos declarados).
- Capacidad conversacional (etiqueta conversational en el Hub).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.

## Casos de uso

- Agentes educativos con memoria: el modelo mantiene 2048 vectores simbólicos de memoria episódica, lo que permite tutorías de cálculo y matemáticas donde el agente recuerda pasos previos del estudiante y recupera contexto por similitud entrópica.
- Inferencia en CPU y dispositivos embebidos: con 596 millones de parámetros y orientación explícita a CPU, es viable en portátiles sin GPU o en hardware de borde para asistentes ligeros.
- Generación de explicaciones paso a paso de demostraciones matemáticas: el tokenizador con tokens `<THM>`, `<LEM>` y `<D_IF>` permite estructurar la salida en teoremas, lemas y definiciones, útil en herramientas de apoyo al estudio de cálculo.
- Planificación procedural en pipelines de automatización: el modelo puede descomponer tareas en pasos y mantener estado mediante la memoria simbólica, adecuado para agentes de bajo coste en entornos con restricciones de memoria.
- Generación de código auxiliar de pequeña escala: para scripts cortos y fragmentos de código en flujos de trabajo donde no se requiere un modelo grande y la latencia en CPU es aceptable.
- Investigación en arquitecturas híbridas simbólico-neuronales: el modelo sirve como banco de pruebas reproducible para estudiar la integración de módulos simbólicos (LNN, GNN) y memoria externa sobre un backbone transformer estándar.
- Prototipado de agentes de investigación con presupuesto de memoria reducido: la combinación de memoria persistente y tamaño compacto permite desplegar agentes exploratorios en entornos con VRAM o RAM limitadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,2 GB solo para pesos (596 M de parámetros), más overhead de activaciones y de la memoria simbólica (2048 vectores de dimensión 1024, del orden de decenas de MB en FP32).
- En cuantización de 8 bits: alrededor de 0,6 GB de pesos; en 4 bits: alrededor de 0,3 GB (estimación teórica, no se documentan cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); en GPU de datacenter (A100, H100) el modelo queda sobradamente dimensionado y el cuello de botella será la latencia, no la memoria.
- Cabe en GPU consumer y también en CPU: el autor lo orienta explícitamente a inferencia en CPU y entornos embebidos.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta en el Hub), endpoints compatibles. No se documentan integraciones con vLLM, llama.cpp ni Ollama, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Symbiotic-1B | 596 M | No disponible | AFL-3.0 | Hugging Face (2.804 descargas) | Fine-tuning de Qwen3-0.6B con módulos simbólicos y memoria persistente |
| Qwen/Qwen3-0.6B | 0,6 B | No disponible en esta ficha | Apache-2.0 (según el modelo base) | Hugging Face, ampliamente distribuido | Modelo base; sin módulos simbólicos ni memoria externa |
| Symbiotic-8B | No disponible | No disponible | No disponible | Hugging Face (4 descargas) | Variante mayor de la misma serie, según la model card |
| Symiotic-14B | No disponible | No disponible | No disponible | Hugging Face (3 descargas) | Variante mayor de la misma serie, según la model card |

La comparación con alternativas de la misma categoría (modelos de menos de 1.000 millones de parámetros para razonamiento) no está disponible con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Menor fluidez en lenguaje libre que las variantes mayores de la serie, según reconoce el propio autor.
- La precisión simbólica depende de la curación de la memoria: sin memoria bien mantenida, el rendimiento en tareas lógicas puede degradarse.
- El modo "Dream Mode" requiere calentamiento o sembrado simbólico para consultas complejas.
- Riesgo de alucinación inherente a un modelo de 596 millones de parámetros afinado sobre un dataset específico de cálculo; no se han publicado evaluaciones de fidelidad.
- Soporte exclusivo de inglés: no hay capacidades multilingües documentadas.
- Licencia AFL-3.0: es una licencia de tipo académico; conviene revisar sus condiciones antes de uso comercial en producción.
- El modelo requiere código y módulos personalizados (memory.pt, tokens especiales, procesadores simbólicos); no es un transformer estándar y puede no funcionar correctamente con pipelines genéricos de transformers sin la configuración adecuada.
- La model card menciona "Qwen-1B" como base, mientras que los metadatos del Hub indican Qwen/Qwen3-0.6B; existe una discrepancia entre la documentación y los metadatos.
- No se documentan datos de entrenamiento (tokens, composición) ni evaluaciones independientes; la reproducibilidad del fine-tuning no está garantizada.
- El marco Discrepancy Calculus que respalda el modelo es una propuesta teórica del autor sin validación externa conocida en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Symbiotic-8B: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Symiotic-14B: https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Symbiotic-Beta: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Discrepancy Calculus: Foundations and Core Theory (DOI: 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI: 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI: 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
