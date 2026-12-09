# wimmmm/deepseek-v4.1-flash-iq2xxs-radiance

## Resumen

DeepSeek-V4.1-Flash-IQ2XXS-Radiance es una redistribucion cuantizada del checkpoint oficial `deepseek-ai/DeepSeek-V4.1-Flash-1017`, publicada por el usuario wimmmm. Se trata de un empaquetado en formato GGUF IQ2_XXS (aproximadamente 2,3 bits por peso) de un modelo de arquitectura MoE (mixture of experts) con capacidades multimodales de imagen a texto, orientado especificamente al ecosistema AMD ROCm sobre GPUs RDNA4 (gfx1201). El autor lo presenta como un "contenedor radiance", es decir, un artefacto listo para servirse con el runtime Radiance en lugar de con llama.cpp o vLLM convencionales.

El modelo base es un MoE de DeepSeek con etiquetas think y soporte de contexto de hasta 1.048.576 tokens, segun la configuracion de despliegue incluida en la model card. La variante aqui descrita aplica cuantizacion uniforme IQ2_XXS a todas las reglas de expertos enrutados, mantiene el tronco y la atencion en q6_K-q8_0, usa iq4_nl para el modulo Engram y omite el drafter DSpark. El autor afirma que no hay abliteration, por lo que el comportamiento deberia coincidir con el modelo oficial.

Su relevancia es fundamentalmente practica: permite ejecutar un modelo de gran tamano en un nodo de 4 GPUs de consumo profesional (Radeon AI PRO R9700) con un contexto de 1M tokens y KV cache en fp8, algo que las variantes de mayor precision no permiten por limites de VRAM. El repositorio ocupa 268,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer, con modulo Engram y drafter DSpark omitido en esta variante |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (segun configuracion de despliegue) |
| Tipos de cuantizacion | GGUF IQ2_XXS uniforme (~2,3 bits) en expertos enrutados; tronco/atencion q6_K-q8_0; Engram iq4_nl |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en contenedor Radiance (`.rad`) |
| Tamano del repositorio | 268,9 GB (251 GiB segun la model card) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de un MoE con atencion transformer, un modulo denominado Engram y un drafter especulativo DSpark. Esta variante cuantizada conserva el tronco y las capas de atencion en precision relativamente alta (q6_K-q8_0), degrada los expertos enrutados a IQ2_XXS uniforme y mantiene el modulo Engram en iq4_nl. El drafter DSpark se omite, por lo que no hay decodificacion especulativa integrada en este contenedor (`num-speculative-tokens: 0` en la configuracion de ejemplo).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO. El autor indica explicitamente que no se ha aplicado abliteration y que el comportamiento debe coincidir con el del checkpoint oficial. La cuantizacion se realizo con la herramienta `rad-convert` dentro de la imagen `stilldeadcode/radiance:2.4.1`, usando la receta de forma UD-IQ1_S de Unsloth pero con todas las reglas de expertos a iq2_xxs.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada.
- Modo de razonamiento: la model card menciona etiquetas think en el modelo base, lo que implica soporte de cadenas de razonamiento explicitas.
- Contexto largo: hasta 1.048.576 tokens con KV cache en fp8, con un coste declarado de aproximadamente 1,8 GiB por rank.
- Capacidades de codigo y matematicas: no disponible de forma explicita en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modulo Engram y arquitectura MoE con enrutamiento por expertos; el drafter especulativo DSpark esta omitido en esta variante.

## Casos de uso

- Analisis de documentos extensos con imagenes: el contexto de 1M tokens permite procesar manuales tecnicos, informes o expedientes completos con figuras intercaladas en una sola pasada, sin fragmentacion.
- Asistencia sobre bases de codigo de gran tamano: con contexto de un millon de tokens se puede cargar un repositorio entero y hacer preguntas de arquitectura o refactorizacion, aunque la viabilidad depende de la calidad de la cuantizacion IQ2_XXS en tareas de codigo.
- Procesamiento multimodal por lotes en infraestructura AMD: el contenedor esta pensado para nodos con 4x Radeon AI PRO R9700; encaja en pipelines de extraccion de informacion de capturas, diagramas o documentos escaneados.
- Despliegue en laboratorios con hardware ROCm: equipos que ya disponen de GPUs RDNA4 pueden servir el modelo con el runtime Radiance sin depender de CUDA ni de GPUs NVIDIA.
- Experimentacion con cuantizacion extrema: util para investigadores que quieran medir la degradacion de un MoE grande a ~2,3 bits frente al checkpoint oficial en tareas de razonamiento y vision.
- Servicio de chat multi-turno con contexto largo: la configuracion de ejemplo soporta 4 secuencias concurrentes y cache de prefijo de 4096 MiB, adecuada para asistentes con historial extenso.
- Evaluacion comparativa de runtimes: la model card incluye mediciones entre la imagen bakon y la upstream 2.6.0, lo que permite reproducir y comparar rendimiento de decodificacion multi-stream.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (MMLU, HumanEval, GSM8K). Si incluye mediciones de rendimiento de inferencia en un nodo de 4x Radeon AI PRO R9700 a 300 W, con contexto de 1M tokens, KV en fp8 y 4 secuencias:

| Imagen | Decode x1 | Decode x4 | Decode x8 | Prefill @32k | Smoke test |
|---|---|---|---|---|---|
| bakon ds41-novl (recomendada) | 52,9 tok/s | 142,7 tok/s | 95,0 tok/s | no disponible | no disponible |
| upstream 2.6.0 | 54,6 tok/s | 65,6 tok/s | 96,9 tok/s | 2.796 tok/s | 8/8 PASS |

Como referencia, el autor menciona que la variante mixta iq1_s/iq2_xxs (243 GiB) alcanza 71,6 tok/s en x1 y 139-168 tok/s en x4 en el mismo equipo, pero con salidas mas ruidosas, y que la variante MXFP4 "lossless" (386 GiB) rinde a unos 4 tok/s porque sus 69 GiB por rank de expertos se transmiten por PCIe.

## Requisitos de hardware

- VRAM estimada: el autor indica que se necesitan aproximadamente 48 GiB por rank de pool de host fijado en memoria (pinned host pool), con 200.000 MiB configurados en el ejemplo; el peso total del contenedor es de 251 GiB.
- GPU recomendadas: 4x AMD Radeon AI PRO R9700 (gfx1201, RDNA4) segun la configuracion de referencia; tambien se menciona soporte ROCm en general.
- GPUs de consumo: no se documenta funcionamiento en GPUs consumer de gama alta tipo RX 7900 XTX; el modelo esta dimensionado para un nodo multi-GPU profesional.
- Opciones de despliegue: runtime Radiance, con la imagen `quay.io/wvdschel/radiance:bakon-ds41-novl-b8542e34455d` (recomendada) o `stilldeadcode/radiance:2.6.0` (upstream). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de sistema: `--privileged`, dispositivos `/dev/kfd` y `/dev/dri`, `--ulimit memlock=-1`, grupos `render` y `video`, y limite de memlock elevado en el servicio podman para evitar que el pool de host colapse y los expertos se transmitan desde disco.
- Latencia y throughput: ver tabla de rendimiento; el prefill medido en la imagen upstream es de 2.796 tok/s a 32k de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-IQ2XXS-Radiance (esta ficha) | no disponible (MoE) | 1.048.576 | IQ2_XXS uniforme, 251 GiB | MIT | 4x Radeon AI PRO R9700 (ROCm) |
| Variante mixta iq1_s/iq2_xxs del mismo autor | no disponible (MoE) | 1.048.576 | Mixta iq1_s/iq2_xxs, 243 GiB | MIT | 4x Radeon AI PRO R9700 (ROCm) |
| Variante MXFP4 "lossless" del mismo autor | no disponible (MoE) | 1.048.576 | MXFP4, 386 GiB | MIT | 4x Radeon AI PRO R9700 (ROCm) |
| Checkpoint oficial deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | Original (sin cuantizar) | no disponible | no disponible |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ2_XXS a ~2,3 bits puede degradar de forma apreciable la calidad en tareas sensibles a precision, como codigo, matematicas o razonamiento de varios pasos; el autor no publica evaluaciones de calidad frente al checkpoint original.
- El drafter DSpark esta omitido, por lo que no hay decodificacion especulativa y la latencia en x1 puede ser mayor que en otras variantes.
- El despliegue esta atado al runtime Radiance y a hardware AMD ROCm gfx1201; no se documenta compatibilidad con CUDA, vLLM, llama.cpp u Ollama.
- El pool de host fijado en memoria es critico: si el limite de memlock no es suficientemente alto, los expertos se transmiten desde disco y el rendimiento cae drasticamente.
- El repositorio no registra descargas ni likes, y el autor es un usuario individual, no el equipo oficial de DeepSeek; conviene verificar la integridad de los pesos antes de usarlos en produccion.
- La licencia declarada es MIT, pero al derivar del checkpoint oficial de DeepSeek conviene revisar los terminos del modelo base para uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni tasas de alucinacion; al ser una cuantizacion agresiva, el riesgo de alucinacion puede ser mayor que en el modelo original.
- La fecha de creacion del repositorio (2026-12-08) y la nomenclatura del modelo base deben tratarse con cautela; no se ha podido verificar de forma independiente la existencia del checkpoint oficial referenciado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wimmmm/deepseek-v4.1-flash-iq2xxs-radiance
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Imagen recomendada del runtime: quay.io/wvdschel/radiance:bakon-ds41-novl-b8542e34455d
- Imagen upstream del runtime: stilldeadcode/radiance:2.6.0
- Imagen de conversion: stilldeadcode/radiance:2.4.1
