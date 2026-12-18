# TNSA/NGen-5-5B-FP8

## Resumen

NGen-5 5B es un modelo de lenguaje de tipo transformer con backbone "looped" (recurrente en profundidad) desarrollado por TNSA, distribuido en formato FP8-E4M3 y publicado con licencia Apache 2.0. Aunque la nomenclatura comercial indica "5B", los metadatos del Hub reportan 4.169.800.704 parametros de pesos completos, coherente con la descripcion del autor de un modelo de 4,17B parametros.

Su principal singularidad tecnica es la Tri-Flux Attention (TFA), una ruta lateral recurrente de memoria constante O(1) inyectada en seis capas concretas, junto con un backbone de 22 capas fisicas repetidas dos veces (44 capas logicas) y pesos de embedding residual dedicados. El modelo declara una ventana de contexto de 524K tokens, lo que lo situa en la gama de contexto largo, y soporta ingles e hindi.

Es relevante ahora porque propone una arquitectura alternativa a los transformers densos convencionales que combina repeticion de capas, attention hibrida y cuantizacion FP8 nativa, con integracion declarada en Ollama y en el ecosistema Transformers mediante codigo remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" NGen5OW: 22 capas fisicas x 2 loops (44 capas logicas), GQA (48Q / 8KV, head_dim=128), Tri-Flux Attention (TFA) en capas [3, 7, 11, 15, 19, 21] |
| Parametros totales | 4.169.800.704 (~4,17B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 524K tokens (segun el autor) |
| Tipos de cuantizacion | FP8-E4M3 (checkpoint publicado, ~5,19 GB) |
| Idiomas soportados | Ingles (en) e hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con codigo personalizado (`custom_code`), compatible con OpenArchX y PyTorch |

## Arquitectura y entrenamiento

El modelo emplea el backbone NGen5OW, un transformer con repeticion de capas: 22 capas fisicas que se ejecutan en dos pasadas para dar 44 capas logicas, lo que reduce el numero de parametros fisicos sin reducir la profundidad efectiva. La atencion usa Grouped Query Attention con 48 cabezas de consulta y 8 de clave/valor (head_dim de 128). Sobre esa base se anade Tri-Flux Attention, una ruta lateral recurrente de memoria constante O(1) inyectada en las capas 3, 7, 11, 15, 19 y 21, que aporta unos 453M de parametros adicionales. Ademas, el modelo incorpora `model.extra_embed_tokens`, un conjunto de embeddings residuales dedicados de unos 510M de parametros que se integran mediante compuerta en el flujo residual de entrada.

El autor implementa la arquitectura en dos ficheros: `modeling_ngen5_ow.py` (OpenArchX) y `modeling_ngen5_ow_torch.py` (PyTorch). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion figura como no disponible. Si se publican deltas de ajuste fino sobre un checkpoint previo ("Pre-Tune Checkpoint") en las metricas de perplejidad, lo que sugiere al menos una fase de ajuste posterior al preentrenamiento, aunque no se especifica su naturaleza.

## Capacidades

- Generacion de texto conversacional en ingles e hindi.
- Razonamiento con modo "thinking": los ejemplos de la model card muestran respuestas que incluyen etiquetas think antes del contenido final.
- Generacion de codigo: la model card incluye un ejemplo de funcion Python para encontrar el substring palindromico mas largo en O(n^2).
- Ventana de contexto muy amplia (524K tokens declarados), adecuada para documentos largos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Integracion declarada con Ollama y con Transformers mediante `trust_remote_code`.

## Casos de uso

- Analisis de documentos extensos: con una ventana declarada de 524K tokens, el modelo puede procesar contratos, informes tecnicos o bases de codigo completas en una sola pasada sin troceado, lo que simplifica pipelines de resumen y extraccion de informacion.
- Asistente conversacional bilingue ingles-hindi: el soporte nativo de ambos idiomas permite desplegar atencion al cliente o asistentes internos para mercados de India y usuarios angloparlantes sin modelos auxiliares de traduccion.
- Generacion de codigo asistida: el modelo produce funciones Python con explicacion del razonamiento (etiquetas think), util en entornos de desarrollo que requieren justificar decisiones de implementacion.
- Razonamiento con traza explicita: el modo thinking permite auditar el proceso de razonamiento en tareas de analisis, util para revision humana en dominios regulados.
- Despliegue en infraestructura modesta: al estar cuantizado en FP8-E4M3 (~5,19 GB de checkpoint), puede servirse en una unica GPU consumer de gama alta o en entornos con VRAM limitada, reduciendo costes frente a modelos densos de mayor tamano.
- Evaluacion de arquitecturas de contexto largo: como modelo de investigacion con TFA y backbone looped, sirve para experimentar con tecnicas de memoria constante en tareas de recuperacion sobre contextos muy largos.
- Prototipado rapido via Ollama: la etiqueta `ollama` sugiere soporte para ejecucion local sencilla, adecuado para pruebas de concepto en estaciones de trabajo.

## Benchmarks y rendimiento

| Benchmark | Pre-Tune Checkpoint | NGen-5 5B (Final) | Delta |
|---|---|---|---|
| ARC-Challenge (50Q Acc %) | 42,0 | 42,0 | +0,00 |
| Fable-5.1 Reasoning PPL (held-out, menor es mejor) | 288,462 | 9,268 | -279,19 |
| WikiText-2 PPL (menor es mejor) | 57,396 | 29,852 | -27,54 |

No se han publicado en la informacion disponible resultados de benchmarks estandar adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos de referencia. La model card solo reporta los tres valores de la tabla anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8-E4M3 ocupa ~5,19 GB; con overhead de activaciones y cache KV para contexto largo, se estima un minimo de 8-10 GB para contextos cortos y bastante mas para contextos cercanos a 524K tokens.
- GPU recomendadas: GPU con soporte FP8 nativo (H100, H200, L40S) para maximo rendimiento; A100 (sin FP8 nativo) puede ejecutar el modelo con conversion o dequantizacion; RTX 4090 (24 GB) es suficiente para el checkpoint en FP8 con contextos moderados.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con contextos reducidos; en GPUs de 8 GB requeriria cuantizacion adicional no publicada.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, OpenArchX (`modeling_ngen5_ow.py`), Ollama (segun las etiquetas del repositorio). vLLM, TGI y llama.cpp no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NGen-5 5B (FP8) | ~4,17B | 524K (declarado) | Apache 2.0 | Hugging Face, Ollama (etiqueta) |
| Alternativas de ~4-7B | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables concretos con los que contrastar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; el entrenamiento en ingles e hindi puede introducir sesgos culturales especificos de esos idiomas.
- Riesgo de alucinacion: no se reportan evaluaciones de factualidad; los ejemplos de la model card muestran respuestas truncadas en el modo thinking, lo que sugiere posibles problemas de longitud o coherencia en generaciones largas.
- Limitaciones de idioma: solo se declaran ingles e hindi; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor y debe auditarse antes de usarlo en produccion.
- Caveats para produccion: la arquitectura es experimental (backbone looped, TFA, embeddings residuales dedicados) y el repositorio tiene muy poca traccion (49 descargas, 0 likes al momento de la consulta), por lo que el soporte comunitario y la madurez del ecosistema son limitados. Los benchmarks publicados son escasos y no incluyen evaluaciones estandar de razonamiento o codigo. La ventana de 524K tokens esta declarada por el autor pero no verificada en la informacion disponible. El checkpoint FP8 requiere hardware con soporte adecuado o conversion previa.

## Enlaces

- Hugging Face: https://huggingface.co/TNSA/NGen-5-5B-FP8
- Repositorio base referenciado en la model card: https://huggingface.co/TNSA/NGen-5-5B
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
