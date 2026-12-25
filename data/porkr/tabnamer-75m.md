# porkr/TabNamer-75M

## Resumen

TabNamer-75M es un modelo de lenguaje de 75.222.144 parámetros desarrollado por porkr, diseñado específicamente para la generación de títulos de pestaña en terminales, resúmenes de intención de una línea y embeddings semánticos de 576 dimensiones. A diferencia de la mayoría de modelos publicados, se ha entrenado al 100 % desde inicialización aleatoria, sin pesos preentrenados ni tablas de búsqueda externas, lo que lo convierte en un caso poco habitual de modelo "from-scratch" con ficha completa de receta de entrenamiento.

Su arquitectura es un transformer encoder-decoder asimétrico con 10 capas de encoder y 4 de decoder, anchura d=576, 9 cabezas de atención, RoPE, RMSNorm, SwiGLU y un vocabulario BPE ByteLevel de 24.576 tokens con distinción de mayúsculas y minúsculas, compartido entre entrada y salida. Con ese reparto, el cuerpo activo del transformer concentra 61.066.368 parámetros (81,2 % del total), frente al 57,3 % de FLAN-T5-small, sobre un presupuesto total ligeramente menor.

Es relevante ahora porque se distribuye como motor semántico local dentro de PorkiCoder (v3.0.0+) mediante `onnxruntime-node`, con un paquete ONNX de cuantización FP16 solo de pesos (`wf16`) de 172,81 MB que corre en CPU de Apple Silicon a 45,0 ms p50 y 53,2 ms p95, unos 80 MB menos que el bundle anterior basado en FLAN-T5-small ajustado. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder asimétrico (10 encoder / 4 decoder), RoPE, RMSNorm, SwiGLU, vocabulario BPE ByteLevel de 24.576 tokens compartido (tied) |
| Parametros totales | 75.222.144 |
| Parametros activos | No aplica (no es MoE). Cuerpo activo del transformer: 61.066.368 |
| Longitud de contexto | Hasta 256 tokens de entrada (según la descripción de la receta); no disponible longitud máxima de salida más allá de los límites de título (32 caracteres) e intent (una línea) |
| Tipos de cuantizacion | FP16 solo de pesos (`wf16`) en el paquete ONNX distribuido; no se detallan otras cuantizaciones (INT8, INT4) en la información proporcionada |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch (repo con `library_name: pytorch`) |

## Arquitectura y entrenamiento

El modelo emplea un grafo encoder-decoder asimétrico pensado para una tarea intrínsecamente asimétrica: entradas largas y ruidosas (hasta 256 tokens de prompts, rutas de sistema y contexto previo) y salidas muy cortas (un título de 2-3 palabras o una frase de intención). Cada capa usa RMSNorm en lugar de LayerNorm, RoPE en lugar de sesgos posicionales relativos y SwiGLU en la FFN con dimensión d_ff=1536. El vocabulario de 24.576 tokens BPE ByteLevel, con preservación de mayúsculas, está compartido entre embeddings y LM head, lo que reduce el gasto en tabla de embeddings a 14.155.776 parámetros frente a los 32.901.120 del FLAN-T5-small no compartido.

El entrenamiento se realizó en tres etapas sin gasto en API en la nube (estación de trabajo local GB10) y con un cortafuegos de fugas verificado por SHA-256, prefijo normalizado de 12 tokens e ID de sesión. La etapa 1 consistió en preentrenamiento UL2 desde cero durante 30.000 pasos (semilla 902026), con 1.474.560.000 tokens vistos en una mezcla 50 % R-Denoiser / 25 % X-Denoiser / 25 % S-Denoiser y pérdida de entropía cruzada final de 2,8717. La etapa 2 fue un SFT multi-tarea equilibrado por rol con 48.243 filas (50/50 peticiones de usuario y emisiones de asistente), supervisión auxiliar de la etiqueta de intención y replay UL2. La etapa 3 aplicó un SWA soup promediando checkpoints de SFT seguido de 2 épocas (380 pasos) de DPO on-policy suave con anclaje NLL y negativos duros de fidelidad a entidades.

