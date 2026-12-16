# Walkowicz/kairos-phronesis-2.0-maxi

## Resumen

Kairos Phronesis 2.0 Maxi es un ajuste fino (finetune) de tipo "motor de decisión" bilingüe (inglés y portugués de Brasil) construido sobre el modelo base IFM/K2-Horizon-7B, que pese al nombre comercial tiene 9.000 millones de parámetros (8.999.178.240 según los metadatos del Hub) y una ventana de contexto declarada de 512K tokens. Lo desarrolla el usuario Walkowicz y se distribuye en formato GGUF bajo licencia Apache 2.0, con soporte explícito para llama.cpp y Ollama.

El modelo está orientado a la toma de decisiones calibrada: incorpora una "decision index" propia, entrenamiento con GRPO y RLVR (refuerzo con recompensa verificable), alineación CoT-to-logit mediante la etiqueta think `<ifm|think_fast>`, y mecanismos de abstención activa cuando la confianza es baja. Además, el autor declara la integración de proyectores multimodales externos: Whisper-large-v3-turbo (MIT) para audio y SigLIP2-SO400M (Apache 2.0) para visión.

Su relevancia actual radica en que propone un enfoque poco común: en lugar de optimizar solo la generación de texto, optimiza la calibración de la decisión y la capacidad de decir "no sé", algo crítico en pipelines de agentes y sistemas de enrutamiento automático. El repo ocupa 59,2 GB e incluye múltiples cuantizaciones GGUF generadas con imatrix sobre GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base IFM/K2-Horizon-7B); proyectores multimodales externos Whisper-large-v3-turbo (audio) y SigLIP2-SO400M (visión) |
| Parametros totales | 8.999.178.240 (~9,00B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512K tokens (según model card) |
| Tipos de cuantizacion | GGUF con cuantizaciones generadas mediante GPU-imatrix (niveles concretos no disponibles) |
| Idiomas soportados | en, pt (portugués de Brasil); reparto declarado 50,0% EN / 50,0% PT-BR "zero-leakage" |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); safetensors no disponible en este repo |
| Modelo base | IFM/K2-Horizon-7B (finetune) |
| Pipeline | text-generation |
| Tamano del repo | 59,2 GB |

## Arquitectura y entrenamiento

El modelo parte de IFM/K2-Horizon-7B, un transformer decoder-only de 9.000 millones de parámetros con contexto declarado de 512K tokens. Sobre esa base, el autor aplica un pipeline de ajuste en varias etapas: SFT con alineación CoT-to-logit (la cadena de razonamiento se alinea con la distribución de logits mediante la etiqueta think `<ifm|think_fast>`), seguido de una etapa "Stage 3B" de GRPO con RLVR (Group Relative Policy Optimization con recompensas verificables). El resultado es un modelo especializado en producir decisiones calibradas y en abstenerse cuando la evidencia es insuficiente.

El entrenamiento declara un dataset bilingüe equilibrado al 50,0% en inglés y 50,0% en portugués de Brasil, con "zero-leakage" entre idiomas. La model card menciona además una "Decision Index" propia y un conjunto de evaluación denominado DecisionBench (variantes de 5, 14 y 43 tareas), así como un "Gauntlet 2.0" de 80 casos. La integración multimodal no es nativa del transformer: se apoya en proyectores externos (Whisper-large-v3-turbo para audio y SigLIP2-SO400M para visión), lo que implica que el soporte multimodal depende del runtime que orqueste esos proyectores. Las cuantizaciones GGUF se generaron con imatrix sobre GPU, lo que suele mejorar la fidelidad de los niveles bajos de cuantización.

## Capacidades

- Generación de texto bilingüe inglés / portugués de Brasil con reparto declarado 50/50.
- Toma de decisiones calibrada con "decision index" propia y puntuaciones de confianza.
- Abstención activa: el modelo puede declinar responder cuando la confianza es baja.
- Razonamiento con modo "think" (etiqueta think `<ifm|think_fast>`), alineado a logits durante el SFT.
- Capacidades multimodales declaradas vía proyectores externos: audio (Whisper-large-v3-turbo) y visión (SigLIP2-SO400M).
- Soporte de conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el enfoque de decisión calibrada sugiere uso en pipelines de enrutamiento, pero no se detalla.

## Casos de uso

