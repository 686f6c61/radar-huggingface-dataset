# tuteliq/Ministral-3-14B-Instruct-2512-BF16

## Resumen

Ministral 3 14B Instruct 2512 BF16 es la variante post-entrenada para instrucciones del modelo más grande de la familia Ministral 3 de Mistral AI. Combina un modelo de lenguaje de 13,5B parámetros con un codificador de visión de 0,4B (13,945B parámetros totales según metadatos del Hub) y está diseñado para despliegue en el borde (*edge*), con capacidad de ejecutarse en 32 GB de VRAM en BF16 y menos de 24 GB en cuantización.

El modelo resuelve el problema de obtener capacidades de frontera (visión, agentes con *function calling* nativo, salida JSON, ventana de contexto de 256k y soporte multilingüe en más de una decena de idiomas) en hardware restringido, compitiendo con modelos de mayor tamaño como Mistral Small 3.2 24B según la model card. La versión BF16 se publica bajo licencia Apache 2.0, lo que permite uso comercial y modificación sin restricciones, algo relevante para despliegues privados y *fine-tuning*.

La relevancia actual radica en la combinación de licencia permisiva, contexto muy largo (256k) y huella de memoria contenida, en un contexto donde los modelos abiertos de gama media están desplazando a los de frontera cerrados en despliegues locales y entornos con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (transformer de lenguaje de 13,5B + codificador de visión de 0,4B) |
| Parametros totales | 13.945.031.680 (13,5B LM + 0,4B vision encoder) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256k tokens |
| Tipos de cuantizacion | BF16 nativo; se citan versiones adicionales (FP8 sin pérdida y otras cuantizaciones en la colección de checkpoints) |
| Idiomas soportados | Inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe (la model card indica "docenas de idiomas") |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); librería declarada: vllm |

## Arquitectura y entrenamiento

Ministral 3 14B se compone de dos módulos: un modelo de lenguaje denso de 13,5B parámetros y un codificador de visión de 0,4B. No es un modelo MoE ni híbrido SSM: la model card no menciona componentes de atención lineal ni decodificación especulativa. El soporte de visión se integra mediante el codificador visual, lo que habilita el análisis de imágenes junto con texto en una única ventana de contexto de 256k tokens.

El modelo parte de la base pre-entrenada `mistralai/Ministral-3-14B-Base-2512` y se somete a un post-entrenamiento orientado a instrucciones (*instruct post-trained*). La model card no desglosa el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. Se documenta la existencia de una variante *Reasoning* separada, lo que indica que la versión Instruct no incorpora un modo de razonamiento explícito con etiquetas think. La publicación asociada es el paper arXiv:2601.08584 y el blog de Mistral AI.

## Capacidades

- Generación de texto y seguimiento de instrucciones en modo conversacional.
- Visión: análisis de imágenes y razonamiento sobre contenido visual combinado con texto.
- Capacidades agénticas con *function calling* nativo y salida en formato JSON.
- Adherencia fuerte a *system prompts*, según la model card.
- Multilingüe en más de una decena de idiomas (en, fr, es, de, it, pt, nl, zh, ja, ko, ar).
- Razonamiento y resolución de problemas matemáticos y de código (evaluado en AIME, GPQA Diamond, LiveCodeBench y MATH).
- Ventana de contexto larga de 256k tokens para documentos extensos y conversaciones multi-turno.
- Optimizado para despliegue en el borde con huella de memoria reducida.

## Casos de uso

- Asistentes privados en entornos restringidos: despliegue local de un chat o asistente corporativo que opera sobre datos sensibles sin salir de la infraestructura, aprovechando que cabe en 32 GB de VRAM en BF16 y menos de 24 GB cuantizado.
- Agentes locales con ejecución de herramientas: integración de *function calling* nativo y salida JSON en pipelines de automatización que invocan APIs internas, con contexto de 256k para mantener el estado de la tarea.
- Análisis documental con visión: procesamiento de facturas, informes escaneados o capturas de pantalla combinando el codificador visual con la ventana de 256k para documentos extensos.
- Atención al cliente multilingüe: gestión de conversaciones multi-turno en español, francés, alemán, italiano, árabe o japonés gracias al soporte multilingüe y la adherencia a *system prompts* para fijar la política de respuesta.
- Generación de código en entornos con privacidad de datos: asistencia de código local en equipos de desarrollo que no pueden enviar código a APIs externas, validado en LiveCodeBench con 0,646 en la variante ministerial comparada.
- *Fine-tuning* y especialización por dominio: al publicarse bajo Apache 2.0 y en safetensors BF16, es apto para ajuste supervisado sobre corpus propio (legal, sanitario, técnico) y posterior cuantización para despliegue.
- Razonamiento matemático asistido: uso en herramientas educativas o de análisis financiero con soporte evaluado en AIME24/AIME25 y MATH Maj@1 de 0,904.

