# suraj-ranganath/sys1-extract-4b-v3

## Resumen

System One 4B es un modelo de extraccion de informacion guiada por esquema (schema-guided extraction) desarrollado por Suraj Ranganath como fine-tuning de Qwen/Qwen3.5-4B. Su proposito es convertir un documento, una pregunta y un JSON Schema en un unico objeto JSON valido, resolviendo el problema de obtener salidas estructuradas y verificables a partir de texto no estructurado (facturas, extractos, pedidos, nominas, transcripciones de llamadas y reuniones). Fue la participacion mas rapida del autor en el Interfaze System One Extraction Challenge celebrado en Bengaluru en diciembre de 2026.

El modelo parte de una arquitectura multimodal image-text-to-text de Qwen3.5 con 4.539.265.536 parametros, pero el checkpoint publicado se usa en modo solo texto (`--language-model-only` en vLLM) y esta especializado en extraccion en ingles. La relevancia practica esta en su equilibrio entre latencia y precision: 1,24 s de media por peticion en el conjunto de desarrollo del autor (98 documentos), con el 98/98 de respuestas validas frente al esquema, y un peso en disco de 5,51 GB gracias a la conversion parcial a FP8.

El checkpoint se publica bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con transformers y vLLM. No es un modelo de proposito general: es una herramienta de extraccion estructurada afinada con LoRA en dos rondas sobre datos sinteticos generados por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.5-4B), usada en modo solo texto |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 49.152 tokens configurados en la receta de vLLM; contexto nativo de la base: 262.144 tokens (no evaluado por el autor) |
| Tipos de cuantizacion | FP8 en bloque (200 matrices de proyeccion de texto convertidas a bloques 128x128 con activaciones dinamicas); resto de pesos en BF16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5,51 GB en 5 shards) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer multimodal de tipo image-text-to-text con 4.539 millones de parametros. El fine-tuning se realizo en dos rondas de LoRA solo sobre el asistente (assistant-only LoRA), con rango 16, alpha 32, dropout cero, optimizador AdamW, tamano de lote efectivo de 8 tras acumulacion, semilla 42 y entropia cruzada sobre la finalizacion del JSON y el token de fin. La primera ronda (extraccion amplia) uso 1.024 ejemplos durante 128 pasos con tasa de aprendizaje 2,5e-5 en una H200; la segunda (contrastes dirigidos y revision) uso 432 ejemplos durante 54 pasos con tasa 1,2e-5 en una H100. El entrenamiento completo duro 6 minutos y 6 segundos, excluyendo preparacion, fusion de adaptadores, evaluacion y exportacion.

Los datos de entrenamiento son documentos sinteticos con objetivos calculados en Python, cubriendo facturas, extractos, pedidos, nominas, llamadas y reuniones. La segunda ronda incluyo 256 ejemplos emparejados, 128 ejemplos independientes y 48 ejemplos de reunion, disenados para contrastes finos como la cancelacion de una linea de un pedido activo frente a la sustitucion del pedido completo, o la linea con mayor precio unitario frente a la de mayor importe imponible. Los documentos de practica del reto y sus respuestas se excluyeron del entrenamiento, y no se usaron registros de entrenamiento del Structured Output Benchmark. Tras fusionar los adaptadores, se convirtieron 200 matrices de proyeccion de texto a FP8 en bloque 128x128 con activaciones dinamicas, dejando el resto en BF16, de modo que no es necesario cargar ningun adaptador por separado.

## Capacidades

- Extraccion de informacion guiada por JSON Schema: dado un documento, una pregunta y un esquema, devuelve un unico objeto JSON valido.
- Generacion de salida estructurada con restricciones de esquema (schema-constrained output), limitada a 2.048 tokens en la receta recomendada.
- Comprension de documentos en ingles: facturas, extractos bancarios, pedidos, nominas y transcripciones con etiquetas de hablante.
- Procesamiento de texto plano, salida de OCR y transcripciones etiquetadas por hablante.
- Modo de pensamiento desactivado por defecto en la plantilla de chat (el autor recomienda thinking desactivado y temperatura cero).
- Compatibilidad con tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible; el modelo esta disenado para una unica pasada de extraccion.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Vision y audio nativos: la arquitectura base es image-text-to-text, pero el autor indica que las imagenes crudas y el audio crudo quedaron fuera de su evaluacion y la receta de despliegue usa `--language-model-only`.

