# zyMaViewer/Recurrent-OLMo-2-DFlash2

## Resumen

Recurrent-OLMo-2-DFlash2 es un modelo borrador (draft) de decodificación especulativa entrenado para acelerar la inferencia de `smcleish/Recurrent-OLMo-2-0425-train-recurrence-32`, un transformer recurrente de tipo looped derivado de OLMo 2. Lo desarrolla zyMaViewer y se publica junto al trabajo LoopAhead, descrito en el paper "Meet the Future Halfway: Foresight-Guided Speculative Decoding for Looped Transformers" (arXiv:2611.40037). No es un modelo generativo autónomo: su función es proponer tokens que el modelo objetivo verifica en profundidad.

El borrador tiene 419.013.888 parámetros en 5 capas con tamaño oculto 2048, y comparte los embeddings de tokens y la cabeza de lenguaje del modelo objetivo. Tras un token ancla, propone siete tokens en paralelo (bloque de 8) que el objetivo de profundidad completa verifica, aprovechando las 32 iteraciones recurrentes del target (200 capas desenrolladas).

Su relevancia es práctica: en la evaluación del autor sobre una RTX 3090 logra una aceleración media de 3,65× frente a decodificación autorregresiva, con picos de 4,32× en HumanEval+, manteniendo una tasa de aceptación media (MAT) de 4,52 tokens por paso de verificación. Es un componente de infraestructura para servir modelos recurrentes, no un modelo para uso directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 draft (transformer de 5 capas) para decodificacion especulativa sobre target recurrente/looped |
| Parametros totales | 419.013.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como modelo autonomo; el target usa limites de generacion/contexto de 1.024/2.048 tokens en evaluacion |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, 0,838 GB) |

## Arquitectura y entrenamiento

El borrador es un transformer de 5 capas con hidden size 2048 que comparte los embeddings de tokens y la cabeza de lenguaje del target. Incorpora convolución con kernel 2 y tamaño de grupo 16, y un selector de candidatos con rango 256 y top-k 16. Opera en bloques de 8 tokens: un ancla más siete propuestas generadas en paralelo. Las características se extraen de cinco capas del target desenrollado (salidas de decoder zero-based en `[1, 50, 99, 148, 197]`), sobre un target con 32 loops y 200 capas desenrolladas.

El entrenamiento usa el target congelado para generar continuaciones sobre 20.000 prompts de entrenamiento y 256 prompts de validación disjuntos, provenientes de Alpaca, CodeAlpaca y el split de entrenamiento de GSM8K; las respuestas fuente se descartan. La generación usa temperatura 0, semilla 1234, EOS normal y límites de 1.024/2.048 tokens. SpecForge entrena el borrador durante 16.000 actualizaciones AdamW con batch efectivo 8, learning rate 0,0006, 4% de warmup, gradient clipping a 1,0 y 512 anclas. El objetivo combina pérdida de tokens `lk_lambda`, pérdida del selector (coeficiente 1) y ponderación D-PACE (alpha 0,5). La validación cada 1.000 actualizaciones selecciona el paso 15.000 por máximo `eval/simulated_acc_len`.

## Capacidades

- Decodificación especulativa: propone siete tokens en paralelo tras un ancla para que el target los verifique.
- Aceleración de inferencia sobre transformers recurrentes/looped, no sobre transformers estándar.
- Integración con SGLang mediante el ejemplo de carga que registra el target recurrente completo y captura las cinco capas de características entrenadas.
- Verificación nativa en SGLang con CUDA Graph.
- Generación de texto en inglés heredada del target (Alpaca, CodeAlpaca, GSM8K como dominios de entrenamiento).
- No soporta tool calling, agentes, visión ni audio de forma nativa; depende de las capacidades del target.
- No es un modelo autónomo: requiere cargarse junto al checkpoint objetivo.

## Casos de uso

- Servicio de inferencia de OLMo 2 recurrente en producción: se despliega junto al target en SGLang para reducir la latencia de decodificación en aproximadamente 3,65× de media, lo que abarata el coste por token servido.
- Generación de código asistida: con 4,32× de aceleración en HumanEval+ y MAT de 5,13, es adecuado para completar código en IDE o pipelines de CI/CD donde la latencia importa.
- Razonamiento matemático por lotes: 2,94× en MATH500 y 3,73× en GSM8K permiten procesar grandes volúmenes de problemas aritméticos con menor tiempo de GPU.
- Evaluación de modelos recurrentes: sirve como referencia para medir el impacto de la decodificación especulativa guiada por foresight en arquitecturas looped.
- Investigación en decodificación especulativa: el par target+draft y el código de LoopAhead permiten reproducir experimentos y comparar variantes de borradores.
- Despliegue en hardware de consumo: al ser un borrador de 0,8 GB en BF16, cabe junto al target en GPUs como la RTX 3090 usada en la evaluación, habilitando prototipos de bajo coste.
- Chatbot de dominio inglés con contexto de hasta 2.048 tokens: hereda el comportamiento conversacional del target con menor latencia.

