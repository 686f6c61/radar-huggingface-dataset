# reaperdoesntknow/Symbiotic-1B

## Resumen

Symbiotic-1B (también presentado en su model card como SymbioticLM-1B) es un modelo de lenguaje de 596.049.920 parámetros publicado por el usuario reaperdoesntknow dentro del portfolio de Convergent Intelligence LLC: Research Division. Se construye como un ajuste fino del modelo Qwen/Qwen3-0.6B al que se añaden módulos simbólicos propios (ThoughtDynamicsLNN, CrystallineProcessor, LiquidThoughtProcessor, HelicalDNAProcessor) y una memoria episódica persistente de 2048 vectores simbólicos, con el objetivo declarado de ofrecer razonamiento simbólico en entornos con recursos limitados, incluida inferencia en CPU.

El modelo resuelve el problema del razonamiento estructurado con restricciones de memoria: en lugar de escalar parámetros, incorpora un pipeline simbólico y recuperación contextual de memoria que el autor describe como "motor cognitivo" completo. El repositorio incluye pesos en safetensors y PyTorch, tokenizador con tokens simbólicos especiales (etiquetas THM, LEM y D_IF) y un fichero `memory.pt` con los vectores de memoria serializados.

Es relevante ahora por su tamaño reducido (compatible con GPU de consumo e incluso CPU), su licencia permisiva AFL-3.0 y su enfoque híbrido simbólico-transformer, poco común en modelos de menos de 1B parámetros. No obstante, la documentación técnica disponible es escasa y no incluye benchmarks verificables, por lo que debe evaluarse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida simbólico-transformer (backbone Qwen3 rotary transformer + módulos simbólicos) |
| Parámetros totales | 596.049.920 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (solo se publican pesos en safetensors y PyTorch) |
| Idiomas soportados | Inglés (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors, PyTorch (`model.bin`), más `memory.pt` |

## Arquitectura y entrenamiento

La model card describe una arquitectura "Hybrid Symbolic–Transformer" que combina el backbone rotary transformer de Qwen con un pipeline de procesamiento simbólico. Los módulos simbólicos declarados son ThoughtDynamicsLNN, CrystallineProcessor (descrito como DNAConv GNN), LiquidThoughtProcessor y HelicalDNAProcessor, con una dimensión simbólica de 1024. Además, el modelo incorpora una memoria de 2048 vectores simbólicos con recuperación entrópica y contextual, y un modo "Dream" de simulación simbólica mediante ThoughtGenerator.

El entrenamiento parte de Qwen/Qwen3-0.6B y utiliza el dataset `0xZee/dataset-CoT-Advanced-Calculus-268`, orientado a cadenas de pensamiento de cálculo avanzado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO. El marco teórico declarado es "Discrepancy Calculus" (DISC), una aproximación de teoría de la medida que trata las singularidades de entrenamiento (mesetas de pérdida, colapso de modo, olvido catastrófico) como señales estructurales; se citan los conceptos de operador de discrepancia, conjuntos de salto y "ghost imprinting". No hay detalles verificables sobre hiperparámetros, duración del ajuste ni metodología de evaluación.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento simbólico y matemático, orientado a cálculo avanzado según el dataset de ajuste.
- Memoria episódica persistente de 2048 vectores simbólicos con recuperación contextual.
- Generación de explicaciones basadas en grafos (según usos previstos declarados).
- Planificación procedural y modelado matemático.
- Generación de código a pequeña escala.
- Tokens especiales simbólicos (etiquetas THM, LEM y D_IF) para marcar teoremas, lemas y definiciones.
- Modo "Dream" de simulación simbólica con ThoughtGenerator.
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión ni audio.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Inferencia en CPU para prototipos de razonamiento simbólico: el modelo está diseñado explícitamente para entornos con memoria limitada, por lo que puede ejecutarse en portátiles o servidores sin GPU para experimentos de lógica y matemáticas.
- Agentes educativos con memoria: la memoria episódica de 2048 vectores permite mantener contexto de ejercicios previos del estudiante y recuperar explicaciones relevantes en tutoría de cálculo.
- Generación de explicaciones basadas en grafos: los módulos CrystallineProcessor (DNAConv GNN) y HelicalDNAProcessor están orientados a producir explicaciones estructuradas paso a paso para problemas matemáticos.
- Planificación procedural en asistentes ligeros: adecuado para descomponer tareas en pasos cuando no se requiere fluidez lingüística alta y sí bajo consumo de recursos.
- Modelado matemático de cálculo avanzado: el ajuste sobre cadenas de pensamiento de cálculo permite resolver y justificar problemas de derivadas, integrales y límites con trazas simbólicas.
- Generación de código de pequeño tamaño: puede asistir en snippets cortos en pipelines de validación o scripts de análisis, aunque sin garantías de calidad comparable a modelos de código dedicados.
- Investigación en arquitecturas híbridas: útil como banco de pruebas para estudiar la fusión de módulos simbólicos con transformers pequeños y el marco Discrepancy Calculus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas, y tampoco se han encontrado evaluaciones independientes en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,2 GB solo para pesos (596M parámetros × 2 bytes), más overhead de activaciones y memoria simbólica (2048 vectores de dimensión 1024).
- VRAM estimada en cuantización de 8 bits: en torno a 0,6-0,7 GB solo para pesos; en 4 bits, unos 0,3-0,4 GB (estimaciones teóricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, T4); también cabe en GPUs de datacenter como A100 o H100 aunque está sobredimensionada para ellas.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer actuales, e incluso en CPU según declara el autor.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints compatibles según los tags del Hub. No se declaran versiones GGUF ni soporte explícito de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Symbiotic-1B | 596M | No disponible | AFL-3.0 | Híbrido simbólico-transformer con memoria episódica |
| Qwen/Qwen3-0.6B | ~600M | No disponible en la información | Apache 2.0 (según modelo base) | Modelo base; sin módulos simbólicos ni memoria persistente |
| Symbiotic-8B | No disponible | No disponible | No disponible | Variante mayor del mismo portfolio, 4 descargas |
| Symiotic-14B | No disponible | No disponible | No disponible | Variante mayor del mismo portfolio, 3 descargas |

La comparación con alternativas de la misma categoría (modelos de ~600M para razonamiento simbólico) no está disponible en la información proporcionada. Frente a su modelo base Qwen3-0.6B, Symbiotic-1B añade módulos simbólicos y memoria, pero no publica métricas que cuantifiquen la mejora.

## Limitaciones y advertencias

- Menor fluidez en lenguaje libre que variantes mayores, según admite el propio autor.
- La precisión simbólica depende de la curación de la memoria; sin memoria bien poblada el rendimiento puede degradarse.
- El modo "Dream" requiere calentamiento o sembrado simbólico para consultas complejas.
- Riesgo de alucinación no evaluado: no hay benchmarks ni estudios de fiabilidad publicados.
- Solo inglés declarado; no hay soporte multilingüe verificado.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con conversaciones largas.
- Licencia AFL-3.0: permisiva pero con obligaciones de atribución y cláusulas específicas; conviene revisar su compatibilidad antes de uso comercial en producción.
- Documentación técnica incompleta: faltan detalles de entrenamiento, hiperparámetros y evaluación; el marco Discrepancy Calculus no cuenta con validación independiente en la información disponible.
- El repositorio ocupa 3,5 GB para un modelo de 596M parámetros, lo que sugiere artefactos adicionales (memoria, pesos duplicados en `model.bin` y safetensors) que deben tenerse en cuenta al desplegar.
- El modelo se presenta como "1B" en el nombre pero tiene 596M parámetros reales; no confundir el etiquetado con el tamaño efectivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de ajuste: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Discrepancy Calculus: Foundations and Core Theory (DOI: 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI: 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI: 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Symbiotic-8B: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Symiotic-14B: https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Symbiotic-Beta: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Portfolio del autor: https://huggingface.co/reaperdoesntknow
