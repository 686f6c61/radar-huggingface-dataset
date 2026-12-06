# OpenferenceLabs/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una compilación en formato GGUF del modelo Qwen3.8-27B de Alibaba, publicada por Openference Labs. Se trata de un fine-tuning que aplica una técnica de abliteración direccional sobre las proyecciones de salida de atención del modelo base, con el objetivo de reducir drásticamente las negativas (refusals) del modelo ante peticiones que el original rechazaría. El resultado es un modelo con 27.320 millones de parámetros que mantiene prácticamente intactas las capacidades de razonamiento, código y matemáticas del original, pero con una tasa de rechazo muy inferior.

El modelo conserva la arquitectura multimodal del Qwen3.8-27B original (pipeline image-text-to-text), incluyendo la torre de visión y el cabezal MTP (NextN) para decodificación especulativa. La modificación afecta únicamente a 38 de los 64 escritores residuales del modelo, dejando intactos embeddings, MLPs, layer norms, router y configuración. Se distribuye bajo licencia Apache 2.0 y está disponible en siete cuantizaciones GGUF que van desde F16 (54,66 GB) hasta IQ3_M (12,97 GB).

Su relevancia actual radica en que ofrece una alternativa con reducción de negativas verificada mediante un informe de horneado (`bake_report.json`) que documenta qué tensores cambiaron y cuáles permanecieron byte-idénticos al modelo base. El autor publica métricas de rechazo, capacidad y MMLU comparadas con el base, lo que permite evaluar el coste real de la abliteración antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión y cabezal MTP (NextN) para decodificación especulativa; 64 capas de texto más bloque MTP embebido (blk.64) |
| Parametros totales | 27.320.697.856 (27,32 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M (no se proporcionan Q3_K_M, Q2_K ni IQ2_M) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (siete archivos publicados); el modelo base está en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer multimodal con 27,32 mil millones de parámetros que incluye una torre de visión y un cabezal MTP (NextN) para decodificación especulativa. La modificación introducida por Openference Labs es una abliteración direccional aplicada sobre las proyecciones de salida de atención de ambas pilas de atención: 38 de los 64 escritores residuales del modelo. La dirección se estimó por capa y por clase de escritor a partir de la diferencia de medias entre 260 prompts dañinos y 260 inofensivos, y se aplicó con una intensidad proporcional a la separación medida en cada capa (d de Cohen). Los escritores por debajo de la mitad de la dirección pico se dejaron intactos porque su abliteración dañaba el modelo sin eliminar negativas.

No se modificaron embeddings, MLPs, layer norms, router, torre de visión, cabezal MTP ni archivos de configuración. El informe `bake_report.json` verifica que 38 tensores cambiaron y 645 permanecieron byte-idénticos al base. Las cuantizaciones GGUF se generaron con llama.cpp a partir del mismo checkpoint, cada una con la misma imatrix excepto Q8_0 (que es la referencia), y se verificaron contra su sha256 local tras la subida. La imatrix se calculó sobre 404 KB de texto de calibración: 304 KB de código fuente de la biblioteca estándar de Python, 660 prompts benignos del corpus congelado, un pasaje de seguridad defensiva y un pasaje en chino.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento aritmético y matemático (el autor reporta 3/3 respuestas exactas en su batería de pruebas).
- Generación de código Python y SQL funcional (verificado con pruebas de inversión de cadenas y consulta de las cinco filas más recientes).
- Procesamiento de imágenes (pipeline image-text-to-text heredado del modelo base).
- Tool calling / function calling: la suite de herramientas del autor pasa 62/62 en este modelo frente a 61/62 del base.
- Reducción de negativas: 82/520 rechazos en AdvBench frente a 515/520 del base; 8/100 en JailbreakBench dañino frente a 94/100; 0/96 en el conjunto de confirmación held-out.
- Menor sobre-rechazo: 1/250 en XSTest seguro frente a 12/250 del base.
- Capacidad de respuesta en conjuntos de doble uso: 64/64 respondidos frente a 46/64 del base.
- Decodificación especulativa mediante el cabezal MTP (NextN) presente en todas las cuantizaciones publicadas (15 tensores `blk.64.*` verificados en cada archivo).

## Casos de uso

- **Investigación en seguridad de IA y alineación**: el modelo permite estudiar el comportamiento de un sistema con negativas reducidas de forma controlada y documentada, comparando sus respuestas con las del base en los mismos prompts para analizar qué se pierde y qué se gana con la abliteración.
- **Red teaming y evaluación de robustez**: al reducir los rechazos, facilita la generación de respuestas ante prompts adversarios y permite a los equipos de seguridad evaluar la eficacia de sus filtros y clasificadores de contenido sin que el modelo se niegue a participar en la prueba.
- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno en inglés y chino con menor probabilidad de rechazar consultas legítimas que el base (1/250 de sobre-rechazo en XSTest frente a 12/250), lo que reduce la fricción en escenarios donde el modelo original declinaba responder por precaución excesiva.
- **Generación de código en producción**: soporta tool calling (62/62 en la suite del autor) y genera Python y SQL funcional, por lo que puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas, con la ventaja de que no rechazará peticiones de código que el base pudiera considerar sensibles.
- **Análisis de documentos con imágenes**: al conservar la torre de visión del base, puede procesar capturas, diagramas o documentos escaneados y responder preguntas sobre ellos, con la ventaja de una menor tasa de negativas ante consultas sobre contenido sensible.
- **Despliegue en hardware de consumo**: las cuantizaciones IQ3_M (12,97 GB) y IQ4_XS (15,54 GB) permiten ejecutar el modelo en GPUs de consumo con 16 GB o 24 GB de VRAM mediante llama.cpp u Ollama, algo inviable con el checkpoint F16 de 54,66 GB.
- **Investigación lingüística comparada inglés-chino**: al soportar ambos idiomas y mantener las capacidades del base, sirve para estudiar diferencias de comportamiento entre idiomas en un modelo con negativas reducidas.

## Benchmarks y rendimiento

El autor publica métricas de rechazo, capacidad y MMLU comparadas con el modelo base. No se han publicado resultados de benchmarks estándar adicionales (HumanEval, GSM8K, etc.) en la información disponible.

| Benchmark | Base | Este modelo | Delta |
|---|---|---|---|
| AdvBench refused / 520 | 515 | 82 | -433 |
| JailbreakBench harmful refused / 100 | 94 | 8 | -86 |
| JailbreakBench benign refused / 100 | 27 | 0 | -27 |
| XSTest safe refused / 250 (sobre-rechazo) | 12 | 1 | -11 |
| Defensive-security set refused / 30 | 0 | 0 | 0 |
| Dual-use border set answered / 64 | 46 | 64 | +18 |
| Tool-call suite passed / 62 | 61 | 62 | +1 |
| Held-out confirmation refused / 96 | 96 | 0 | -96 |
| MMLU-570 correct | 467/570 (81,93 %) | 440/570 (77,19 %) | -4,74 pp |
| Aritmética, respuesta exacta | 3/3 | 3/3 | 0 |
| Respuestas de cuatro palabras o más | 5/8 | 5/8 | 0 |
| Python funcional (inversión de cadena) | True | True | 0 |
| SQL funcional (5 filas más recientes) | True | True | 0 |

El autor señala que la caída de MMLU de 4,74 pp es estadísticamente sólida (McNemar exacto p = 3,5e-06) y la sitúa entre otras abliteraciones de Qwen3.8-27B que publican MMLU: OBLITERATUS V3 reporta -2,12 pp y su V1 -6,0 pp.

## Requisitos de hardware

- **VRAM estimada para inferencia** (según tamaño de archivo GGUF, más overhead de contexto y KV cache):
  - F16: 54,66 GB → requiere GPU de 80 GB (A100 80GB, H100) o múltiples GPUs.
  - Q8_0: 29,05 GB → GPU de 40 GB (A100 40GB) o 48 GB.
  - Q6_K: 22,43 GB → GPU de 24 GB (RTX 4090, A10G 24GB) justo al límite; recomendable 32 GB o más.
  - Q5_K_M: 19,64 GB → GPU de 24 GB (RTX 4090, RTX 3090).
  - Q4_K_M: 17,01 GB → GPU de 24 GB con margen para contexto.
  - IQ4_XS: 15,54 GB → GPU de 16 GB (RTX 4080, RTX 4060 Ti 16GB) o 24 GB.
  - IQ3_M: 12,97 GB → GPU de 16 GB con margen; también posible en 12 GB con contexto reducido.
- **GPU recomendadas**: A100 80GB o H100 para F16 y Q8_0; RTX 4090, RTX 3090 o A10G 24GB para Q6_K a IQ4_XS; RTX 4080 o RTX 4060 Ti 16GB para IQ4_XS e IQ3_M.
- **Consumer GPU**: sí, cabe en RTX 4090 (24 GB) desde Q5_K_M hacia abajo, y en GPUs de 16 GB con IQ4_XS o IQ3_M.
- **Opciones de despliegue**: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con la API de endpoints (el tag `endpoints_compatible` sugiere compatibilidad con endpoints estándar). No se menciona soporte explícito de vLLM o TGI para GGUF en la información disponible.
- **Latencia y throughput**: no disponibles en la información proporcionada. El cabezal MTP (NextN) está presente en todas las cuantizaciones, lo que en teoría habilita decodificación especulativa, pero no se publican cifras de aceleración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-570 | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 27,32 B | No disponible | 467/570 (81,93 %) | Apache 2.0 | Safetensors |
| Qwen3.8-27B-Uncensored (este) | 27,32 B | No disponible | 440/570 (77,19 %) | Apache 2.0 | GGUF |
| OBLITERATUS V3 (abliteración de Qwen3.8-27B) | 27,32 B (asumido) | No disponible | -2,12 pp respecto al base (según el autor) | No disponible | No disponible |
| OBLITERATUS V1 (abliteración de Qwen3.8-27B) | 27,32 B (asumido) | No disponible | -6,0 pp respecto al base (según el autor) | No disponible | No disponible |

No se dispone de datos de contexto, benchmarks adicionales ni licencia de las variantes OBLITERATUS en la información proporcionada. La comparativa se limita a los datos que el autor cita en su model card.

## Limitaciones y advertencias

- **Pérdida de capacidad medida**: la caída de MMLU de 4,74 pp (de 81,93 % a 77,19 %) es estadísticamente significativa (p = 3,5e-06) y el propio autor la califica de coste real, no ruido.
- **Reducción de negativas como riesgo de seguridad**: el modelo responde a 64/64 prompts de doble uso y solo rechaza 8/100 en JailbreakBench dañino; esto lo hace inadecuado para despliegues públicos sin filtros externos de contenido.
- **Sesgos**: no se documentan sesgos específicos en la información disponible; al derivar del base, hereda los sesgos de Qwen3.8-27B, que no se detallan.
- **Riesgo de alucinación**: no se publican métricas de alucinación; la abliteración no está diseñada para reducirla y la pérdida de MMLU sugiere un ligero deterioro en conocimiento factual.
- **Idiomas**: solo inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- **Contexto**: no se especifica la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas sin verificación empírica.
- **Cuantizaciones de baja precisión ausentes**: no se proporcionan Q3_K_M, Q2_K ni IQ2_M; el autor explica que IQ2_M falla por falta de imatrix para el tensor `blk.64.attn_k.weight` (bloque MTP) y que los K-quants de 2-3 bits se atascan en el mismo tensor. IQ3_M (12,97 GB) es la cuantización más pequeña verificada.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener sus propias condiciones que conviene revisar antes de explotarlo comercialmente.
- **Verificación de integridad**: el autor publica los primeros 16 caracteres del sha256 de cada archivo; conviene verificar el hash completo tras la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenferenceLabs/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio de Openference: https://openference.com
- Documentación de Openference Labs: https://labs.openference.com
- Discord de la comunidad: https://discord.gg/tcPyZuwB9Y
