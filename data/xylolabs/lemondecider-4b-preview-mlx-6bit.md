# Xylolabs/LemonDecider-4B-preview-MLX-6bit

## Resumen

LemonDecider-4B-preview-MLX-6bit es una cuantizacion calibrada en formato MLX de 6 bits del modelo inclusionAI/LemonDecider-4B-preview, un modelo de clasificacion de decisiones desarrollado por Xylolabs sobre el backbone Qwen3.5-4B. A diferencia de un modelo generativo convencional, LemonDecider no produce texto libre: recibe una pregunta de decision tipada junto con un estado (texto o JSON estructurado) y devuelve en un unico pase forward probabilidades calibradas sobre un conjunto de opciones, una probabilidad si/no o una puntuacion ordinal. Esto lo convierte en una pieza especializada para enrutamiento, clasificacion y toma de decisiones automatizada dentro de pipelines.

La version aqui descrita es una cuantizacion MLX orientada a Apple Silicon, con pesos de 6 bits (group_size=64, affine) y un runtime nativo en Python (`lemondecider_mlx.py`) que no requiere PyTorch ni transformers. El repositorio ocupa 3,4 GB y esta pensado para equipos con 16 GB de memoria unificada. Los pesos del backbone se distribuyen bajo licencia Apache 2.0 (Qwen3.5, Alibaba Cloud) y los componentes del protocolo de decision bajo licencia MIT.

El modelo base cuenta con 4.206.404.096 parametros y una capacidad de contexto de hasta 262.144 tokens por pregunta, con soporte de 1 a 255 opciones por consulta. Es relevante ahora porque ofrece una alternativa determinista y de baja latencia frente a los LLM generativos para tareas de decision, con metricas de fidelidad frente a BF16 documentadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5-4B (atencion lineal + atencion completa periodica) con cabeza de decision lineal sobre el estado oculto final |
| Parametros totales | 4.206.404.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (plantilla incluida) |
| Tipos de cuantizacion | MLX 6-bit group_size=64 affine (pesos principales y embeddings); 8-bit en compuertas de recurrencia Gated DeltaNet; BF16/FP32 en readout, layer norms, conv1d, A_log y dt_bias; existen variantes hermanas de 8-bit y 4-bit |
| Idiomas soportados | EN, ZH, KO (segun los prompts de calibracion y evaluacion del autor); no se documenta una lista oficial completa |
| Licencia | Apache 2.0 (backbone) + MIT (componentes del protocolo de decision) |
| Formato de pesos | safetensors (MLX), 3,42 GB, 6,51 bits efectivos por peso |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-4B en configuracion hibrida, combinando capas de atencion lineal con capas de atencion completa periodica. Sobre el estado oculto del ultimo token no de padding se aplica una cabeza de lectura lineal (`readout.weight`) que proyecta hacia hasta 255 opciones de decision. La atencion en las capas completas es no causal (SDPA), lo que permite que cada pregunta se responda de forma independiente y global sobre el estado de entrada. Los pesos se almacenan en BF16 y el postprocesado de probabilidades se realiza en FP32.

La cuantizacion de esta variante se calibro con 128 prompts de decision limpios en EN/ZH/KO, sin solapamiento con el conjunto de evaluacion, mediante un procedimiento de dos pasadas alternando OBS con ordenacion Hessiana y un refit Gauss-Seidel completo de `(scale, bias)` sobre la Hessiana. La precision se asigna por clase de tensor: 200 proyecciones principales del lenguaje a 6 bits, 48 compuertas de recurrencia Gated DeltaNet (`in_proj_a`, `in_proj_b`) a 8 bits, `embed_tokens` a 6 bits, y capas sensibles (readout, layer norms, conv1d, A_log, dt_bias) en BF16/FP32 sin perdida. Se omiten 297 tensores de `backbone.visual.*` (0,67 GB) porque el modelo es solo texto y rechaza entradas de imagen y video.

## Capacidades

- Clasificacion de decisiones tipadas: devuelve probabilidades calibradas sobre un conjunto de opciones (hasta 255) en un unico pase forward, sin generar texto.
- Decision si/no: produce una probabilidad `noul` para preguntas binarias.
- Puntuacion ordinal: emite una puntuacion ordinal (`score`) para decisiones con orden implicito.
- Entrada de texto y JSON estructurado: acepta estados en lenguaje natural o en JSON, adecuado para integrarse en sistemas que manejan objetos de estado.
- Contexto largo: hasta 262.144 tokens por pregunta, con error explicito si se excede el limite en lugar de truncar silenciosamente.
- Multilinguee limitado: calibrado y evaluado en ingles, chino y coreano.
- Sin bucle de chat: cada pregunta se responde de forma independiente, lo que simplifica el despliegue y reduce la latencia.
- Runtime nativo MLX sin PyTorch ni transformers, con dependencias minimas (`mlx`, `numpy`, `tokenizers`, `jinja2`).

