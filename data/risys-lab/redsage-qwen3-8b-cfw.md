# RISys-Lab/RedSage-Qwen3-8B-CFW

## Resumen

RedSage-Qwen3-8B-CFW es un modelo de lenguaje de 8.190 millones de parametros desarrollado por RISys-Lab, resultado de aplicar entrenamiento continuado (Continued Pre-Training, CPT) sobre Qwen/Qwen3-8B-Base para especializarlo en el dominio de la ciberseguridad. Se trata de la primera etapa de la pipeline RedSage, un proyecto de LLM generalista de ciberseguridad presentado en ICLR 2026.

El modelo se entrena sobre CyberFineWeb, un corpus de aproximadamente 11,7 mil millones de tokens extraido de FineWeb (2013-2024) mediante un clasificador ModernBERT-base entrenado para identificar contenido de ciberseguridad. Para mitigar el olvido catastrofico se aplica una estrategia de replay con un 30 % de muestras de FineWeb-Edu.

Es relevante porque demuestra una mejora consistente sobre el modelo base en benchmarks de ciberseguridad (RedSage-Bench: 84,86 frente a 84,24 de media macro; media externa 5-shot: 82,66 frente a 80,81) sin degradar las capacidades generales. Al ser un checkpoint base sin SFT ni DPO, esta pensado como punto de partida para fine-tuning posterior, no como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior via herramientas estandar) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo 16,4 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-8B-Base, un transformer decoder-only de 8,19 mil millones de parametros. El entrenamiento continuado se realizo con Axolotl sobre aproximadamente 11,7 mil millones de tokens de CyberFineWeb (subconjunto mas reciente de un corpus filtrado de ~125 millones de documentos y ~89,8 mil millones de tokens). El filtrado se hizo con un clasificador ModernBERT-base entrenado sobre el Cybersecurity Topic Classification dataset para detectar contenido de ciberseguridad en Common Crawl.

La estrategia antiolvido combina los datos de dominio con un 30 % de replay de FineWeb-Edu. Hiperparametros: learning rate 2,5e-6 constante con warmup lineal, optimizador AdamW y 1 epoca. No se aplica SFT ni DPO en esta variante; el pipeline completo de RedSage continua con Targeted Pre-Training (RedSage-Qwen3-8B-Base), SFT (RedSage-Qwen3-8B-Ins) y DPO (RedSage-Qwen3-8B-DPO).

## Capacidades

- Generacion de texto y completion en dominio de ciberseguridad (conceptos, frameworks, herramientas CLI, Kali Linux).
- Conocimiento de frameworks y taxonomias de seguridad, y de tecnicas ofensivas y defensivas.
- Razonamiento general preservado gracias al replay de FineWeb-Edu.
- No es un modelo de chat: al ser un base model sin SFT ni DPO, no soporta de forma fiable instrucciones conversacionales ni etiquetas think.
- Soporte de tool calling / function calling: no disponible (no entrenado para ello en esta etapa).
- Capacidades de agente y razonamiento multi-paso: no disponibles en este checkpoint base.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Fine-tuning para tareas de ciberseguridad: punto de partida para SFT/DPO en clasificacion de incidentes, generacion de informes CTI o analisis de vulnerabilidades, aprovechando que ya ha absorbido ~11,7B tokens de dominio.
- Completion de texto tecnico de seguridad: generar descripciones de reglas, explicaciones de CVE o documentacion de configuracion de firewalls/IDS, tarea para la que el modelo esta explicitamente disenado como base model.
- Investigacion en adaptacion de dominio: banco de pruebas para estudiar dinamicas de CPT, olvido catastrofico y ratios de replay (30 % FineWeb-Edu en este caso).
- Generacion de preguntas y material de evaluacion: producir items tipo MCQ sobre frameworks y herramientas de seguridad para construir benchmarks internos.
- Preentrenamiento de clasificadores o embeddings de seguridad: usar las representaciones del modelo como backbone para tareas downstream de deteccion y etiquetado.
- Asistencia en analisis de comandos CLI y Kali: el modelo muestra mejoras especificas en las categorias Tools (CLI) y Tools (Kali) de RedSage-Bench (85,30 y 79,32 frente a 85,08 y 78,86 del base).
- Base para sistemas RAG de documentacion de seguridad: combinado con recuperacion, puede completar respuestas tecnicas sobre configuracion y procedimientos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (0-shot en RedSage-Bench, 5-shot en benchmarks externos):

