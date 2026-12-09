# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-grpo660-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-grpo660-lora es un adaptador LoRA para el modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por Uygar Kurt en el marco de su proyecto Post-Training Lab. El adaptador especializa un modelo de lenguaje de 0,5 mil millones de parametros en tool calling estructurado y, de forma destacable, en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta del usuario. Se entrena en dos fases: primero 2.800 actualizaciones de supervised fine-tuning (SFT) y despues 660 actualizaciones de Group Relative Policy Optimization (GRPO) sobre el dataset uygarkurt/xlam-tool-calling-mixed.

La relevancia de esta ficha no reside en el rendimiento bruto del modelo, sino en su caracter de estudio reproducible: el autor documenta el coste de entrenamiento (0,8 horas totales en una GPU de consumo) y el efecto medible de GRPO sobre las metricas de tool calling. Los resultados muestran una mejora en exactitud de llamada a herramienta (xLAM ETC del 73,72% al 76,43%), en precision de nombre de funcion (95,89% al 96,50%) y en BFCL Single-turn FC (51,76% al 54,36%), a costa de un descenso en la deteccion de irrelevancia (48,84% frente a 58,83% del adaptador SFT).

El adaptador es un fichero PEFT que debe cargarse sobre el modelo base original; no incluye pesos completos. Esta pensado para entornos con recursos muy limitados y para experimentacion en investigacion sobre post-entrenamiento, no como modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA PEFT |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos del adaptador en safetensors; la cuantizacion depende del modelo base y del runtime) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5 mil millones de parametros. El entrenamiento se realizo en dos etapas sobre el dataset mixto de tool calling uygarkurt/xlam-tool-calling-mixed. La primera etapa consistio en 2.800 actualizaciones de SFT (0,4 horas de entrenamiento). La segunda continuo el adaptador SFT con 660 actualizaciones de GRPO (otras 0,4 horas), una tecnica de optimizacion por politica que usa recompensas relativas dentro de un grupo de respuestas muestreadas, sin necesidad de un modelo critico separado. El tiempo total de bucle de entrenamiento fue de 0,8 horas, excluyendo carga de modelo, preparacion de datos y evaluacion externa.

La innovacion tecnica principal es el objetivo dual de entrenamiento: no solo producir llamadas a herramienta correctas en formato estructurado, sino tambien aprender a abstenerse cuando ninguna de las herramientas ofrecidas es relevante. El autor documenta que GRPO mejora las metricas de llamada correcta pero degrada la deteccion de irrelevancia respecto al adaptador SFT, un compromiso relevante para quien vaya a desplegar el modelo. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de su caracter mixto de tool calling.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones en formato estructurado, con una exactitud de llamada (xLAM ETC) del 76,43% y de nombre de funcion (xLAM FNA) del 96,50% en el holdout de evaluacion.
- Abstención ante herramientas irrelevantes: capacidad entrenada explicitamente para no emitir una llamada cuando ninguna herramienta ofrecida encaja con la consulta, aunque con un rendimiento limitado (48,84% en la metrica de irrelevancia).
- Razonamiento basico y matematicas: MMLU del 39,76% y MATH-500 del 18,20%, coherentes con el tamano de 0,5B.
- Seguimiento de instrucciones: IFEval con precision estricta a nivel de prompt del 30,50%.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio, modo thinking ni agentes multi-paso mas alla del tool calling de un solo turno.

## Casos de uso

- Prototipado de asistentes con tool calling en entornos con GPU de consumo: el adaptador se carga sobre Qwen2.5-0.5B-Instruct y permite experimentar con llamadas a funciones estructuradas en una unica GPU de gama media, con un coste de entrenamiento documentado de 0,8 horas.
- Investigacion sobre post-entrenamiento: sirve como caso reproducible para estudiar el efecto de GRPO sobre SFT en tareas de function calling, comparando las metricas del adaptador SFT con las del adaptador SFT+GRPO publicadas por el autor.
- Filtrado y enrutamiento de consultas: la capacidad de abstención, aunque imperfecta, permite usarlo como primer clasificador que decide si una consulta requiere invocar una herramienta o debe responderse en texto libre.
- Educacion y demos de agentes: su tamano reducido facilita desplegar demos interactivas de agentes con llamadas a API en portatiles o entornos con recursos limitados.
- Evaluacion de pipelines de tool calling: util para validar harness de evaluacion (xLAM ETC, xLAM FNA, BFCL Single-turn FC) antes de escalar a modelos mayores.
- Generacion de texto conversacional de bajo coste en ingles: para tareas simples de chat o resumen donde no se requiera alta precision factual ni contexto largo.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor. Las puntuaciones son porcentajes. La primera fila es el adaptador SFT usado para inicializar GRPO; la segunda es el adaptador actual (SFT + GRPO).

