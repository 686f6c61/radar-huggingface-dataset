# netprojects/Inkling-2-Mini-MLX-3bit

## Resumen

Inkling-2-Mini-MLX-3bit es una cuantizacion de 3 bits del modelo base thinkingmachines/Inkling-2-Mini, publicada por netprojects y optimizada especificamente para Apple Silicon mediante la libreria MLX. El modelo original es un mixture-of-experts (MoE) "looped" de Thinking Machines con 26.388 millones de parametros totales, unos 3.400 millones activos por token y hasta 1M de tokens de contexto, con entrada de texto e imagen. Esta build concreta reduce el peso a 14,1 GB (mas 0,64 GB del borrador de decodificacion especulativa) para que quepa en Macs de 32 GB de memoria unificada.

La relevancia de esta publicacion esta en la tecnica de cuantizacion empleada, denominada LayerFit: en lugar de aplicar un mismo esquema de bits a todas las capas, se busca una receta por capa midiendo como afecta cada eleccion a la salida del modelo. El resultado, segun el autor, es una fidelidad notablemente mayor que una cuantizacion estandar de 3 bits al mismo tamano: KL de 0,0157 frente a 0,0424 (un 63% menor) y un 95,9% de coincidencia en el siguiente token frente al 95,5% de la build estandar.

Se distribuye bajo licencia Apache 2.0, incluye el encoder de vision y el borrador DSpark de decodificacion especulativa, y funciona con mlx-vlm estandar ademas de integrarse en LM Studio y en el runtime propio inkling2-mlx para tool calls estilo OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas "looped" (24 capas, las 12 centrales se ejecutan 3 veces: 48 pasadas de capa por token) |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | Aproximadamente 3,4B por token |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | 3 bits mixta por capa (LayerFit v0.7); expertos enrutados de capas 0-17 en NVFP4 nativo, capas 18-23 en 3 bits afines grupo 128, atencion entre 5 y 8 bits, embeddings y capa de salida 5 bits, encoder de vision 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas mtp.safetensors para el borrador DSpark |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con una estructura poco habitual: de sus 24 capas, las doce centrales se ejecutan tres veces por token, lo que da 48 pasadas de capa efectivas con solo 24 capas fisicas de parametros. Esto permite aumentar la profundidad computacional sin incrementar el numero de pesos. Solo se activan unos 3,4B parametros por token, lo que mantiene el coste de inferencia contenido pese a los 26,4B totales. El modelo acepta texto e imagen y soporta contextos de hasta 1M tokens.

Esta build concreta no reentrena el modelo, sino que cuantiza los pesos originales (revision 6e7c824) con una receta por capa. Los expertos enrutados de las capas 0-17 se conservan en NVFP4 nativo de MLX sin modificacion alguna (byte a byte iguales a los publicados), salvo las proyecciones gate y down de la capa 14 y la up de la capa 15, que pasan a 3 bits. Las capas 18-23 usan 3 bits con grupo 128. La atencion se cuantiza a 8 bits en las capas 6, 8 y 12, a 5 bits en las 19-22 y a 6 bits en el resto. La receta completa esta en quant-recipe.json. Se incluye ademas el borrador DSpark (mtp.safetensors) para decodificacion especulativa. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o las fases de RLHF/DPO del modelo original en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con ventanas de hasta 1M tokens.
- Entrada de imagen (pipeline image-text-to-text) mediante encoder de vision incluido y cuantizado a 4 bits.
- Razonamiento y matematicas: la model card reporta 48/50 en GSM8K con esta build, frente a 47/50 de la build de 4/8 bits.
- Tool calling estilo OpenAI a traves del runtime inkling2-mlx.
- Decodificacion especulativa con el borrador DSpark incluido, que acelera la generacion.
- Capacidades multilingues: no disponible.
- Modo thinking: la model card no detalla etiquetas think ni modos de razonamiento extendido para esta build.

## Casos de uso

- Asistente local en Mac de 32 GB: el modelo cabe en 14,1 GB mas 0,64 GB de borrador, dejando margen para macOS y prompts largos; permite conversaciones multi-turno con contexto extenso sin conexion a la nube.
- Analisis de documentos e imagenes: al aceptar entrada image-text-to-text, sirve para extraer informacion de capturas, diagramas o documentos escaneados junto con texto, con contexto de hasta 1M tokens para lotes grandes.
- Generacion de codigo en local: la ventana de contexto amplia y el soporte de tool calls via inkling2-mlx permiten integrarlo en flujos de edicion de codigo y ejecucion de herramientas desde el propio Mac.
- Razonamiento matematico asistido: los 48/50 en GSM8K lo hacen util para resolucion de problemas paso a paso en entornos educativos o de prototipado.
- Agentes multi-paso en estacion de trabajo: la combinacion de tool calling, contexto largo y decodificacion especulativa lo hace viable para tareas encadenadas donde la latencia importa.
- Prototipado de aplicaciones de vision-lenguaje: al funcionar con mlx-vlm estandar y LM Studio, permite validar pipelines multimodales en Apple Silicon antes de pasar a produccion en GPU.
- Evaluacion de tecnicas de cuantizacion: las builds LayerFit de 2, 2,5, 3 y 4 bits con metricas KL publicadas sirven como referencia para estudiar el impacto de la cuantizacion mixta.

