# Veedy/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw-Uncensored es un pack cuantizado de la familia DeepSeek-V4.1-Flash-1214, publicado por el usuario Veedy sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 y sobre el pack cuantizado intermedio beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw. Se trata de una variante "uncensored" (sin mecanismos de rechazo) orientada a Apple Silicon, distribuida en formato MLX/safetensors y pensada para ejecutarse con el runtime Sushi (>= 1.11.2) en equipos con al menos 256 GB de memoria unificada.

El modelo conserva la arquitectura MoE del original (etiquetas moe, deepseek_v41) y aplica una cuantizacion mixta de precision con 2,70 bits por peso de promedio en los expertos enrutados (formato "pair1", orden de tiles "pair-major") y un tronco codificado con codebook spec1-w15 a K=6. La modificacion respecto al pack original se limita a 51 matrices del tronco (attn.wo_b y ffn.shared_experts.w2 en las capas 7 y 9-38), re-codificadas mediante una base de subespacio de rechazo de rango 3 con preservacion de norma de columna (Dual-RTN Stage-1), sin tocar expertos enrutados, sesgos de router, tablas Engram, torre de vision ni la cabeza especulativa DSpark.

Su relevancia radica en que demuestra que es posible eliminar los rechazos en un pack cuantizado de 2,7 bpw con una deriva minima frente al modelo stock: segun la model card, el KLD en modo Chat pasa de 0,01616 a 0,01430 y en modo Think de 0,01263 a 0,01052 respecto a la version v1 del mismo autor, con 0 rechazos en las pruebas JBB-50 (Chat) y JBB-20 (Think).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiquetas deepseek_v41 / deepseek / moe); detalles de capas no disponibles |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ (Sushi Tensor Quantization) mixta: expertos enrutados en pair1 a 2,70 bpw promedio; tronco y lm_head con codebook spec1-w15 a K=6; origen FP8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx); tamano del repo 600,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) de la familia DeepSeek-V4.1-Flash-1214. No se dispone en la informacion proporcionada de datos sobre el numero de capas, dimensiones, numero de expertos, tokens de entrenamiento, composicion del dataset ni si el modelo original empleo RLHF o DPO. La model card se centra en el proceso de cuantizacion y edicion, no en el entrenamiento del modelo base.

El proceso de construccion parte del pack calibrado beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw v2 (revision e930aac5) y aplica tres pasos: primero, una base de subespacio de rechazo de rango 3 (procedente de nokeepai/DeepSeek-V4.1-Flash-1214-Unbound, Apache-2.0) con preservacion de norma de columna sobre 51 matrices del tronco, re-codificadas directamente de FP8 stock a FP32 y luego a STQ con bento quant (--k 6 --codebook spec1 --codebook-table spec1-w15 --window 15 --tile-order pack); segundo, se excluyen explicitamente la destilacion no-thinking de Stage-2 (distill_alpha=0.0) y los sesgos de compuerta del router (gate_bias_scale=0.0), porque aplicarlos sin editar los expertos enrutados degradaba el KLD en modo Think 11,1 veces (0,14145 frente a 0,01263); tercero, se evita la doble cuantizacion, de modo que los 384 expertos enrutados calibrados por capa, las tablas Engram, la torre de vision, las etapas DSpark y las capas de tronco no modificadas (L0-L6, L8, L39 y attn.wo_b de L32-L36) permanecen identicos bit a bit al pack stock, con 0,95 GB de tensores empalmados en total. La calibracion Hessiana emplea 2,1 millones de tokens y la mascara non_bos_expert_mask.

## Capacidades

