# TechPrototyper/Qwen4-35B-A3B-NVFP4-W4A16-abliterated-vllm

## Resumen

Qwen4-35B-A3B-NVFP4-W4A16-abliterated-vllm es una variante comunitaria del modelo Qwen4-35B-A3B de Alibaba, publicada por TechPrototyper. Se trata de una compilacion en cuantizacion NVFP4 con activaciones W4A16 (pesos de 4 bits, activaciones de 16 bits), pensada para ejecutarse en vLLM estandar sobre una unica GPU de consumo, en concreto una RTX 5090. Sobre esa base cuantizada se ha aplicado una edicion de ablacion direccional que reduce el comportamiento de rechazo (refusal) del modelo original, siguiendo la metodologia publicada por OpenUncensored.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B original, con 40 capas que combinan atencion lineal y atencion dispersa, 256 expertos enrutados y una ventana de contexto declarada de 860k tokens con soporte de vision. El checkpoint pesa 45,7 GB en disco y contiene 56.823.261.843 parametros segun los safetensors publicados, si bien la nomenclatura del modelo indica 35B totales y 3B activos, dato que no coincide con el recuento real de tensores.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantizacion de 4 bits con formato NVFP4 compatible con el path ModelOpt de vLLM, contexto muy largo con capacidades multimodales (imagen y video), y una modificacion deliberada del comportamiento de rechazo. Es un artefacto claramente orientado a experimentacion e investigacion, no a despliegues de produccion con requisitos de seguridad o cumplimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (20 capas de atencion lineal, 6 de atencion dispersa, 40 capas totales), torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); la nomenclatura indica 35B totales / 3B activos |
| Parametros activos | 3B (segun nomenclatura del modelo base; no verificado en la informacion disponible) |
| Longitud de contexto | 860k tokens (declarado en la model card) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos de 4 bits, activaciones de 16 bits), con escalas de bloque buscadas por MSE; pesos BF16 en proyecciones de atencion y expertos compartidos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (17 de 23 shards de pesos modificados respecto al build base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (revision 849378c8db0d4537b7c6731738147378729d8920 en BF16 para los pesos no MTP, y revision e45bb9529f2e6c3f4c2c91984926a3e1619f296d para la cabeza MTP). La arquitectura es un MoE con 40 capas: 20 usan atencion lineal (linear_attn) y 6 usan atencion dispersa (self_attn), con 256 expertos enrutados por capa y un experto compartido. Incluye una torre de vision para entrada image-text-to-text y una tabla PLE/Engram que, segun la model card, es byte-identica a la del release oficial Qwen/Qwen4-35B-A3B-FP8.

La cuantizacion NVFP4 se realizo con NVIDIA TensorRT Model Optimizer (NVFP4QTensor, Apache-2.0), aplicando busqueda de escalas de bloque por MSE sobre los expertos enrutados; el resto de pesos se mantiene como Qwen los publico. La edicion de ablacion direccional se aplica sobre las 26 capas 8-33 (de 40): para cada peso que escribe en el residual stream se aplica W' = W - 1.5 · B Bᵀ W, donde B es una base de rango 2 de las direcciones de rechazo de esa capa. Los pesos editados son la proyeccion de salida de atencion, el down_proj del experto compartido y el down_proj de los 256 expertos enrutados. La fuerza 1.5 elimina la componente de rechazo y devuelve la mitad invertida, dejando una componente residual de 0,5x la original.

Las comprobaciones de build reportadas por el autor incluyen: componente de rechazo restante en down_proj de expertos tras re-codificar NVFP4 de 0,502-0,504 (objetivo 0,500); coseno de la direccion tras la edicion de -0,985 a -0,988; error RMS relativo de cuantizacion de los expertos re-codificados de 0,0857-0,0860 (build base 0,0859); y tamano relativo de la edicion del 4,5-5,4 % (Frobenius). El autor indica que se probaron cinco variantes y que solo la publicada recibio la evaluacion larga. No se detalla en la informacion disponible el volumen ni la composicion de los datos de entrenamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto declarada de 860k tokens.
- Entrada multimodal image-text-to-text: procesamiento de imagenes mediante torre de vision.
- Soporte de video segun las etiquetas del repositorio (vision, video).
- Razonamiento de multiples pasos y uso en pipelines de agentes (etiquetas long-context y agent-oriented en el ecosistema Qwen4).
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque el autor menciona un "tool gate" en la evaluacion de variantes.
- Capacidades multilingues: no disponibles; el autor menciona haber proyectado "eight trait and language directions" en una variante, pero no se detalla la cobertura de idiomas.
- Comportamiento de rechazo reducido de forma deliberada (abliterated/uncensored): el modelo responde a prompts que el base rechazaria.
- Modo thinking: la model card no lo detalla; no disponible.

## Casos de uso

- Investigacion sobre alineacion y refusal: el modelo permite estudiar como la ablacion direccional afecta al comportamiento de rechazo en un MoE cuantizado, comparando con el build base NVFP4 sin editar.
- Procesamiento de documentos largos con imagenes: la ventana de 860k tokens y la torre de vision permiten analizar informes, contratos o expedientes con figuras y tablas en una sola pasada.
- Analisis de video y transcripcion visual: las etiquetas de video sugieren uso en resumen y extraccion de informacion de clips, adecuado por el contexto largo y la entrada multimodal.
- Despliegue en una unica RTX 5090: el formato NVFP4 W4A16 y el soporte en vLLM estandar permiten servir el modelo en hardware de consumo, util para prototipos y demos locales.
- Evaluacion de robustez y red teaming: al tener el refusal reducido, sirve como sujeto de prueba para medir la eficacia de filtros externos y clasificadores de seguridad.
- Generacion de codigo y tareas tecnicas: hereda las capacidades del Qwen4-35B-A3B base, con contexto suficiente para repositorios completos; requiere validacion manual por el riesgo de alucinacion.
- Experimentos de cuantizacion: el checkpoint y los scripts de build permiten reproducir y comparar el impacto de NVFP4 frente a BF16 y FP8 en calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta unicamente mediciones de su propio harness, no benchmarks publicos, y la model card se interrumpe antes de detallar los resultados. Los datos disponibles son las comprobaciones de build:

| Comprobacion | Resultado |
|---|---|
| Componente de rechazo restante en down_proj de expertos (objetivo 0,500) | 0,502 - 0,504 |
| Coseno de la direccion tras la edicion (esperado -1) | -0,985 a -0,988 |
| Error RMS relativo de cuantizacion de expertos re-codificados | 0,0857 - 0,0860 (base: 0,0859) |
| Tamano relativo de la edicion (Frobenius) | 4,5 - 5,4 % |
| Edicion nula (fuerza 0) frente a bytes publicados, una capa | 150 de 150.995.200 valores difieren |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 45,7 GB en disco; en inferencia con NVFP4 W4A16 se requiere aproximadamente esa cifra mas overhead de KV cache y activaciones. Con contexto de 860k tokens la KV cache puede crecer de forma significativa; el autor menciona NVFP4 KV cache y offload a disco Engram en la imagen qwen4 de vLLM.
- GPU recomendada: RTX 5090 (objetivo declarado del build, 32 GB de VRAM; requiere offload de parametros via --cpu-offload-params para el checkpoint completo).
- Otras GPU: A100 80 GB y H100 80 GB permiten cargar el modelo sin offload; no confirmado en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 5090 con offload; en GPU de 24 GB (RTX 4090) no cabe el checkpoint completo sin offload agresivo.
- Despliegue: vLLM estandar con la imagen vllm/vllm-openai:qwen4, que incluye el path ModelOpt W4A16_NVFP4, KV cache NVFP4, KV cache extensible, offload a disco Engram y --cpu-offload-params. No requiere plugin ni kernels parcheados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| TechPrototyper/Qwen4-35B-A3B-NVFP4-W4A16-abliterated-vllm | 56,8B (safetensors) | 860k | NVFP4 W4A16 | apache-2.0 | Refusal reducido, vision y video, vLLM estandar |
| TechPrototyper/Qwen4-35B-A3B-NVFP4-W4A16-vllm | 56,8B (safetensors) | 860k | NVFP4 W4A16 | apache-2.0 | Build base sin edicion de refusal |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | BF16 | apache-2.0 | Fuente de las direcciones de refusal; sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B (nomenclatura) | 860k | BF16 / FP8 | apache-2.0 | Modelo oficial de Alibaba, comportamiento de rechazo intacto |

## Limitaciones y advertencias

- El comportamiento de rechazo ha sido reducido deliberadamente: el modelo puede generar contenido que el base rechazaria. No es un asistente "seguro" de proposito general y el autor lo advierte explicitamente.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion de 4 bits puede incrementar la degradacion en tareas de razonamiento fino, aunque el error RMS reportado es similar al del build base.
- Sesgos conocidos: no documentados en la informacion disponible; los sesgos del modelo base Qwen4 se heredan sin mitigacion adicional.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no esta afiliado a Alibaba ni a OpenUncensored y no hay endorsement de estos; el uso en produccion con requisitos de cumplimiento o seguridad no esta recomendado por el propio autor.
- Coincidencia de parametros: la nomenclatura indica 35B totales / 3B activos, pero los safetensors suman 56,8B; conviene verificar el recuento real antes de dimensionar hardware.
- Idiomas: no disponibles; no se puede garantizar cobertura multilingue mas alla del modelo base.
- Evaluacion limitada: solo la variante publicada recibio la evaluacion larga del autor, y los resultados de esa evaluacion no estan disponibles en la informacion proporcionada; no hay benchmarks publicos independientes.
- Contexto de 860k: la KV cache a esa longitud puede exceder la VRAM de una RTX 5090; el autor depende de KV cache NVFP4 y offload a disco, lo que afecta a la latencia.
- Fecha de creacion 2026-12-12 y solo 16 descargas: ecosistema de validacion muy reducido.

## Enlaces

- Hugging Face: https://huggingface.co/TechPrototyper/Qwen4-35B-A3B-NVFP4-W4A16-abliterated-vllm
- Build base NVFP4: https://huggingface.co/TechPrototyper/Qwen4-35B-A3B-NVFP4-W4A16-vllm
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Fuente de la edicion de refusal: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- NVIDIA TensorRT Model Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer
- vLLM: https://github.com/vllm-project/vllm
- Paper referenciado (arXiv 2603.04444): https://arxiv.org/abs/2603.04444
- Paper referenciado (arXiv 2506.16655): https://arxiv.org/abs/2506.16655