## Casos de uso

- Extraccion de campos de facturas en un pipeline contable: el modelo recibe el texto de la factura (o su salida de OCR) y un JSON Schema con campos como numero, fecha, base imponible, IVA y total, y devuelve el objeto JSON listo para insertar en una base de datos. La validacion 98/98 frente al esquema en el conjunto de desarrollo lo hace adecuado para procesos donde una respuesta mal formada romperia el pipeline.
- Procesamiento de nominas y extractos bancarios: con una latencia mediana de 0,99 s por peticion, se puede procesar un lote de cientos de documentos en minutos en una sola GPU, extrayendo lineas de concepto, periodos y retribuciones con el esquema definido por el equipo financiero.
- Analisis de transcripciones de llamadas y reuniones: el modelo acepta transcripciones etiquetadas por hablante y extrae compromisos, fechas implicitas y acciones acordadas. El autor advierte que la precision en transcripciones es la mas baja (32,2% en el reto), por lo que es adecuado como primer paso con revision humana.
- Revision de pedidos y cambios comerciales: los contrastes de entrenamiento (cancelar una linea frente a sustituir el pedido completo, linea de mayor precio unitario frente a mayor importe imponible) lo hacen util para sistemas de gestion de pedidos que necesitan distinguir operaciones ambiguas sobre lineas de producto.
- Servicio de extraccion como API interna: el despliegue con vLLM (`vllm serve`, `--max-model-len 49152`, `--max-num-seqs 1`) permite exponer un endpoint compatible con OpenAI para que aplicaciones internas envien documento, pregunta y esquema y reciban JSON.
- Enriquecimiento de datos para busqueda y analitica: convertir documentos no estructurados en registros JSON validados por esquema antes de indexarlos en un almacen analitico, aprovechando la salida restringida por esquema para evitar campos inventados.
- Clasificacion y extraccion en formularios de atencion al cliente: dado un correo o formulario y un esquema de incidencia, extraer categoria, producto, fecha y descripcion estructurada para enrutar el ticket.

## Benchmarks y rendimiento

Resultados oficiales del Interfaze System One Extraction Challenge (evaluacion oculta del organizador, variante privada del Structured Output Benchmark, con calidad ponderada al 90% y velocidad al 10%):

| Resultado oficial | Este 4B | Mixed 9B (mismo autor) |
|---|---:|---:|
| Puntos del evento | 74,30 | 74,82 |
| Calidad de benchmark | 73,99% | 75,63% |
| Precision de valores | 60,8% | 65,0% |
| Precision de valores en email | 81,7% | 85,9% |
| Precision de valores en OCR | 63,1% | 67,5% |
| Precision de valores en transcripcion | 32,2% | 35,3% |
| Shards de pesos | 5,51 GB | 11,91 GB |

Latencia medida por el autor en un conjunto de desarrollo propio de 98 documentos, una peticion cada vez, sobre una Modal RTX PRO 6000 con vLLM 0.29.0, restricciones de esquema y prefix caching desactivados (el cronometro incluye formateo y generacion, excluye carga del modelo y red):

| Conjunto de desarrollo | Media | Mediana | p95 | Esquema valido |
|---|---:|---:|---:|---:|
| 4B | 1,24 s | 0,99 s | 2,68 s | 98/98 |
| 9B | 1,90 s | 1,51 s | 4,27 s | 98/98 |