En una única pasada local del encoder, el modelo produce un título de pestaña estricto de 2-3 palabras (≤ 32 caracteres) mediante búsqueda por haz restringida con W=4, los tres mejores candidatos y un margen de confianza calibrado; una línea de resumen etiquetada como intención para tarjetas de progreso de agentes; y un embedding semántico de 576 dimensiones normalizado L2 (`pooled_embed`) para agrupación de ráfagas, detección de bucles, solapamiento entre pestañas y búsqueda semántica local.

## Capacidades

- Generación de títulos de pestaña de terminal de 2-3 palabras (≤ 32 caracteres) con búsqueda por haz restringida (W=4) y top-3 de candidatos con margen de confianza calibrado.
- Generación de un resumen de intención de una línea (etiqueta interna de intención, sin mostrar las etiquetas de razonamiento al usuario) orientado a tarjetas de progreso de agentes en vivo.
- Producción de un embedding semántico de 576 dimensiones normalizado L2 a partir de la misma pasada de encoder.
- Detección de solapamiento entre pestañas, detección de bucles y agrupación de ráfagas mediante los embeddings generados localmente.
- Búsqueda semántica local sobre trazas y prompts sin llamadas a red.
- Preentrenamiento UL2 con mezclas R/X/S-Denoiser (capacidad de denoising y reconstrucción parcial de entradas), aunque el uso publicado se restringe a las tres salidas anteriores.
- Comprensión de entradas de hasta 256 tokens con código, prosa técnica, rutas y contexto previo.
- Ejecución en dispositivo vía ONNX Runtime (`onnxruntime-node` en Apple Silicon CPU); no se reportan capacidades de tool calling, agentes multi-paso ni multimodalidad.

## Casos de uso

- Nombrado automático de pestañas en terminales y multiplexores: el modelo recibe hasta 256 tokens de prompt, ruta y contexto previo y genera un título de 2-3 palabras vía búsqueda por haz restringida, útil para gestores de pestañas que necesitan etiquetas cortas y consistentes sin invocar la nube.
- Tarjetas de progreso de agentes de código: la línea de resumen de intención permite mostrar en la interfaz un texto breve de la tarea en curso mientras el agente trabaja, con latencia de decenas de milisegundos en CPU local.
- Detección de solapamiento entre pestañas: el embedding de 576 dimensiones normalizado L2 generado en la misma pasada permite comparar pestañas mediante producto escalar y avisar cuando dos ventanas cubren la misma tarea.
- Detección de bucles y agrupación de ráfagas: sobre trazas de agente, los embeddings permiten agrupar emisiones repetidas y señalar bucles sin enviar datos fuera del dispositivo, gracias a la ejecución 100 % local en ONNX Runtime.
- Búsqueda semántica local en el historial de sesión: indexación de prompts y rutas pasadas con los embeddings de 576 dimensiones para recuperar comandos o ficheros relacionados sin servicios externos.
- Sustitución de un FLAN-T5-small ajustado en productos de escritorio: el paquete ONNX `wf16` de 172,81 MB (80,2 MB menos que el bundlet anterior) cabe en instaladores de escritorio y reduce el coste de distribución sin perder el grueso del rendimiento en peticiones de usuario.
- Clasificación rápida de intención en pipelines internos: la supervisión auxiliar de la etiqueta de intención, aunque pensada para tarjetas de progreso, puede reutilizarse para etiquetar trazas antes de búsquedas o alertas.

## Benchmarks y rendimiento

El autor publica una evaluación ciega con juicio por subagentes y posiciones intercambiadas (olas A/B y B/A; los desacuerdos de orden se cuentan como inestables) contra FLAN-T5-small ajustado, con intervalos de confianza bootstrap al 95 % agrupados por sesión. Se reproduce la tabla tal como aparece en la model card:

| Panel | Slice | n (sesiones) | TabNamer-75M útil | FLAN-T5 útil | Media (75M / FLAN) | Votos (75M / FLAN / Igual / Ninguno / Inestable) | Ganancia decisiva 75M % [IC 95 %] |
|---|---|---:|---:|---:|---:|---:|---:|
| cal-160 | Todos los mensajes | 160 (53) | 116/160 (72,5 %) | 124/160 (77,5 %) | 7,144 / 7,213 | 47 / 35 / 45 / 19 / 14 | 57,3 % [45,7; 68,8] |
| cal-160 | Peticiones de usuario | 80 (37) | 55/80 (68,8 %) | 57/80 (71,2 %) | 6,997 / 6,891 | 27 / 16 / 17 / 11 / 9 | 62,8 % [46,3; 77,5] |
| cal-160 | Emisiones de asistente | 80 (53) | 61/80 (76,2 %) | 67/80 (83,8 %) | 7,291 / 7,536 | 20 / 19 / 28 / 8 / 5 | 51,3 % [34,7; 69,2] |
| dev-84 | Todos (`gentle_soup/epoch-2`) | 84 (19) | 69/84 (82,1 %) | 74/84 (88,1 %) | 7,286 / 7,451 | 26 / 31 / 17 / 2 / 8 | 45,6 % [33,3; 60,3] |

Lectura: en preferencia decisiva sobre `cal-160`, el modelo supera al FLAN-T5-small ajustado (57,3 % global, 62,8 % en peticiones de usuario), pero la "utilidad" aislada (umbral ≥ 6,0/10) queda 5-6 puntos por detrás del FLAN-T5-small (72,5 % frente a 77,5 % en cal-160; 82,1 % frente a 88,1 % en dev-84), principalmente en sustantivos raros fuera de distribución. La media de puntuación Favors / mean es muy parecida en cal-160 (7,144 vs 7,213) y algo inferior en dev-84 (7,286 vs 7,451). En la comparativa interna de parámetros que aporta el autor, el modelo tiene 75,22M totales frente a 76,96M (-2,26 %), 61,07M activos en cuerpo frente a 44,06M (+38,6 %), y un bundle ONNX de 172,81 MB frente a 253,0 MB (-80,2 MB). No se publican otras métricas estándar (MMLU, HumanEval, GSM8K ni similares), al ser un modelo especializado en tareas de nombrado y resumen.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el paquete ONNX `wf16` ocupa 172,81 MB en disco, lo que permite ejecución en CPU sin GPU dedicada; el modelo en FP16 ocuparía ~150 MB y en FP32 ~300 MB, cifras estimadas a partir de los 75,22M parámetros.
- GPU recomendadas: no se recomienda ninguna GPU específica; el despliegue publicado funciona en CPU de Apple Silicon con `onnxruntime-node`.
- ¿Cabe en GPU de consumo?: sí, con margen amplio para cualquier GPU de consumo (APUs, RTX 3060, RTX 4090) dado el tamaño sub-200 MB; el cuello de botella sería la latencia de secuencia de 256 tokens, no la memoria.
- Opciones de despliegue: ONNX Runtime (`onnxruntime-node` en la aplicación PorkiCoder v3.0.0+); el repositorio incluye pesos en safetensors y un grafo PyTorch (`library_name: pytorch`), por lo que también se puede cargar con Transformers u otros runners compatibles con safetensors; no se reporta compatibilidad específica con vLLM, llama.cpp, Ollama ni TGI (el modelo no está en GGUF).
- Latencia y throughput medidos: 45,0 ms p50 y 53,2 ms p95 por pasada local en CPU de Apple Silicon, en una única pasada de encoder que produce título, intención y embedding. No se publica throughput agregado ni número de tokens por segundo.

## Comparativa con modelos similares

