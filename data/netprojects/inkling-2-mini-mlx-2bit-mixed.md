# netprojects/Inkling-2-Mini-MLX-2bit-mixed

## Resumen

Inkling 2 Mini MLX 2-bit mixed es una cuantizacion del modelo multimodal Inkling 2 Mini de Thinking Machines, adaptada por NetProjects para ejecutarse en Apple Silicon mediante MLX. El modelo original es un mixture-of-experts (MoE) de 26.400 millones de parametros totales con unos 3.400 millones activos por token, disenado para entrada de texto e imagen y con una ventana de contexto de hasta un millon de tokens. Esta version reduce el peso a 9,5 GB (mas 0,64 GB del borrador de decodificacion especulativa) para que quepa en Macs de 16 GB de memoria unificada.

La relevancia de esta ficha esta en que demuestra como una receta de cuantizacion por capas (LayerFit) permite llevar un MoE multimodal de 26B a un equipo de consumo sin un runtime personalizado: el resultado carga en mlx-vlm estandar y conserva el encoder de vision y el borrador DSpark. La arquitectura subyacente es un transformer MoE con bucle (las doce capas centrales se ejecutan tres veces, lo que da 48 pasadas de capa por token) e incluye decodificacion especulativa.

Conviene leer esta ficha como una evaluacion de la cuantizacion, no del modelo base: los datos de fidelidad respecto al original (porcentaje de siguiente token identico, divergencia KL, aciertos en GSM8K) son los que aporta el autor de la cuantizacion, y las capacidades del modelo heredan las del Inkling 2 Mini original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (inkling2_loop), vision encoder incluido, decodificacion especulativa DSpark |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | ~3,4B por token |
| Longitud de contexto | Hasta 1.000.000 de tokens (modelo base) |
| Tipos de cuantizacion | MLX affine por capas: expertos en 2 y 3 bits (grupo 128), atencion en 4, 5 y 6 bits (grupo 64 o 128), embeddings 4 bits (grupo 128), capa de salida 4 bits (grupo 64), vision encoder 2 bits (grupo 128) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas mtp.safetensors para el borrador especulativo |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts con 24 capas, de las cuales las doce centrales se reejecutan tres veces, sumando 48 pasadas de capa por token. Combina un encoder de vision con el tronco de texto, de modo que acepta entrada image-text-to-text. El autor de la cuantizacion no detalla el dataset de entrenamiento original ni si hubo RLHF o DPO; esa informacion corresponde a la model card de Thinking Machines, no incluida en la informacion disponible.

La innovacion de esta version es la receta LayerFit: en lugar de aplicar la misma precision a todas las capas, se mide el impacto de cada eleccion de bits y tamano de grupo sobre la salida del modelo y se reparten los bits donde mas importan. Los expertos enrutados se recuantizan desde sus valores NVFP4 / MXFP8 originales. El resultado es una cuantizacion mixta que cabe en unos 10,7 GB de memoria de GPU disponibles en un Mac de 16 GB. Se incluye el borrador de decodificacion especulativa DSpark (mtp.safetensors) para acelerar la generacion.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Entrada de imagen (image-text-to-text) mediante el vision encoder incluido, aunque en 2 bits la precision en detalles finos es menor.
- Soporte de tool calling / function calling en formato OpenAI a traves de la libreria inkling2-mlx.
- Razonamiento multi-paso y uso como agente, heredado del modelo base.
- Contexto largo de hasta un millon de tokens en el modelo original (limitado en la practica por la memoria del equipo).
- Decodificacion especulativa integrada para reducir latencia.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Asistente local en un Mac de 16 GB: el modelo cabe en memoria unificada y permite conversaciones multi-turno sin conexion, adecuado para quien quiere privacidad y no depender de la nube.
- Prototipado de agentes con tool calling: gracias al soporte de function calling en formato OpenAI, se puede integrar en flujos que consultan APIs o ejecutan acciones, usando el contexto largo para mantener el estado de la conversacion.
- Analisis de imagenes con texto: el encoder de vision permite describir o responder preguntas sobre capturas y fotos, aceptable para tareas donde no se exige precision milimetrica (colores y posiciones se resuelven, formas finas pueden fallar).
- Desarrollo y pruebas de pipelines MLX: sirve como banco de pruebas para validar integraciones con mlx-vlm y LM Studio antes de pasar a builds de mayor precision.
- Resumen y procesamiento de documentos largos: el contexto de hasta 1M tokens del modelo base permite ingerir documentos extensos, siempre que la memoria del equipo lo permita.
- Educacion e investigacion: permite estudiar el comportamiento de un MoE multimodal cuantizado en hardware de consumo, comparando fidelidad frente al original con las metricas publicadas.
- Generacion de codigo asistida en local: util para autocompletado y explicaciones, aunque con menor fidelidad que el build de 4 bits.

