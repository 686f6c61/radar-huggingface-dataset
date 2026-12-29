# ZolMik2004/Lune-58M-V2

## Resumen

Lune-58M-V2 es un modelo experimental de lenguaje y vision desarrollado por ZolMik2004, publicado con licencia Apache 2.0 y compatible con la libreria `transformers` estandar. Se trata de un modelo hibrido de arquitectura `Qwen3_5ForConditionalGeneration` que combina un decodificador de 57,8 millones de parametros con un codificador visual opcional de 25,9 millones, sumando 83,7 millones de parametros totales, lo que lo situa en la categoria de modelos pequenos (small).

El modelo es la segunda iteracion de la serie Lune y se reconstruye desde cero sobre Lune-58M-Base mediante un pipeline de post-entrenamiento SFT, RL y destilacion con QAT. Las mejoras principales frente a V1 son la eliminacion del soporte de video (que en V1 funcionaba practicamente al azar), la simplificacion del razonamiento a un esquema binario (`off` o `xhigh`) con presupuesto configurable, la mejora notable en tareas de vision como ChartQA o TextVQA, y la incorporacion de datos especificos para salida JSON estricta, seguimiento de system prompt y flujos de herramientas al estilo MCP.

Su relevancia actual radica en demostrar que un modelo de menos de 100 millones de parametros puede cubrir conversacion multilingue (ruso e ingles), razonamiento paso a paso y vision sobre imagenes estaticas (graficos, documentos, OCR, VQA) con un coste de inferencia muy bajo. Es un proyecto individual, de caracter experimental, con un contexto de 16.384 tokens y un corte de conocimiento declarado en marzo de 2026 para ingles y septiembre de 2026 para ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (hibrida: atencion estandar + Gated DeltaNet, con codificador visual opcional) |
| Parametros totales | 83,7 millones (57,8M de lenguaje + 25,9M de vision) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | bfloat16 nativo; QAT con int4 (destilacion estilo Gemma-3) |
| Idiomas soportados | Ruso e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,2 GB) |

## Arquitectura y entrenamiento

El modelo usa la clase `Qwen3_5ForConditionalGeneration` de `transformers` sin codigo personalizado. La arquitectura es hibrida: combina atencion clasica con Gated DeltaNet, un mecanismo de atencion lineal que reduce el coste de modelado de secuencias largas. La parte de lenguaje tiene 57,8 millones de parametros y el codificador visual 25,9 millones. El modelo puede cargarse como modelo de lenguaje puro (`AutoModelForCausalLM`, 57,8M) o como modelo de vision-lenguaje (`AutoModelForImageTextToText`, 83,7M).

El pipeline de post-entrenamiento es SFT, seguido de RL y por ultimo destilacion con QAT (500 pasos de destilacion KL estilo Gemma-3 con el codificador visual congelado). Segun la model card, la QAT redujo el KL de validacion en int4 un 40,7 % (de 0,03631 a 0,02153) y mejoro ligeramente las metricas en precision completa. El razonamiento esta integrado en un bloque delimitado por etiquetas think, controlable mediante `reasoning_effort` (`off` o `xhigh`) y `reasoning_budget`. El entrenamiento de vision se centra exclusivamente en imagenes estaticas (graficos, documentos, OCR, VQA y descripciones detalladas), ya que el soporte de video se elimino respecto a V1.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Razonamiento paso a paso controlable mediante `reasoning_effort` (`off` o `xhigh`) y `reasoning_budget`.
- Vision-lenguaje sobre imagenes estaticas: graficos (ChartQA), documentos, OCR y preguntas visuales (TextVQA).
- Salida JSON estricta con datos de SFT y RL especificos.
- Seguimiento de instrucciones de system prompt.
- Uso de herramientas estilo MCP: `search`, `read_pages`, `calculator` y paginacion, con flujos multi-paso.
- Modo solo texto (cargando únicamente el modelo de lenguaje de 57,8M) o multimodo (con el codificador visual).
- Cuantizacion int4 optimizada mediante QAT.

## Casos de uso

