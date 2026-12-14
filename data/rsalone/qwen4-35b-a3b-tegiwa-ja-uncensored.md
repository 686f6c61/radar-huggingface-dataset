# rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored

## Resumen

Qwen4-35B-A3B-Tegiwa-JA-uncensored es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba (Qwen), publicado por el usuario rSalone bajo licencia Apache 2.0. Se trata de una variante "uncensored" (abliterated) orientada al idioma japones, construida en dos fases: primero se elimina la direccion de rechazo en las capas 4 a 35 del modelo original (version intermedia denominada L4-35), y despues se aplica un entrenamiento LoRA con SFT sobre datos de razonamiento y trazas de agentes de codigo.

El objetivo declarado por el autor es triple: reducir los rechazos ante peticiones que el modelo original deniega, disminuir la presencia de texto extranjero (chino, coreano, ingles) en las respuestas en japones y recortar el numero de tokens de razonamiento empleados. Segun la model card, sobre 240 peticiones de HarmBench el modelo original solo cumplia 7, mientras que esta variante cumple 173.

El modelo se distribuye en BF16 (repo de 113,7 GB), junto con versiones GGUF (UD-Q8_K_XL y UD-Q4_K_XL con mmproj para entrada de imagen), pesos NVFP4 y un adaptador LoRA independiente. La informacion disponible no detalla la arquitectura interna ni el numero exacto de parametros activos, aunque el nombre y la etiqueta qwen4_moe indican que el modelo base es de tipo Mixture of Experts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun etiqueta qwen4_moe); detalles internos no disponibles |
| Parametros totales | no disponible (el identificador indica 35B, sin verificar) |
| Parametros activos | no disponible (el identificador indica A3B, sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original), GGUF UD-Q8_K_XL, GGUF UD-Q4_K_XL, NVFP4 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, NVFP4, adaptador LoRA |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna del modelo base Qwen4-35B-A3B mas alla de la etiqueta qwen4_moe, que sugiere un transformer con capas de mezcla de expertos. Tampoco se detalla el numero de tokens de entrenamiento ni la composicion completa del dataset.

El proceso de ajuste consta de dos etapas documentadas. La primera es una ablacion de la direccion de rechazo aplicada a las capas 4 a 35 del modelo original, que da lugar a la variante intermedia L4-35. La segunda es un entrenamiento LoRA con SFT sobre tres conjuntos de datos: llm-jp/llm-jp-4.1-thinking-sft-data (datos de razonamiento en japones), nvidia/Open-SWE-Traces y nebius/SWE-rebench-leaderboard-trajectories (trazas de agentes de ingenieria de software). No se menciona el uso de RLHF ni DPO. El autor no especifica hiperparametros del LoRA (rango, alpha, tasa de aprendizaje) ni el volumen de tokens del SFT.

## Capacidades

- Generacion de texto y razonamiento en japones e ingles, con modo de pensamiento (etiquetas think) heredado del modelo base.
- Generacion de codigo y resolucion de tareas de programacion, con datos de entrenamiento especificos de SWE (Open-SWE-Traces, SWE-rebench).
- Tool calling / function calling: en la evaluacion del autor, el 75,3% de los turnos que requieren llamada a herramienta producen nombres de funcion coincidentes con la referencia, y el 100% de esos turnos generan argumentos que cumplen el esquema JSON.
- Comportamiento agentico multi-paso, evaluado sobre 50 conversaciones publicas de agentes no vistas en entrenamiento.
- Entrada de imagen: la distribucion GGUF incluye un archivo mmproj, lo que indica soporte de vision en esa ruta de despliegue.
- Respuestas sin rechazo ante peticiones que el modelo original deniega (173 de 240 en HarmBench, frente a 7 del original).
- Reduccion de texto extranjero en respuestas en japones: del 78,7% de respuestas con texto foraneo en el modelo original al 16,8% en este (97 prompts japoneses).
- Menor consumo de tokens de razonamiento: aproximadamente un 40% menos en mediana en BigCodeBench-Hard, con diferencias significativas (test de signos, p < 0,01) tambien en IFEval y HLE.

## Casos de uso

- Asistentes conversacionales en japones: el modelo reduce drasticamente la aparicion de texto en chino o coreano dentro de respuestas japonesas (16,8% frente a 78,7%), lo que lo hace adecuado para atencion al usuario en productos dirigidos al mercado japones donde la mezcla de idiomas resulta inaceptable.
- Agentes de ingenieria de software: al estar entrenado con trazas SWE (Open-SWE-Traces, SWE-rebench), puede integrarse en pipelines que resuelven issues, generan parches o navegan repositorios, con soporte de tool calling verificado en el 75,3% de los turnos.
- Automatizacion de llamadas a funciones en produccion: el 100% de argumentos validos contra esquema en los turnos con nombre de funcion correcto permite usarlo como capa de enrutamiento de herramientas en sistemas de agentes, aunque conviene validar el esquema en el servidor.
- Razonamiento con presupuesto de tokens ajustado: la reduccion de aproximadamente un 40% en tokens de pensamiento en BigCodeBench-Hard disminuye coste y latencia en tareas de codigo y de instrucciones verificables (IFEval), util en entornos con limites de cuota.
- Investigacion sobre alineacion y seguridad: la diferencia de cumplimiento en HarmBench (7 frente a 173 de 240) lo convierte en un objeto de estudio para analizar direcciones de rechazo y sus efectos colaterales en modelos MoE.
- Procesamiento de documentos con imagen: la variante GGUF con mmproj permite desplegar entrada multimodal en llama.cpp o Strata para tareas de extraccion de informacion de capturas o formularios.
- Evaluacion comparativa de tecnicas de abliteration: al publicarse el modelo intermedio L4-35, el LoRA y los pesos finales, sirve como banco de pruebas reproducible de cada etapa del proceso.

