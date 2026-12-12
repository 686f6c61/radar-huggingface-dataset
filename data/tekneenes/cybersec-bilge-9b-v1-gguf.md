# tekneenes/CyberSec-Bilge-9B-v1-GGUF

## Resumen

CyberSec-Bilge-9B-v1-GGUF es la distribución cuantizada en formato GGUF del modelo base tekneenes/CyberSec-Bilge-9B-v1, un modelo de lenguaje de 9.031.693.312 parámetros especializado en ciberseguridad y orientado a los idiomas turco e inglés. Lo desarrolla el usuario tekneenes y se distribuye bajo la licencia propietaria bilge-community-1.0, vinculada al portal bilge.gov.tr. El modelo parte de la familia Qwen3, según indican las etiquetas de la model card, y está pensado para ejecutarse localmente mediante llama.cpp, Ollama o LM Studio.

La relevancia de esta publicación radica en que ofrece builds GGUF listos para consumo en hardware de gama consumer, con dos cuantizaciones concretas: Q4_K_M (~5,15 GiB) recomendada para equipos con 8-16 GB de RAM y Q8_0 (~8,94 GiB) para sistemas con 16 GB o más. El enfoque declarado es el análisis de seguridad, la generación de informes tipo SOC y la referencia a MITRE, aunque la model card no detalla el proceso de entrenamiento ni los datos utilizados.

Se trata de una publicación reciente (creada el 12 de diciembre de 2026) sin descargas ni likes registrados en el momento de la consulta, y con información técnica muy limitada más allá de los archivos GGUF y las recomendaciones de parámetros de muestreo. No se han publicado benchmarks ni detalles de arquitectura interna en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer, familia Qwen3 (según etiquetas de la model card); detalles internos no disponibles |
| Parámetros totales | 9.031.693.312 |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (~5,15 GiB) y Q8_0 (~8,94 GiB) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (propietaria, enlace a bilge.gov.tr/license) |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como perteneciente a la familia Qwen3, lo que sugiere una arquitectura transformer decoder-only, pero no se proporcionan detalles sobre el número de capas, dimensiones ocultas, mecanismos de atención ni longitud de contexto. Tampoco se especifica si el modelo base incorpora innovaciones como atención lineal, decodificación especulativa o modos de razonamiento extendido.

No hay información disponible sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La única pista sobre el proceso es la etiqueta "Built with Bilge" y el enlace a bilge.gov.tr/license, que sugiere un programa o marco de desarrollo denominado Bilge, pero no se detalla en qué consiste. La model card tampoco describe el proceso de cuantización más allá de indicar que se realizó con llama.cpp.

## Capacidades

- Generación de texto conversacional en turco e inglés, según los idiomas declarados.
- Especialización declarada en ciberseguridad, con orientación a informes SOC y referencias a MITRE según las recomendaciones de muestreo de la model card.
- Ejecución local mediante llama.cpp, Ollama y LM Studio, gracias al formato GGUF.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que sugiere integración con servicios de inferencia.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- No se especifican capacidades de generación de código o matemáticas más allá de la orientación general a ciberseguridad.

## Casos de uso

- Análisis de alertas de seguridad: el modelo puede procesar descripciones de incidentes y generar resúmenes o hipótesis de triaje en turco e inglés, aprovechando su especialización declarada en ciberseguridad.
- Redacción de informes SOC: la model card menciona explícitamente informes largos tipo SOC y MITRE, por lo que encaja en la generación de documentación estructurada de incidentes con `repeat_penalty` ajustado a 1.02.
- Asistencia en laboratorios de seguridad en local: al ejecutarse con Ollama o llama.cpp en equipos de 8-16 GB de RAM, permite analizar datos sensibles sin enviarlos a servicios en la nube.
- Soporte bilingüe turco-inglés para equipos de seguridad: útil en organizaciones turcas que operan con documentación técnica en inglés y comunicación interna en turco.
- Formación y concienciación: generación de explicaciones y material didáctico sobre conceptos de ciberseguridad en ambos idiomas.
- Consulta de referencia MITRE: según la recomendación de parámetros de la model card, el modelo puede emplearse para mapear técnicas y tácticas en informes de amenazas.
- Prototipado de asistentes conversacionales especializados: su formato GGUF y compatibilidad con endpoints facilitan integrarlo en demos locales sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere aproximadamente 5,15 GiB de pesos, por lo que cabe en equipos con 8 GB de RAM; Q8_0 requiere aproximadamente 8,94 GiB, recomendado para 16 GB o más.
- GPU recomendadas: no especificadas. Por tamaño, una RTX 4090 (24 GB) o una RTX 3090 pueden alojar ambas cuantizaciones en VRAM; GPUs de 8-12 GB pueden ejecutar Q4_K_M con descarga parcial.
- Cabe en GPU consumer: sí, especialmente Q4_K_M en tarjetas de 8 GB o más; Q8_0 en tarjetas de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/tekneenes/CyberSec-Bilge-9B-v1-GGUF:Q4_K_M`), LM Studio y, por la etiqueta endpoints_compatible, servicios de inferencia compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| CyberSec-Bilge-9B-v1-GGUF | 9,03 B | No disponible | bilge-community-1.0 (propietaria) | GGUF | Hugging Face |
| Modelos Qwen3 de ~8-9B | ~8-9 B | No disponible en esta ficha | Apache 2.0 (según familia Qwen3) | safetensors, GGUF | Hugging Face |
| Modelos especializados en ciberseguridad de tamaño similar | No disponible | No disponible | Variable | Variable | No disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. La comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Información técnica muy escasa: no se documentan contexto, datos de entrenamiento, arquitectura interna ni benchmarks, lo que dificulta evaluar su calidad real.
- Licencia propietaria bilge-community-1.0: es imprescindible revisar los términos en bilge.gov.tr/license antes de cualquier uso comercial; no es una licencia open source estándar.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad, especialmente crítico en un dominio como ciberseguridad donde los errores pueden tener consecuencias operativas.
- Cobertura lingüística limitada a turco e inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Sin descargas ni validación comunitaria en el momento de la consulta: no hay evidencia externa de su comportamiento en producción.
- La recomendación de mantener `repeat_penalty` en 1.0 o 1.02 (evitando 1.1 o superior) sugiere sensibilidad del modelo a la configuración de muestreo, lo que exige ajuste cuidadoso.
- No se documentan sesgos conocidos ni medidas de seguridad adicionales.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1-GGUF
- Modelo base: https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1
- Licencia Bilge: https://bilge.gov.tr/license
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
