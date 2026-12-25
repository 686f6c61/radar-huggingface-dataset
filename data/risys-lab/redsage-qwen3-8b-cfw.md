# RISys-Lab/RedSage-Qwen3-8B-CFW

## Resumen

RedSage-Qwen3-8B-CFW es un modelo de lenguaje de 8.190.735.360 parámetros desarrollado por RISys-Lab, obtenido mediante preentrenamiento continuado (CPT) sobre Qwen/Qwen3-8B-Base con el corpus CyberFineWeb, un conjunto de datos web de ciberseguridad destilado de FineWeb. El objetivo es adaptar un modelo generalista al dominio de la seguridad informática sin perder capacidades generales de razonamiento.

Se trata de la primera etapa de la pipeline RedSage, que posteriormente encadena preentrenamiento dirigido, ajuste supervisado (SFT) y DPO. Al ser un modelo base, no ha recibido ajuste por instrucciones ni alineación por preferencias: se comporta como un motor de completado de texto. Es relevante ahora porque publica resultados comparativos frente a Qwen3-8B-Base en benchmarks de ciberseguridad (RedSage-Bench, CyberMetric, MMLU-Security, SecBench, SECURE) con una ganancia media de 1,85 puntos en el promedio de benchmarks externos (80,81 → 82,66), manteniendo un tamaño que cabe en GPU de consumo de gama alta.

La licencia Apache 2.0, el formato safetensors compatible con transformers y text-generation-inference, y una ventana de contexto heredada de Qwen3, lo sitúan como pieza intermedia para quien quiera construir un asistente especializado en seguridad partiendo de un checkpoint ya expuesto a vocabulario y textos técnicos del dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (modelo base Qwen/Qwen3-8B-Base); detalles finos de capas, cabezas y dimensiones no disponibles en la informacion proporcionada |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No disponible (no es un modelo MoE, segun el linaje Qwen3-8B) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen/Qwen3-8B-Base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 16,4 GB) |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de 8,19 mil millones de parámetros, inicializada desde Qwen/Qwen3-8B-Base y ajustada por preentrenamiento continuado (Stage 1 de la pipeline RedSage). No se aplicaron SFT ni DPO en este checkpoint, por lo que no dispone de comportamiento instruccional. El entrenamiento se ejecutó con el framework Axolotl, con optimizador AdamW, learning rate constante de 2.5e-6 con warmup lineal, una sola época y una tasa de replay del 30 % de muestras de FineWeb-Edu mezcladas con el corpus de dominio para mitigar el olvido catastrófico.

Los datos proceden de CyberFineWeb, construido filtrando FineWeb (2013–2024) con un clasificador ModernBERT-base entrenado sobre el Cybersecurity Topic Classification dataset. El filtrado produjo aproximadamente 125 millones de documentos (unos 89.800 millones de tokens), de los que se seleccionó el subconjunto más reciente de unos 11.700 millones de tokens para esta etapa. No se documenta el uso de decodificación especulativa, atención lineal ni otras optimizaciones de inferencia.

## Capacidades

- Completado y generación de texto técnico de ciberseguridad en inglés, orientado a continuación de contextos (completion engine) en lugar de conversación.
- Conocimiento de dominio: genera, frameworks, herramientas CLI y utilidades ofensivas y defensivas de Kali Linux, evaluación de exposición de red, conceptos de CWET y KCV (según las categorías de RedSage-Bench y SECURE reportadas por el autor).
- Razonamiento general preservado por la estrategia de replay con FineWeb-Edu, no solo conocimiento específico de seguridad.
- Base para fine-tuning posterior: puede servir como punto de partida para SFT y DPO en tareas concretas de seguridad.
- Sin soporte documentado de tool calling ni function calling en esta etapa.
- Sin comportamiento de agente multi-paso ni modo thinking implementado mediante etiquetas think (no se ha aplicado ajuste instruccional que lo active de forma fiable).
- Sin capacidades de visión, audio ni multimodalidad documentadas.
- Multilingüismo limitado al inglés para uso previsto.

## Casos de uso

- Punto de partida para SFT en tareas de ciberseguridad (por ejemplo, clasificación de eventos SOC o redacción de informes de vulnerabilidad): el modelo ya ha visto 11.700 millones de tokens de dominio y reduce el coste de convergencia de un ajuste supervisado posterior respecto a Qwen3-8B-Base.
- Investigación en dinámicas de adaptación de dominio: el autor publica el linaje completo de cuatro etapas (CPT, preentrenamiento dirigido, SFT, DPO) con el mismo backbone, lo que permite medir de forma aislada el efecto de cada etapa y del ratio de replay del 30 %.
- Autocompletado de documentación técnica y runbooks de seguridad: dado que es un modelo de completado en inglés y con vocabulario de frameworks y CLI de Kali, puede integrarse como motor de sugerencias en un editor para textos de análisis de red o configuración de firewalls.
- Generación de explicaciones de conceptos defensivos y de amenazas como apoyo a formación interna: los resultados en CTI-Bench (RCM, 67,60 frente a 63,50 del base) sugieren uso para relaciones de causa-efecto en inteligencia de amenazas.
- Corpus de evaluación de seguridad: puede servir como 'base' de referencia en comparativas de modelos especializados mediante RedSage-Bench, CyberMetric, SecBench y SECURE sin coste de licencia (Apache 2.0).
- Pipelines de clasificación y etiquetado de tickets o alertas en inglés: mediante prompt de completado con etiquetas candidatas (no requiere tool calling), con la advertencia de que no es un modelo alineado y la salida debe validarse.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card.

