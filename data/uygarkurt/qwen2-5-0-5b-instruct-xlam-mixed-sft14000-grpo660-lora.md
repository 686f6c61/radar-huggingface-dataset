# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-grpo660-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-grpo660-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. No se trata de un modelo completo, sino de pesos de adaptador PEFT que deben cargarse sobre el checkpoint original de Qwen para funcionar. Su objetivo es especializar un modelo muy pequeno (0.5 mil millones de parametros) en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes.

El entrenamiento combina dos fases: un ajuste supervisado (SFT) de 14.000 actualizaciones seguido de 660 actualizaciones de Group Relative Policy Optimization (GRPO) sobre el dataset uygarkurt/xlam-tool-calling-mixed. El resultado es un adaptador orientado a producir llamadas a funciones en formato estructurado, con un rendimiento notable en precision de nombre de funcion (97,90% en xLAM FNA) pero con capacidades generales muy limitadas por el tamano del modelo base.

La relevancia de esta ficha radica en que documenta un experimento de post-entrenamiento reproducible en una GPU de consumo, publicado con DOI en Research Square, y porque ilustra el compromiso entre especializacion en tool calling y degradacion de capacidades generales (MMLU alrededor del 38%, MATH-500 alrededor del 18%) en modelos de menos de mil millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base); el adaptador anade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens, segun la documentacion de Qwen) |
| Tipos de cuantizacion | no disponible para el adaptador; aplicables las del modelo base (GGUF, AWQ, GPTQ, etc. segun ecosistema) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5 mil millones de parametros. La tecnica de adaptacion es LoRA (Low-Rank Adaptation) mediante la libreria PEFT, lo que implica que solo se entrenan matrices de bajo rango insertadas en las capas del modelo base, manteniendo congelados los pesos originales. El repositorio contiene unicamente los pesos del adaptador, no el modelo completo.

El proceso de entrenamiento consta de dos etapas secuenciales sobre el dataset uygarkurt/xlam-tool-calling-mixed. Primero, 14.000 actualizaciones de SFT (2,2 horas de tiempo de bucle de entrenamiento). Despues, 660 actualizaciones de GRPO (0,4 horas), una variante de optimizacion por politica que refuerza la generacion de llamadas correctas y la abstencion ante herramientas irrelevantes. El tiempo total de bucle es de 2,6 horas, excluyendo carga de modelo, preparacion de datos y evaluacion externa. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de su nombre.

## Capacidades

- Generacion de llamadas a funciones en formato estructurado (tool calling), con alta precision en el nombre de la funcion (97,90% en xLAM FNA).
- Abstencion cuando las herramientas ofrecidas no son relevantes, aunque con una tasa de acierto limitada (59,36% en el subset de irrelevancia).
- Generacion de texto conversacional en ingles, heredada del modelo base Instruct.
- Razonamiento basico y matematicas elementales, con rendimiento bajo (MATH-500 alrededor del 18%).
- Seguimiento de instrucciones con formato estricto, con precision estricta a nivel de prompt del 28,47% en IFEval.
- No se documentan capacidades de vision, audio, agentes multi-paso ni modo de razonamiento extendido (thinking mode).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Enrutamiento de peticiones a APIs en entornos con recursos muy limitados: el adaptador puede clasificar la intencion del usuario y emitir la llamada a la herramienta adecuada en un formato estructurado, aprovechando su alta precision de nombre de funcion, en despliegues donde no cabe un modelo mayor.
- Prototipado rapido de asistentes con tool calling en una sola GPU de consumo: al ocupar menos de 1 GB en cuantizacion de 4 bits, permite iterar sobre esquemas de herramientas y prompts sin infraestructura dedicada.
- Filtrado de consultas fuera de dominio: la capacidad de abstencion (relevance/irrelevance) permite descartar peticiones que no encajan con el conjunto de herramientas disponible antes de invocar un sistema mayor, como una capa de pre-filtrado barata.
- Educacion e investigacion sobre post-entrenamiento: sirve como caso reproducible de SFT + GRPO en hardware de consumo, documentado con DOI, para estudiar el efecto de la especializacion sobre capacidades generales.
- Pruebas de regresion de pipelines de function calling: su tamano reducido permite ejecutarlo en CI para validar que los esquemas de herramientas y los parsers de salida funcionan correctamente antes de desplegar modelos mayores.
- Demos interactivas y entornos embebidos: al ser un adaptador pequeno y ligero, puede integrarse en notebooks o aplicaciones de demostracion donde el coste computacional es el factor limitante.
- Clasificacion de intenciones con salida estructurada en ingles: util para tareas de extraccion de parametros y generacion de JSON en flujos de automatizacion simples.

