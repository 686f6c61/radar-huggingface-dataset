# Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 es la version cuantizada en NVFP4 del modelo Dory2.0-4B de NVIDIA, publicada por Xylolabs para su ejecucion en vLLM. Se trata de un modelo de lenguaje de 4.000 millones de parametros con una arquitectura hibrida de Gated Delta Product (GDP) y atencion, disenada para escalar el computo de inferencia mediante la repeticion de un bloque de capas compartido (modelo "looped") sin anadir parametros. El checkpoint permite ajustar el numero de bucles por token en tiempo de inferencia (de 1 a 4), de modo que un unico modelo cubre distintos presupuestos de computo.

La version NVFP4 reduce el peso de los archivos a 3,50 GB frente a los pesos BF16 originales, con una divergencia KL media de 0,0235 a un bucle, 0,0223 a dos bucles y 0,0214 a cuatro bucles respecto al BF16, y una coincidencia Top-1 del 92,8% a dos bucles. Es relevante ahora porque permite desplegar en una GPU de 12 GB un modelo con ventana de contexto de hasta 256K tokens y modo de razonamiento, algo reservado habitualmente a modelos mucho mayores. La model card indica que es apto para uso comercial y no comercial bajo licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + atencion, con Elastic Latent Recurrence |
| Parametros totales | 4B (3.095.114.048 segun metadatos del Hub) |
| Parametros activos | No es MoE; bloque de capas compartido aplicado entre 1 y 4 veces por token |
| Longitud de contexto | Hasta 256K tokens en el modelo base; la configuracion de ejemplo usa 32768 |
| Tipos de cuantizacion | NVFP4 (pesos) con escalas MXFP8; checkpoint BF16 disponible en el modelo base |
| Idiomas soportados | Ingles |
| Licencia | OpenMDW-1.1 (campo `license: other` en el Hub) |
| Formato de pesos | safetensors (repo de 3,5 GB); libreria vLLM |

## Arquitectura y entrenamiento

Dory2.0-4B emplea una arquitectura hibrida que combina Gated Delta Product (GDP), un mecanismo de estado lineal, con capas de atencion, y se entrena con Elastic Latent Recurrence. La innovacion central es el bucle: un bloque compartido de capas se aplica repetidamente al mismo token, de forma que el modelo puede gastar mas computo por token sin incrementar el numero de parametros. El numero de bucles es configurable en inferencia (`n_recurrent_loops` en vLLM), con valor por defecto 4 y recomendacion de NVIDIA de usar 2. Segun la documentacion del modelo, mas bucles mejoran la precision en razonamiento y reducen el numero de tokens generados.

El modelo base fue publicado por NVIDIA el 22 de diciembre de 2026. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos figuran como no disponibles. La cuantizacion NVFP4 realizada por Xylolabs se evalua frente al BF16 en WikiText-2, conversacion y texto reservado sobre una H200.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento con modo de pensamiento activable (`enable_thinking`), con etiquetas think y parser de razonamiento `nemotron_v3`.
- Soporte de tool calling y function calling mediante el parser `qwen3_coder` y eleccion automatica de herramientas en vLLM.
- Ajuste del computo por token entre 1 y 4 bucles, seleccionable por peticion (`vllm_xargs: {"num_loops": 2}`).
- Ventana de contexto larga de hasta 256K tokens en el modelo base.
- Modelo solo de texto; no se declaran capacidades de vision ni audio.
- Multilingue limitado al ingles.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso aprovechando la ventana de hasta 256K tokens del modelo base, con coste de memoria reducido gracias a los pesos NVFP4.
- Agentes con tool calling: integracion en vLLM con `--enable-auto-tool-choice` y parser `qwen3_coder` para que el modelo invoque funciones en flujos de automatizacion.
- Razonamiento con presupuesto de computo variable: usar 2 bucles para respuestas rapidas y 4 bucles para consultas complejas, ajustando la latencia por peticion sin cambiar de modelo.
- Despliegue en estaciones de trabajo o servidores con GPU de 12 GB: el peso de 3,5 GB mas 2,0 GB de cache para 32K de contexto cabe en hardware consumer de gama alta.
- Generacion de codigo asistida en pipelines internos: el soporte de tool calling y el modo de razonamiento permiten usar el modelo en tareas de autocompletado y correccion con verificacion por herramientas.
- Prototipado de investigacion sobre modelos looped: permite reproducir los experimentos del paper de Elastic Latent Recurrence con un checkpoint cuantizado y evaluar el efecto del numero de bucles.
- Clasificacion y extraccion de informacion en ingles sobre documentos largos: la ventana de 256K tokens permite procesar contratos o informes completos en una sola pasada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los unicos datos disponibles son metricas de fidelidad de la cuantizacion frente al BF16, medidas en una H200 sobre WikiText-2, conversacion y texto reservado:

