# TreyPrograms/Oscar-Pro-v1-GGUF

## Resumen

Oscar Pro v1 (GGUF) es un ajuste fino de tipo LoRA sobre el modelo base openbmb/MiniCPM5-2B, publicado por TreyPrograms en formato GGUF para su uso con llama.cpp. Forma parte de la familia Oscar v1 junto a Oscar Flash v1 y Oscar Thinking v1, y se presenta como el nivel orientado a razonamiento y codigo con un proceso multimodal mas profundo. El autor ya ha anunciado la familia Oscar v2, ajustada directamente sobre Oscar v1.

El modelo tiene aproximadamente 2.000 millones de parametros y se distribuye en un repositorio de 36,6 GB que contiene cuantizaciones desde F32 hasta Q1_0. El ajuste se realizo con LoRA (r=16) sobre 502 filas de datos (200 de razonamiento, 92 de codigo, 84 multimodales, 56 de identidad, 50 de hechos y 20 generales) durante 5 epocas con un entrenador propio en PyTorch puro ejecutado en Colab, sin transformers ni peft.

Su relevancia practica es limitada pero concreta: es un modelo conversacional pequeno, con licencia Apache 2.0, que expone un formato de chat ChatML con bloques de razonamiento, y que puede ejecutarse en hardware muy modesto mediante llama.cpp. Conviene senalar que el ajuste es de volumen muy reducido, por lo que el comportamiento fuera de los dominios entrenados dependera casi por completo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM5-2B; el ajuste es LoRA r=16) |
| Parametros totales | 2B (modelo base; recuento no verificado) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 2048` |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base openbmb/MiniCPM5-2B; lo unico indicado es que el ajuste se aplica mediante LoRA con rango 16 sobre 502 filas de datos. La composicion del conjunto de entrenamiento es: 200 filas de razonamiento, 92 de codigo, 84 multimodales, 56 de identidad, 50 de hechos y 20 generales. El entrenamiento se ejecuto durante 5 epocas con un entrenador escrito a mano en PyTorch puro (sin transformers ni peft) sobre Colab.

El formato de chat es ChatML y el autor indica que los bloques de razonamiento (etiquetas think) se rellenan previamente durante el ajuste. El proceso multimodal se plantea como entrenamiento para razonar sobre imagenes, tablas, diagramas y capturas descritos en texto (observar, inferir, responder), pero el modelo es un modelo de texto y no procesa imagenes directamente. No se documentan datos de tokens de entrenamiento, composicion del dataset del modelo base, ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato ChatML.
- Razonamiento con bloques explicitos (etiquetas think prellenadas durante el ajuste).
- Generacion y asistencia en codigo, con el mayor peso del dataset de ajuste (92 filas).
- Procesamiento de contexto multimodal descrito en texto: tablas, diagramas, capturas y descripciones de imagenes, aplicando un esquema de observar, inferir y responder. No hay vision directa.
- Consciencia de identidad y de nivel dentro de la familia (Flash, Thinking, Pro) segun las 56 filas de identidad del dataset.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Modo thinking: si, mediante bloque de razonamiento con etiquetas think.

## Casos de uso

- Razonamiento en local sobre GPU de consumo: con cuantizacion Q4_K_M o Q6_K el modelo cabe en GPUs domesticas y sirve para tareas de razonamiento sencillo sin coste de API, ejecutado con `llama-cli` o `llama-server` con `--jinja`.
- Asistencia de codigo en entornos sin conexion: el repositorio incluye cuantizaciones de 3 y 4 bits, adecuadas para autocompletado y explicacion de fragmentos pequenos en portatiles o equipos sin GPU dedicada.
- Analisis de tablas o diagramas previamente descritos: el modelo esta entrenado para trabajar sobre descripciones textuales de imagenes y tablas, por lo que encaja en pipelines donde un OCR o un modelo de vision describe el contenido y Oscar Pro razona sobre la descripcion.
- Chat conversacional integrado en aplicaciones con ChatML: al ser un modelo de 2B con licencia Apache 2.0, se puede embeber en aplicaciones de escritorio o plugins que requieran un asistente local pequeno.
- Base para prototipos de fine-tuning: al publicarse las cuantizaciones y documentarse el metodo LoRA, sirve como punto de partida reproducible para experimentos de ajuste de bajo coste en Colab.
- Investigacion sobre formateo de razonamiento: el modelo prellena bloques de razonamiento en el ajuste, lo que lo hace util para estudiar como un modelo de 2B imita cadenas de pensamiento inducidas por datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada. Con 2B parametros, el rango habitual para cuantizaciones de 4 a 8 bits se situa aproximadamente entre 1,5 y 3 GB, pero el autor no proporciona mediciones; el tamano del repositorio (36,6 GB) incluye todas las cuantizaciones y no indica el peso individual de cada archivo.
- Cuantizacion recomendada por el autor: Q6_K. Alternativas mas ligeras: Q4_K_M y Q4_K_S. Las cuantizaciones Q2_0 y Q1_0 se describen como muy pequenas y con perdida de calidad.
- GPU recomendadas: no disponibles. Por tamano, el modelo es apto para GPU de consumo; el autor ejecuta con 4 hilos de CPU (`-t 4`) lo que sugiere viabilidad en CPU.
- Cabe en GPU de consumo: si, por el tamano de 2B parametros, aunque no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: llama.cpp mediante `llama-cli` o `llama-server`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de tipo API. El ejemplo oficial es `llama-cli -hf TreyPrograms/Oscar-Pro-v1-GGUF:Q6_K -c 2048 -t 4 --jinja`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Oscar Pro v1 (GGUF), TreyPrograms | 2B (no verificado) | no disponible | Apache 2.0 | GGUF | Fine-tune LoRA de MiniCPM5-2B sobre 502 filas |
| openbmb/MiniCPM5-2B | 2B | no disponible | Apache 2.0 | no disponible | Modelo base; no se dispone de su ficha en la informacion proporcionada |
| Oscar Flash v1 / Oscar Thinking v1 | 2B (familia) | no disponible | Apache 2.0 | no disponible | Mencionados en la model card como parte de la misma familia |
| Oscar v2 (Flash, Thinking, Pro) | no disponible | no disponible | no disponible | no disponible | Version anunciada como vigente, ajustada sobre Oscar v1 |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste se realizo sobre solo 502 filas de datos, por lo que la cobertura fuera de los dominios entrenados (razonamiento, codigo, identidad, hechos y multimodal) sera limitada y heredara en gran medida el comportamiento del modelo base.
- El modelo es de texto: no procesa imagenes directamente. Las capacidades "multimodales" se limitan a razonar sobre descripciones textuales de imagenes, tablas y diagramas.
- La model card declara que el proceso multimodal fue entrenado sobre descripciones; no se documenta ninguna validacion cuantitativa de esta capacidad.
- El recuento de parametros de 2B no esta verificado y no debe usarse para inferir el tamano exacto de los pesos ni la VRAM necesaria.
- No se documentan idiomas soportados; no hay garantia de calidad en castellano.
- No se documentan datos sobre sesgos, alucinacion o evaluaciones de seguridad. En un modelo de 2B ajustado con un dataset tan pequeno, el riesgo de alucinacion en tareas factuales es relevante.
- La longitud de contexto no esta documentada; el ejemplo de ejecucion fija `-c 2048`, que no debe interpretarse como el maximo del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta atribucion adicional obligatoria ni restricciones de nombre para la familia Oscar.
- Las etiquetas de razonamiento se prellenan durante el ajuste; las respuestas del modelo pueden incluir razonamiento interno que conviene filtrar en produccion.
- Las cuantizaciones Q2_0 y Q1_0 estan explicitamente marcadas por el autor como de calidad degradada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TreyPrograms/Oscar-Pro-v1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