| Benchmark | Qwen3-8B-Base | RedSage-8B-CFW |
|---|---|---|
| RedSage-Bench Macro Average | 84,24 | 84,86 |
| RedSage-Bench Knowledge (Gen) | 83,08 | 83,62 |
| RedSage-Bench Knowledge (Frameworks) | 81,94 | 83,30 |
| RedSage-Bench Skill (Offensive) | 88,23 | 88,81 |
| RedSage-Bench Tools (CLI) | 85,08 | 85,30 |
| RedSage-Bench Tools (Kali) | 78,86 | 79,32 |
| Media externa (5-shot) | 80,81 | 82,66 |
| CTI-Bench (MCQ) | 68,80 | 68,40 |
| CTI-Bench (RCM) | 63,50 | 67,60 |
| CyberMetric (500) | 92,00 | 93,80 |
| MMLU (Security) | 83,00 | 86,00 |
| SecBench (En) | 82,84 | 83,62 |
| SecEva (MCQ) | 75,60 | 76,10 |
| SECURE (CWET) | 92,70 | 93,33 |
| SECURE (KCV) | 75,05 | 81,34 |
| SECURE (MEAT) | 93,81 | 93,72 |

Las mejoras mas notables se dan en CTI-Bench RCM (+4,10), SECURE KCV (+6,29), MMLU Security (+3,00) y CyberMetric 500 (+1,80). Hay ligeros retrocesos en CTI-Bench MCQ (-0,40) y SECURE MEAT (-0,09).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: ~16,4 GB de pesos, por lo que se recomienda GPU con 24 GB o mas (RTX 4090, A10G, L4 con cuantizacion).
- En cuantizacion de 8 bits: ~8-9 GB de VRAM, viable en RTX 3090/4090.
- En cuantizacion de 4 bits (GPTQ/AWQ/GGUF Q4): ~5-6 GB, viable en GPUs consumer de 8 GB (RTX 3070, RTX 4060 Ti).
- GPU recomendadas para produccion: A100 40/80 GB, H100, L40S; para investigacion, RTX 4090.
- Opciones de despliegue: transformers con `device_map="auto"` (uso mostrado en la model card), vLLM, TGI (tag `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama mediante conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedSage-Qwen3-8B-CFW | 8,19B | no disponible | Ciberseguridad (CPT, base) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B-Base | 8,19B | no disponible | Generalista (base) | Apache-2.0 | Hugging Face |
| RedSage-Qwen3-8B-DPO | 8,19B | no disponible | Ciberseguridad (chat alineado) | Apache-2.0 | Hugging Face |
| RedSage-Qwen3-8B-Ins | 8,19B | no disponible | Ciberseguridad (SFT) | Apache-2.0 | Hugging Face |

Frente a Qwen3-8B-Base, RedSage-CFW mejora la media externa de ciberseguridad en +1,85 puntos manteniendo el mismo tamano y licencia. Frente a las variantes Ins y DPO de la misma familia, CFW es un checkpoint intermedio pensado para fine-tuning, no para uso conversacional directo.

## Limitaciones y advertencias

- Es un base model sin SFT ni DPO: no responde de forma fiable a instrucciones ni mantiene formato conversacional; para chat debe usarse RedSage-Qwen3-8B-DPO.
- Riesgo de alucinacion en contenido tecnico de seguridad: como todo LLM, puede inventar CVE, comandos o referencias; requiere verificacion en contextos de produccion.
- Sesgos y calidad de datos: el corpus proviene de Common Crawl filtrado con un clasificador; puede heredar sesgos de la web y ruido residual del filtrado.
- Idioma: solo ingles segun la model card; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; conviene verificar la configuracion del modelo base Qwen3-8B-Base antes de disenar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribucion y las condiciones del modelo base Qwen3.
- Caveat de seguridad: un modelo especializado en ciberseguridad puede generar contenido ofensivo (la propia model card reporta resultados en Skill Offensive); debe desplegarse con controles de uso y politicas de contenido.
- No esta entrenado para tool calling ni para agentes multi-paso en esta etapa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-CFW
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante SFT: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Ins
- Variante DPO: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-DPO
- Variante Targeted Pre-Training: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Base
- Paper (OpenReview): https://openreview.net/forum?id=W4FAenIrQ2
- Paper (arXiv): https://arxiv.org/abs/2601.22159
- Repositorio GitHub: https://github.com/RISys-Lab/RedSage
- Framework de entrenamiento: https://github.com/axolotl-ai-cloud/axolotl
