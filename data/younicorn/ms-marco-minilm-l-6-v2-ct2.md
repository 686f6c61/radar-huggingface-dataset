# Younicorn/ms-marco-MiniLM-L-6-v2-CT2

## Resumen

ms-marco-MiniLM-L-6-v2-CT2 es una conversion al formato CTranslate2 del cross-encoder `cross-encoder/ms-marco-MiniLM-L6-v2`, publicada por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribucion optimizada para inferencia del conocido reranker de Sentence Transformers, pensada para integrarse en pipelines de recuperacion de informacion (RAG, busqueda semantica) donde la latencia y el consumo de memoria son criticos.

El modelo original es un transformer MiniLM de 6 capas entrenado como cross-encoder sobre el dataset MS MARCO para la tarea de reordenacion de pasajes. Recibe un par consulta-documento y devuelve una puntuacion de relevancia, lo que permite refinar los resultados de un retriever inicial (tipicamente bi-encoder o BM25). Su tamano reducido lo hace apto para despliegues en CPU o GPU de gama baja.

La aportacion concreta de esta version es el empaquetado en CTranslate2 con dos carpetas de pesos preconvertidos (`float16/` de 47 MB e `int8_float16/` de 25 MB) y la posibilidad de seleccionar el tipo de computo en tiempo de carga entre un amplio conjunto de opciones (float16, bfloat16, int8, int16 para CPU Intel, etc.). El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MiniLM (cross-encoder), 6 capas, derivado de `cross-encoder/ms-marco-MiniLM-L6-v2` |
| Parametros totales | no disponible (el modelo base MiniLM-L6 tiene del orden de 22,7 M de parametros, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (este ultimo para CPU Intel); dos carpetas almacenadas: `float16/` e `int8_float16/` |
| Idiomas soportados | no disponible (el modelo base esta orientado a ingles por el dataset MS MARCO) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un cross-encoder basado en MiniLM con 6 capas de transformer. A diferencia de un bi-encoder, que codifica consulta y documento por separado, el cross-encoder procesa ambos concatenados y produce una unica puntuacion de relevancia, lo que mejora la precision del ranking a costa de un mayor coste computacional por par evaluado. Por eso se emplea tipicamente en una segunda fase de reordenacion sobre un conjunto acotado de candidatos.

El entrenamiento original corresponde al modelo `cross-encoder/ms-marco-MiniLM-L6-v2` de Sentence Transformers, afinado sobre el dataset MS MARCO para la tarea de ranking de pasajes. Esta publicacion de Younicorn no aporta entrenamiento adicional: es una conversion de los pesos a CTranslate2. La innovacion practica es el empaquetado con dos variantes de pesos y la flexibilidad de seleccionar el tipo de computo al cargar, permitiendo elegir entre precision (float16) y tamano reducido (int8_float16, la mitad de descarga) segun el entorno de despliegue.

## Capacidades

- Reordenacion de pasajes (reranking): puntua la relevancia de un par consulta-documento para refinar resultados de un retriever.
- Busqueda semantica en dos fases: actua como segunda etapa tras BM25 o un bi-encoder.
- Puntuacion de similitud consulta-documento para filtrar candidatos en pipelines RAG.
- Inferencia optimizada mediante CTranslate2 con seleccion de tipo de computo en carga.
- Despliegue ligero en CPU (incluye soporte int16 para CPUs Intel) y en GPU.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo discriminativo de ranking, no generativo.
- Capacidades multilingues: no disponible; el modelo base esta entrenado sobre MS MARCO, principalmente en ingles.

## Casos de uso

- Reordenacion en pipelines RAG: tras recuperar los N documentos mas similares con un bi-encoder, el cross-encoder puntua cada par consulta-pasaje y reordena para enviar solo los mas relevantes al modelo generativo, reduciendo ruido y coste de contexto.
- Busqueda empresarial sobre documentacion interna: integrar el modelo como etapa de reranking en un buscador sobre wikis o repositorios, aprovechando su bajo coste en CPU para servir consultas concurrentes.
- Filtrado de candidatos en sistemas de preguntas y respuestas: puntuar pares pregunta-pasaje extraidos de un corpus para seleccionar la evidencia antes de la respuesta.
- Deduplicacion y seleccion de evidencia: puntuar multiples fragmentos recuperados y descartar los de baja relevancia antes de la sintesis.
- Despliegue en entornos con recursos limitados: la variante `int8_float16/` de 25 MB permite ejecutar el reranker en contenedores pequenos o en CPU sin GPU dedicada.
- Evaluacion offline de sistemas de recuperacion: usar las puntuaciones para medir y comparar la calidad de distintos retrievers sobre un conjunto de validacion.
- Servicio de ranking de baja latencia en produccion: al ser un modelo de 6 capas, el coste por par es bajo y encaja en una etapa de reordenacion sobre decenas de candidatos por consulta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; la variante `float16/` ocupa 47 MB en disco y la `int8_float16/` 25 MB, por lo que la huella en memoria es del orden de decenas de MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo no requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja lo ejecutan con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo, e incluso en CPU.
- Opciones de despliegue: CTranslate2 (formato nativo del repositorio); tambien puede usarse el modelo base original con Sentence Transformers o con frameworks compatibles con cross-encoders.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de un modelo de 6 capas, se espera baja latencia por par, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| ms-marco-MiniLM-L-6-v2-CT2 (este) | no disponible (base MiniLM-L6) | no disponible | Cross-encoder reranking | Apache 2.0 | CTranslate2 |
| cross-encoder/ms-marco-MiniLM-L6-v2 | no disponible (base MiniLM-L6) | no disponible | Cross-encoder reranking | Apache 2.0 | safetensors / PyTorch |
| Otros rerankers de la familia MiniLM (p. ej. variantes L-12) | no disponible | no disponible | Cross-encoder reranking | Apache 2.0 | safetensors / PyTorch |

La diferencia principal frente al modelo base es el formato y la optimizacion para inferencia (CTranslate2 con seleccion de computo en carga), no la calidad del ranking, que hereda del original. Frente a variantes de 12 capas, este modelo prioriza velocidad y tamano sobre precision.

## Limitaciones y advertencias

- Es un modelo discriminativo de ranking; no genera texto ni soporta instrucciones, tool calling ni razonamiento multi-paso.
- El modelo base esta entrenado sobre MS MARCO, predominantemente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Riesgo de sesgo heredado del dataset MS MARCO y de la distribucion de pasajes de entrenamiento.
- La puntuacion de relevancia es relativa al par evaluado; no debe interpretarse como probabilidad calibrada sin validacion.
- Al ser una conversion de terceros (usuario Younicorn, sin descargas ni likes registrados), conviene validar la fidelidad de los pesos frente al modelo original antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base original.
- No se documentan limitaciones de longitud de contexto; verificar el maximo soportado por el tokenizador del modelo base antes de procesar documentos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/ms-marco-MiniLM-L-6-v2-CT2
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Documentacion de CTranslate2: https://opennmt.net/CTranslate2/
- Sentence Transformers (cross-encoders): https://www.sbert.net/
