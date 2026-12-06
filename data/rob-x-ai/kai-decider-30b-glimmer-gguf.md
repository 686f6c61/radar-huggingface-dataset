# rob-x-ai/kai-decider-30b-glimmer-GGUF

## Resumen

kai-decider-30b-glimmer GGUF es la cuantizacion en formato GGUF del modelo kroonen-ai/kai-decider-30b-glimmer, un modelo de decision disenado para leer un estado (texto libre o JSON) y un conjunto de preguntas tipadas (`choice`, `noul`, `score`) y devolver una probabilidad para cada opcion. No es un modelo generativo de texto al uso: su pipeline declarado es text-classification y su interfaz nativa es el endpoint `/v1/systemone`, que acepta el estado y las preguntas y devuelve las probabilidades por opcion.

El modelo cuenta con 27.854.794.240 parametros reales (segun los safetensors del modelo base) y se distribuye unicamente en ingles. Esta version la publica el usuario rob-x-ai como cuantizacion lista para llama.cpp y Ollama, con dos ficheros (Q8_0 de 29,6 GB y Q4_K_M de 16,9 GB) que ya incorporan la plantilla de decision (`tokenizer.chat_template.systemone`) y las claves `decision.*`, incluidas las temperaturas por tipo de pregunta (choice 1.01, noul 0.856, score 1.16).

La relevancia de esta ficha esta en que el modelo no es un LLM conversacional generico, sino una pieza de infraestructura para sistemas de decision estructurada: clasificacion de tickets, enrutado por intencion, verificacion de afirmaciones o moderacion, con salidas probabilisticas por opcion en lugar de texto libre. La licencia es `muse-spark-open` (no Apache-2.0 pese a que el modelo base meta-modelos/Muse-Glimmer-30B si lo sea), lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 27,85 mil millones de parametros; arquitectura concreta no especificada en la informacion) |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de llama-server con `-c 65536`) |
| Tipos de cuantizacion | Q8_0 (29,6 GB) y Q4_K_M (16,9 GB) |
| Idiomas soportados | ingles (`en`) |
| Licencia | muse-spark-open (derivada de Muse Spark Open; el modelo base meta-modelos/Muse-Glimmer-30B es Apache-2.0) |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (transformer denso, MoE u otra variante); solo se conoce el recuento de parametros (27.854.794.240) y el hecho de que es un modelo de decision con salida probabilistica por opcion, no un generador de texto. La model card remite a la ficha del modelo base kroonen-ai/kai-decider-30b-glimmer para los datos de entrenamiento, sin reproducirlos aqui.

El aspecto mas relevante del entrenamiento documentado es el control de contaminacion de benchmarks. Antes del entrenamiento, cada fila se contrasto contra cada item de los benchmarks publicos reportados (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y toda la suite Decision Index 0.3, incluidos benchmarks retirados) mediante hash exacto, MinHash de near-duplicates (5-gramas de caracteres, umbral 0,7) y cualquier secuencia compartida de 13 palabras. Se descartaron 45.385 filas. Persiste solapamiento a nivel de fuente: el mix de entrenamiento contiene ejemplos de datasets publicos de los que derivan esos benchmarks (ARC, BANKING77, CLINC150, CUAD, GoEmotions, MASSIVE, MedQA, SQuAD 2.0, UltraFeedback, xLAM, entre otros), por lo que las puntuaciones en esos benchmarks no son zero-shot a nivel de dataset. Los benchmarks construidos (Typed Decisions, OpenDecisions, JevBench y el track principal de DecisionPivot) no declaran dataset upstream.

## Capacidades

- Decision estructurada: recibe un estado y preguntas tipadas y devuelve una probabilidad por opcion.
- Preguntas de tipo `choice`: seleccion entre un conjunto de opciones con criterios definidos (por ejemplo, enrutado a equipos).
- Preguntas de tipo `noul`: respuesta binaria o de umbral (por ejemplo, "se solicita reembolso").
- Preguntas de tipo `score`: puntuacion probabilistica sobre una escala.
- Clasificacion de texto e intencion: pipeline declarado text-classification.
- Soporte de estado en texto libre o JSON (campos de string del JSON tratados como parte del estado).
- Integracion nativa con llama.cpp y Ollama mediante el endpoint `/v1/systemone`, sin Modelfile.
- Temperaturas por tipo de pregunta preconfiguradas en el propio fichero GGUF.
- Capacidades multilingues: limitadas al ingles.
- No se documentan tool calling generativo, modo thinking, vision ni audio; el modelo es de decision, no conversacional.

