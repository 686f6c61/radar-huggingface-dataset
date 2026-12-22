# sandpies/cleantie-v2Sing-hybrid

## Resumen

CleanTie & HandTie es una familia de checkpoints derivados de MiniMax-H3 Ref2VA, un modelo de difusion para generacion de audio y video a partir de imagen o referencia, distribuidos en formato de archivo unico para ComfyUI. El autor, sandpies, publica una suite de variantes cuantizadas (INT8, W6, W4W6, BF16) optimizadas para inferencia en 8 pasos y con un peso minimo de 14,3 GiB, lo que reduce de forma sustancial los requisitos de VRAM respecto al modelo base.

La relevancia actual del repositorio radica en su enfoque de "rebase" sobre el backbone MiniMax-H3: la serie V3 reconstruye el modelo desde cero sobre `Minimax-h3_Singularity_V3` e introduce bloqueos selectivos de atencion (bloques 0-7, 25-49 y 40-49) para preservar la fidelidad de audio y evitar regresiones del modelo base. El repositorio acumula 76.917 descargas y 48 likes, y su tamano total asciende a 1949,2 GB.

No se dispone de datos sobre arquitectura interna detallada, numero de parametros, longitud de contexto ni idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de audio y video (pipeline image-to-video, familia MiniMax-H3 Ref2VA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, INT8 (MinMaxxed), W6 (G16 HQ), W4W6 (compact), GPTQ, convrot |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (etiquetada como `other`) |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

El modelo se basa en MiniMax-H3 en su variante Ref2VA (referencia a video y audio), un pipeline de difusion que genera video y audio condicionado por una imagen o referencia. La serie V3 del repositorio realiza un "rebase" completo sobre el backbone `DataifyResearch/Minimax-h3_Singularity_V3` en BF16 sin ruido, en lugar de aplicar un parche sobre V2. Sobre esa base se aplican bloqueos de atencion selectivos: el `token_refiner` y `condition_proj` se fijan a 0,80 de Ref2VA y 0,20 de FL2VA; se anula la inyeccion de `K` de SingV3 en los bloques 25 a 49; se mantiene un ancla temprana escalonada en los bloques 0 a 7; y se preserva la cola de audio pura en los bloques 40 a 49 con `mlp.fc2` fijado y `adaln_proj` en FP32 con separacion de modalidades.

Los checkpoints turbo de 8 pasos integran una pasada FP32 `1.0x PureTurbo_NoTR` y reportan verificacion sobre un conjunto held-out neutral `H_val` con NRMSE entre -39,14% y -39,34% frente a INT8 ingenuo. Se mencionan LoRAs aplicadas (por ejemplo `Anatomy_V2_Lean` y `10Eros_Max_raw_v1.0_ref2va`) y una receta de doble K (`Dual-K`). No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de video a partir de imagen o referencia (pipeline image-to-video).
- Generacion conjunta de audio y video (audio-video-generation), con cola de audio preservada en los bloques 40 a 49.
- Inferencia turbo en 8 pasos, con variantes "unturbo" disponibles para ajuste fino.
- Soporte de cuantizacion multiple: BF16, INT8 MinMaxxed, W6 G16 HQ y W4W6 compact, hasta 14,3 GiB.
- Compatibilidad con ComfyUI mediante archivos unicos de difusion.
- Variantes con LoRA de anatomia y de estilo (por ejemplo `Anatomy_V2_Lean`, `10Eros_Max_raw_v1.0_ref2va`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue.

## Casos de uso

- Generacion de clips anime a partir de una imagen de referencia: los checkpoints etiquetados como `anime` y `ref2va` permiten producir video con audio a partir de una sola referencia visual, usando la inferencia turbo de 8 pasos para reducir tiempos de generacion.
- Prototipado rapido en ComfyUI: al distribuirse como archivos unicos en safetensors, se pueden cargar directamente en flujos de ComfyUI sin conversion previa, lo que acelera la iteracion de prompts y estilos.
- Despliegue en GPU de gama alta con VRAM limitada: la variante W4W6 compact de 14,3 GiB permite ejecutar el modelo en tarjetas consumer de 24 GB, algo inviable con el backbone BF16 completo.
- Produccion de video con audio sincronizado: la preservacion de la cola de audio pura en los bloques 40 a 49 esta orientada a mantener coherencia audio-video en clips generados.
- Ajuste de estilo mediante LoRA: las variantes `SilkTie`, `HandTie`, `InkTie` y `MotionTie` permiten seleccionar estilos concretos sin reentrenar el modelo base.
- Investigacion sobre cuantizacion de modelos de difusion: el repositorio publica metricas NRMSE sobre `H_val` para comparar recetas de cuantizacion (INT8, W6, W4W6), util como referencia para estudiar el impacto de la cuantizacion en modelos de video.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son las metricas NRMSE sobre el conjunto held-out neutral `H_val` para las variantes V3:

| Variante | Receta | Neutral `H_val` (INT8 MinMaxxed) | Mejora vs INT8 ingenuo |
|---|---|---|---|
| Handtie-V3-Spine | Spine V3 puro (0% LoRA de anatomia) | 0,7552% -> 0,4581% | -39,34% |
| Handtie-V3-Core | Spine V3 + 1,0x CoreTrio | 0,7559% -> 0,4600% | -39,14% |
| Handtie-V3-NsfwPLUS | Spine V3 + 1,0x Anatomy_V2_Lean | 0,7554% -> 0,4594% | -39,18% |
| SilkTie-V3 | Spine V3 x 10Eros_Max_raw_v1.0_ref2va + 1,0x PureTurbo_NoTR | 0,7561% -> 0,4587% | -39,33% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante W4W6 compact ocupa 14,3 GiB, lo que permite inferencia en GPUs de 16 GB o superiores; las variantes BF16 requieren bastante mas VRAM (no se especifica la cifra exacta).
- GPU recomendadas: no se indican modelos concretos en la informacion proporcionada; por el tamano de las variantes cuantizadas, encajan en RTX 4090 (24 GB) y GPUs de datacenter como A100 o H100 para las versiones BF16.
- Cabe en GPU consumer: si, al menos la variante W4W6 compact de 14,3 GiB en tarjetas de 16 GB o mas.
- Opciones de despliegue: ComfyUI (formato diffusion-single-file); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de difusion.
- Latencia y throughput: no disponibles; se menciona inferencia turbo en 8 pasos, pero sin cifras de tiempo por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CleanTie & HandTie (este repo) | no disponible | no disponible | NRMSE H_val -39,14% a -39,34% vs INT8 | MiniMax-H3 Community License | Hugging Face, safetensors |
| MiniMaxAI/MiniMax-H3 (base) | no disponible | no disponible | no disponible | MiniMax-H3 Community License | Hugging Face |
| DataifyResearch/Minimax-h3_Singularity_V3 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Pika-Labs/Pika-H3-Flex | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La serie V3 esta marcada como experimental: no ha completado la validacion visual en vivo y V2 sigue siendo la version recomendada para uso diario.
- El modelo base y sus derivados se distribuyen bajo la MiniMax-H3 Community License Agreement, con restricciones que deben revisarse antes de uso comercial.
- El repositorio incluye variantes con contenido para adultos (etiquetas `NsfwPLUS`, `10Eros`) y LoRAs de anatomia, lo que exige control de acceso y filtrado en entornos de produccion.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de fidelidad semantica en la informacion disponible.
- Idiomas soportados: no disponibles; el modelo es de generacion audiovisual, no de texto.
- El tamano total del repositorio (1949,2 GB) implica costes de almacenamiento y descarga elevados; conviene descargar solo la variante necesaria.
- La cuantizacion INT8 y W4W6 introduce perdida de calidad frente a BF16; las metricas NRMSE publicadas solo cubren el conjunto `H_val` neutral.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sandpies/cleantie-v2Sing-hybrid
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax-H3 Community: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Backbone Singularity V3: https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3
- Carpeta experimental V3: https://huggingface.co/sandpies/cleantie-v2Sing-hybrid/tree/main/experimental_v3
