# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-grpo3960-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-grpo3960-lora es un adaptador LoRA entrenado sobre el modelo instructivo Qwen2.5-0.5B-Instruct de Alibaba Qwen. Lo desarrolla Uygar Kurt en el marco de su proyecto Post-Training Lab y su objetivo es especializar un modelo muy pequeno en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. El entrenamiento utiliza Group Relative Policy Optimization (GRPO) partiendo directamente del modelo instructivo base, sin una fase previa de supervised fine-tuning.

La relevancia del artefacto es metodologica mas que de rendimiento bruto: demuestra que es posible ejecutar un ciclo de RL con GRPO de 3.960 actualizaciones en 2,8 horas sobre una unica GPU de consumo, y que ese ajuste mejora de forma medible la precision de llamadas a herramientas en un modelo de 0,5 mil millones de parametros. El adaptador incrementa la exactitud de tool-call en xLAM del 63,84% al 70,05% y la precision de nombre de funcion del 90,03% al 93,35%, a costa de una ligera regresion en capacidades generales como MMLU o MATH-500.

Se distribuye como pesos PEFT en safetensors (el repositorio ocupa 0,0 GB, es decir, unicamente el adaptador) y debe cargarse sobre el checkpoint original de Qwen2.5-0.5B-Instruct. La model card esta integramente en ingles y declara solo ese idioma, aunque el modelo base es multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA entrenado mediante GRPO |
| Parametros totales | 0,5 mil millones (modelo base); el adaptador anade un numero no disponible de parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible; al ser un adaptador LoRA, la cuantizacion depende del checkpoint base sobre el que se fusione |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors o formato compatible con transformers |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5 mil millones de parametros. La innovacion del trabajo no reside en la arquitectura sino en el procedimiento de post-entrenamiento: se parte del modelo instructivo ya alineado y se aplica GRPO directamente, sin SFT intermedio, durante 3.960 actualizaciones sobre el dataset uygarkurt/xlam-tool-calling-mixed. GRPO es un algoritmo de optimizacion de politica que estima la ventaja relativa de cada respuesta dentro de un grupo de muestras, eliminando la necesidad de un modelo critico separado y reduciendo el coste de memoria frente a PPO.

El dataset mezcla ejemplos de tool calling con casos en los que las herramientas ofrecidas son irrelevantes, de modo que la recompensa entrena simultaneamente la emision correcta de llamadas estructuradas y la abtencion. El entrenamiento completo consumio 2,8 horas en una GPU de consumo, sin contar carga de modelo, preparacion de datos ni evaluacion externa. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens vistos ni los hiperparametros de GRPO (tamano de grupo, tasa de aprendizaje, coeficiente KL).

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: emision de llamadas a funciones con nombre y argumentos en formato parseable, con mejora medida en exactitud de llamada (xLAM ETC) y de nombre de funcion (xLAM FNA).
- Abtencion ante herramientas irrelevantes: el adaptador sube la metrica de Irrelevance del 66,93% al 73,27%, es decir, aprende a rechazar llamadas cuando ninguna herramienta encaja.
- Razonamiento de un solo turno orientado a seleccion de funcion (BFCL single-turn function calling).
- Capacidades generales heredadas del base: matemeticas basicas (MATH-500 al 14,40% tras el ajuste) e instrucciones (IFEval al 25,69%).
- No se declaran capacidades de vision, audio, thinking mode explicito ni soporte de agentes multi-paso mas alla del tool calling de un turno.

## Casos de uso