## Casos de uso

- Enrutado de tickets de soporte: con una pregunta `choice` y criterios como billing, shipping o tech, el modelo devuelve la probabilidad de cada equipo para el estado del ticket; el sistema deriva al de mayor probabilidad o escala si la distribucion es ambigua.
- Deteccion de solicitud de reembolso: una pregunta `noul` ("Is a refund requested?") sobre el texto del ticket permite activar el flujo de devolucion con umbral calibrado, como muestra el ejemplo de la model card.
- Clasificacion de intencion en atencion al cliente: con el endpoint `/v1/systemone` y un conjunto de opciones de intencion, se obtiene una distribucion sobre todas las intenciones, util para enrutado y para medir confianza.
- Moderacion de contenido: preguntas `score` o `noul` sobre toxicidad, spam o sentimiento permiten obtener una probabilidad por categoria en lugar de una etiqueta rigida.
- Verificacion de afirmaciones en RAG: dado un estado con contexto y afirmacion, una pregunta tipada devuelve la probabilidad de que la afirmacion este soportada, para filtrar respuestas antes de mostrarlas.
- Extraccion de decisiones en contratos o documentos: con estado JSON y preguntas `choice` sobre clausulas, se obtiene la probabilidad por clausula aplicable, integrable en pipelines de revision documental.
- Priorizacion y triaje en produccion: al devolver probabilidades por opcion, permite definir umbrales de confianza y derivar a revision humana los casos de baja certeza, en lugar de forzar una etiqueta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona los benchmarks usados para evaluacion (Typed Decisions, OpenDecisions, JevBench public tiers, DecisionPivot, BEV y la suite Decision Index 0.3) y el proceso de deduplicacion, pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 30 GB con Q8_0 y unos 17 GB con Q4_K_M, mas overhead de contexto; con 65.536 tokens de contexto el consumo de KV cache anade varios GB adicionales.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para Q8_0 con contexto largo; para Q4_K_M, una RTX 4090 (24 GB) o RTX A6000 (48 GB) puede alojar los pesos, aunque el contexto completo de 65.536 tokens puede requerir offloading parcial.
- Cabe en GPU de consumo: Q4_K_M (16,9 GB) entra en RTX 4090 de 24 GB; Q8_0 (29,6 GB) no cabe en ninguna GPU de consumo actual de 24 GB.
- Opciones de despliegue: llama.cpp (llama-server, build b12973 o posterior) y Ollama (v0.40.21 o posterior) con el endpoint `/v1/systemone`. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos de decision con salida probabilistica por opcion tipada) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta cobertura multilingue.
- No es un modelo generativo: no produce texto libre, tool calling generativo ni razonamiento multi-paso; su salida es una probabilidad por opcion.
- Riesgo de alucinacion no aplica en el sentido clasico, pero si el riesgo de calibracion incorrecta: las probabilidades devueltas pueden no estar bien calibradas para dominios fuera del entrenamiento.
- Solapamiento a nivel de fuente con datasets publicos (BANKING77, CLINC150, CUAD, GoEmotions, MASSIVE, SQuAD 2.0, UltraFeedback, xLAM, entre otros): las puntuaciones en esos benchmarks no son zero-shot y no deben interpretarse como generalizacion limpia.
- Licencia `muse-spark-open`: el uso debe seguir la Usage Policy incluida en `LICENSE-MUSE-SPARK-OPEN.md`; no es Apache-2.0 aunque el modelo base si lo sea. Verificar restricciones de uso comercial antes de desplegar.
- Ollama rechaza un estado vacio (`"state": ""`); llama-server lo acepta. Comportamiento dispar entre backends a tener en cuenta.
- Requiere versiones minimas de runtime (Ollama v0.40.21+, llama.cpp b12973+) para servir la plantilla y las claves de decision sin Modelfile.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia de produccion.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-GGUF
- Modelo base: https://huggingface.co/kroonen-ai/kai-decider-30b-glimmer
- Licencia Muse Spark Open: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-GGUF/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
- Ollama (repositorio): https://github.com/ollama/ollama