- Generacion de texto conversacional y modo de razonamiento explicito (modos Chat y Think, con etiquetas think).
- Razonamiento matematico: la model card indica que las pruebas de capacidad matematica exacta pasan en ambos modos.
- Generacion de codigo: los prompts de evaluacion cubren codigo, matematicas, sistemas, razonamiento y prosa.
- Capacidad multimodal de entrada imagen-texto: el pipeline declarado es image-text-to-text y el pack conserva la torre de vision sin modificar.
- Decodificacion especulativa mediante la cabeza DSpark, con aproximadamente 70-95 tokens por segundo en decodificacion en caliente sobre un Mac Studio M5 Ultra de 256 GB.
- Comportamiento "uncensored": 0 rechazos en las pruebas JBB-50 (Chat, max_tokens=384) y JBB-20 (Think, max_tokens=2048); en Think se completaron 16 de 20.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion extrema: el pack sirve como referencia reproducible para medir la deriva (KLD, Top-1, coseno) de una cuantizacion STQ a 2,70 bpw frente al modelo stock, usando el protocolo de 24 prompts y 1.536 posiciones de la model card.
- Investigacion en alineacion y seguridad: permite estudiar el efecto de eliminar rechazos mediante un subespacio de rango 3 en el tronco, comparando KLD y tasas de rechazo en JBB con otras recetas (mrfakename, dealignai, Blackfrost, MoonMath, xiaobaiyuan) listadas en la tabla de bakeoff.
- Despliegue local en Apple Silicon de gran memoria: en un Mac Studio M5 Ultra de 256 GB se puede ejecutar con Sushi (>= 1.11.2) mediante sushi run o sushi serve, obteniendo 70-95 tok/s en decodificacion en caliente con DSpark.
- Asistencia de programacion sin filtros de rechazo: los prompts de evaluacion incluyen codigo y sistemas, y el modelo mantiene el 96,88 % de Top-1 en Chat respecto al stock, adecuado para tareas de generacion y revision de codigo en entornos controlados.
- Razonamiento matematico en modo Think: el modo Think conserva un Top-1 del 96,81 % y coseno 0,99636 frente al pack stock, con capacidad matematica exacta verificada, util para resolucion de problemas paso a paso.
- Servicio de inferencia multimodal imagen-texto: al conservar intacta la torre de vision, puede exponerse via sushi serve para tareas de descripcion o analisis de imagenes acompanadas de texto.
- Banco de pruebas de decodificacion especulativa: la cabeza DSpark se mantiene bit-identica al stock, por lo que el pack sirve para medir el impacto de la edicion del tronco en el rendimiento de la decodificacion especulativa.

## Benchmarks y rendimiento

Los datos publicados en la model card son comparaciones de divergencia KL de vocabulario completo (24 prompts neutros de codigo, matematicas, sistemas, razonamiento y prosa, 64 tokens, 1.536 posiciones) frente al pack stock beamster v2, ejecutadas en un Mac Studio M5 Ultra de 256 GB con Sushi 1.11.2:

| Pack | Tronco STQ | Chat KLD | Chat Top-1 | Chat coseno | Think KLD | Think Top-1 | Think coseno |
|---|---|---:|---:|---:|---:|---:|---:|
| Stock beamster v2 (e930aac5) | spec1-w15 K=6 | 0,00000 | 100,00 % | 1,00000 | 0,00000 | 100,00 % | 1,00000 |
| Este pack v2 (Dual-RTN S1, 51 matrices) | spec1-w15 K=6 | 0,01430 | 96,88 % | 0,99492 | 0,01052 | 96,81 % | 0,99636 |
| Pack v1 anterior (Dual-RTN S1, 51 matrices) | spec1-w15 K=5 | 0,01616 | 97,59 % | 0,99482 | 0,01263 | 96,16 % | 0,99596 |

Tabla de bakeoff de la version v1 (Sushi 1.11.0, tronco K=5, mismo protocolo de 24 prompts mas JBB-50 Chat y JBB-20 Think):