| Metrica | 1 bucle | 2 bucles | 4 bucles |
|---|---:|---:|---:|
| Divergencia KL media vs BF16 | 0,0235 | 0,0223 | 0,0214 |
| Coincidencia Top-1 vs BF16 | no disponible | 92,8% | no disponible |
| Tamano del checkpoint | 3,50 GB | 3,50 GB | 3,50 GB |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 3,5 GB de pesos mas 2,0 GB de cache para un contexto de 32K, mas los buffers de vLLM; la model card recomienda planificar para una GPU de 12 GB.
- GPU recomendadas: la evaluacion de precision se realizo en una NVIDIA H200; para inferencia en produccion se recomienda cualquier GPU con soporte NVFP4 y al menos 12 GB de VRAM.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o mas con soporte de NVFP4.
- Opciones de despliegue: vLLM exclusivamente segun la documentacion; requiere instalar el PR 69214, ya que ninguna version publicada de vLLM ejecuta el modelo todavia. No se mencionan soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuracion de ejemplo usa `--dtype bfloat16`, `--max-model-len 32768`, temperatura 1.0 y `top_p` 0.95.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 | 4B | Hasta 256K (ejemplo a 32768) | NVFP4 | OpenMDW-1.1 | Hugging Face, vLLM con PR 69214 |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B | Hasta 256K | BF16 | OpenMDW-1.1 | Hugging Face |
| Modelos de 4B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento de modelos comparables, por lo que la comparativa se limita al checkpoint BF16 del mismo modelo y a la ausencia de referencias externas.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- No hay benchmarks de tareas publicados, solo metricas de fidelidad de cuantizacion; el rendimiento real en razonamiento o codigo no esta documentado en la informacion disponible.
- Requiere una version parcheada de vLLM (PR 69214) que no forma parte de ninguna release; la instalacion implica compilar desde una rama concreta.
- El campo de licencia en el Hub es `license: other` con nombre OpenMDW-1.1; conviene revisar el archivo LICENSE y NOTICE antes de uso comercial.
- La cuantizacion NVFP4 introduce una divergencia KL media de 0,0214 a 0,0235 frente al BF16, con un 7,2% de discrepancias Top-1 a dos bucles.
- Riesgo de alucinacion inherente a modelos de 4B; no se documentan evaluaciones de seguridad ni de sesgos.
- El numero de bucles afecta a la latencia y al consumo de computo; el valor por defecto de 4 no coincide con la recomendacion de NVIDIA de usar 2.
- La model card original contiene marcadores TODO para las fechas de corte de los datos de preentrenamiento y postentrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Paper: https://arxiv.org/abs/2610.12582
- Blog de NVIDIA: https://research.nvidia.com/labs/nemotron/dory2.0/
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-labs-dory2.0-4b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- PR de vLLM: https://github.com/vllm-project/vllm/pull/69214
- Pagina de NVIDIA Nemotron: https://developer.nvidia.com/nemotron
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4/blob/main/BENCHMARKS.md