## Benchmarks y rendimiento

Evaluación con decodificación greedy en RTX 3090, EOS normal y paradas por tarea, límites de generación/contexto de 1.024/2.048. HumanEval+ usa 164 prompts; el resto, 128. La referencia autorregresiva (AR) usa cinco prompts por tarea en el mismo backend y GPU.

| Benchmark | Aceleracion sobre AR | MAT |
|---|---:|---:|
| HumanEval+ | 4,32× | 5,13 |
| MBPP+ | 4,29× | 4,99 |
| MATH500 | 2,94× | 3,84 |
| BBH | 2,99× | 4,16 |
| GSM8K | 3,73× | 4,49 |
| Media | 3,65× | 4,52 |

MAT se define como tokens decodificados divididos por pasos de verificación. Los valores de precisión completa están en `benchmark_results.csv` del repositorio.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 0,84 GB en BF16 (0,838 GB de pesos).
- VRAM total: la del target recurrente (32 loops, 200 capas desenrolladas) más el borrador; el dato exacto del target no está disponible en la información proporcionada.
- GPU validadas: RTX 3090 en la evaluación del autor; se espera funcionamiento en A100, H100 y otras GPUs con soporte de CUDA Graph.
- Cabe en GPU de consumo junto al target si la VRAM total lo permite; no se documenta el requisito mínimo del target.
- Despliegue: SGLang con el ejemplo `examples/dflash2/serve.py` y `--speculative-draft-model-path`. No se documentan opciones para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: la aceleración media es 3,65× sobre AR; no se publican tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Recurrent-OLMo-2-DFlash2 | 419 M (draft) | no disponible (target 2.048 en eval) | Draft especulativo para target recurrente | Apache 2.0 | Hugging Face, 36 descargas |
| Recurrent-OLMo-2-0425-train-recurrence-32 (target) | no disponible | no disponible | Modelo generativo recurrente | no disponible en la informacion | Hugging Face |
| Borradores EAGLE/Medusa tipicos | cientos de M | depende del target | Draft especulativo para transformers estandar | variable | variable |
| DFlash2 (Inco AI) | no disponible | no disponible | Metodo de drafting paralelo | no disponible | blog y codigo |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el target `smcleish/Recurrent-OLMo-2-0425-train-recurrence-32` no genera texto útil.
- Solo inglés; no se documentan capacidades multilingües.
- Riesgo de alucinación heredado del target; el borrador no corrige errores factuales, solo propone tokens que el target verifica.
- Sesgos desconocidos: no se documenta análisis de sesgos ni composición demográfica del dataset.
- Entrenado sobre Alpaca, CodeAlpaca y GSM8K, por lo que su aceptación puede degradarse fuera de esos dominios (código, matemáticas, instrucciones generales).
- La aceleración depende del hardware y del backend; los 3,65× se midieron en una RTX 3090 con SGLang, no son extrapolables sin validación.
- Licencia Apache 2.0 permite uso comercial del borrador, pero debe verificarse la licencia del target antes de producción.
- Repositorio con 36 descargas y 0 likes: ecosistema pequeño, poca validación externa.
- Requiere SGLang con soporte del target recurrente y CUDA Graph; otros backends no están documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zyMaViewer/Recurrent-OLMo-2-DFlash2
- Modelo objetivo: https://huggingface.co/smcleish/Recurrent-OLMo-2-0425-train-recurrence-32
- Paper: https://arxiv.org/abs/2611.40037
- Codigo LoopAhead: https://github.com/whucs21Mzy/loopahead
- Guia de entrenamiento DFlash2: https://github.com/whucs21Mzy/loopahead/blob/main/docs/dflash2.md
- Ejemplo de inferencia SGLang: https://github.com/whucs21Mzy/loopahead/tree/main/examples/dflash2
- Blog DFlash 2 (Inco AI): https://inco.ai/blog/dflash2/