| Aspecto | TabNamer-75M | Fine-tuned FLAN-T5-small (predecesor retirado) | Comentarios |
|---|---|---|---|
| Pesos preentrenados | Ninguno (`origin="random"`) | Google FLAN-T5-small + SFT | El modelo se entrena desde inicialización aleatoria |
| Parámetros totales | 75.222.144 | 76.961.152 | -2,26 % en total |
| Parámetros en cuerpo activo | 61.066.368 (81,2 %) | 44.060.000 (57,3 %) | +38,6 % en cuerpo activo |
| Embeddings + LM head | 14.155.776 (tied, 24.576 BPE) | 32.901.120 (no compartido, 32.128 SentencePiece) | Ahorro de 18,7M parámetros reasignados al transformer |
| Profundidad / anchura / cabezas | 10E / 4D · d=576 · 9h · d_ff=1536 (SwiGLU) | 6E / 6D · d=512 · 8h · d_ff=1024 | Asimetría adaptada a la tarea |
| Normalización / posición | RMSNorm + RoPE | LayerNorm + sesgo relativo | Cambio estructural |
| Salidas por pasada local | Título, intención, margen, top-3, embedding 576d | Sólo cadena de título | El modelo añade embedding y resumen de intención |
| Bundle ONNX | 172,81 MB | 253,0 MB | -80,2 MB |
| Licencia | Apache-2.0 | No disponible en la información proporcionada | — |
| Disponibilidad | [porkr/TabNamer-75M](https://huggingface.co/porkr/TabNamer-75M) | [porkr/porkicoder-tab-namer-77m](https://huggingface.co/porkr/porkicoder-tab-namer-77m) | Ambos en el Hub, aunque el segundo está retirado |

## Limitaciones y advertencias

- Sesgos: no se documentan evaluaciones específicas de sesgo de género, etnia o dominio. El entrenamiento mezcla trazas de agentes de código y prosa técnica, por lo que el vocabulario puede estar sesgado hacia ese tipo de contenido y hacia términos en inglés.
- Riesgo de alucinación: el modelo es un encoder-decoder pequeño (75M) entrenado desde cero; el autor reporta que la utilidad aislada queda 5-6 puntos por debajo del FLAN-T5-small ajustado en sustantivos raros fuera de distribución, lo que sugiere mayor probabilidad de títulos o intenciones imprecisos en entradas poco representadas.
- Idioma: exclusivamente inglés (`en`). No hay soporte declarado de castellano ni de otros idiomas; los títulos o intenciones generados a partir de entradas en castellano probablemente degradarán de forma significativa, aunque no hay medición publicada.
- Contexto: entradas limitadas a 256 tokens y salidas con límites duros (título ≤ 32 caracteres, intención en una línea). No es adecuado para tareas de razonamiento largo ni de generación libre.
- Licencia: Apache-2.0 permite uso comercial y modificación sin atribución obligatoria adicional ni restricciones de uso; se recomienda revisar el texto de licencia del paquete ONNX por si contuviera avisos adicionales (no detallados en la ficha).
- Límite de afirmación explícito ("claim boundary"): el lanzamiento es de pesos y evaluación abiertos, pero las trazas privadas de entrenamiento no se publican. Las comparativas publicadas contra FLAN-T5-small provienen de una evaluación con subagentes como jueces, no de benchmarks estándar como MMLU o HumanEval.
- Producción: la latencia de 45-53 ms está medida en CPU de Apple Silicon para el paquete ONNX `wf16`. En otras plataformas (Linux x86, ARM de servidor, GPU) no hay cifras publicadas y las latencias pueden variar. La inferencia en FP16 solo de pesos (`wf16`) requiere comprobar la precisión del hardware objetivo.
- El modelo se marca en la configuración de Hugging Face con `pipeline_tag: summarization` pero la etiqueta de inferencia es `inference: false` y no hay, al momento de la ficha, un widget operativo en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/porkr/TabNamer-75M
- Informe de investigación completo: https://porkicoder.com/research/tab-namer-75m-2026-11-27.html
- Aplicación de escritorio PorkiCoder: https://porkicoder.com
- Predecesor retirado (FLAN-T5-small ajustado): https://huggingface.co/porkr/porkicoder-tab-namer-77m
- Figura de comparativa y reasignación de parámetros: `figures/tabnamer-75m-hero.png` dentro del repositorio del modelo en el Hub
