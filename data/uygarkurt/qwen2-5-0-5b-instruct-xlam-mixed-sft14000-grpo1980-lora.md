# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-grpo1980-lora

## Resumen

El modelo `uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-grpo1980-lora` es un adaptador LoRA entrenado sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba. Lo desarrolla Uygar Kurt como parte de su proyecto Post-Training Lab, y su objetivo concreto es especializar un modelo pequeno (0,5 mil millones de parametros) en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes. El entrenamiento combina una fase de supervised fine-tuning (SFT) de 14.000 actualizaciones con una fase posterior de Group Relative Policy Optimization (GRPO) de 1.980 actualizaciones sobre el dataset `uygarkurt/xlam-tool-calling-mixed`.

La relevancia de este adaptador es doble. Por un lado, demuestra que es posible especializar tareas de function calling en un modelo de 0,5B con un coste de entrenamiento muy bajo (3,3 horas de bucle de entrenamiento en total, segun la model card, y aparentemente en una GPU de consumo). Por otro, el trabajo se publica como articulo en Research Square ("Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU"), lo que lo convierte en un caso de estudio reproducible de post-entrenamiento eficiente.

No se trata de un modelo generativo de proposito general: es un adaptador PEFT que debe cargarse sobre Qwen2.5-0.5B-Instruct. Su rendimiento en tareas generales (MMLU 37,95%, MATH-500 17,80%) es bajo en terminos absolutos, coherente con el tamano del modelo base, pero mantiene una precision alta en tool calling (xLAM ETC 80,94%, FNA 97,11%) y mejora la deteccion de irrelevancia respecto al adaptador SFT previo (69,69% frente a 66,40%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5B parametros. El adaptador en si es un LoRA de rango bajo entrenado con la libreria PEFT, por lo que no modifica los pesos del base: se carga encima. El entrenamiento se realizo en dos etapas encadenadas. Primero, 14.000 actualizaciones de SFT (2,2 horas de bucle de entrenamiento). Despues, 1.980 actualizaciones de GRPO (1,1 horas) que continuan el adaptador SFT, no el base original. El total declarado es de 3,3 horas de bucle de entrenamiento, excluyendo carga de modelo, preparacion de datos y evaluacion externa.

El dataset de entrenamiento es `uygarkurt/xlam-tool-calling-mixed`, una mezcla orientada a tool calling derivada del ecosistema xLAM. La innovacion tecnica principal es el uso de GRPO no solo para mejorar la precision de las llamadas a herramientas, sino especificamente para entrenar la abstencion cuando las herramientas ofrecidas son irrelevantes: la fase GRPO mejora la metrica de Irrelevance del 66,40% al 69,69%, a costa de una ligera caida en MMLU (38,04% a 37,95%), MATH-500 (18,40% a 17,80%) e IFEval (29,02% a 28,10%). No se documentan tecnicas como decodificacion especulativa ni attention lineal.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones con nombre y argumentos (xLAM FNA 97,11%, ETC 80,94%).
- Abstencion ante herramientas irrelevantes: capacidad entrenada explicitamente via GRPO (Relevance 83,33%, Irrelevance 69,69%).
- Razonamiento basico y matematicas elementales, limitado por el tamano del base (MMLU 37,95%, MATH-500 17,80%).
- Seguimiento de instrucciones a nivel basico (IFEval 28,10% en precision estricta a nivel de prompt).
- Soporte de function calling de un solo turno evaluado con subconjuntos de BFCL-v3 (57,46%).
- Capacidades multilingues limitadas: la model card declara unicamente ingles.
- No se documentan capacidades de vision, audio, modo thinking ni agentes multi-paso.

## Casos de uso

- Enrutamiento de herramientas en asistentes ligeros: el adaptador puede decidir si una consulta del usuario requiere invocar una funcion del catalogo disponible o responder directamente, gracias a su entrenamiento en relevancia e irrelevancia. Es adecuado en entornos con recursos muy limitados donde no cabe un modelo mayor.
- Prototipado rapido de pipelines de function calling: al ser un adaptador sobre un base de 0,5B, se puede desplegar en una sola GPU de consumo para validar esquemas de herramientas antes de escalar a modelos mayores.
- Filtrado de consultas irrelevantes en sistemas de agentes: la metrica de Irrelevance (69,69%) indica que el modelo puede usarse como primera capa para descartar peticiones que no encajan con las herramientas ofrecidas, reduciendo llamadas innecesarias a modelos mas caros.
- Educacion e investigacion en post-entrenamiento: el adaptador y su articulo asociado sirven como caso reproducible de SFT + GRPO en GPU de consumo, util para cursos y laboratorios que ensenan tecnicas de RLHF/RL ligero.
- Extraccion estructurada de parametros: dado un esquema de funcion, el modelo puede generar los argumentos en formato estructurado (JSON-like) para integraciones con APIs, con la precision de nombre de funcion del 97,11% en el holdout evaluado.
- Evaluacion comparativa de tecnicas de alineacion: investigadores pueden comparar el adaptador SFT puro frente al SFT+GRPO para medir el efecto de GRPO en abstencion y tool calling, usando los checkpoints publicados.
- Despliegue en dispositivos edge o entornos con VRAM reducida: al ser un base de 0,5B, es viable en GPUs de gama baja o incluso CPU con cuantizacion del base, para tareas acotadas de clasificacion de intencion y seleccion de herramienta.

## Benchmarks y rendimiento

Resultados declarados en la model card (porcentajes; la primera fila es el adaptador SFT inicial, la segunda el adaptador SFT+GRPO actual):

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT 14.000 | 38,04% | 18,40% | 29,02% | 81,33% | 97,68% | 56,19% | 83,33% | 66,40% |
| SFT + GRPO (este adaptador) | 37,95% | 17,80% | 28,10% | 80,94% | 97,11% | 57,46% | 83,33% | 69,69% |

Notas de la model card: xLAM ETC es precision exacta de llamada a herramienta; xLAM FNA es precision de nombre de funcion. Las puntuaciones xLAM usan el holdout de solo llamadas (2.287 ejemplos evaluados, 700 omitidos), no el split de test del dataset mixto. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a subconjuntos seleccionados. IFEval usa precision estricta a nivel de prompt. No se ofrecen comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Para un base de 0,5B en fp16 se estiman en torno a 1 GB de pesos, mas overhead de activaciones y KV cache; el adaptador LoRA anade una cantidad marginal. Estas cifras son estimaciones generales, no datos de la model card.
- GPU recomendadas: cualquier GPU moderna con al menos 4-8 GB de VRAM deberia ser suficiente para inferencia del base en fp16; el entrenamiento se realizo, segun el titulo del articulo, en una GPU de consumo.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, asi como en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con peft (carga del adaptador sobre el base), vLLM con soporte LoRA, llama.cpp/Ollama solo si se fusionan los pesos del adaptador en el base y se convierte a GGUF (no se documenta en la model card).
- Latencia y throughput: no disponibles. El tamano del modelo sugiere latencias bajas en GPU, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B-Instruct + LoRA SFT+GRPO) | 0,5B | no disponible | xLAM ETC 80,94%, FNA 97,11%, BFCL 57,46% | no disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible | no evaluado en la informacion disponible | Apache 2.0 (segun el base, no confirmado en esta ficha) | Hugging Face |
| Adaptador SFT previo del mismo autor | 0,5B | no disponible | xLAM ETC 81,33%, FNA 97,68%, BFCL 56,19% | no disponible | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento con alternativas de la misma categoria distintas del base y del adaptador SFT previo.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia del adaptador, lo que impide confirmar si el uso comercial esta permitido. El base Qwen2.5-0.5B-Instruct tiene su propia licencia que debe verificarse por separado.
- Solo ingles: la model card declara unicamente el idioma en, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Tamano muy reducido: MMLU 37,95% y MATH-500 17,80% indican capacidades generales limitadas; no es adecuado para razonamiento complejo ni matematicas avanzadas.
- Riesgo de alucinacion: como todo modelo generativo pequeno, puede inventar nombres de funciones o argumentos fuera del esquema ofrecido; la precision exacta de llamada (ETC 80,94%) implica que aproximadamente una de cada cinco llamadas no es exacta en el holdout evaluado.
- Abstencion imperfecta: aunque GRPO mejora la Irrelevance al 69,69%, sigue habiendo un 30,31% de casos de irrelevancia mal gestionados en el subconjunto evaluado.
- Evaluaciones no estandarizadas: las metricas xLAM, BFCL y de relevancia son agregados propios del estudio, con subconjuntos seleccionados y scripts personalizados, por lo que no son directamente comparables con resultados publicos de terceros.
- Contexto no documentado: no se indica la longitud de contexto efectiva del adaptador ni si el entrenamiento la modifica respecto al base.
- Dependencia del base: el adaptador no funciona de forma autonoma; requiere cargar Qwen2.5-0.5B-Instruct y la version de transformers/peft compatible.
- Fecha de creacion futura (2026) en los metadatos: conviene verificar la vigencia y el estado de mantenimiento del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-grpo1980-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Articulo (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