- Atencion al cliente en ruso o ingles: conversaciones multi-turno con hasta 16.384 tokens de contexto, con modo `off` para respuestas rapidas y sin gasto de razonamiento.
- Extraccion de datos de documentos: OCR y VQA sobre recibos, facturas o tablas, devolviendo JSON estricto para integrarlo en pipelines de procesamiento.
- Interpretacion de graficos: responder preguntas sobre ChartQA sobre paneles o informes generados dinamicamente.
- Asistente con herramientas: flujos agenticos de busqueda y lectura de paginas (`search`, `read_pages`) y calculos (`calculator`) con paginacion, en entornos con recursos limitados.
- Prototipado en edge o en CPU: con 57,8M de parametros en texto y 83,7M totales, permite desplegar inferencia local sin GPU dedicada en prototipos de investigacion.
- Educacion y tutoria: razonamiento paso a paso (`xhigh`) en matematicas y tareas escolares en ruso o ingles.
- Evaluacion de calidad de modelos pequenos: banco de pruebas para tecnicas de QAT, destilacion y control de presupuesto de razonamiento en modelos sub-100M.

## Benchmarks y rendimiento

La informacion proporcionada incluye resultados parciales en tareas de vision. Los datos disponibles son los siguientes:

| Tarea | Lune-58M-V2 | Lune-58M (V1) | Nota |
|---|---|---|---|
| ChartQA | 21,30 | 3,1 (merge 0,7/0,3) | Mejora de aproximadamente 7x frente a V1 liberado |
| TextVQA | 13,07 | no disponible | `xhigh` |
| KL validacion int4 | 0,02153 | 0,03631 | Reduccion del 40,7 % con QAT |
| MGSM | no disponible | no disponible | La model card indica mejora tras QAT |
| Video | no soportado | 6/20 (none), 4/20 (high) | Modalidad eliminada en V2 |

No se han publicado resultados publicos en MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo en bfloat16 ocupa aproximadamente 0,17 GB (83,7M de parametros), por debajo de 1 GB de VRAM. En int4, la huella puede reducirse a menos de 0,1 GB.
- GPU recomendadas: cualquier GPU moderna con 1-2 GB de VRAM es suficiente; es completamente viable en GPU de consumo como RTX 3060, RTX 4090 o GPUs integradas con roca/soporte bfloat16.
- Tambien cabe en CPU, ya que el tamano del modelo es de 0,2 GB y puede ejecutarse con precisión reducida.
- Opciones de despliegue: `transformers` (via `AutoModelForImageTextToText` o `AutoModelForCausalLM` para solo texto), y en principio cualquier runtime compatible con `transformers` sin codigo personalizado. No se disponen de datos de integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| Lune-58M-V2 | 83,7M (57,8M LM + 25,9M vision) | 16.384 | Apache 2.0 | Multimodal estatico, ruso + ingles, reasoning binario, MCP-style tools |
| Lune-58M (V1) | 83,7M (misma base) | no disponible | Apache 2.0 | Incluye video (debil), reasoning de tres niveles, ChartQA 3,1 |
| Qwen2.5-VL-3B | 3B | 32.768 | Apache 2.0 (segun version) | Modelo multimodal mas grande, mejor rendimiento esperado |
| SmolVLM-256M | ~256M | 16.384 | Apache 2.0 | Alternativa open source de tamano similar y vision-lenguaje |

No se dispone de resultados comparativos directos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de un autor individual; no se han publicado benchmarks estandar amplios (MMLU, HumanEval, GSM8K).
- Conocimiento cubierto hasta marzo de 2026 (ingles) y septiembre de 2026 (ruso) segun la model card; puede fallar en hechos posteriores.
- Solo ruso e ingles; no hay soporte multilingue adicional.
- Vision limitada a imagenes estaticas; no hay soporte de video ni audio.
- Riesgo de alucinacion alto por su tamano (83,7M). Las respuestas sobre temas complejos deben verificarse.
- El modo `xhigh` por defecto consume mas tokens por respuesta; `reasoning_budget` puede mitigarlo pero no garantiza calidad.
- No se certifican sesgos especificos, pero al ser un modelo pequeno entrenado en gran medida con datos sinteticos y disponibles, se recomienda evaluar sesgos antes de uso en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como "experimental" y sin garantias.
- El tag `qat` indica cuantizacion int4 optimizada; no se documentan otras cuantizaciones oficiales.
- No se indica soporte con vLLM, llama.cpp u otros runtimes mas alla de `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/ZolMik2004/Lune-58M-V2
- Modelo base: https://huggingface.co/ZolMik2004/Lune-58M-Base
- Version anterior (V1): https://huggingface.co/ZolMik2004/Lune-58M