## Benchmarks y rendimiento

Resultados publicados en la model card (variante Ministral 3 14B frente a comparables):

### Razonamiento

| Modelo | AIME25 | AIME24 | GPQA Diamond | LiveCodeBench |
|---|---|---|---|---|
| Ministral 3 14B | 0,850 | 0,898 | 0,712 | 0,646 |
| Qwen3-14B (Thinking) | 0,737 | 0,837 | 0,663 | 0,593 |

### Instruct

| Modelo | Arena Hard | WildBench | MATH Maj@1 | MM MTBench |
|---|---|---|---|---|
| Ministral 3 14B | 0,551 | 68,5 | 0,904 | 8,49 |
| Qwen3 14B (Non-Thinking) | 0,427 | 65,1 | 0,870 | no disponible |

Nota: la model card sitúa a Ministral 3 14B en rendimiento comparable a Mistral Small 3.2 24B (afirmación cualitativa del autor, sin tabla cifrada en la información disponible).

## Requisitos de hardware

- VRAM en BF16: aproximadamente 28 GB de pesos (el repo ocupa 27,9 GB); la model card indica que cabe en 32 GB de VRAM en BF16.
- VRAM cuantizado: la model card indica menos de 24 GB de RAM/VRAM en cuantización; no se detallan formatos concretos por debajo de FP8 en la información disponible.
- GPU recomendadas: tarjetas con 32 GB o más para BF16 (A100 40/80GB, H100, RTX 6000 Ada, RTX 5090 o similares de 32+ GB). En cuantización, el modelo puede encajar en GPU de 24 GB como la RTX 4090 o la RTX 3090.
- Consumer GPU: sí, en cuantización en GPUs de 24 GB; en BF16 no cabe en GPUs de consumo actuales de 24 GB.
- Opciones de despliegue: vLLM (librería declarada en el Hub), `mistral-common` como tokenizador/parser, y la colección de checkpoints adicionales incluye formatos GGUF para llama.cpp/Ollama según referencia a la colección oficial.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Visión | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 14B Instruct 2512 | 13,5B LM + 0,4B visión (~13,9B totales) | 256k | Apache 2.0 | Sí | HF (BF16 y FP8) |
| Qwen3-14B | ~14B | no disponible en esta ficha | no disponible | no disponible | HF |
| Mistral Small 3.2 24B | 24B | no disponible en esta ficha | no disponible | no disponible | HF |
| Ministral 3 8B Instruct 2512 | 8B aprox. | 256k (familia) | Apache 2.0 | Sí | HF |

Frente a Qwen3-14B, la model card de Mistral reporta ventajas en AIME25 (0,850 vs 0,737), AIME24 (0,898 vs 0,837), GPQA Diamond (0,712 vs 0,663), LiveCodeBench (0,646 vs 0,593), Arena Hard (0,551 vs 0,427), WildBench (68,5 vs 65,1) y MATH Maj@1 (0,904 vs 0,870).

## Limitaciones y advertencias

- Sesgos conocidos: la model card no documenta evaluación de sesgos ni de seguridad; un modelo multilingüe de este tamaño puede presentar sesgos culturales y de género según la composición del dataset (no desglosada).
- Riesgo de alucinación: no se publican tasas de alucinación ni evaluaciones de seguridad. En aplicaciones críticas conviene validar salidas y restringir contextos.
- Limitaciones de idioma: aunque se listan 11 idiomas, el rendimiento de los benchmarks se reporta mayoritariamente en inglés; las capacidades de visión no se evalúan de forma específica en la información disponible.
- Contexto: la ventana es de 256k tokens, pero la degradación de rendimiento en longitudes cercanas al límite no está documentada.
- Licencia: Apache 2.0 permite uso comercial y modificación sin restricciones; la model card incluye un aviso de *gated access* con referencia a la política de privacidad de Mistral AI.
- Disponibilidad del Hub: el repositorio de la variante BF16 (`tuteliq/Ministral-3-14B-Instruct-2512-BF16`) tiene 0 descargas y 0 likes, lo que indica una publicación reciente y sin validación de la comunidad; la versión oficial es la de `mistralai/Ministral-3-14B-Instruct-2512`.
- Producción: verificar la tokenización con `mistral-common` antes de desplegar y usar vLLM con la versión de `mistral3` compatible, ya que el formato de pesos puede no ser directamente consumible por otras herramientas.

## Enlaces

- Repositorio objetivo: https://huggingface.co/tuteliq/Ministral-3-14B-Instruct-2512-BF16
- Versión oficial FP8: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Base-2512
- Colección Ministral 3 - Additional Checkpoints: https://huggingface.co/collections/mistralai/ministral-3-additional-checkpoints
- Blog: https://mistral.ai/news/mistral-3
- Paper: https://arxiv.org/abs/2601.08584
- Política de privacidad de Mistral AI: https://mistral.ai/terms/