- Enrutamiento y triaje en sistemas de agentes: el modelo puede actuar como "capa de decisión" que clasifica una petición entrante y decide si debe responder, derivar a otro modelo o abstenerse, gracias a su calibración (ECE 0,0663 declarado) y a la abstención activa.
- Atención al cliente en portugués de Brasil e inglés: conversaciones multi-turno con contexto largo (hasta 512K tokens) para mantener historial extenso de tickets o chats sin truncar.
- Evaluación de riesgo y moderación con umbral de confianza: usar la puntuación calibrada para decidir cuándo escalar a revisión humana en lugar de forzar una respuesta.
- Análisis de documentos largos bilingües: contratos, informes o expedientes en inglés y portugués que requieren extracción de decisiones o recomendaciones con trazabilidad de confianza.
- Pipelines de decisión con recompensa verificable (RLVR): el modelo está entrenado para tareas donde la respuesta correcta es verificable, útil en entornos de evaluación automática y QA interno.
- Asistentes de voz o análisis de audio en portugués/inglés: mediante el proyector Whisper-large-v3-turbo, transcribir y decidir sobre audio en flujos de atención o accesibilidad.
- Clasificación de imágenes con decisión asociada: usando SigLIP2-SO400M como proyector de visión para tareas de inspección o triaje visual con umbral de abstención.

## Benchmarks y rendimiento

Los datos publicados en la model card son internos del autor (Decision Index, DecisionBench, Gauntlet 2.0) y no corresponden a benchmarks estándar de la comunidad. Se recogen tal cual, sin verificación independiente:

| Benchmark | Resultado | Notas |
|---|---|---|
| 14-Task DI Public Probe | 73,27 | Base: 44,46 |
| 5-Task DI | 68,47 | — |
| Unseen DI | 68,00 | — |
| Hanno DecisionBench | 77,06% (23.900) | — |
| 43-Task Macro | 71,86% | ECE 0,0663 |
| Gauntlet 2.0 (80 casos) | 88,75% (71/80) | Schema 97,50% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa para un modelo de ~9B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 6-8 GB de VRAM y las de 8 bits del orden de 10-12 GB, pero el autor no publica cifras concretas por nivel de cuantización.
- GPU recomendadas: no disponible en la información proporcionada. El repo menciona cuantizaciones generadas con GPU-imatrix, pero no especifica modelos de GPU.
- Cabe en GPU de consumo: no confirmado por el autor; por tamaño (9B) es plausible en GPUs de 16-24 GB con cuantizaciones bajas, pero no hay dato oficial.
- Opciones de despliegue: llama.cpp y Ollama (tags explícitos), además de endpoints compatibles (`endpoints_compatible`). vLLM y TGI no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el modelo base IFM/K2-Horizon-7B (9,00B, 512K de contexto) es el punto de partida, pero no se dispone de resultados comparativos frente a alternativas de la misma categoría (modelos de decisión calibrada bilingües). Se indica "no disponible" en lugar de estimar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kairos Phronesis 2.0 Maxi | ~9,00B | 512K | Apache 2.0 | GGUF (llama.cpp/Ollama) |
| IFM/K2-Horizon-7B (base) | ~9,00B | 512K | no disponible | no disponible |
| Alternativas de decision calibrada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un finetune bilingüe EN/PT-BR, el rendimiento fuera de esos dos idiomas no está garantizado.
- Riesgo de alucinación: el modelo incorpora abstención activa y calibración (ECE 0,0663), pero no se aportan tasas de alucinación medidas de forma independiente.
- Limitaciones de contexto o idioma: contexto declarado de 512K, pero no se detalla el comportamiento real en ventanas extremas; cobertura limitada a inglés y portugués de Brasil.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los proyectores externos tienen licencias propias (Whisper-large-v3-turbo MIT, SigLIP2-SO400M Apache 2.0) que deben respetarse por separado.
- Caveats para producción: los benchmarks son internos del autor y no han sido verificados por terceros; el soporte multimodal depende de proyectores externos y del runtime que los orqueste; el repo ocupa 59,2 GB, lo que implica gestionar múltiples cuantizaciones; no hay datos de latencia ni throughput publicados.
- La model card incluye HTML embebido y afirmaciones de marketing ("flagship", "zero-leakage") que conviene tratar como declaraciones del autor, no como hechos verificados.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-maxi
- Modelo base: IFM/K2-Horizon-7B (referenciado en la model card; no se proporciona URL directa)
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
