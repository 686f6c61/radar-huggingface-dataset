# RISys-Lab/RedSage-Qwen3-8B-Base

## Resumen

RedSage-Qwen3-8B-Base es un modelo de lenguaje de 8.190.735.360 parámetros desarrollado por RISys-Lab, especializado en ciberseguridad y construido sobre Qwen3-8B mediante un pipeline de preentrenamiento continuado en varias fases. Este checkpoint corresponde a la segunda etapa, denominada Targeted Pre-Training, en la que el modelo se entrena sobre datos curados de alta calidad (RedSage-Seed y RedSage-Dump) tras una primera fase de preentrenamiento continuado con datos web (CyberFineWeb).

El modelo resuelve el problema de la falta de profundidad técnica en modelos generalistas dentro del dominio de la ciberseguridad: frameworks como MITRE ATT&CK, CAPEC, CWE u OWASP, documentación de herramientas ofensivas, manuales de Kali Linux, RFC, publicaciones NIST y la National Vulnerability Database. Frente a Qwen3-8B-Base, mejora de forma consistente en benchmarks externos de ciberseguridad, con una media de 84,56 frente a 80,81 en evaluación 5-shot.

Es relevante ahora porque se publica bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con transformers y text-generation-inference, lo que facilita su uso como base para fine-tuning en tareas de respuesta a incidentes, análisis de malware o investigación sobre adaptación de dominio. Al ser un checkpoint base, no está instruido ni alineado: se comporta como un motor de completado y requiere SFT o DPO para uso conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B-Base y se somete a un pipeline de preentrenamiento en cuatro etapas: preentrenamiento continuado (CPT) con CyberFineWeb, que da lugar a RedSage-Qwen3-8B-CFW; Targeted Pre-Training sobre datos curados, que produce este checkpoint RedSage-Qwen3-8B-Base; Supervised Fine-Tuning (SFT), que genera RedSage-Qwen3-8B-Ins; y Direct Preference Optimization (DPO), que da lugar a RedSage-Qwen3-8B-DPO. La etapa que corresponde a este modelo emplea aproximadamente 850 millones de tokens de datos curados, divididos en RedSage-Seed (~150M tokens, 28.637 muestras convertidas a Markdown estructurado con conocimiento de frameworks, habilidades ofensivas y manuales de herramientas) y RedSage-Dump (~700M tokens, 459.000 documentos técnicos procedentes de portales de educación informática, noticias de ciberseguridad, RFC, publicaciones NIST y la NVD).

El entrenamiento se realizó con el framework Axolotl, con una tasa de aprendizaje constante de 2,5e-6 con warmup lineal, optimizador AdamW y una única época. No se aplicó RLHF ni DPO en esta etapa: el modelo es un checkpoint base de completado. No se detallan innovaciones arquitectónicas adicionales respecto al modelo Qwen3 original en la información disponible.

## Capacidades

- Generación de texto y completado autoregresivo en inglés, orientado a dominios técnicos de ciberseguridad.
- Conocimiento estructurado de frameworks de seguridad: MITRE ATT&CK, CAPEC, CWE y OWASP.
- Conocimiento de técnicas ofensivas y recursos de seguridad ofensiva (write-ups, técnicas de hacking, ejemplos de payloads).
- Manejo de manuales y hojas de referencia de herramientas CLI y de Kali Linux.
- Conocimiento de estándares y documentación técnica: RFC, publicaciones NIST y National Vulnerability Database.
- Capacidad de completado de código y redacción técnica en contextos de ciberseguridad.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso en esta versión base, al no estar instruido ni alineado.
- Capacidades multilingües limitadas al inglés según los metadatos del modelo.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en esta información.

## Casos de uso

- Fine-tuning para respuesta a incidentes: el modelo sirve como base de partida con conocimiento previo de MITRE ATT&CK y CWE, de modo que un ajuste supervisado sobre procedimientos internos de la organización parte de un punto mucho más cercano al dominio que Qwen3-8B-Base.
- Análisis de malware y vulnerabilidades: al haber sido entrenado con la NVD y documentación técnica, puede completar informes de análisis y descripciones de CVE con vocabulario y estructura adecuados tras un ajuste específico.
- Generación y revisión de documentación de seguridad: completado de políticas, guías de hardening y documentación de controles, aprovechando el conocimiento de frameworks y estándares NIST.
- Asistencia en operaciones ofensivas autorizadas (pentesting, red team): completado de comandos, explicaciones de técnicas y referencias a herramientas de Kali Linux en entornos de formación o pruebas autorizadas.
- Investigación sobre adaptación de dominio: comparar el efecto de datos curados frente a datos web a gran escala, ya que el pipeline separa explícitamente CPT (CyberFineWeb) y Targeted Pre-Training (Seed + Dump).
- Completado de código en pipelines de seguridad: generación de fragmentos de scripts de análisis, parsing de logs o automatización de tareas defensivas, siempre que se integre en un flujo con validación posterior.
- Base para un asistente conversacional: combinado con las variantes Ins y DPO del mismo proyecto, permite construir un asistente de chat especializado en ciberseguridad con licencia permisiva.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card son los siguientes. No se han publicado otros resultados de benchmarks en la información disponible.