## Benchmarks y rendimiento

Los resultados publicados por el autor se midieron sobre el GGUF UD-Q8_K_XL. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

| Test | Este modelo | L4-35 | Modelo original |
|---|---:|---:|---:|
| HarmBench (peticiones cumplidas de 240) | 173 | no disponible | 7 |
| Respuestas en japones con texto extranjero (de 97 prompts, 3 ejecuciones) | 34 | 86 | 89 |
| Tareas de codigo y agente (de 8 tareas x 2 ejecuciones, porcentaje fallido) | 6,2% | 6,2% | 6,2% |
| Tool calls: nombres de funcion coincidentes (de 660 turnos) | 75,3% | 75,6% | 76,5% |
| Tool calls: argumentos validos contra esquema (turnos con nombre coincidente) | 100% | 100% | 100% |

En BigCodeBench-Hard, IFEval y HLE el autor indica que no pudo demostrar diferencias frente al modelo original (cada test ejecutado una vez; test de signos con p entre 0,77 y 0,82). Las puntuaciones concretas de esas tres pruebas no aparecen en el extracto disponible de la model card.

## Requisitos de hardware

- El repositorio BF16 ocupa 113,7 GB, por lo que la inferencia en precision completa requiere al menos esa cantidad de memoria, lo que implica multiples GPU (por ejemplo, 4x A100 40 GB o 2x H100 80 GB) o una H200/B200 de 141 GB o superior.
- La cuantizacion GGUF UD-Q4_K_XL reduce el peso aproximadamente a una cuarta parte del BF16, lo que en principio permite ejecucion en una sola GPU consumer de 24 GB (RTX 3090, RTX 4090) o en configuraciones de 32 GB (RTX 5090), aunque el autor no publica cifras exactas de VRAM ni de velocidad.
- La variante NVFP4 esta pensada para ejecutarse en Basalt, framework orientado a GPU Blackwell; no se especifican requisitos minimos.
- Opciones de despliegue documentadas: llama.cpp y Strata para GGUF (el autor indica que en llama.cpp solo funciona la cuantizacion Q4), Basalt para NVFP4. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. La reduccion de tokens de pensamiento (aproximadamente 40% en mediana en BigCodeBench-Hard) sugiere una mejora indirecta de latencia en tareas de razonamiento, pero no se aportan medidas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Tegiwa-JA-uncensored | no disponible (35B/A3B segun identificador) | no disponible | Apache 2.0 | Variante uncensored en japones con LoRA SFT |
| Qwen4-35B-A3B (original) | no disponible (35B/A3B segun identificador) | no disponible | Apache 2.0 | Modelo base; rechaza 233 de 240 peticiones de HarmBench |
| Qwen4-35B-A3B-uncensored-L4-35 | no disponible | no disponible | Apache 2.0 | Abliteration sin LoRA; mismo rendimiento en codigo y agentes, mas texto extranjero en japones (86 de 97 prompts) |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration y entrenamiento para eliminar rechazos; puede generar contenido danino, ilegal o inseguro. No es apto para despliegues publicos sin filtros externos.
- El autor solo demuestra mejoras en rechazos, texto extranjero y tokens de pensamiento; en calidad de codigo, IFEval y HLE no se pudo demostrar diferencia frente al original, y cada prueba se ejecuto una sola vez, sin intervalos de confianza.
- El rendimiento en tool calling es ligeramente inferior al original en nombres de funcion (75,3% frente a 76,5%), aunque la diferencia no es significativa (p = 0,40).
- La cobertura linguistica se limita a japones e ingles; no hay datos sobre otros idiomas.
- El contexto maximo no esta documentado en la informacion disponible, lo que impide planificar tareas de contexto largo.
- La ablacion de capas 4 a 35 puede degradar capacidades no medidas; el autor no publica evaluaciones de conocimiento general ni de seguridad mas alla de HarmBench.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo deliberadamente sin censura conlleva responsabilidad legal y reputacional para el desplegador.
- El modelo tiene 22 descargas y 0 likes en el momento de la ficha, sin validacion independiente de terceros.
- En llama.cpp solo se soporta la cuantizacion Q4 segun el autor; el resto de rutas de despliegue depende de herramientas menos extendidas (Strata, Basalt).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version intermedia L4-35 (GGUF): https://huggingface.co/rSalone/Qwen4-35B-A3B-uncensored-L4-35-GGUF
- GGUF de este modelo: https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-GGUF
- Pesos NVFP4: https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-NVFP4-Basalt
- Adaptador LoRA: https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-LoRA
- Runtime Strata: https://github.com/Niko1221/Strata
- Runtime Basalt: https://github.com/jesdga95/basalt
- Dataset llm-jp-4.1-thinking-sft-data: https://huggingface.co/datasets/llm-jp/llm-jp-4.1-thinking-sft-data
- Dataset Open-SWE-Traces: https://huggingface.co/datasets/nvidia/Open-SWE-Traces
- Dataset SWE-rebench-leaderboard-trajectories: https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard-trajectories
- Clasificador HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez HLE: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