## Benchmarks y rendimiento

Los datos proceden de la model card y corresponden a evaluaciones propias del autor con scripts de Post-Training Lab. Todas las puntuaciones son porcentajes.

| Checkpoint | Paso | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT inicial (adaptador previo) | SFT 14.000 | 38,04 | 18,40 | 29,02 | 81,33 | 97,68 | 56,19 | 83,33 | 66,40 |
| SFT + GRPO (este adaptador) | GRPO 660 | 37,97 | 18,40 | 28,47 | 81,68 | 97,90 | 56,91 | 83,33 | 59,36 |

Notas: xLAM ETC es la precision exacta de llamada a herramienta; xLAM FNA es la precision del nombre de funcion. Las puntuaciones xLAM usan el holdout de solo llamadas (2.287 ejemplos evaluados, 700 omitidos). BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno. IFEval usa precision estricta a nivel de prompt. No se aportan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5 mil millones de parametros ocupa aproximadamente 1 GB en FP16 y alrededor de 0,3-0,5 GB en cuantizacion de 4 bits, mas el overhead del runtime. El adaptador anade una cantidad marginal.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. Tambien es viable en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama requeririan fusionar el adaptador con el modelo base y convertirlo a GGUF; vLLM y TGI son posibles tras fusionar los pesos, aunque el soporte de adaptadores LoRA en vLLM existe de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada. El tiempo de entrenamiento reportado (2,6 horas totales) sugiere que la inferencia es muy rapida, pero no se aportan metricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,5 mil millones | no disponible | Tool calling especializado | no disponible | Hugging Face (44 descargas) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5 mil millones | 32.768 tokens | Instruct generalista | Apache 2.0 (segun Qwen) | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 mil millones | 32.768 tokens | Instruct generalista | Apache 2.0 (segun Qwen) | Hugging Face |
| Modelos especializados en tool calling de mayor tamano (p. ej. familia xLAM) | variable | no disponible | Tool calling | variable | Hugging Face |

La comparacion directa de rendimiento con alternativas no esta disponible en la informacion proporcionada, ya que la model card no incluye comparaciones con otros modelos. El adaptador sacrifica capacidades generales (MMLU y MATH-500 apenas varian respecto al SFT inicial) a cambio de una mejora marginal en tool calling (xLAM ETC de 81,33% a 81,68% y FNA de 97,68% a 97,90%), con un empeoramiento en la deteccion de irrelevancia (de 66,40% a 59,36%).

## Limitaciones y advertencias

- Modelo base de solo 0,5 mil millones de parametros: capacidades generales muy limitadas (MMLU alrededor del 38%, MATH-500 alrededor del 18%), inadecuado para tareas de razonamiento complejo.
- Solo ingles: la model card declara unicamente el idioma en, por lo que el uso en castellano no esta soportado ni evaluado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base Qwen2.5-0.5B-Instruct y del dataset antes de un despliegue en produccion.
- Riesgo de alucinacion: como todo modelo pequeno, puede generar llamadas a funciones inexistentes o parametros invalidos, especialmente fuera de la distribucion del dataset de entrenamiento.
- La capacidad de abstencion empeoro tras GRPO (de 66,40% a 59,36% en irrelevancia), lo que indica que el modelo tiende a forzar llamadas cuando no deberia.
- Es un adaptador, no un modelo completo: requiere cargar el modelo base Qwen2.5-0.5B-Instruct y la libreria PEFT; no funciona de forma autonoma.
- Evaluaciones realizadas con scripts propios del autor y subconjuntos seleccionados (BFCL, xLAM), por lo que los resultados no son directamente comparables con leaderboards estandar.
- Sin datos publicados sobre sesgos, robustez adversarial ni comportamiento en contextos largos.
- Repositorio con muy poca traccion (44 descargas, 0 likes) y sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-grpo660-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Publicacion cientifica (DOI): https://doi.org/10.21203/rs.3.rs-11540864/v1