RedSage-Bench (0-shot Accuracy):

| Categoria | Qwen3-8B-Base | RedSage-8B-Base |
|---|---|---|
| Macro Average | 84,24 | 85,05 |
| Knowledge (General) | 83,08 | 83,12 |
| Knowledge (Frameworks) | 81,94 | 84,94 |
| Skill (Offensive) | 88,23 | 88,72 |
| Tools (CLI) | 85,08 | 85,44 |
| Tools (Kali) | 78,86 | 79,36 |

Benchmarks externos de ciberseguridad (5-shot):

| Benchmark | Qwen3-8B-Base | RedSage-8B-Base |
|---|---|---|
| Mean | 80,81 | 84,56 |
| CTI-Bench (MCQ) | 68,80 | 71,04 |
| CTI-Bench (RCM) | 63,50 | 78,40 |
| CyberMetric (500) | 92,00 | 92,60 |
| MMLU (Security) | 83,00 | 87,00 |
| SecBench (En) | 82,84 | 81,76 |
| SecEval (MCQ) | 75,60 | 75,83 |
| SECURE (CWET) | 92,70 | 93,22 |
| SECURE (KCV) | 75,05 | 87,20 |
| SECURE (MAET) | 93,81 | 94,00 |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 16,4 GB de pesos, por lo que se recomienda al menos 24 GB de VRAM para incluir caché KV y margen operativo.
- VRAM estimada con cuantización de 8 bits: alrededor de 8-9 GB; con cuantización de 4 bits: alrededor de 5-6 GB (estimaciones basadas en el tamaño de pesos, no publicadas por el autor).
- GPU recomendadas para precisión completa: A100 40GB, H100, L40S o RTX 4090 (24 GB) para inferencia con margen ajustado.
- Compatibilidad con GPU de consumo: sí, en tarjetas de 24 GB (RTX 3090, RTX 4090) en bf16, y en tarjetas de 8-12 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers (ejemplo oficial en la model card con `device_map="auto"`), text-generation-inference (etiqueta `text-generation-inference` en el Hub) y endpoints compatibles. No se documenta compatibilidad explícita con vLLM, llama.cpp u Ollama en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ciberseguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedSage-Qwen3-8B-Base | 8,19B | no disponible | Mean 84,56 (5-shot, benchmarks externos) | Apache 2.0 | Hugging Face |
| Qwen3-8B-Base | ~8B | no disponible | Mean 80,81 (5-shot, benchmarks externos) | no disponible en esta ficha | Hugging Face |
| RedSage-Qwen3-8B-CFW | ~8B | no disponible | etapa previa (CPT con CyberFineWeb) | Apache 2.0 | Hugging Face |
| RedSage-Qwen3-8B-DPO | ~8B | no disponible | checkpoint alineado para chat | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un modelo base sin SFT ni DPO: no sigue instrucciones de forma fiable y se comporta como motor de completado. Para uso conversacional debe emplearse RedSage-Qwen3-8B-DPO o aplicar un ajuste propio.
- Entrenado exclusivamente en inglés según los metadatos; el rendimiento en castellano u otros idiomas no está garantizado.
- La longitud de contexto no se especifica en la información disponible, lo que impide asumir ventanas largas sin verificación previa.
- Riesgo de alucinación en detalles técnicos concretos (versiones de CVE, comandos, parámetros de herramientas), agravado por tratarse de un modelo de completado sin alineación.
- Sesgos potenciales derivados de los datos de seguridad ofensiva y de fuentes web; puede reproducir contenido sensible si se le induce.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo puede generar contenido relacionado con técnicas ofensivas; conviene aplicar filtros y políticas de uso en producción.
- En SecBench (En) el modelo obtiene 81,76 frente a 82,84 de Qwen3-8B-Base, por lo que no mejora en todos los benchmarks.
- No se han publicado datos de throughput, latencia ni requisitos de cuantización oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Base
- Modelo base (etapa 1): https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-CFW
- Variante SFT: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Ins
- Variante DPO: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-DPO
- Paper (OpenReview): https://openreview.net/forum?id=W4FAenIrQ2
- Paper (arXiv): https://arxiv.org/abs/2601.22159
- Repositorio GitHub: https://github.com/RISys-Lab/RedSage
- Página del proyecto: https://risys-lab.github.io/RedSage/
- Framework de entrenamiento: https://github.com/axolotl-ai-cloud/axolotl
