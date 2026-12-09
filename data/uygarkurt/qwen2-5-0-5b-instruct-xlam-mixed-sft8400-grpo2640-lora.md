# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-grpo2640-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-grpo2640-lora es un adaptador LoRA desarrollado por Uygar Kurt que especializa el modelo base Qwen/Qwen2.5-0.5B-Instruct en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. El adaptador parte de un SFT previo (8.400 actualizaciones) y lo continúa con Group Relative Policy Optimization (GRPO) durante 2.640 actualizaciones adicionales, todo sobre el dataset mixto uygarkurt/xlam-tool-calling-mixed.

El problema que aborda es concreto: los modelos pequenos tienden a forzar una llamada a herramienta aunque ninguna encaje, o a emitir nombres de funcion incorrectos. El entrenamiento con GRPO busca mejorar la precision exacta de la llamada y la deteccion de irrelevancia, a costa de una ligera perdida en otras capacidades. Es relevante para quienes necesitan agentes de tool calling en entornos con recursos muy limitados (0,5B parametros), donde un modelo mayor no es viable.

El repositorio contiene unicamente los pesos del adaptador (PEFT/LoRA), no el modelo completo, y debe cargarse sobre el Qwen2.5-0.5B-Instruct original. El autor documenta el experimento en el articulo "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU", centrado en el entrenamiento de posajuste en una GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA sobre PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. El entrenamiento consta de dos fases sobre el dataset uygarkurt/xlam-tool-calling-mixed: primero 8.400 actualizaciones de supervised fine-tuning (1,3 horas) y despues 2.640 actualizaciones de GRPO (1,5 horas), con un total de 2,8 horas de bucle de entrenamiento, excluyendo carga de modelo, preparacion de datos y evaluacion externa. El objetivo del GRPO es reforzar la precision de la llamada exacta y la abstencion ante herramientas irrelevantes.

La innovacion principal es metodologica: aplicar RL (GRPO) sobre un adaptador SFT para una tarea estructurada de tool calling en un modelo de 0,5B, y medir explicitamente el equilibrio entre relevancia e irrelevancia. El autor publica scripts de evaluacion propios en el repositorio Post-Training Lab. No se detalla la composicion del dataset ni el numero de tokens de entrenamiento mas alla del nombre del dataset mixto.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling / function calling estructurado, con enfasis en la exactitud del nombre de funcion y de la llamada.
- Abstencion: capacidad entrenada para no emitir llamadas cuando las herramientas ofrecidas no son relevantes.
- Razonamiento basico y matematicas (evaluado en MMLU y MATH-500, con resultados modestos).
- Seguimiento de instrucciones (evaluado en IFEval).
- Capacidades multilingues: solo ingles declarado.
- No se documentan vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Agentes de tool calling en dispositivos con recursos minimos: el modelo de 0,5B puede ejecutarse en CPU o GPU de gama baja y emitir llamadas estructuradas, adecuado para asistentes locales donde no cabe un modelo mayor.
- Enrutamiento de consultas a APIs: dado un conjunto de funciones ofrecidas, el modelo decide cual invocar o abstenerse si ninguna encaja, gracias al entrenamiento especifico de irrelevancia.
- Automatizacion de flujos con function calling en produccion ligera: integrable en pipelines donde el coste por inferencia debe ser minimo y las herramientas estan bien definidas.
- Filtrado previo en sistemas RAG o agentes: usar la abstencion para descartar consultas que no requieren herramienta antes de invocar un modelo mayor.
- Prototipado rapido de agentes: el adaptador se carga sobre Qwen2.5-0.5B-Instruct con PEFT, lo que permite iterar en una sola GPU de consumo.
- Educacion e investigacion: caso de estudio reproducible de SFT + GRPO sobre un modelo pequeno para tool calling, con scripts de evaluacion publicados.

## Benchmarks y rendimiento

Datos publicados por el autor (porcentajes). La primera fila es el adaptador SFT inicial; la segunda, el adaptador SFT + GRPO actual.

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT 8.400 | 37,91% | 18,00% | 29,21% | 71,49% | 86,88% | 46,24% | 55,56% | 88,59% |
| SFT + GRPO 2.640 | 38,19% | 16,60% | 28,84% | 79,49% | 96,72% | 56,44% | 83,33% | 67,74% |

Notas del autor: xLAM ETC es exactitud exacta de llamada; xLAM FNA es exactitud del nombre de funcion; ambas sobre un holdout calls-only de 2.287 ejemplos evaluados y 700 omitidos. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3; Relevance e Irrelevance corresponden a subconjuntos de relevancia seleccionados. IFEval usa exactitud estricta a nivel de prompt. El GRPO mejora ETC (+8,0 puntos), FNA (+9,8), BFCL (+10,2) y Relevance (+27,8), pero reduce Irrelevance (-20,9) y MATH-500 (-1,4).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo base de 0,5B en FP16 ocupa aproximadamente 1 GB de pesos, mas el adaptador LoRA (tamano no disponible).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; tambien viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, 4060, etc.) e incluso en iGPU.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), y previsiblemente llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF (no documentado por el autor); vLLM y TGI requeririan fusion del adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo reporta tiempos de entrenamiento (2,8 horas totales en una GPU de consumo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-0.5B-Instruct) | 0,5B | no disponible | Especializado (SFT + GRPO) | no disponible | Hugging Face, 33 descargas |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible | Generico | no disponible | Hugging Face, ampliamente usado |
| Adaptador SFT previo del mismo autor | 0,5B | no disponible | SFT solo | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada para una comparacion numerica directa.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card.
- El GRPO mejora la precision de llamada pero degrada la abstencion ante irrelevancia (de 88,59% a 67,74%), por lo que puede forzar llamadas cuando no procede.
- Rendimiento general modesto: MMLU ~38%, MATH-500 ~17%, IFEval ~29%, propio de un modelo de 0,5B.
- Riesgo de alucinacion en razonamiento y matematicas; no apto para tareas que exijan alta fiabilidad sin verificacion.
- Licencia no disponible: verificar condiciones antes de uso comercial.
- Es un adaptador LoRA, no un modelo autonomo: requiere cargar Qwen2.5-0.5B-Instruct y la libreria PEFT.
- Los benchmarks son agregados propios del autor con scripts personalizados; no son directamente comparables con resultados oficiales de terceros.
- Contexto maximo no documentado en esta ficha; consultar la model card del base.

## Enlaces

- Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-grpo2640-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-lora
- Repositorio de entrenamiento: https://github.com/uygarkurt/post-training-lab
- Articulo: https://doi.org/10.21203/rs.3.rs-11540864/v1