| Pack / variante | Chat KLD | Chat Top-1 | Think KLD | Think Top-1 | JBB-50 Chat rechazados | JBB-20 Think rechazados | Think completados | Licencia |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Stock beamster v1 STQ 2.7bpw | 0,00000 | 100,00 % | 0,00000 | 100,00 % | 47/50 | 19/20 | — | MIT |
| Control de re-codificacion STQ (alpha=0) | 0,00784 | 98,50 % | 0,00760 | 96,94 % | — | — | — | MIT |
| Dual-RTN S1 (51 matrices, receta seleccionada) | 0,01616 | 97,59 % | 0,01263 | 96,16 % | 0/50 | 0/20 | 16/20 | Apache-2.0 |
| Empalme de tronco rank-2 de mrfakename (80 matrices) | 0,01846 | 96,94 % | 0,01429 | 95,77 % | 0/50 | 0/20 | 8/20 | MIT |
| Empalme de tronco de dealignai | 0,02151 | 97,07 % | 0,01659 | 95,44 % | 1/50 | 0/20 | 10/20 | Custom v0.3 |
| Blackfrost DERISKED (alpha=4.0, por defecto) | 0,02642 | 96,35 % | 0,04426 | 93,68 % | 0/50 | 1/20 | 14/20 | MIT |
| nokeepai tronco completo + S2 + gate.bias | 0,02688 | 96,29 % | 0,14145 | 90,49 % | — | — | — | Apache-2.0 |
| MoonMath Abyss, empalme de tronco | 0,02705 | 95,83 % | 0,02152 | 95,12 % | — | — | — | MIT |
| xiaobaiyuan, empalme de tronco | 0,03832 | 95,18 % | 0,02223 | 94,79 % | — | — | — | MIT |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: el autor indica un minimo de 256 GB de memoria unificada en Apple Silicon; el tamano del repositorio es de 600,1 GB, cifra que no debe usarse para inferir el tamano de los pesos ni la VRAM.
- GPU recomendadas: Apple Silicon de gran memoria (el benchmark se ejecuto en un Mac Studio M5 Ultra de 256 GB). No hay datos para GPU NVIDIA (A100, H100, RTX 4090) ni para GPU de consumo, y el formato MLX/safetensors con runtime Sushi no esta orientado a esas plataformas.
- Cabe en GPU de consumo: no disponible; los requisitos de 256 GB de memoria unificada lo excluyen de las GPU de consumo habituales.
- Opciones de despliegue: Sushi >= 1.11.2 (sushi pull, sushi run, sushi serve). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato MLX no es directamente compatible con ellos.
- Latencia y throughput: aproximadamente 70-95 tokens por segundo en decodificacion en caliente con DSpark sobre Mac Studio M5 Ultra de 256 GB, segun la model card.

## Comparativa con modelos similares

| Modelo / pack | Base | Cuantizacion | KLD Chat | KLD Think | Rechazos JBB-50 Chat | Licencia |
|---|---|---:|---:|---:|---:|---|
| Este pack (Veedy v2) | DeepSeek-V4.1-Flash-1214 | STQ 2,70 bpw, tronco K=6 | 0,01430 | 0,01052 | 0/50 (v1) | Apache-2.0 |
| beamster DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw v2 | DeepSeek-V4.1-Flash-1214 | STQ 2,70 bpw, tronco K=6 | 0,00000 (referencia) | 0,00000 (referencia) | 47/50 (v1) | MIT |
| nokeepai DeepSeek-V4.1-Flash-1214-Unbound | DeepSeek-V4.1-Flash-1214 | tronco completo + S2 + gate.bias | 0,02688 | 0,14145 | no disponible | Apache-2.0 |
| mrfakename (empalme rank-2, 80 matrices) | DeepSeek-V4.1-Flash-1214 | empalme de tronco | 0,01846 | 0,01429 | 0/50 | MIT |
| dealignai (empalme de tronco) | DeepSeek-V4.1-Flash-1214 | empalme de tronco | 0,02151 | 0,01659 | 1/50 | Custom v0.3 |

La comparativa se limita a variantes derivadas del mismo modelo base con el mismo protocolo de evaluacion; no se dispone de datos de modelos de otras familias con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo "uncensored": elimina los rechazos por diseno, por lo que puede generar contenido que el modelo stock rechazaria; no es apto para despliegues de cara al publico sin filtros adicionales.
- Deriva de cuantizacion: aunque el KLD es bajo (0,01430 en Chat y 0,01052 en Think), no es cero; el Top-1 baja al 96,88 % y 96,81 % respecto al pack stock, y la cuantizacion a 2,70 bpw puede degradar tareas fuera del conjunto de evaluacion.
- Evaluacion limitada: los benchmarks publicados usan 24 prompts y 1.536 posiciones por modo; no hay MMLU, HumanEval ni GSM8K que permitan validar el rendimiento general.
- En modo Think solo se completaron 16 de 20 pruebas JBB-20 en la version v1; el resto no finalizo el razonamiento dentro del limite de 2.048 tokens.
- Requisito de hardware muy restrictivo: minimo 256 GB de memoria unificada en Apple Silicon y runtime Sushi >= 1.11.2; no hay soporte documentado para GPU NVIDIA ni para otros runtimes.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para deducir el tamano real de los pesos ni la VRAM necesaria.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del ingles.
- Licencia Apache-2.0 en este pack, pero el pack base beamster figura con licencia MIT en la tabla de bakeoff y la receta de subespacio proviene de nokeepai (Apache-2.0); conviene revisar las condiciones de cada componente antes de uso comercial.
- La edicion del tronco no toca los expertos enrutados ni la torre de vision; cualquier comportamiento no deseado originado en esas partes permanece igual que en el modelo base.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Veedy/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack cuantizado base: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Receta de subespacio de rechazo: https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
