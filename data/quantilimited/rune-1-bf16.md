# quantilimited/rune-1-bf16

## Resumen

Rune 1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Quanti AI, orientado específicamente a generación de código y tareas de programación avanzada ("deep-coding"). Esta ficha corresponde a la variante en precisión completa BF16 (16 bits), que es el build de máxima calidad del modelo, sin cuantización. El modelo cuenta con 35.000 millones de parámetros totales, de los cuales 3.200 millones se activan por token gracias a su arquitectura dispersa MoE.

La relevancia de esta variante BF16 radica en que ofrece la calidad máxima de inferencia cuando la memoria lo permite: ocupa 114 GB repartidos en 33 shards de safetensors, por lo que no cabe en una sola GPU de 80 GB y requiere offload a CPU o dos GPUs de 80 GB. Una parte sustancial del peso (aproximadamente 41 GB) corresponde a una tabla de n-gramas que permanece en 16 bits en ambos builds. El modelo se publica bajo licencia Apache 2.0, lo que facilita su uso comercial, y está pensado para despliegues en inglés con capacidades de generación de texto y conversación.

La ficha principal del modelo (`quantilimited/rune-1`) contiene los benchmarks, detalles de entrenamiento y la variante cuantizada a 4 bits (64,1 GB en dos shards, compatible con una GPU de 24 GB), que es la opción práctica para la mayoría de entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) dispersa, tipo Qwen4 MoE según metadatos del Hub |
| Parametros totales | 56.823.261.843 (≈56,8 mil millones; la model card indica 35B, discrepancia no aclarada) |
| Parametros activos | 3.200 millones por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (16 bits) en este build; existe variante 4-bit en el repo principal |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (33 shards, 114 GB) |
| Libreria | Transformers |
| Pipeline | Text-generation (image-text-to-text en tags del Hub) |
| Tamano del repo | 113,7 GB |

## Arquitectura y entrenamiento

Rune 1 emplea una arquitectura de mezcla de expertos (MoE) dispersa, con 3.200 millones de parámetros activos por token sobre un total de parámetros que la model card cifra en 35.000 millones (los metadatos del Hub reportan 56.823.261.843 parámetros en los pesos, una discrepancia que la documentación disponible no resuelve). El tag de arquitectura en el Hub es `qwen4_moe`, lo que sugiere una base derivada de la familia Qwen4 con capas MoE. Una característica destacable es la presencia de una tabla de n-gramas de aproximadamente 41 GB que se mantiene en 16 bits en ambos builds (BF16 y 4-bit), probablemente empleada para decodificación especulativa o predicción asistida por n-gramas.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales más allá de la propia arquitectura MoE y la tabla de n-gramas. Para obtener información de entrenamiento y benchmarks es necesario consultar la model card principal (`quantilimited/rune-1`), que no está incluida en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Generación de código y tareas de programación avanzada ("deep-coding" según los tags del modelo).
- Razonamiento y resolución de problemas de programación.
- Soporte de plantilla de chat incluida (`chat_template.jinja`).
- Capacidad multimodal declarada en los tags del Hub (`image-text-to-text`), aunque el pipeline principal es `text-generation` y la model card no detalla el soporte de visión.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta explícitamente soporte de tool calling, function calling, agentes o modo de razonamiento extendido.

## Casos de uso

- **Asistente de programación en IDE**: el modelo puede integrarse en extensiones de editor para autocompletado, generación de funciones y refactorización, aprovechando su especialización en código y su arquitectura MoE que activa solo 3.200 millones de parámetros por token, lo que reduce el coste computacional por inferencia frente a un modelo denso de tamaño equivalente.
- **Generación de código en producción**: con soporte de plantilla de chat y pipeline de text-generation, puede desplegarse detrás de una API para generar fragmentos de código, tests unitarios o documentación técnica en pipelines de integración continua.
- **Revisión y explicación de código**: el modelo puede analizar fragmentos de código y explicar su funcionamiento o señalar posibles errores, útil en herramientas de revisión de pull requests.
- **Migración y traducción entre lenguajes de programación**: su orientación a "deep-coding" lo hace adecuado para tareas de conversión de código entre lenguajes, aunque no se documenta explícitamente esta capacidad.
- **Generación de documentación técnica**: puede redactar docstrings, README y comentarios de código a partir de fragmentos fuente, en inglés.
- **Chat conversacional técnico**: mediante la plantilla de chat incluida, puede gestionar conversaciones multi-turno sobre temas de desarrollo de software.
- **Evaluación de calidad en investigación**: la variante BF16 sirve como referencia de máxima calidad para comparar frente a la variante cuantizada a 4 bits en estudios de degradación por cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta variante remite a la card principal (`quantilimited/rune-1`) para consultar los benchmarks, que no están incluidos en los datos proporcionados.

## Requisitos de hardware

- **VRAM estimada**: 114 GB en BF16 para los pesos completos (33 shards de safetensors), de los cuales unos 41 GB corresponden a la tabla de n-gramas que permanece en 16 bits.
- **GPU recomendadas**: no cabe en una sola GPU de 80 GB (A100 80 GB, H100 80 GB). La model card indica ejecutarlo con offload a CPU sobre una GPU de 80 GB, o repartido entre dos GPUs de 80 GB.
- **Consumer GPU**: no cabe en GPUs de consumo (RTX 4090 de 24 GB, etc.) en esta variante BF16. Para GPUs de 24 GB existe la variante 4-bit de 64,1 GB en dos shards, que según la model card sí cabe en una GPU de 24 GB (presumiblemente con offload parcial).
- **Opciones de despliegue**: Transformers con `device_map="auto"` y `torch_dtype=torch.bfloat16` (ejemplo oficial en la model card). No se documentan otras opciones como vLLM, llama.cpp o TGI, aunque el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa. Como referencia estructural, el modelo comparte categoría (MoE de código en inglés, licencia permisiva) con familias como Qwen MoE o DeepSeek-Coder, pero no hay datos en la información disponible para comparar parámetros activos, contexto, rendimiento o disponibilidad.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Rune 1 (BF16) | 56,8B (metadatos) / 35B (card) | 3,2B | No disponible | Apache-2.0 | No disponible |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Discrepancia en el número de parámetros**: la model card indica 35B mientras que los metadatos del Hub reportan 56.823.261.843 parámetros; conviene verificar antes de dimensionar infraestructura.
- **Idioma**: solo inglés declarado; el rendimiento en castellano u otros idiomas no está garantizado.
- **Contexto**: la longitud de contexto no está documentada, lo que impide planificar casos de uso que dependan de ventanas largas.
- **Riesgo de alucinación**: no hay documentación sobre evaluación de alucinaciones ni sobre datos de entrenamiento que permitan estimar su fiabilidad en código.
- **Sesgos**: no se documentan sesgos conocidos, pero al ser un modelo entrenado principalmente en inglés y orientado a código, puede presentar sesgos en dominios no técnicos.
- **Licencia**: Apache-2.0 permite uso comercial, pero conviene revisar la card principal por si existen términos adicionales o restricciones de uso aceptable.
- **Hardware**: la variante BF16 no es viable en GPUs de consumo; para producción en hardware limitado debe usarse la variante 4-bit.
- **Madurez**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es reciente (2026-12-18), por lo que no hay evidencia comunitaria de estabilidad en producción.
- **Soporte multimodal incierto**: el tag `image-text-to-text` sugiere capacidades de visión, pero la model card no las documenta; no asumir soporte de imagen sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantilimited/rune-1-bf16
- Model card principal (benchmarks, entrenamiento y variante 4-bit): https://huggingface.co/quantilimited/rune-1
