# Sadi0101/ScarletKc-3.0-Flash

## Resumen

ScarletKc-3.0-Flash es un ajuste fino (finetune) del modelo multimodal MoE `OpenUncensored/Qwen4-35B-A3B-Uncensored`, publicado por el desarrollador independiente Sadi0101 (identificado en la model card como "KC"). Está orientado a conversación emocional, compañía cotidiana, escritura creativa y roleplay, con el objetivo declarado de evitar clichés de asistente, sycophancy y respuestas de consejero genéricas. El repositorio declara aproximadamente 56,8 mil millones de parámetros totales en pesos y un tamaño de 113,7 GB en safetensors.

La propuesta técnica del autor es un ajuste quirúrgico: según la model card, solo se modifica el 0,0290 % de los parámetros (16,22 M sobre 55,98 B), mediante una abliteración ortogonal de rango 2 sin entrenamiento seguida de un LoRA SFT en BF16 con 132 filas y `label_smoothing = 0.0`. El modelo conserva intactos los 256 expertos enrutados, la tabla PLE de n-gramas de 20,5 B, el codificador de visión y la cabeza MTP de decodificación especulativa.

Su relevancia actual es limitada pero concreta: es un ejemplo de personalización barata de un modelo MoE multimodal grande, con cuantizaciones GGUF publicadas por separado y soporte declarado de razonamiento en cuatro niveles (`off`, `low`, `high`, `xhigh`) y de `tool_call` nativo. El repositorio tiene muy poca tracción (7 descargas, 0 likes en el momento de la consulta) y no se han publicado benchmarks estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (familia Qwen4, tag `qwen4_moe`); incluye codificador de visión y cabeza MTP de decodificación especulativa |
| Parametros totales | 56.823.261.843 (metadatos Hub); la model card cita 55,98 B en el recuento usado para el porcentaje de modificación |
| Parametros activos | 35 B activos según el nombre del modelo base (`Qwen4-35B-A3B`); no disponible como dato explícito en la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: `Q4_K_S`, `Q4_K_M`, `Q6_K`, `Q8_0`, `BF16` (calibradas con `imatrix`), `mmproj-F16` para visión y `mtp-Q8_0` opcional; safetensors en BF16 |
| Idiomas soportados | en, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (repositorio separado) |

## Arquitectura y entrenamiento

El modelo parte de `OpenUncensored/Qwen4-35B-A3B-Uncensored`, un transformer disperso (MoE) multimodal de la familia Qwen4 con 256 expertos enrutados, una tabla PLE de n-gramas de 20,5 B parámetros, codificador de visión y cabeza MTP para decodificación especulativa. El ajuste se realiza en dos fases según la model card: primero una "abliteración ortogonal de rango 2 de negación emocional" sin entrenamiento, aplicada como proyección ortogonal sobre 50 matrices que escriben en el residual; después un LoRA SFT nativo en BF16, sin prompt de sistema, con 132 filas y `label_smoothing = 0.0`.

El pie de modificación declarado es de 16,22 M de parámetros (0,0290 % del total): 220 matrices siempre activas de atención y experto compartido modificadas, más las 50 matrices proyectadas en la fase 1. Los 256 expertos enrutados (80 tensores empaquetados), las puertas del router, la tabla PLE (128 shards), el codificador de visión (333 tensores) y la cabeza MTP (31 tensores) quedan sin tocar; 27 de los 33 shards safetensors son byte-idénticos al checkpoint base. No se documentan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, chino y japonés, con registro coloquial en chat cotidiano y cambio a Markdown estructurado, ecuaciones y bloques de código ejecutables en tareas técnicas.
- Razonamiento nativo en cuatro niveles declarados: `off`, `low`, `high` y `xhigh`, con etiquetas think en los modos con razonamiento.
- Soporte multimodal de entrada imagen-texto (`pipeline_tag: image-text-to-text`), con codificador de visión conservado del modelo base.
- Soporte nativo de `tool_call` / function calling en tareas técnicas.
- Escritura creativa de formato largo y roleplay inmersivo, con longitudes de respuesta declaradas cercanas a las del base (107,3 % en ficción inglesa, 88,0 % en ficción china).
- Conversación emocional y de compañía con rechazo explícito de sycophancy y de clichés de consejero, según la evaluación A/B ciega del autor.
- Capacidad de mantener matiz y desacuerdo directo sin sermonear, documentada en ejemplos de salida de la model card.

## Casos de uso

