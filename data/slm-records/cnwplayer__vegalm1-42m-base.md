# SLM-Records/CNWPlayer__VegaLM1-42M-Base

## Resumen
VegaLM1-42M-Base es un modelo de lenguaje de tipo small language model (SLM) experimental, con 42.054.144 parametros, desarrollado por el usuario SLM-Records y publicado en Hugging Face bajo licencia MIT. Se presenta como la version base de la serie VegaLM1-42M, una familia entrenada desde cero sobre una mezcla de corpus en ingles, y esta orientado a servir como punto de partida para ajustes posteriores o para tareas de investigacion en modelos ligeros.

El modelo emplea una arquitectura transformer estilo Llama (12 capas, dimension oculta de 512, 8 cabezas de atencion y 4 cabezas KV) con un contexto de 2.048 tokens y un vocabulario de 32.000 tokens. Su interes practico no reside en el rendimiento absoluto, sino en su tamano reducido: al operar alrededor de 42 millones de parametros, es desplegable en CPU y en GPU de consumo con huella de memoria minima, lo que lo convierte en una pieza util para prototipado, docencia y experimentacion con tecnicas de adaptacion.

Es relevante ahora porque ejemplifica la tendencia de modelos satelite de bajo coste dentro del ecosistema open source: entrenados con presupuestos modestos (unos 3.000 millones de tokens vistos) y liberados con licencia permisiva, para servir de base a ajustes especificos o a estudios de escalado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (12 capas; hidden size 512; 8 cabezas de atencion; 4 cabezas KV) |
| Parametros totales | 42.054.144 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no especificado por el autor; al ser arquitectura Llama en safetensors, es compatible con cuantizacion a 8 y 4 bits mediante herramientas estandar (no confirmado en la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (formato Llama) |

Detalles adicionales de arquitectura: tamano intermedio de 880, vocabulario de 32.000 tokens, tag de pipeline no disponible en el Hub, tamano del repositorio de 2,1 GB.

## Arquitectura y entrenamiento
Se trata de un transformer decoder-only con atencion grouped-query (GQA), dado que la configuracion declara 8 cabezas de atencion y 4 cabezas KV. Con 12 capas, dimension oculta 512 y tamano intermedio 880, la estructura es coherente con los parametros totales reportados (42.054.144). No se describe en la model card el uso de atencion lineal, decodificacion especulativa ni otros mecanismos de eficiencia.

El entrenamiento se organizo en tres fases segun la model card:
- Primeros 262 millones de tokens procedentes de una seleccion de 90M de `fineweb-edu`.
- Siguientes 688 millones con una mezcla 50/25/15/10 de `fineweb-edu`, `fineweb`, `wikipedia` y un conjunto de replay, que el autor cifra en torno a 420M de tokens.
- Ultimos 2.000 millones de tokens con una mezcla 60/25/15 de `stack-v3-train`, `dclm-baseline-1.0` y `smollm-corpus`, con una sola pasada (1 epoch).

No se mencionan en la informacion disponible tecnicas de RLHF, DPO ni ajuste por instrucciones; el autor identifica explicitamente el modelo como "base". Tampoco se detallan hiperparametros de entrenamiento, tasa de aprendizaje, regimen de decodificacion del corpus ni detalles del optimizador.

## Capacidades
- Generacion de texto en ingles: continuacion y completado de texto, al estilo de un modelo base preentrenado.
- Razonamiento y conocimiento general de nivel basico, consistente con un modelo de 42M de parametros y unos 3.000 millones de tokens de entrenamiento.
- Capacidad muy limitada de tareas de eleccion multiple (ver resultados en arc_easy, arc_challenge, hellaswag y piqa).
- Trazas de habilidad aritmetica minina segun el benchmark Arithmark 3 del autor (34,50% de exactitud en continuacion cruda; 33,90% en acc norm).
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni de razonamiento multi-paso estructurado.
- Monolingue en ingles: no se declara soporte multilingue ni de castellano.
- Sin capacidades de vision, audio ni modo thinking descritos.

## Casos de uso
- Prototipado de pipelines de NLP en local: al ocupar una huella de memoria muy reducida (42M de parametros), el modelo se puede cargar en portatiles o incluso en CPU para validar tokenizacion, formateo de prompts y flujos de evaluacion antes de escalar a un modelo mayor.
- Investigacion sobre ajuste fino: como modelo base con licencia MIT y arquitectura Llama estandar, sirve para experimentar con LoRA, QLoRA o ajuste completo sobre dominios concretos y medir efectos con bajo coste computacional.
- Docencia y aprendizaje practico: permite ilustrar el ciclo completo de entrenamiento, evaluacion (perplejidad, benchmarks de eleccion multiple) y despliegue sin necesidad de infraestructura de GPU avanzada.
- Generacion de texto auxiliar en aplicaciones de bajo ancho de banda: por ejemplo, autocompletado de formularios o sugerencias de texto corto en entornos con restricciones de memoria.
- Benchmark comparativo de modelos pequenos: util como punto de referencia frente a otros SLM de la misma escala (SmolLM, TinyLlama reducido, modelos derivados) en estudios de escalado o de seleccion de datos.
- Pruebas de infraestructura de inferencia: al usar el formato Llama safetensors, puede cargarse en vLLM, llama.cpp u Ollama (con conversion previa a GGUF) para validar configuraciones de servidores, medicion de latencia y pipelines de CI.
- Experimentos educativos de aritmetica y comprension lectora: permite evaluar la frontera entre memorizacion y generalizacion en modelos de muy baja escala con conjuntos como ARC o PIQA.

## Benchmarks y rendimiento
Datos publicados en la model card por el autor (evaluacion zero-shot):

| Tarea | Version | Filtro | n-shot | Metrica | Valor | Stderr |
| :--- | ---: | :--- | ---: | :--- | ---: | ---: |
| arc_challenge | 1 | none | 0 | acc | 0,1800 | ± 0,0112 |
| arc_challenge | 1 | none | 0 | acc_norm | 0,2125 | ± 0,0120 |
| arc_easy | 1 | none | 0 | acc | 0,3763 | ± 0,0099 |
| arc_easy | 1 | none | 0 | acc_norm | 0,3523 | ± 0,0098 |
| hellaswag | 1 | none | 0 | acc | 0,2629 | ± 0,0044 |
| hellaswag | 1 | none | 0 | acc_norm | 0,2686 | ± 0,0044 |
| piqa | 1 | none | 0 | acc | 0,5702 | ± 0,0116 |
| piqa | 1 | none | 0 | acc_norm | 0,5762 | ± 0,0115 |

Otros datos reportados:
- Elo en Bananamind Base Bench 1.1: 944.
- Arithmark 3: 34,50% de exactitud en continuacion cruda; 33,90% en accuracy normalizada (metrica principal).

No se han publicado resultados comparables con modelos de la misma categoria ni puntuaciones en MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 84 MB en precision completa FP32 (42M x 4 bytes); en BF16/FP16, aproximadamente 84 MB de pesos mas overhead de activaciones y cache KV; en cuantizacion 8-bit, del orden de 42 MB; en 4-bit, del orden de 21 MB. Cifras aproximadas calculadas a partir del numero de parametros, no reportadas por el autor.
- GPU recomendadas: cualquier GPU moderna con mas de 1 GB de VRAM es sobrada; funciona en RTX 3060, RTX 4060, RTX 4090, T4, A100 o H100, aunque estas ultimas estan enormemente sobredimensionadas.
- Cabe en GPU de consumo y tambien en CPU: la inferencia completa es viable en un portatil moderno sin GPU dedicada.
- Opciones de despliegue: al declararse formato Llama y safetensors, es compatible con transformers (Hugging Face), llama.cpp (previa conversion a GGUF), Ollama (previa creacion de Modelfile) y, en principio, vLLM o TGI una vez convertido a los formatos soportados; ninguna de estas integraciones esta confirmada explicitamente en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Para un modelo de este tamano se espera una generacion muy rapida en GPU y en el entorno de cientos de tokens por segundo en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares
No hay datos comparativos publicados en la informacion disponible que permitan contrastar directamente VegaLM1-42M-Base con alternativas de la misma escala. Como referencia cualitativa, los modelos SLM cercanos en tamano y orientacion educativa o de investigacion incluyen:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VegaLM1-42M-Base | 42M | 2.048 | MIT | Hugging Face (0 descargas) |
| SmolLM-135M (Hugging Face) | 135M | no confirmado | Apache-2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2.048 | Apache-2.0 | Hugging Face |
| Modelos de la serie Pythia pequena | 70M–160M | 2.048 | Apache-2.0 | Hugging Face |

Nota: las filas de modelos externos se incluyen como contexto general, no como comparacion directa con datos de rendimiento; no se dispone de resultados comparativos verificados en el material aportado.

## Limitaciones y advertencias
- Rendimiento bajo en tareas estandar: exactitudes en HellaSwag (26,86%), ARC-Challenge (21,25% acc_norm) y ARC-Easy (35,23% acc_norm) cercanas al azar, propias de un modelo de muy baja escala.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre corpus web en ingles (`fineweb`, `dclm-baseline-1.0`, `wikipedia`, `stack-v3-train`), es previsible la presencia de sesgos derivados de dichos datos.
- Riesgo de alucinacion: alto por la baja capacidad parametrica y porque es un modelo base sin ajuste por instrucciones; cualquier afirmacion factual debe tratarse con cautela.
- Limitacion de contexto: 2.048 tokens, suficiente para tareas cortas pero insuficiente para documentos largos o conversaciones extensas.
- Idioma: solo ingles; no se documenta soporte de castellano ni de otras lenguas, por lo que su uso en espanol dara resultados degradados.
- Licencia: MIT, permisiva y sin restricciones de uso comercial documentadas, pero conviene revisar los terminos de los datasets de entrenamiento (fineweb, dclm, stack-v3-train) por si imponen condiciones adicionales.
- Estado del proyecto: etiquetado como "experimental", con 0 descargas y 0 likes en el momento de la ficha; el autor reconoce el uso de IA en la elaboracion del proyecto y describe decisiones de entrenamiento poco convencionales (por ejemplo, una sola epoca en la fase final).
- Sin pipeline declarado en el Hub ni guia de uso estandarizada (chat template, formatos de prompt), lo que complica su integracion en aplicaciones de produccion.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/CNWPlayer__VegaLM1-42M-Base
- Datasets referenciados en la model card:
  - https://huggingface.co/datasets/HuggingFaceCode/stack-v3-train
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
  - https://huggingface.co/datasets/wikimedia/wikipedia
  - https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
  - https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
