# peenerbox/Amuse-Glummer-30B-v1-exl3

## Resumen

Amuse-Glummer-30B-v1-exl3 es una cuantizacion EXL3 de 5,0 bits por peso (bpw) del modelo TheDrummer/Amuse-Glummer-30B-v1, un ajuste fino no abliterado del Muse-Glimmer-1.5-30B de Meta orientado a roleplay y generacion conversacional multimodal (texto e imagen). La publica el usuario peenerbox bajo licencia Apache 2.0 y esta empaquetada en formato EXL3 para la libreria exllamav3, con soporte nativo de xe-serve v0.19.0 o superior.

El punto diferencial de esta build es que mantiene la torre de vision ViT-G/14 de 50 capas en BF16 sin cuantizar, de modo que la capacidad de vision funciona de serie en xe-serve, algo que las conversiones EXL3 convencionales desactivan al cuantizar las capas trellis de vision. Los pesos de texto se cuantizan a 5,0 bpw con codebook mul1, el lm_head a 6 bpw y los embed_tokens en BF16, con una calibracion de 125 x 4096 tokens (512.000 tokens).

El modelo esta pensado para despliegue en Intel Arc Pro B70 (32 GB o 2 x B70 con 64 GB) mediante xe-serve y ExLlamaV3, e incluye compatibilidad con decodificacion especulativa DFlash-2. El repositorio ocupa 23,3 GB y el recuento de parametros en los metadatos del Hub es de 11.642.962.816.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), base Muse-Glimmer-1.5-30B; torre de vision ViT-G/14 de 50 capas |
| Parametros totales | 11.642.962.816 (segun metadatos del Hub); el nombre comercial indica 30B |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 524.288 tokens configurados en xe-serve (`--max-seq 524288`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | EXL3 5,0 bpw (texto, codebook mul1), lm_head 6 bpw, embed_tokens BF16, vision tower BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (exllamav3) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del ajuste fino TheDrummer/Amuse-Glummer-30B-v1, que a su vez deriva de Meta Muse-Glimmer-1.5-30B. La arquitectura combina un modelo de lenguaje transformer con una torre de vision ViT-G/14 de 50 capas que procesa imagenes junto con texto (pipeline image-text-to-text). Esta build concreta no reentrena el modelo: aplica la conversion de exllamav3 v1.7.4 con los parametros `-b 5.0 -hb 6 -vb 16 -eb 16 -cb mul1 -cr 125 -cc 4096`, es decir, 5,0 bpw para el cuerpo de texto, 6 bpw para lm_head, BF16 para embeddings y para la torre de vision, codebook mul1 y calibracion sobre 125 secuencias de 4096 tokens.

La innovacion tecnica relevante es la preservacion de la torre de vision en BF16 sin cuantizar, que evita el problema de las builds EXL3 con capas `*.trellis` cuantizadas, donde xe-serve desactiva la vision automaticamente. Ademas, la build esta disenada para combinarse con un modelo borrador DFlash-2 para decodificacion especulativa (`--dflash-k 11`), lo que acelera la generacion en el entorno xe-serve. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con estilos de personaje y roleplay.
- Comprension de imagenes (image-text-to-text) gracias a la torre ViT-G/14 en BF16.
- Razonamiento y generacion de codigo: no documentado explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.
- Decodificacion especulativa mediante DFlash-2 con `--dflash-k 11` en xe-serve.
- Contexto extendido configurable hasta 524.288 tokens con cuantizacion KV int4.

## Casos de uso

- Roleplay y compania conversacional: el modelo esta ajustado especificamente para roleplay y conserva resistencias de personaje naturales (build no abliterada), lo que lo hace adecuado para bots de personaje con interacciones largas gracias al contexto configurable de hasta 524.288 tokens.
- Asistentes multimodales con imagenes: al mantener la torre de vision en BF16, puede describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados en un servidor xe-serve.
- Despliegue en hardware Intel Arc: es una de las pocas builds EXL3 optimizadas para Intel Arc Pro B70 (32 GB o 2 x B70 con 64 GB), lo que permite servir un modelo de 30B en GPU de consumo profesional sin GPUs NVIDIA.
- Servidores de chat de baja latencia: combinado con DFlash-2 como modelo borrador y KV en int4, reduce el coste por token en cargas conversacionales de muchos usuarios concurrentes.
- Generacion creativa y narrativa: la naturaleza del ajuste (Amuse-Glimmer, orientado a escritura creativa) lo hace util para continuar historias, dialogos y guiones con contexto largo.
- Evaluacion de cuantizaciones: sirve como referencia para comparar el impacto de EXL3 5,0 bpw frente al modelo original en BF16 en tareas de vision y roleplay.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 23,3 GB, por lo que la inferencia requiere aproximadamente 24 GB de VRAM para los pesos, mas la cache KV (cuantizable a int4) y overhead de runtime.
- GPU objetivo declarada: Intel Arc Pro B70 de 32 GB o configuracion de 2 x B70 con 64 GB.
- GPU NVIDIA: no se documenta compatibilidad; EXL3 y exllamav3 estan orientados a CUDA, pero la build esta optimizada para xe-serve en Intel Arc.
- GPU de consumo: 24 GB de pesos no caben en GPUs consumer de 8-16 GB; encajaria en tarjetas de 24 GB o mas si el runtime lo soporta, dato no confirmado.
- Opciones de despliegue: xe-serve v0.19.0 o superior con exllamav3; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: no disponibles; se recomienda usar DFlash-2 (`--dflash-k 11`) para acelerar la decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| peenerbox/Amuse-Glummer-30B-v1-exl3 | 11,6B (metadatos Hub) | hasta 524.288 en xe-serve | Si (ViT-G/14 BF16) | Apache 2.0 | EXL3 5,0 bpw |
| peenerbox/Amuse-Glummer-30B-v1-heretic-exl3 | mismo base | hasta 524.288 en xe-serve | Si (BF16) | Apache 2.0 | EXL3 5,0 bpw |
| TheDrummer/Amuse-Glummer-30B-v1 | 30B (nominal) | no disponible | Si | Apache 2.0 | safetensors BF16 |
| SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw | 30B (nominal) | no disponible | no disponible | no disponible | EXL3 5,0 bpw |

La diferencia principal frente a la build heretic es que esta conserva la resistencia natural de personaje sin abliteracion; frente al modelo original en BF16, ofrece un 5,0 bpw con vision intacta y menor huella de memoria; frente a la build de SharkQuant, esta incluye la torre de vision sin cuantizar y esta pensada como modelo principal, mientras que la de SharkQuant se usa como borrador DFlash-2 en el ejemplo de despliegue.

## Limitaciones y advertencias

- El modelo base es un ajuste fino de roleplay; puede producir contenido de ficcion o personajes con sesgos propios del dataset de entrenamiento.
- Riesgo de alucinacion estandar en modelos de lenguaje de este tamano; no hay benchmarks publicados que lo cuantifiquen.
- La cuantizacion a 5,0 bpw introduce perdida de precision frente al BF16 original, especialmente en tareas sensibles a matices.
- La longitud de contexto de 524.288 tokens depende de la configuracion de xe-serve y de la cuantizacion KV int4; el contexto nativo del modelo base no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el ajuste fino deben verificarse por separado.
- El despliegue esta fuertemente orientado a xe-serve y exllamav3 en Intel Arc; no hay soporte documentado para otros runtimes.
- El recuento de parametros del Hub (11,6B) no coincide con el nombre comercial (30B); conviene verificar el modelo base antes de planificar recursos.
- No se declaran idiomas soportados; el rendimiento en castellano no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/peenerbox/Amuse-Glummer-30B-v1-exl3
- Modelo base: https://huggingface.co/TheDrummer/Amuse-Glimmer-30B-v1
- Build heretic: https://huggingface.co/peenerbox/Amuse-Glimmer-30B-v1-heretic-exl3
- Modelo borrador DFlash-2: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw
