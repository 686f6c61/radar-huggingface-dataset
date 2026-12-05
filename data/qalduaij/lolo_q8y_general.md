# qalduaij/lolo_Q8y_General

## Resumen

lolo_Q8y_General es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.8-27B, desarrollado por Qusai Al-duaij (qalduaij) como parte de la familia "lolo AI Ecosystem". Se trata de un modelo de 27.781 millones de parámetros orientado a generación de texto conversacional, especializado en asuntos públicos, institucionales, históricos, culturales y del sector energético y financiero de Kuwait, con una política lingüística estricta de árabe estándar moderno formal (MSA) y sin dialecto.

El modelo se distribuye bajo licencia Apache 2.0, soporta árabe y inglés, y está disponible tanto en formato safetensors (transformers) como en GGUF cuantizado (Q4_K_M de 15,84 GB), lo que facilita su despliegue en Ollama y LM Studio. El repositorio ocupa 102,3 GB e incluye un Modelfile y una plantilla de chat.

Su relevancia radica en ser un ejemplo de "IA soberana" de nicho: un ajuste individual, no corporativo, centrado en un dominio geográfico y lingüístico muy concreto, con decodificación basada en la arquitectura de su modelo base y orientado a despliegue local mediante cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido (Gated DeltaNet + Attention) heredado de Qwen3.8-27B; ajuste LoRA RSLoRA (r=16, alpha=32) |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M (Q4_K_M publicado: 15,84 GB); pesos safetensors sin cuantizar |
| Idiomas soportados | Árabe (MSA formal) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, descrito en la model card como una arquitectura densa híbrida que combina Gated DeltaNet con mecanismos de atención. El ajuste se realizó mediante LoRA con RSLoRA (r=16, alpha=32), según indica el autor, lo que implica que los pesos publicados incorporan la adaptación sobre la base. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de la descripción cualitativa.

El corpus de entrenamiento se describe como 100% árabe estándar formal (0% dialecto), compuesto por fuentes históricas e institucionales kuwaitíes, el calendario oficial KUNA, la memoria explicativa de la Constitución de Kuwait, el directorio de entidades kuwaitíes (KW-*), hechos de soberanía (20x) y una fase de alineación mediante DPO. No se detallan hiperparámetros, número de pasos ni datos cuantitativos sobre el volumen del dataset. El autor declara explícitamente que el proyecto es individual y no cuenta con un equipo científico de investigación.

## Capacidades

- Generación de texto conversacional en árabe estándar moderno formal y en inglés.
- Conocimiento especializado en asuntos públicos, institucionales, históricos y culturales de Kuwait.
- Cobertura de temáticas del sector energético y financiero kuwaití según la model card.
- Fusión de conocimiento cruzado árabe-inglés (cross-lingual AR <-> EN).
- Alineación mediante DPO para respuestas institucionales y formales.
- Despliegue local mediante Ollama y LM Studio a través de los GGUF publicados.
- Compatibilidad con la librería transformers y plantilla de chat propia (chat_template.jinja).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Consultas institucionales kuwaitíes: el modelo responde en árabe formal sobre entidades, normativa y estructura administrativa de Kuwait, aprovechando el corpus KUNA y KW-* con el que fue ajustado.
- Atención ciudadana formal: puede gestionar consultas de ciudadanos o residentes sobre trámites y servicios públicos en registro formal, evitando dialecto y manteniendo tono institucional.
- Documentación histórica y cultural: redacción y síntesis de contenido sobre historia y cultura kuwaití a partir del conocimiento inyectado en el ajuste.
- Comunicación bilingüe árabe-inglés: traducción y adaptación de mensajes institucionales entre ambos idiomas manteniendo el registro formal.
- Despliegue local en entornos con requisitos de soberanía de datos: al distribuirse en GGUF Q4_K_M (15,84 GB) y funcionar en Ollama o LM Studio, permite ejecución on-premise sin enviar datos a la nube.
- Generación de borradores de comunicados y notas institucionales: el sesgo hacia MSA formal lo hace adecuado para textos administrativos y corporativos en árabe.
- Asistencia en investigación sobre el sector energético y financiero kuwaití: como punto de partida para resúmenes y preguntas frecuentes, con verificación humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-18 GB con Q4_K_M (15,84 GB de pesos más overhead de contexto); en torno a 30-32 GB con Q8_0; los pesos safetensors sin cuantizar (27,78 B parámetros) requieren del orden de 56 GB en FP16.
- GPU recomendadas: A100 40/80 GB o H100 para los pesos completos en FP16; RTX 4090 (24 GB) o A6000 (48 GB) para Q8_0; GPUs de 16-24 GB (RTX 4080, RTX 4090, RTX A4000 16 GB con margen ajustado) para Q4_K_M.
- Cabe en GPU de consumo: sí, con Q4_K_M en GPUs de 16 GB o más; con Q8_0 requiere 24 GB o más.
- Opciones de despliegue: Ollama (`ollama run hf.co/qalduaij/lolo_Q8y_General:Q8_0` o `:Q4_K_M`), LM Studio, llama.cpp mediante GGUF, y transformers con los pesos safetensors (vLLM o TGI no se documentan explícitamente en la información disponible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lolo_Q8y_General | 27,78 B (denso) | no disponible | Apache 2.0 | HF (safetensors + GGUF) | Ajuste de nicho kuwaití, MSA formal |
| Qwen/Qwen3.8-27B (base) | 27 B (denso) | no disponible | no disponible en la información | HF | Modelo base sin especialización de dominio |
| lolo_Q8y_Legal (mismo autor) | 27 B (Qwen3.8-27B) | no disponible | no disponible en la información | HF | Variante especializada en derecho y legislación kuwaití |
| lolo_Q8y_Dialect_v3_31B (mismo autor) | 31 B (Gemma 4) | no disponible | no disponible en la información | HF | Variante en dialecto kuwaití, no MSA |

## Limitaciones y advertencias

- Proyecto individual sin equipo de investigación: el propio autor declara que no es programador profesional ni dispone de respaldo científico, y que el modelo está en desarrollo.
- Sesgo de registro extremo: la política de 100% MSA formal y cero dialecto puede producir respuestas inadecuadas para contextos coloquiales o para usuarios que esperan dialecto kuwaití.
- Dominio muy restringido: el conocimiento está centrado en Kuwait (instituciones, historia, energía, finanzas); el rendimiento fuera de ese ámbito no está documentado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni benchmarks; el conocimiento inyectado sobre normativa y datos institucionales debe verificarse contra fuentes oficiales.
- Idiomas limitados a árabe e inglés; no se documenta soporte de otros idiomas.
- Longitud de contexto no especificada: no es posible planificar cargas de contexto largo con garantías.
- Sin datos de benchmarks: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a alternativas.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones y la naturaleza experimental del ajuste desaconsejan su uso en producción sin validación previa.
- El repositorio incluye varios formatos y un Modelfile; conviene verificar la integridad de los GGUF antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/qalduaij/lolo_Q8y_General
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio del autor: https://www.alduaij.uk
- Variantes de la familia lolo: https://huggingface.co/qalduaij/lolo_Q8y_Legal, https://huggingface.co/qalduaij/lolo_Q8y_Dialect_v2, https://huggingface.co/qalduaij/lolo_Q8y_Dialect_v3_31B, https://huggingface.co/qalduaij/lolo_Q8y_Dialect_v4_26B_A4B, https://huggingface.co/qalduaij/lolo_Q8y_Dialect_v5_E2B
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