## Casos de uso

- Enrutamiento de tickets de soporte: dado un estado en JSON con el contenido del ticket y metadatos, el modelo devuelve la probabilidad de cada categoria de destino en un solo pase, lo que permite clasificar y derivar sin un LLM generativo.
- Moderacion de contenido binaria: con la salida `noul` se obtiene una probabilidad calibrada de si un texto infringe una politica, util para umbrales ajustables en produccion.
- Clasificacion de intenciones en asistentes conversacionales: sobre el estado del dialogo, el modelo elige entre un conjunto acotado de acciones o intents, integrable como paso previo a un agente generativo.
- Evaluacion de riesgo en creditos o seguros: la puntuacion ordinal `score` permite ordenar solicitudes segun riesgo con una salida calibrada y trazable.
- Toma de decisiones en pipelines de datos: clasificar registros estructurados (por ejemplo, estados de pedido) en categorias de accion sin generar texto, reduciendo coste y latencia frente a un LLM.
- Investigacion en calibracion: al devolver probabilidades calibradas y no texto, es adecuado para estudiar la fiabilidad de decisiones automatizadas y comparar tecnicas de cuantizacion.
- Despliegue local en Apple Silicon: con 3,42 GB y 16 GB de memoria unificada, permite ejecutar clasificacion de decisiones en portatiles Mac sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a PyTorch BF16 exacto (control de auto-KL de 0,000000) sobre 75 peticiones de decision retenidas (`choice`, `noul`, `score` en EN/ZH/KO mas `example.json`):

| Cuantizacion | Tamano | KL de decision | Acuerdo top-1 | PCC de logits validos | Ejemplo |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,47 GB | 0,000076 | 100,00 % (75/75) | 0,999978 | 3/3 |
| MLX 6-bit | 3,42 GB | 0,000278 | 100,00 % (75/75) | 0,999905 | 3/3 |
| MLX 4-bit | 2,53 GB | 0,005883 | 100,00 % (75/75) | 0,997696 | 3/3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 3,42 GB para los pesos en 6 bits; con overhead del runtime, se recomienda al menos 8 GB libres y 16 GB de memoria unificada para un uso holgado.
- GPU recomendadas: Apple Silicon (serie M) con memoria unificada de 16 GB o superior. No esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en consumer GPU: si, en equipos Mac con chip M y 16 GB de memoria unificada; las variantes de 4 bits (2,53 GB) reducen aun mas el requisito.
- Opciones de despliegue: runtime nativo MLX incluido (`lemondecider_mlx.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LemonDecider-4B-preview-MLX-6bit | 4,21 B | 262.144 tokens | MLX safetensors 6-bit | Apache 2.0 + MIT | Hugging Face (Xylolabs) |
| LemonDecider-4B-preview-MLX-8bit | 4,21 B | 262.144 tokens | MLX safetensors 8-bit | Apache 2.0 + MIT | Hugging Face (Xylolabs) |
| LemonDecider-4B-preview-MLX-4bit | 4,21 B | 262.144 tokens | MLX safetensors 4-bit | Apache 2.0 + MIT | Hugging Face (Xylolabs) |
| inclusionAI/LemonDecider-4B-preview | 4,21 B | 262.144 tokens | BF16 (transformers) | Apache 2.0 + MIT | Hugging Face (inclusionAI) |

No se dispone de datos de benchmarks comparativos con otros modelos de clasificacion de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto y JSON: rechaza entradas de imagen y video; los pesos visuales se han eliminado deliberadamente.
- Idiomas: la calibracion y evaluacion se limitan a EN/ZH/KO; el rendimiento en castellano u otros idiomas no esta documentado.
- No es un modelo generativo: no produce respuestas en texto libre ni mantiene un bucle de chat; su uso esta restringido a decisiones tipadas.
- Contexto estricto: si una peticion excede los 262.144 tokens, el modelo lanza un error en lugar de truncar, lo que exige gestion previa del tamano de entrada.
- Riesgo de alucinacion: aunque la salida es probabilistica y calibrada, las probabilidades pueden estar mal calibradas fuera de la distribucion de entrenamiento; conviene validar umbrales en produccion.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Licencia: el backbone es Apache 2.0 y el protocolo de decision MIT; es necesario conservar los avisos `LICENSE`, `LICENSE.code` y `NOTICE` del modelo base.
- Dependencia de Apple Silicon: el formato MLX limita el despliegue a hardware Apple; para otros entornos habria que usar el modelo base en BF16.
- Madurez: es una version preview y la cuantizacion se publico el 2026-12-07; no hay historial de estabilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Repositorio del runtime y assets: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md y accuracy-by-size.csv (incluidos en el repositorio del modelo)