RedSage-Bench (0-shot, exactitud):

| Categoria | Qwen3-8B-Base | RedSage-8B-CFW |
|---|---:|---:|
| Macro average | 84,24 | 84,86 |
| Knowledge (General) | 83,08 | 83,62 |
| Knowledge (Frameworks) | 81,94 | 83,30 |
| Skill (Offensive) | 88,23 | 88,81 |
| Tools (CLI) | 85,08 | 85,30 |
| Tools (Kali) | 78,86 | 79,32 |

Benchmarks externos de ciberseguridad (5-shot):

| Benchmark | Qwen3-8B-Base | RedSage-8B-CFW |
|---|---:|---:|
| Media | 80,81 | 82,66 |
| CTI-Bench (MCQ) | 68,80 | 68,40 |
| CTI-Bench (RCM) | 63,50 | 67,60 |
| CyberMetric (500) | 92,00 | 93,80 |
| MMLU (Security) | 83,00 | 86,00 |
| SecBench (En) | 82,84 | 83,62 |
| SecEval (MCQ) | 75,60 | 76,10 |
| SECURE (CWET) | 92,70 | 93,33 |
| SECURE (KCV) | 75,05 | 81,34 |
| SECURE (MAET) | 93,81 | 93,72 |

MMLU, HumanEval o GSM8K generales no se publican en la información disponible. El campo model-index del Hub no contiene resultados.

## Requisitos de hardware

- Peso en bf16/fp16: 8,19 mil millones de parámetros equivalen a unos 16,4 GB de pesos, lo que exige al menos una GPU con 24 GB de VRAM para cargar el modelo con poca reserva para KV cache y activaciones.
- GPU de datacenter recomendadas: A100 40/80 GB, H100 80 GB, aprovechables con tensor parallelism o serving en vLLM/TGI.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado; en 16 GB solo cabría con cuantización (no se documentan pesos GGUF ni AWQ/GPTQ en la información disponible).
- Despliegue: compatible con transformers (manifestado por AutoModelForCausalLM), safetensors y text-generation-inference según tags del Hub; llama.cpp, Ollama o vLLM no están confirmados como soportados en la información disponible.
- Latencia y throughput: no disponibles (no publicados en la model card).
- El tamaño de repositorio de 16,4 GB indica que los propios ficheros safetensors en el Hub ocupan cerca de los 16 GB, sin pesos cuantizados adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Rendimiento en ciberseguridad (5-shot) segun autor |
|---|---:|---|---|---|---|
| RedSage-Qwen3-8B-CFW | 8,19B | No disponible (heredado de Qwen3-8B) | Ciberseguridad | Apache 2.0 | Media 82,66 en la bateria externa publicada |
| Qwen/Qwen3-8B-Base | 8,19B | No disponible | General | Apache 2.0 | Media 80,81 en la misma bateria |
| RedSage-Qwen3-8B-Ins | 8,19B (mismo backbone) | No disponible | Ciberseguridad con SFT | Apache 2.0 (segun linaje publicado) | No disponible en la info proporcionada |
| RedSage-Qwen3-8B-DPO | 8,19B (mismo backbone) | No disponible | Ciberseguridad alineado (DPO) | Apache 2.0 (segun linaje publicado) | No disponible en la info proporcionada |

Alternativas fuera de la familia RedSage: no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin SFT ni DPO: no responde de forma instruccional ni sigue formatos de chat; su uso en conversación directa requerirá ajuste o prompting de completado muy controlado.
- Riesgo de alucinación de comandos, CVE, parámetros de herramientas y procedimientos técnicos, mayor en un modelo expuesto a una sola época sobre web filtrada.
- Sesgos heredados del dataset FineWeb (2013–2024) y del clasificador ModernBERT usado como filtro; el sesgo específico de dominio no está cuantificado por el autor.
- Idioma: únicamente inglés; su uso en castellano no está respaldado por evaluación.
- Contenido ofensivo: parte del entrenamiento proviene de material web de seguridad que puede incluir técnicas de ataque; en producción exige filtros y revisión de salidas.
- Restricción de licencia: Apache 2.0 permite uso comercial y modificación, pero el corpus FineWeb y los datos subyacentes conservan sus propias condiciones, y el modelo no incluye garantías ni cláusula de exención adicional por uso dual de herramientas de seguridad.
- Al ser un checkpoint intermedio (Stage 1), el propio autor dirige a las variantes posteriores (Base, Ins, DPO) para casos de chat o producción.
- No hay pesos cuantizados publicados ni datos de latencia, por lo que la planificación de despliegue debe validarse localmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-CFW
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante siguiente (preentrenamiento dirigido): https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Base
- Variante con SFT: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Ins
- Variante con DPO: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-DPO
- Paper (OpenReview): https://openreview.net/forum?id=W4FAenIrQ2
- Paper (arXiv): https://arxiv.org/abs/2601.22159
- Repositorio GitHub: https://github.com/RISys-Lab/RedSage
- Página del proyecto: https://risys-lab.github.io/RedSage/
- Framework de entrenamiento (Axolotl): https://github.com/axolotl-ai-cloud/axolotl
