# rabitrabi/rabitrabi-Bilge-9B-Sohbet-GGUF

## Resumen

rabitrabi-Bilge-9B-Sohbet-GGUF es una adaptación conversacional (fine-tune) del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM, publicada por el usuario de la comunidad rabitrabi en formato GGUF para su uso directo con Ollama y llama.cpp. El modelo está entrenado para responder en turco y, de forma destacada, para admitir cuando no sabe algo en lugar de inventar hechos. Se trata de una versión no oficial, no respaldada ni testada por TÜBİTAK BİLGEM.

La versión 2, publicada el 20 de diciembre de 2026, se reentrenó con una mezcla nueva de 55.000 ejemplos de conversación multi-turno y posteriormente recibió un ajuste por preferencias (DPO) centrado en matemáticas. Según el autor, esto mejoró el rendimiento en GSM8K-TR de 150 a 172 sobre 250 preguntas y en código de 26 a 27, manteniendo la capacidad de rechazar la fabricación de datos. La primera versión permanece disponible como revisión `v1`.

El modelo se distribuye en dos cuantizaciones GGUF (Q4_K_M de 5,5 GB y Q8_0 de 9,6 GB) y está pensado para usuarios que necesitan un asistente conversacional en turco ejecutable en hardware de consumo, con una plantilla ChatML integrada y compatibilidad con Ollama y llama.cpp sin parches. El repositorio completo ocupa 30,3 GB y acumula 1.294 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de BILGEM-AI/Bilge-9B-base) |
| Parámetros totales | 9B (según el nombre del modelo; el recuento no está verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (5,5 GB), Q8_0 (9,6 GB) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Bilge Community 1.2 (bilge-community-1.2) |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo es un fine-tune conversacional sobre BILGEM-AI/Bilge-9B-base, un transformer de 9.000 millones de parámetros desarrollado por TÜBİTAK BİLGEM. El proceso de ajuste combina LoRA SFT (supervisión de instrucciones) seguido de DPO (optimización directa por preferencias). La versión 2 se entrenó con una mezcla de 55.000 ejemplos de conversación multi-turno, y el DPO posterior se centró en matemáticas.

Los datasets utilizados en el ajuste son: MarulAI/Marul-SFT-TR, merterbak/Gokada-Instruct-TR, egenksban10/tohum-tr-talimat, BILGEM-AI/GSM8K-TR, zonay/turkish-code-tasks y AhiskaAI/python-instruct-turkish. La plantilla de chat empleada es ChatML (`<|im_start|>user ... <|im_end|>`), embebida en el propio archivo GGUF. El tokenizador usa `llama-bpe` como pre-tokenizador, lo que permite ejecutar el modelo en versiones estándar de Ollama y llama.cpp sin aplicar parches; esto implica diferencias en la segmentación de algunos sufijos con apóstrofo (por ejemplo, «Türkiye'de») respecto a la regla original de Bilge. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición detallada del dataset base.

## Capacidades

- Generación de texto conversacional en turco, con soporte también de inglés.
- Razonamiento matemático paso a paso, con mejora específica tras el DPO de la versión 2 (GSM8K-TR de 150 a 172 sobre 250).
- Generación de código corto, con datos de entrenamiento específicos en Python y tareas de código en turco.
- Traducción turco ↔ inglés.
- Capacidad entrenada para rechazar la fabricación de datos cuando no conoce una persona, libro o evento (21/24 en la prueba de rechazo de invención del autor).
- Conversación multi-turno, gracias a la mezcla de entrenamiento de 55.000 ejemplos con diálogos de varios turnos.
- Plantilla ChatML integrada en el GGUF, compatible con Ollama y llama.cpp sin configuración adicional.
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo gestiona diálogos multi-turno en turco con la plantilla ChatML integrada, lo que permite desplegarlo en Ollama o llama.cpp sin infraestructura adicional y atender consultas en un idioma con menor cobertura en modelos generalistas.
- Tutor de matemáticas en turco: el entrenamiento con GSM8K-TR y el DPO matemático de la versión 2 lo hacen adecuado para resolver problemas aritméticos paso a paso en un contexto educativo, con la ventaja de que el modelo tiende a admitir cuando no sabe resolver algo.
- Generación de código en Python para desarrolladores turcos: los datasets turkish-code-tasks y python-instruct-turkish permiten usarlo como asistente de código corto en entornos donde se requiere documentación o comentarios en turco.
- Traducción turco-inglés en pipelines de contenido: el modelo puede integrarse en flujos de localización para traducir textos breves entre ambos idiomas, aprovechando su entrenamiento bilingüe declarado.
- Prototipado de chatbots locales en hardware de consumo: con Q4_K_M (5,5 GB) cabe en GPU de 6-8 GB o en portátiles, lo que permite a desarrolladores probar asistentes en turco sin depender de APIs externas.
- Filtrado de respuestas inventadas en aplicaciones sensibles: la capacidad entrenada de rechazar la fabricación de datos (21/24 en la prueba del autor) lo hace útil como primera capa en sistemas donde una respuesta errónea sobre entidades desconocidas es peor que un «no lo sé».
- Evaluación comparativa de modelos turcos: sirve como referencia comunitaria para comparar fine-tunes sobre Bilge-9B-base en tareas de chat, matemáticas y código, según la tabla comparativa publicada por el autor.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a evaluaciones propias con vLLM, bf16, generación codiciosa (temperatura 0) y penalización de repetición 1.0:

| Test | Versión 2 | Versión 1 |
|---|---|---|
| GSM8K-TR | 172/250 | 150/250 |
| Código | 27 (escala no especificada) | 26 (escala no especificada) |
| Rechazo de invención | 21/24 | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible. La tabla comparativa completa con otros modelos de chat sobre Bilge-9B-base aparece referenciada en la model card, pero sus valores no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5 GB con Q4_K_M y 9,6 GB con Q8_0, según los tamaños de archivo publicados.
- GPU recomendadas: el autor indica que Q4_K_M es adecuado para GPU de 6-8 GB y portátiles; Q8_0 para GPU de 12 GB o más. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas de 6-8 GB; con Q8_0 en tarjetas de 12 GB o superiores.
- Opciones de despliegue: Ollama (`ollama run hf.co/rabitrabi/rabitrabi-Bilge-9B-Sohbet-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf rabitrabi/rabitrabi-Bilge-9B-Sohbet-GGUF:Q4_K_M -cnv`). El autor menciona también uso con Transformers, con `repetition_penalty=1.0`. No se mencionan vLLM ni TGI para los archivos GGUF.
- Latencia y throughput: no disponible.
- Advertencia de configuración: la penalización de repetición debe ser 1.0; valores como 1.1 degradan las respuestas (el modelo no termina y genera turnos de conversación ficticios). En Ollama el ajuste llega mediante el archivo `params` del repositorio; en llama.cpp el valor por defecto ya es 1.0.

## Comparativa con modelos similares

La model card menciona una comparación con otros modelos de chat construidos sobre Bilge-9B-base disponibles en Hugging Face, bajo las mismas condiciones (vLLM, bf16, temperatura 0, penalización de repetición 1.0), pero los resultados de esa tabla no están incluidos en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| rabitrabi-Bilge-9B-Sohbet (v2) | 9B (no verificado) | No disponible | Bilge Community 1.2 | GGUF | Hugging Face |
| BILGEM-AI/Bilge-9B-base | 9B | No disponible | No disponible | No disponible | Hugging Face |
| Otros fine-tunes de chat sobre Bilge-9B-base | No disponible | No disponible | No disponible | No disponible | Hugging Face (referenciados en la model card) |

No se dispone de datos suficientes para comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Es un fine-tune no oficial: no está aprobado, testado ni respaldado por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Riesgo de alucinación: el modelo está entrenado para admitir cuando no sabe algo, pero el autor reconoce que no siempre lo consigue; la prueba de rechazo de invención obtuvo 21/24.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: el entrenamiento y los datasets son casi exclusivamente en turco; el inglés está declarado como idioma soportado, pero no hay datos sobre su rendimiento.
- Limitaciones de contexto: la longitud de contexto no está publicada.
- Restricciones de licencia: la licencia Bilge Community 1.2 es «other»; las condiciones de uso comercial no están detalladas en la información disponible y deben consultarse en el enlace de licencia.
- Configuración sensible: con penalización de repetición distinta de 1.0 el modelo produce respuestas corruptas (no termina y simula turnos de conversación).
- Tokenizador: el uso de `llama-bpe` como pre-tokenizador difiere de la regla original de Bilge en algunos sufijos con apóstrofo.
- El recuento de parámetros de 9B no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- En producción: no se han publicado datos de latencia, throughput ni estabilidad en cargas concurrentes; el modelo está orientado a conversación y código corto, no a tareas de razonamiento complejo o agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rabitrabi/rabitrabi-Bilge-9B-Sohbet-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge Community 1.2: https://bilge.gov.tr/license
- Repositorio relacionado (GGUF base): https://huggingface.co/rabitrabi/rabitrabi-Bilge-9B-GGUF
- Descarga directa Q4_K_M: https://huggingface.co/rabitrabi/rabitrabi-Bilge-9B-Sohbet-GGUF/resolve/main/rabitrabi-Bilge-9B-Sohbet-Q4_K_M.gguf?download=true
- Descarga directa Q8_0: https://huggingface.co/rabitrabi/rabitrabi-Bilge-9B-Sohbet-GGUF/resolve/main/rabitrabi-Bilge-9B-Sohbet-Q8_0.gguf?download=true