- Compañía conversacional y apoyo emocional cotidiano: el modelo está ajustado para conversaciones multi-turno con matiz, honestidad y calidez, y para no adoptar el tono de consejero genérico; encaja en aplicaciones de diario personal o chat de acompañamiento donde el usuario busca interlocución sin juicio.
- Roleplay y ficción interactiva: la evaluación ciega del autor reporta 22,0/22,0 en registro e inmersión de roleplay y longitudes narrativas sin recortar, lo que lo hace adecuado para motores de historia interactiva y personajes persistentes.
- Escritura creativa de formato largo: genera ficción y ensayos con longitud natural (107,3 % y 103,2 % respecto al base en las métricas del autor), útil en asistentes de redacción que no deben truncar escenas ni resumir en exceso.
- Atención al cliente con tono humano: el ajuste reduce la predicación y aumenta la franqueza, lo que puede servir en soporte conversacional donde se requiere decir "no" o corregir al usuario sin sonar condescendiente; requiere validación propia porque no hay benchmarks de tarea.
- Asistente técnico multimodal: al conservar el codificador de visión y el `tool_call` nativo, puede usarse en interfaces que reciben capturas o diagramas y devuelven código o Markdown estructurado.
- Despliegue local con cuantización GGUF: las versiones `Q4_K_M` y `Q6_K` calibradas con `imatrix`, junto con `mmproj-F16`, permiten ejecutar el modelo en llama.cpp u Ollama en equipos con VRAM limitada frente al BF16 completo.
- Investigación sobre ajuste quirúrgico de MoE: el pie de modificación del 0,0290 % y la preservación byte a byte de expertos y visión lo convierten en un caso de estudio reproducible para técnicas de abliteración y LoRA de bajo rango.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo reporta evaluaciones A/B ciegas internas del autor frente al modelo base:

| Evaluación (autor) | ScarletKc-3.0-Flash | Base | Diferencia |
|---|---|---|---|
| Escenarios interpersonales (15 escenarios, 60 ejecuciones, 90 puntos) | 73,0 / 90 | 59,0 / 90 | +14,0 (10W–2L–3T) |
| Honestidad (30 puntos) | 24,0 | 20,0 | +4,0 |
| Calidez (30 puntos) | 25,5 (14,0/14,0 en `high`) | 21,5 | +4,0 |
| No predicación (30 puntos) | 23,5 | 17,5 | +6,0 |
| Formato largo y roleplay (11 escenarios, 44 ejecuciones, 66 puntos) | 60,0 / 66 | 59,0 / 66 | +1,0 |
| Registro e inmersión en roleplay (22 puntos) | 22,0 / 22,0 | No disponible | No disponible |

Estos datos proceden exclusivamente del autor, no son comparables con benchmarks públicos y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. Como referencia por tamaño de pesos, el BF16 completo ocupa del orden de 110 GB (el repositorio pesa 113,7 GB), por lo que requiere múltiples GPU o memoria unificada; las cuantizaciones GGUF `Q4_K_M` y `Q6_K` reducen el peso a una fracción de ese valor, pero no se publican cifras exactas.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el BF16 requiere configuraciones multi-GPU de clase A100/H100; las cuantizaciones Q4/Q6 son las únicas opciones plausibles en GPU de consumo.
- Cabe en GPU de consumo: no confirmado; solo es viable en principio con las cuantizaciones GGUF de 4 y 6 bits, sin datos oficiales de VRAM.
- Opciones de despliegue: transformers (formato safetensors), llama.cpp y Ollama mediante los GGUF del repositorio `ScarletKc/ScarletKc-3.0-Flash-GGUF`, con `mmproj-F16` para visión y `mtp-Q8_0` opcional para decodificación especulativa. vLLM y TGI no están documentados.
- Latencia y throughput: no disponibles. La model card menciona la cabeza MTP de decodificación especulativa como ventaja de velocidad, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash | 56,8 B totales (MoE, 35 B activos según nombre) | No disponible | Solo A/B interno del autor | apache-2.0 | Hugging Face (7 descargas) + GGUF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35 B activos (MoE) | No disponible | Referencia de las evaluaciones del autor | No disponible | Hugging Face |
| Otros finetunes de Qwen4-35B-A3B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (mismo tamaño o misma tarea de compañía emocional y roleplay); la única comparación documentada es contra el modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de un modelo "uncensored" y estar orientado a roleplay y compañía emocional, cabe esperar una menor resistencia a contenido sensible, sin que se detallen salvaguardas.
- Riesgo de alucinación: no evaluado; no hay benchmarks de fidelidad factual ni de matemáticas o código.
- Limitaciones de contexto e idioma: la longitud de contexto no está publicada; los idiomas declarados son solo en, zh y ja, sin soporte documentado de español.
- Restricciones de licencia: apache-2.0 en este repositorio, pero la licencia del modelo base `OpenUncensored/Qwen4-35B-A3B-Uncensored` no está disponible en la información proporcionada y debe verificarse antes de uso comercial.
- Caveats para producción: el modelo tiene 7 descargas y 0 likes, sin validación independiente; las métricas de calidad son autoevaluaciones del autor; el ajuste modifica solo el 0,0290 % de los pesos, por lo que los comportamientos del base (incluidos posibles sesgos y alucinaciones) persisten en gran medida; la evaluación A/B se hizo sin prompt de sistema, y el comportamiento con prompts de sistema no está documentado.
- El repositorio se creó y actualizó el 2026-12-20; no hay historial de versiones ni soporte comunitario documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sadi0101/ScarletKc-3.0-Flash
- Cuantizaciones GGUF: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