El 4B empleo aproximadamente un 35% menos de tiempo por peticion que el 9B mixto en la misma carga de trabajo, mientras que el 9B aventajo al 4B en 4,2 puntos porcentuales de precision de valores en el reto. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 5,51 GB en disco (FP8 parcial + BF16); con la cache KV para 49.152 tokens de contexto se recomienda al menos 16-24 GB de VRAM, aunque el autor no publica una cifra exacta.
- GPU recomendadas: el autor ejecuto la inferencia en una RTX PRO 6000 (Modal) y el entrenamiento en H200 y H100. Se requiere una GPU con soporte FP8 para el despliegue tal como esta publicado.
- GPU de consumo: cabe en tarjetas consumer con 16 GB o mas (por ejemplo RTX 4090 o RTX 5080) siempre que soporten FP8; en GPUs sin FP8 nativo habria que reconvertir los pesos a BF16, lo que aumenta el uso de memoria.
- Opciones de despliegue: vLLM 0.29.0 es la opcion documentada (`vllm serve suraj-ranganath/sys1-extract-4b-v3 --revision 56daf22d7a791abea802fb4c0a678464b680cc19 --host 127.0.0.1 --dtype bfloat16 --language-model-only --max-model-len 49152 --max-num-seqs 1`). Tambien es compatible con la libreria transformers. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 1,24 s de media y 0,99 s de mediana por peticion en una RTX PRO 6000 con `--max-num-seqs 1` y temperatura cero; el autor no reporta throughput agregado con concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el reto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sys1-extract-4b-v3 | 4.539 M | 49.152 configurados (262.144 nativos de la base) | 74,30 puntos; 60,8% precision de valores; 1,24 s/peticion | Apache 2.0 | Hugging Face |
| sys1-extract-9b-mix (mismo autor) | No disponible | No disponible | 74,82 puntos; 65,0% precision de valores; 1,90 s/peticion | No disponible en la informacion | Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | No disponible | 262.144 tokens nativos | No disponible | No disponible en la informacion | Hugging Face |

El 4B se posiciona como la variante rapida y ligera frente al 9B mixto del mismo autor, con una diferencia de 0,52 puntos en la puntuacion oficial del evento y 4,2 puntos en precision de valores, a cambio de un 35% menos de tiempo por peticion y menos de la mitad de peso en disco. Frente al modelo base Qwen3.5-4B, la diferencia es de especializacion: el fine-tuning anade la capacidad de producir JSON valido contra un esquema concreto, a costa de perder generalidad fuera de la tarea de extraccion.

## Limitaciones y advertencias

- Riesgo de alucinacion y errores de calculo: el propio autor advierte que una respuesta sintacticamente valida puede contener calculos incorrectos u omitir una fecha implicita; recomienda revisar importes, revisiones, nombres y fechas contra la fuente.
- Precision baja en transcripciones: la precision de valores en transcripciones es del 32,2%, muy inferior a la de email (81,7%) y OCR (63,1%); no es adecuado para extraccion automatica sin revision en ese tipo de documento.
- Cobertura de evaluacion limitada: las imagenes crudas, el audio crudo y el contexto nativo completo de 262.144 tokens quedaron fuera de la evaluacion del autor; el uso multimodal no esta validado.
- Idioma: el modelo esta afinado y documentado solo para ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que conviene verificar antes de un despliegue comercial.
- Configuracion de despliegue sensible: la receta usa temperatura cero, thinking desactivado, salida limitada a 2.048 tokens y `--max-num-seqs 1`; no hay datos publicados sobre comportamiento con concurrencia alta ni con otros parametros de muestreo.
- Modelo de nicho: no es un modelo de proposito general; fuera de la extraccion guiada por esquema su calidad no esta caracterizada.
- Adopcion muy baja: 53 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suraj-ranganath/sys1-extract-4b-v3
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 9B del mismo autor: https://huggingface.co/suraj-ranganath/sys1-extract-9b-mix
- Codigo fuente y evaluacion: https://github.com/suraj-ranganath/sys-1-extraction
- Receta de entrenamiento: https://github.com/suraj-ranganath/sys-1-extraction/blob/main/docs/training.md
- Datos de latencia por tipo de documento: https://github.com/suraj-ranganath/sys-1-extraction/blob/main/experiments/latency.json
- Reto Interfaze System One Extraction Challenge: https://interfaze.ai/challenges/system-1-extraction-challenge-blr-2026
- Leaderboard del reto: https://interfaze.ai/challenges/system-1-extraction-challenge-blr-2026#leaderboard
- Structured Output Benchmark: https://interfaze.ai/leaderboards/structured-output-benchmark
- Documentos de practica del reto: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Documentacion de vLLM: https://docs.vllm.ai/en/v0.29.0/cli/serve/
- Perfil del autor: https://huggingface.co/suraj-ranganath
- Licencia: https://huggingface.co/suraj-ranganath/sys1-extract-4b-v3/blob/main/LICENSE