## Benchmarks y rendimiento

Datos aportados por el autor de la cuantizacion, comparando con la implementacion Transformers del modelo original:

| Metrica | Este build (2-bit) | 2.5-bit | 3-bit | 4-bit | 4/8-bit |
|---|---|---|---|---|---|
| Mismo siguiente token que el original | 90,2% | 91,0% | 95,9% | 98,6% | 98,4% |
| KL medio frente al original | 0,1066 | 0,0656 | 0,0157 | 0,0023 | 0,0018 |
| GSM8K (50 preguntas) | 47/50 | 46/50 | 48/50 | 48/50 | 47/50 |
| Memoria pico con prompt de 8K tokens | 17,05 GB | 18,25 GB | 21,4 GB | 23,6 GB | 27,8 GB |
| Tamano de pesos | 9,5 GB | 10,8 GB | 14,1 GB | 16,5 GB | 19,5 GB |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval u otros benchmarks del modelo base.

## Requisitos de hardware

- VRAM/memoria unificada: unos 9,5 GB de pesos mas 0,64 GB del borrador; memoria pico medida de 17,05 GB con prompt de 8K tokens, por lo que requiere ajustes en un Mac de 16 GB.
- Equipo objetivo: Macs con Apple Silicon y 16 GB de memoria unificada (uso "stretch": cerrar aplicaciones, prompts de pocos miles de tokens y elevar el limite de memoria de GPU con `sudo sysctl iogpu.wired_limit_mb=12800`).
- Para 24 GB se recomienda el build de 2,5 bits; para 32 GB el de 3 bits; para 32-48 GB el de 4 bits; para 64 GB o mas el de 4/8 bits.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato es MLX para Apple Silicon.
- Despliegue: mlx-vlm estandar (rama main o siguiente release), LM Studio y la libreria inkling2-mlx para tool calls.
- Latencia y throughput: no disponibles; la decodificacion especulativa DSpark esta pensada para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini MLX 2-bit mixed (este) | 26,4B (3,4B activos) | 1M (base) | Apache 2.0 | MLX, Apple Silicon, 9,5 GB |
| Inkling 2 Mini LayerFit MLX 2.5-bit | 26,4B (3,4B activos) | 1M (base) | Apache 2.0 | MLX, 10,8 GB |
| Inkling 2 Mini LayerFit MLX 4-bit | 26,4B (3,4B activos) | 1M (base) | Apache 2.0 | MLX, 16,5 GB |
| Inkling 2 Mini original (Thinking Machines) | 26,4B (3,4B activos) | 1M | Apache 2.0 | Transformers, pesos completos |

La comparativa se limita a los distintos builds del mismo modelo; no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits degrada la fidelidad: solo coincide con el siguiente token del original en el 90,2% de las posiciones y presenta un KL medio de 0,1066, muy superior al 0,0018 del build de 4/8 bits.
- El vision encoder en 2 bits reduce la precision en imagenes: el autor documenta errores como confundir un circulo con un ovalo.
- En un Mac de 16 GB el uso es "stretch": requiere cerrar aplicaciones y limitar la longitud del prompt; la memoria pico con 8K tokens (17,05 GB) supera la memoria disponible por defecto.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equivalente al original.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Thinking Machines.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin reconversion.
- No se han publicado benchmarks estandar (MMLU, HumanEval) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-2bit-mixed
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build de 2,5 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build de 3 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build de 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Repositorio inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Perfil del autor con otros modelos: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