| Checkpoint | Paso | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Adaptador SFT inicial | SFT 2.800 | 39,80% | 18,40% | 29,57% | 73,72% | 95,89% | 51,76% | 83,33% | 58,83% | 0,4 |
| SFT + GRPO (este adaptador) | GRPO 660 | 39,76% | 18,20% | 30,50% | 76,43% | 96,50% | 54,36% | 88,89% | 48,84% | 0,8 |

Notas metodologicas de la model card: xLAM ETC es exactitud exacta de llamada a herramienta; xLAM FNA es exactitud de nombre de funcion. Las puntuaciones xLAM usan el holdout de solo llamadas, con 2.287 ejemplos evaluados y 700 omitidos, en lugar del split de test del dataset mixto. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a los subconjuntos de relevancia seleccionados. IFEval usa precision estricta a nivel de prompt. No se ofrecen comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB de pesos; con el adaptador LoRA y el overhead de runtime, cabe holgadamente en GPUs con 4-6 GB de VRAM. En cuantizacion de 4 bits el modelo base ronda los 0,3-0,5 GB, aunque la cuantizacion no esta documentada por el autor.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPUs de gama baja y en CPU para inferencia con llama.cpp u Ollama, aunque estos runtimes requeririan fusionar el adaptador con el modelo base previamente.
- Cabe en GPU de consumo: si, en practicamente todas las GPU discretas modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador directamente; para vLLM, TGI o llama.cpp es necesario fusionar el adaptador con el modelo base (merge) y exportar a safetensors o GGUF. Ollama requiere el mismo proceso de fusion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera un throughput alto en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA SFT+GRPO) | 0,5B | no disponible | Entrenado especificamente; xLAM ETC 76,43%, BFCL FC 54,36% | no disponible | Hugging Face (32 descargas) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible en esta ficha | Capacidad nativa limitada; no evaluada en la model card | no disponible en esta ficha | Hugging Face (modelo oficial) |
| Adaptador SFT inicial del mismo autor | 0,5B | no disponible | xLAM ETC 73,72%, BFCL FC 51,76%, mejor abstención (58,83%) | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA, no un modelo completo: requiere cargar Qwen/Qwen2.5-0.5B-Instruct y la libreria PEFT; no funciona de forma autonoma.
- Solo soporta ingles segun la model card; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- El rendimiento general es propio de un modelo de 0,5B: MMLU del 39,76%, MATH-500 del 18,20% e IFEval del 30,50%, insuficientes para tareas que requieran razonamiento complejo o precision factual.
- La deteccion de irrelevancia empeoro con GRPO (48,84% frente al 58,83% del adaptador SFT): el modelo tiende a emitir llamadas a herramienta incluso cuando no procede, lo que puede provocar invocaciones erroneas en produccion.
- Riesgo de alucinacion en texto libre y en la seleccion de argumentos de las llamadas a herramienta, no cuantificado en la model card.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Las metricas xLAM y BFCL son agregados especificos del estudio, calculados con scripts propios del autor y sobre subconjuntos seleccionados, por lo que no son directamente comparables con resultados publicados de terceros.
- No se documentan sesgos, composicion del dataset de entrenamiento ni procesos de alineacion de seguridad mas alla del SFT y GRPO descritos.
- El numero de descargas (32) y de likes (0) indica una adopcion muy baja; no hay validacion independiente del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-grpo660-lora
- Adaptador SFT inicial: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper citado (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