## Benchmarks y rendimiento

| Build | Tamano | Coincidencia siguiente token vs codigo original | KL vs codigo original | GSM8K (50 preguntas) | Memoria pico, prompt de 8K |
|---|---|---|---|---|---|
| 4/8 bits | 19,5 GB + 0,64 GB | 98,4% | 0,0018 | 47/50 | 27,8 GB |
| LayerFit 4 bits | 16,5 GB + 0,64 GB | 98,6% | 0,0023 | 48/50 | 23,6 GB |
| LayerFit 3 bits (esta build) | 14,1 GB + 0,64 GB | 95,9% | 0,0157 | 48/50 | 21,4 GB |
| LayerFit 2,5 bits | 10,8 GB + 0,64 GB | 91,0% | 0,0656 | 46/50 | 18,25 GB |
| LayerFit 2 bits | 9,5 GB + 0,64 GB | 90,2% | 0,1066 | 47/50 | 17,05 GB |
| 3 bits estandar (mismo tamano) | 14,1 GB | 95,5% | 0,0424 | no disponible | no disponible |

Las metricas se calculan frente a la implementacion Transformers de Thinking Machines sobre los pesos originales. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 14,1 GB de pesos mas 0,64 GB de borrador; memoria pico de 21,4 GB con un prompt de 8K tokens.
- Equipo objetivo: Mac con 32 GB de memoria unificada (build disenada para ese limite). Para 16 GB existe la build de 2 bits (9,5 GB), para 24 GB la de 2,5 bits (10,8 GB) y para 64 GB o mas la de 4/8 bits (19,5 GB).
- GPU: exclusivamente Apple Silicon (MLX); no aplica a A100, H100 ni RTX 4090.
- Ajuste en GPU de consumo: si, en Macs de 32 GB o superiores; en 16 GB solo con la build de 2 bits y ajustando iogpu.wired_limit_mb.
- Despliegue: mlx-vlm (rama main o proxima release), LM Studio, runtime inkling2-mlx para tool calls.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con DSpark reduce el coste por token generado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX-3bit (esta build) | 26,4B totales, ~3,4B activos | 1M | Apache 2.0 | Hugging Face, MLX | Cuantizacion LayerFit 3 bits para 32 GB |
| Inkling-2-Mini (original) | 26,4B totales, ~3,4B activos | 1M | Apache 2.0 | Hugging Face | Pesos completos en Transformers, requiere mas memoria |
| Inkling-2-Mini-LayerFit-MLX-4bit | 26,4B totales, ~3,4B activos | 1M | Apache 2.0 | Hugging Face, MLX | Mayor fidelidad (KL 0,0023), 16,5 GB, para 32-48 GB |
| Qwen3.8-27B LayerFit | no disponible | no disponible | no disponible | Hugging Face, MLX | Alternativa de tamano similar citada por el mismo autor |

## Limitaciones y advertencias

- La cuantizacion de 3 bits introduce degradacion medible: 95,9% de coincidencia en el siguiente token y KL de 0,0157 frente al modelo original; no es equivalente al modelo sin cuantizar.
- La build esta pensada para MLX y Apple Silicon; no es portable a CUDA ni a otros runtimes sin conversion.
- El rendimiento en contextos muy largos (cerca de 1M tokens) no esta documentado y la memoria pico reportada solo cubre prompts de 8K.
- Los idiomas soportados no estan declarados; no se puede garantizar calidad multilingue.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de sesgo en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- El repositorio fue reemplazado el 29 de noviembre de 2026 por una nueva busqueda LayerFit v0.7; builds anteriores pueden diferir en fidelidad.
- Para Macs de 16 GB la build requiere ajustes del sistema (iogpu.wired_limit_mb) y prompts cortos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-3bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Build LayerFit 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build LayerFit 2,5 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build LayerFit 2 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Build 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Qwen3.8-27B LayerFit: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-4bit
- Coleccion del autor: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