- Enrutamiento de consultas en un asistente conversacional: el modelo decide que herramienta invocar (busqueda, calculo, consulta a API) y se abstiene cuando la peticion es charla general. Su tamano de 0,5B permite ejecutarlo en el mismo proceso que el orquestador.
- Prototipado rapido de pipelines de function calling: sirve como banco de pruebas barato para validar esquemas de herramientas y prompts antes de migrar a modelos mayores, gracias a su bajo coste de inferencia.
- Clasificacion de intencion con rechazo explicito: en sistemas de ticketing, el adaptador puede determinar si una consulta corresponde a una accion automatizable o debe escalarse a un humano, usando la mejora en Irrelevance.
- Investigacion en RL para modelos pequenos: reproducible en una GPU de consumo en menos de 3 horas, es una referencia practica para estudiar GRPO sin infraestructura de datacenter.
- Filtrado previo en arquitecturas de cascada: actuar como primer nivel que resuelve llamadas triviales y deriva las complejas a un modelo mayor, reduciendo coste medio por peticion.
- Educacion y demos de tool calling: su huella minima permite desplegarlo en portatiles con GPU integrada para talleres y tutoriales sobre agentes y function calling.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todas las cifras son porcentajes; la primera fila es el modelo base y la segunda el adaptador GRPO.

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct (base) | 42,04 | 15,80 | 26,80 | 63,84 | 90,03 | 50,28 | 77,78 | 66,93 |
| GRPO (este adaptador) | 41,74 | 14,40 | 25,69 | 70,05 | 93,35 | 50,79 | 77,78 | 73,27 |

Las metricas xLAM se calculan sobre un holdout de solo llamadas con 2.287 ejemplos evaluados y 700 omitidos. BFCL single-turn FC agrega subconjuntos seleccionados de BFCL-v3; Relevance e Irrelevance corresponden a los subconjuntos de relevancia seleccionados. IFEval usa precision estricta a nivel de prompt. Son agregados especificos del estudio, no comparables directamente con los numeros oficiales de los leaderboards.

## Requisitos de hardware

- VRAM para inferencia: el modelo base en FP16 ocupa aproximadamente 1 GB de pesos; con overhead de activaciones y cache KV, un despliegue realista cabe en 2-3 GB. El adaptador LoRA anade unos pocos MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo e incluso en iGPU con memoria unificada suficiente; tambien es viable en CPU para cargas de baja concurrencia.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base), fusion del adaptador y conversion a GGUF para llama.cpp u Ollama, y vLLM o TGI tras fusionar los pesos. El entrenamiento se realizo con el stack de Post-Training Lab sobre una GPU de consumo.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano, se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-0.5B-Instruct) | 0,5B + LoRA | No disponible | Si, especializado (xLAM ETC 70,05%) | No disponible | Hugging Face, 39 descargas |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 tokens (segun documentacion de Qwen, no confirmado aqui) | Generico (xLAM ETC 63,84%) | Apache 2.0 (segun Qwen, no confirmado aqui) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun documentacion de Qwen, no confirmado aqui) | Generico | Apache 2.0 (segun Qwen, no confirmado aqui) | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens (segun documentacion de Hugging Face, no confirmado aqui) | Limitado | Apache 2.0 (segun Hugging Face, no confirmado aqui) | Hugging Face |

No se dispone de resultados de benchmarks comparables entre estos modelos dentro de la informacion proporcionada; las cifras del adaptador solo son directamente contrastables con su propio modelo base.

## Limitaciones y advertencias

- Regresion en capacidades generales: MMLU baja 0,30 puntos, MATH-500 1,40 puntos e IFEval 1,11 puntos respecto al base. El adaptador prioriza tool calling sobre razonamiento general.
- Tamano muy reducido: con 0,5B de parametros, la calidad en tareas abiertas, matematicas e instrucciones complejas es limitada (MATH-500 al 14,40%, IFEval al 25,69%); no es adecuado como modelo generalista.
- Idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta evaluado y probablemente degrade el tool calling.
- Alucinacion: no hay evaluacion especifica de tasas de alucinacion; en un modelo de este tamano el riesgo en generacion libre es alto.
- Licencia no declarada: no se especifica licencia del adaptador, lo que impide confirmar condiciones de uso comercial. La licencia del modelo base debe verificarse por separado en el repositorio de Qwen.
- Benchmarks no estandarizados: las metricas xLAM y BFCL son agregados propios del estudio con scripts personalizados y subconjuntos seleccionados, no comparables con resultados oficiales de leaderboards.
- Contexto no documentado en esta ficha: la longitud de contexto efectiva depende del modelo base y no se ha verificado en la informacion disponible.
- Madurez: 39 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-grpo3960-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper asociado (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
