# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-grpo660-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-grpo660-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba. El adaptador especializa un modelo de lenguaje de 0,5 mil millones de parametros en tool calling estructurado, incluyendo la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta del usuario. Se entrena en dos fases: primero con supervised fine-tuning (SFT) durante 8.400 actualizaciones y despues con Group Relative Policy Optimization (GRPO) durante 660 actualizaciones adicionales.

El modelo resuelve un problema concreto en el ambito de los agentes: no basta con que un modelo genere llamadas a funciones sintacticamente correctas, sino que debe decidir correctamente cuando no debe llamar a ninguna herramienta. El adaptador entrena explicitamente ambos comportamientos (relevance e irrelevance) sobre el dataset uygarkurt/xlam-tool-calling-mixed, derivado de xLAM.

Es relevante por su enfoque metodologico: demuestra que un modelo de 0,5B puede especializarse en tool calling con un coste de entrenamiento de 1,7 horas en una GPU de consumo, segun reporta el autor. El adaptador se distribuye como pesos PEFT (safetensors) y requiere cargarse sobre el modelo base Qwen2.5-0.5B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens, segun especificaciones de Qwen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. El entrenamiento consta de dos etapas sobre el dataset uygarkurt/xlam-tool-calling-mixed: 8.400 actualizaciones de SFT (1,3 horas) seguidas de 660 actualizaciones de GRPO (0,4 horas), con un tiempo total de 1,7 horas de bucle de entrenamiento, excluyendo carga de modelo, preparacion de datos y evaluacion externa. El objetivo declarado es entrenar tool calling estructurado y la abtencion (abstention) cuando las herramientas ofrecidas son irrelevantes.

La innovacion principal es el uso de GRPO sobre un adaptador previamente ajustado con SFT para mejorar la precision de las llamadas a herramientas y, especialmente, el comportamiento de relevancia. Segun los datos del autor, el paso de SFT a SFT+GRPO eleva la exactitud de tool call en xLAM ETC del 71,49% al 78,88%, la precision de nombre de funcion (FNA) del 86,88% al 97,11% y la relevancia del 55,56% al 83,33%, a costa de reducir la tasa de irrelevancia correcta del 88,59% al 64,79%. El entrenamiento se realizo con el framework Post-Training Lab del mismo autor.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones en formato estructurado segun el esquema de herramientas ofrecido.
- Abtencion: capacidad entrenada para no invocar herramientas cuando ninguna es relevante para la consulta.
- Razonamiento multi-paso limitado, heredado del modelo base y reforzado via GRPO en el dominio de tool calling.
- Capacidades multilingues: solo ingles declarado en la model card.
- No se declaran capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Agentes de tool calling ligeros en produccion: el adaptador puede integrarse en pipelines donde se requiere decidir entre invocar una API o responder directamente, con la ventaja de que el modelo base de 0,5B cabe en GPU de consumo y el adaptador anade el comportamiento de abtencion entrenado.
- Enrutamiento de consultas a herramientas: dado un conjunto de funciones disponibles, el modelo selecciona la adecuada o se abstiene, util en sistemas de orquestacion de agentes con multiples herramientas.
- Prototipado rapido de asistentes con function calling: al ser un adaptador LoRA sobre un modelo pequeno, permite iterar en local con coste bajo antes de escalar a modelos mayores.
- Filtrado de consultas fuera de dominio: la capacidad de irrelevancia entrenada permite descartar peticiones que no corresponden a ninguna herramienta disponible, reduciendo llamadas erroneas en produccion.
- Educacion e investigacion en post-entrenamiento: sirve como caso de estudio reproducible de SFT + GRPO sobre un modelo pequeno, con el codigo de Post-Training Lab disponible.
- Evaluacion de tecnicas de RLHF/GRPO: util como baseline para comparar el efecto de GRPO sobre un adaptador SFT en tareas de tool calling.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (porcentajes):

| Checkpoint | Paso | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| SFT inicial | SFT 8.400 | 37,91% | 18,00% | 29,21% | 71,49% | 86,88% | 46,24% | 55,56% | 88,59% | 1,3 |
| SFT + GRPO (este adaptador) | GRPO 660 | 37,96% | 18,40% | 29,02% | 78,88% | 97,11% | 55,21% | 83,33% | 64,79% | 1,7 |

Notas del autor: xLAM ETC es exactitud exacta de tool call; xLAM FNA es exactitud de nombre de funcion; ambas sobre un holdout de solo llamadas con 2.287 ejemplos evaluados y 700 omitidos. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a subconjuntos de relevancia seleccionados. IFEval usa exactitud estricta a nivel de prompt. No se dispone de comparacion con modelos similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; para un modelo base de 0,5B en fp16 se estima en torno a 1 GB de pesos mas overhead de activaciones y KV cache, pero no se aporta medicion oficial.
- GPU recomendadas: no disponible; por tamano, el modelo base cabe en GPU de consumo (el autor menciona entrenamiento en una GPU de consumo en el titulo del paper).
- Cabe en GPU de consumo: si, por el tamano del modelo base (0,5B), aunque no se aportan mediciones concretas.
- Opciones de despliegue: transformers con PEFT (libreria declarada); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros adaptadores o modelos de tool calling.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse antes de produccion.
- Solo ingles declarado; el rendimiento en otros idiomas no esta evaluado.
- Modelo base de 0,5B: capacidades de razonamiento general limitadas (MMLU 37,96%, MATH-500 18,40%), no apto para tareas que requieran conocimiento amplio o matematicas complejas.
- Trade-off relevancia/irrelevancia: el paso a GRPO mejora la relevancia (55,56% a 83,33%) pero reduce la irrelevancia correcta (88,59% a 64,79%), es decir, aumenta la tendencia a invocar herramientas cuando no deberia en algunos casos.
- Riesgo de alucinacion en tool calls: aunque FNA alcanza 97,11%, la exactitud exacta de llamada (ETC) es 78,88%, por lo que persiste un 21% de llamadas no exactas.
- Requiere cargar el adaptador sobre Qwen2.5-0.5B-Instruct; no es un modelo autonomo.
- Evaluaciones realizadas con scripts propios del autor; los agregados son especificos del estudio y no directamente comparables con otros benchmarks publicos.
- El adaptador SFT previo no es necesario por separado segun el autor, pero debe respetarse el orden de carga indicado.

## Enlaces

- Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-grpo660-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-lora
- Dataset: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Paper (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
