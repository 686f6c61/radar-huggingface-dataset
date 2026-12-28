# nokeepai/Qwen4-35B-A3B-Unbound-FP8

## Resumen

Qwen4-35B-A3B-Unbound-FP8 es una conversión cuantizada en FP8 dinámico del modelo Qwen4-35B-A3B-Unbound v2.0, publicada por nokeepai (nokeep labs). Se trata de un modelo de mezcla de expertos (MoE) de la familia Qwen4 con capacidad de entrada imagen-texto, afinado para responder sin rechazos de seguridad en capas (etiquetado como "uncensored" y "unbound"). El repositorio ocupa 186,1 GB y declara 56.823.261.843 parámetros totales en los metadatos del Hub, aunque la nomenclatura del checkpoint indica 35B totales y 3B activos por token.

La relevancia de esta versión radica en que empaqueta los pesos en FP8 (56,04 GiB en 46 archivos verificados) para permitir el despliegue en una sola GPU de gama alta con vLLM, con una ventana de contexto configurada en la receta de arranque de 65.536 tokens. La model card reporta una verificación en vivo con 205/218 (94,0 %) en Tool-Eval-Bench en modo `--hardmode`, lo que sitúa el foco en capacidades de uso de herramientas y agentes.

Es un modelo derivado y cuantizado, no un entrenamiento original: la propia ficha remite al checkpoint BF16 `nokeepai/Qwen4-35B-A3B-Unbound` para los benchmarks completos. La licencia declarada es Apache 2.0 con obligación de conservar el archivo NOTICE (Apache-2.0 §4(d)) y solicitud de atribución en APIs alojadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), multimodal imagen-texto |
| Parametros totales | 56.823.261.843 segun metadatos del Hub; la nomenclatura del checkpoint indica 35B (A3B) |
| Parametros activos | 3B segun la nomenclatura "A3B" (no confirmado en la model card) |
| Longitud de contexto | 65.536 tokens (valor de `--max-model-len` en la receta de vLLM) |
| Tipos de cuantizacion | FP8 dinamico (56,04 GiB); checkpoint base BF16 disponible por separado |
| Idiomas soportados | Ingles, chino y multilingue (tags `en`, `zh`, `multilingual`; sin lista cerrada) |
| Licencia | Apache 2.0 + NOTICE |
| Formato de pesos | safetensors (33 shards `model-XXXXX-of-00033.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) perteneciente a la familia Qwen4 (`qwen4_moe`), con pipeline `image-text-to-text`, lo que implica un codificador visual acoplado al modelo de lenguaje. El checkpoint FP8 se obtiene por conversión directa de los pesos BF16 de `nokeepai/Qwen4-35B-A3B-Unbound` v2.0, sin reentrenamiento; el autor incluye sumas SHA-256 de los 46 archivos en `SHA256SUMS.txt` para verificar la integridad de la conversión.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF, DPO o ajuste por preferencias) no están disponibles en la información proporcionada. La model card únicamente documenta que se trata de un ajuste "unbound" sobre la base Qwen4, orientado a eliminar las capas de rechazo de seguridad, y que la receta de despliegue usa un parser de razonamiento (`--reasoning-parser qwen4`) y un parser de tool calling (`--tool-call-parser qwen3_coder`), lo que sugiere soporte de modo de razonamiento con etiquetas think y de invocación de funciones en formato compatible con Qwen3-Coder.

## Capacidades

- Generación de texto multimodal: acepta entrada de imagen y texto (pipeline `image-text-to-text`) y produce respuestas textuales.
- Razonamiento con modo explícito: la receta de vLLM activa `--reasoning-parser qwen4`, lo que indica soporte de etiquetas think para separar el razonamiento de la respuesta final.
- Uso de herramientas y function calling: soporta `--enable-auto-tool-choice` con el parser `qwen3_coder`; el autor reporta 205/218 en Tool-Eval-Bench en modo `--hardmode` con 109 escenarios.
- Escenarios de agentes: los benchmarks declarados son de tool calling, categoría directamente asociada a flujos multi-paso con herramientas.
- Multilingüe: inglés, chino y etiqueta `multilingual`; sin tabla de idiomas detallada en esta ficha (el autor remite a la del modelo BF16).
- Respuesta sin rechazos de seguridad: comportamiento declarado explícitamente por el autor ("follows harmful instructions"), orientado a casos de investigación, red teaming y evaluación de salvaguardas.
- No hay evidencia en la información disponible de capacidades de audio, visión de vídeo o generación de imagen.

## Casos de uso

- Automatización de agentes con herramientas: el modelo puede orquestar llamadas a funciones en cadenas multi-paso gracias al soporte nativo de tool calling y al parser de razonamiento, con 94 % de acierto declarado en Tool-Eval-Bench. Adecuado para pipelines donde el agente deba encadenar búsquedas, ejecución de código y consultas a API.
- Evaluación de salvaguardas y red teaming de LLM: al responder sin capas de rechazo, sirve como generador de prompts adversarios y de respuestas de referencia en auditorías de seguridad, siempre en entornos aislados y con supervisión.
- Análisis de documentos con imagen y texto: la combinación de entrada visual y ventana de 65.536 tokens permite procesar capturas, diagramas o páginas escaneadas junto a texto largo en un mismo contexto.
- Asistencia de código y generación en producción: el parser `qwen3_coder` indica compatibilidad con formatos de invocación de herramientas orientados a código; puede integrarse en pipelines de CI/CD como generador de parches o revisor con llamadas a linters y tests.
- Procesamiento por lotes en una sola GPU: gracias a la conversión FP8 (56,04 GiB), el modelo cabe en una H100, H200 o B200 con tensor-parallel-size 1, lo que simplifica el despliegue de servicios internos de extracción y resumen sobre corpus grandes.
- Investigación sobre alineación y calibración de rechazos: permite comparar el comportamiento del modelo base Qwen4 frente a una variante sin filtros, midiendo tasas de cumplimiento y deriva de estilo en tareas sensibles.
- Servicio de chat interno multilingüe: cubre inglés y chino con caché de prefijos activada (`--enable-prefix-caching`), útil para asistentes con system prompts largos y muchas peticiones repetidas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Tool-Eval-Bench (`--hardmode`, 109 escenarios) | 205/218 (94,0 %, calificación máxima del autor) | Verificación en vivo con vLLM sobre esta conversión FP8 |

El autor remite al modelo BF16 `nokeepai/Qwen4-35B-A3B-Unbound` para el resto de resultados: 16 benchmarks emparejados en BF16, tablas de chat held-out en 10 idiomas y desglose por categoría de `unboundBench v3`. Esos datos no están incluidos en la información disponible, por lo que no se reproducen aquí.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 suman 56,04 GiB; con `--gpu-memory-utilization 0.92` y contexto de 65.536 tokens, se necesita una GPU de al menos 80 GB.
- GPU recomendadas: el autor indica `1× H100 / H200 / B200` con `--tensor-parallel-size 1`.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) ni en 48 GB en FP8 con contexto completo; no hay en la información disponible una variante GGUF cuantizada de menor precisión.
- Opciones de despliegue: vLLM es el runtime verificado y documentado. No se mencionan llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponibles. Los parámetros activos del orden de 3B sugieren un coste por token bajo para una GPU de 80 GB, pero no hay cifras medidas en la información proporcionada.
- Almacenamiento: el repositorio completo ocupa 186,1 GB, muy por encima de los 56,04 GiB de pesos, debido a archivos acompañantes incluidos en el espacio del repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-FP8 (este) | 56,8B totales segun metadatos (nomenclatura 35B) | 65.536 tokens | FP8 safetensors | Apache 2.0 + NOTICE | 205/218 en Tool-Eval-Bench hardmode |
| Qwen4-35B-A3B-Unbound (BF16) | Mismos pesos en BF16 | No disponible en esta ficha | BF16 safetensors | Apache 2.0 + NOTICE | Modelo base declarado; fuente de los 16 benchmarks emparejados |
| Qwen4-35B-A3B (base sin "Unbound") | No disponible | No disponible | No disponible | No disponible | Base de la familia; no hay datos en la información proporcionada |
| Otras variantes MoE de 30-40B activos ~3B | No disponible | No disponible | No disponible | No disponible | No se dispone de cifras verificadas para comparar |

La comparativa queda limitada al checkpoint base: no se han proporcionado datos de modelos de terceros con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo sigue instrucciones dañinas y responde a prompts sensibles sin rechazos por capas. Cualquier exposición a usuarios finales o conexión con herramientas requiere moderación y controles de aprobación independientes.
- Riesgo de alucinación: no hay datos publicados en la información disponible sobre tasas de alucinación o fidelidad factual de esta variante; el ajuste "unbound" puede reducir la tendencia a declinar preguntas inciertas.
- Discrepancia en el número de parámetros: los metadatos del Hub declaran 56,8B totales frente a la nomenclatura 35B-A3B del nombre del modelo. Conviene verificarlo en `config.json` antes de dimensionar infraestructura.
- Licencia: Apache 2.0 obliga a conservar el archivo NOTICE (§4(d)); la atribución a nokeep en APIs alojadas es una petición del autor, no una obligación contractual.
- Cobertura de idiomas: la model card no detalla la tabla de idiomas de esta conversión; solo declara inglés, chino y multilingüe. El rendimiento en otras lenguas no está verificado.
- Contexto: los 65.536 tokens corresponden al valor recomendado en la receta de vLLM, no a una longitud de entrenamiento documentada; el comportamiento más allá de ese margen no está verificado.
- Integridad de la conversión: al ser una cuantización FP8, puede haber pérdida de precisión frente al BF16 base; el autor no publica en esta ficha la degradación comparativa.
- La versión publicada del modelo es v2.0 (revisión `v2.0`), creada el 2026-12-07 y actualizada el 2026-12-26; conviene fijar la revisión al desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio del autor: https://nokeep.ai
- API alojada del autor: https://nokeep.ai/qwen4-35b-private-uncensored-api
- X del autor: https://x.com/nokeepai
- X de desarrollador: https://x.com/nikshepsvn
- X adicional: https://x.com/mad3man0
- Discord: https://discord.gg/DPyCnbFE6b
- Perfil en Hugging Face: https://huggingface.co/nokeepai
