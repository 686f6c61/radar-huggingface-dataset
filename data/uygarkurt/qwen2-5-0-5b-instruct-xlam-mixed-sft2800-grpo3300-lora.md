# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-grpo3300-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-grpo3300-lora es un adaptador LoRA desarrollado por uygarkurt sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba. El adaptador especializa un modelo pequeño de 0,5 mil millones de parametros en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas son irrelevantes, un comportamiento critico para pipelines de agentes donde una llamada incorrecta puede propagar errores.

El entrenamiento combina dos fases: 2.800 actualizaciones de supervised fine-tuning (SFT) seguidas de 3.300 actualizaciones de Group Relative Policy Optimization (GRPO), todo sobre el dataset mixto uygarkurt/xlam-tool-calling-mixed. El resultado es un adaptador que mejora la precision de llamadas a herramientas respecto al checkpoint SFT de partida, con un coste de entrenamiento total de 2,2 horas en una GPU de consumo segun el autor.

La relevancia de este modelo radica en su enfoque: demostrar que un modelo de 0,5B puede especializarse en function calling con un presupuesto de computo minimo, lo que lo hace atractivo para despliegues en entornos con recursos limitados o para experimentacion rapida en investigacion de post-entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base) + adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-0.5B-Instruct soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. Sobre el se aplica un adaptador LoRA entrenado en dos etapas. La primera etapa consistio en 2.800 actualizaciones de SFT sobre el dataset uygarkurt/xlam-tool-calling-mixed, que entrena llamadas a herramientas estructuradas y abstencion ante herramientas irrelevantes. La segunda etapa continuo el adaptador SFT con 3.300 actualizaciones de GRPO, una variante de optimizacion por politica con recompensas relativas de grupo, sin necesidad de un modelo critico separado.

El entrenamiento completo duro 2,2 horas (0,4 h de SFT y 1,8 h de GRPO), excluyendo carga de modelo, preparacion de datos y evaluacion externa. El autor publica un articulo en Research Square titulado "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU", lo que sugiere que todo el proceso se ejecuto en una GPU de consumo. No se detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling estructurado: genera llamadas a funciones en formato estructurado con nombre de funcion y argumentos.
- Abstencion ante herramientas irrelevantes: capacidad entrenada explicitamente para no invocar funciones cuando ninguna es aplicable.
- Razonamiento multi-paso limitado: el modelo base soporta conversaciones multi-turno, aunque su tamano reducido limita la profundidad de razonamiento.
- Capacidades matematicas y de codigo basicas, heredadas del base Qwen2.5-0.5B-Instruct, con rendimiento bajo segun los benchmarks (MATH-500 17,00%).
- Instrucciones en ingles; no se declaran capacidades multilingues.
- No se declara soporte de vision, audio ni modo thinking.

## Casos de uso

- Agentes de tool calling en entornos con recursos limitados: el adaptador permite desplegar un agente que selecciona funciones de un catalogo definido con un modelo de 0,5B, adecuado para edge computing o dispositivos con poca VRAM.
- Enrutamiento de intenciones en pipelines de agentes: usar el modelo como primera capa que decide si una consulta requiere llamar a una herramienta o responder directamente, aprovechando su capacidad de abstencion entrenada.
- Prototipado rapido de sistemas de function calling: al ser un adaptador LoRA sobre un base pequeño, permite iterar sobre el formato de herramientas y el dataset sin grandes costes de computo.
- Filtrado de llamadas irrelevantes en produccion: el modelo puede actuar como guardrail que descarta invocaciones a funciones cuando la consulta del usuario no encaja, reduciendo falsos positivos en sistemas multi-herramienta.
- Investigacion en post-entrenamiento: sirve como caso de estudio reproducible de SFT + GRPO sobre un modelo pequeño, con tiempos de entrenamiento documentados de 2,2 horas.
- Educacion y demostraciones: util para ensenar tecnicas de RLHF/GRPO y tool calling en cursos o talleres, dado su bajo coste de ejecucion y entrenamiento.
- Clasificacion de consultas con salida estructurada: el modelo puede generar JSON con la funcion seleccionada y sus argumentos, integrable en backends que validan el esquema.

## Benchmarks y rendimiento

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| SFT starting adapter | SFT 2.800 | 39,80% | 18,40% | 29,57% | 73,72% | 95,89% | 51,76% | 83,33% | 58,83% | 0,4 |
| SFT + GRPO (este adaptador) | GRPO 3.300 | 39,70% | 17,00% | 31,05% | 77,66% | 96,72% | 56,70% | 83,33% | 56,15% | 2,2 |

Notas del autor: xLAM ETC es exact tool-call accuracy; xLAM FNA es function-name accuracy. Las puntuaciones xLAM usan el holdout calls-only con 2.287 ejemplos evaluados y 700 omitidos. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 single-turn; Relevance e Irrelevance reportan subconjuntos de relevancia seleccionados. IFEval usa prompt-level strict accuracy. Las evaluaciones xLAM se hicieron con scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 0,5B en fp16 requiere aproximadamente 1 GB de VRAM solo para pesos; con overhead de activaciones y KV cache, unos 2-3 GB. En cuantizacion de 4 bits (si estuviera disponible) cabria en menos de 1 GB, aunque no se confirman cuantizaciones publicadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPUs integradas o CPUs con llama.cpp si se convierte el adaptador.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM y TGI para serving (requiere fusionar el adaptador con el base); llama.cpp/Ollama si se convierte a GGUF. No se documentan conversiones publicadas.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dado el tamano, se espera alta throughput en GPU consumer, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,5B | no disponible | Entrenado (xLAM ETC 77,66%) | no disponible | Hugging Face (32 descargas) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 tokens (segun documentacion de Qwen) | Generico, no especializado | Apache 2.0 (segun Qwen) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun documentacion de Qwen) | Generico, no especializado | Apache 2.0 (segun Qwen) | Hugging Face |
| Hermes-2-Pro 0.5B (si existiera) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas especializadas en tool calling de tamano similar no esta disponible en la informacion proporcionada. El base Qwen2.5-0.5B-Instruct y el 1.5B son los referentes naturales por familia, pero sus cifras de tool calling no se incluyen aqui para no inventar datos.

## Limitaciones y advertencias

- Rendimiento general bajo: MMLU 39,70% y MATH-500 17,00%, lo que limita su uso en tareas de conocimiento o matematicas fuera del tool calling.
- La capacidad de abstencion (Irrelevance) empeoro ligeramente tras GRPO (de 58,83% a 56,15%), lo que indica un trade-off entre invocar herramientas y abstenerse.
- Entrenado solo en ingles; no se declaran capacidades multilingues y el tag de idioma es unicamente "en".
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. El modelo base Qwen2.5-0.5B-Instruct tiene licencia Apache 2.0 segun su documentacion, pero el adaptador no declara licencia propia.
- Riesgo de alucinacion en argumentos de funciones: el modelo puede generar nombres de parametros o valores invalidos; se recomienda validacion de esquema en produccion.
- Contexto no confirmado en esta ficha: aunque el base soporta 32.768 tokens, no se verifica que el adaptador preserve ese limite ni como se comporta en contextos largos.
- Modelo de investigacion con 32 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion independiente.
- El checkpoint GRPO mejora tool calling pero degrada ligeramente MMLU y MATH-500 respecto al SFT, por lo que no es adecuado como modelo generalista.
- No se publican cuantizaciones ni conversiones a GGUF, lo que anade friccion para despliegues en CPU o edge.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-grpo3300-lora
- Adaptador SFT de partida: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper: https://doi.org/10.21203/rs.3.rs-11540864/v1
