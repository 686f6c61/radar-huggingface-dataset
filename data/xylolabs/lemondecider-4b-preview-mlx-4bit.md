# Xylolabs/LemonDecider-4B-preview-MLX-4bit

## Resumen

LemonDecider-4B-preview-MLX-4bit es una cuantizacion calibrada en 4 bits para Apple Silicon del modelo inclusionAI/LemonDecider-4B-preview, publicada por Xylolabs. No es un modelo generativo al uso: es un clasificador de decisiones que responde preguntas tipificadas sobre un estado de texto o JSON y devuelve probabilidades calibradas sobre opciones, una probabilidad si/no (noul) o una puntuacion ordinal, todo en un unico forward pass y sin generar texto de respuesta.

El modelo base emplea un backbone Qwen3.5-4B hibrido (atencion lineal combinada con atencion completa periodica) y anade una cabeza de lectura lineal sobre el estado oculto final que soporta hasta 255 opciones. Esta version MLX reduce el peso a 2,53 GB (4,81 bits efectivos por peso) mediante cuantizacion afin por grupos con calibracion Hessiana, manteniendo una precision casi identica al BF16 original segun las metricas del autor.

Su relevancia practica esta en el despliegue local en Mac: elimina la dependencia de PyTorch y transformers (runtime nativo MLX en `lemondecider_mlx.py`), cabe en equipos con 8-16 GB de memoria unificada y ofrece una tasa de coincidencia top-1 del 100% frente al modelo BF16 en el conjunto de evaluacion del autor. Es una pieza util para enrutado, moderacion o toma de decisiones estructurada en pipelines donde no se quiere pagar el coste de un LLM generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5-4B (atencion lineal + atencion completa periodica) con cabeza de decision lineal |
| Parametros totales | 4.206.404.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (plantilla incluida) |
| Tipos de cuantizacion | MLX 4-bit (group_size=64, affine); variantes hermanas 6-bit y 8-bit |
| Idiomas soportados | EN, ZH, KO (segun calibracion y evaluacion del autor); resto no disponible |
| Licencia | Apache 2.0 (backbone Qwen3.5, Alibaba Cloud); componentes del protocolo de decision bajo MIT |
| Formato de pesos | safetensors (MLX), runtime nativo `lemondecider_mlx.py` |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-4B, un transformer hibrido que alterna capas de atencion lineal con capas de atencion completa periodica, operadas mediante SDPA en modo no causal. Sobre el estado oculto del ultimo token no de relleno se aplica una cabeza de lectura lineal que produce logits sobre hasta 255 opciones, una probabilidad si/no o una puntuacion ordinal. El modelo base es text-only: rechaza entradas de imagen y video, y por eso la cuantizacion omite 297 tensores de `backbone.visual.*` (0,67 GB) que no se usan.

La cuantizacion se calibro con 128 prompts de decision limpios en EN/ZH/KO sin solapamiento con el conjunto de evaluacion, usando dos pasadas alternas de OBS con ordenacion Hessiana y un refit Gauss-Seidel completo de `(scale, bias)` sobre la Hessiana. La precision se asigna por clase de tensor: 200 proyecciones principales del lenguaje en 4-bit (group_size=64 affine), 48 puertas de recurrencia Gated DeltaNet (`in_proj_a`, `in_proj_b`) en 8-bit, `embed_tokens` en 6-bit, y `readout.weight`, layer norms, `conv1d`, `A_log` y `dt_bias` en BF16/FP32 sin perdida. No se dispone de informacion sobre el proceso de entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Clasificacion de decisiones tipificadas: devuelve probabilidades calibradas sobre hasta 255 opciones en un unico forward pass, sin generar texto.
- Modo `noul`: probabilidad si/no sobre una pregunta binaria.
- Modo `score`: puntuacion ordinal sobre un estado dado.
- Entrada de texto libre y JSON estructurado; no admite imagenes ni video.
- Contexto de hasta 262.144 tokens por pregunta; las peticiones que exceden el limite lanzan error en lugar de truncar silenciosamente.
- Multilinguee limitado a EN, ZH y KO segun la calibracion y evaluacion del autor.
- No soporta tool calling, function calling ni razonamiento agente multi-paso: es un clasificador, no un generador.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Enrutado de peticiones en pipelines: dado un estado textual o JSON, el modelo devuelve la probabilidad de cada ruta candidata en un solo forward pass, lo que permite decidir el siguiente paso sin coste de generacion.
- Moderacion y filtrado binario: el modo `noul` evalua si un contenido cumple una politica concreta y devuelve una probabilidad calibrada, adecuada para umbrales ajustables en produccion.
- Clasificacion de tickets de soporte: con contexto de hasta 262k tokens se puede pasar el historial completo de una conversacion y obtener la categoria o la accion recomendada.
- Puntuacion ordinal de calidad: el modo `score` permite ordenar respuestas, resenas o candidatos en una escala definida, util para ranking y evaluacion automatica.
- Decisiones sobre estados estructurados: al aceptar JSON, encaja en flujos de aprobacion (devoluciones, reembolsos, verificaciones) donde la decision depende de varios campos.
- Despliegue local en Mac para prototipado: el runtime nativo MLX sin PyTorch permite iterar en un portatil Apple Silicon con 8-16 GB de memoria unificada antes de mover la logica a servidor.
- Evaluacion de politicas en investigacion: la calibracion y las metricas KL frente a BF16 facilitan estudios de sensibilidad a la cuantizacion en tareas de decision.

## Benchmarks y rendimiento

Metricas publicadas por el autor frente a PyTorch BF16 (control de auto-KL 0,000000) sobre 75 peticiones de decision reservadas (`choice`, `noul`, `score` en EN/ZH/KO mas `example.json`):

| Variante | Tamano | KL de decision | Coincidencia top-1 | PCC de logits validos | Ejemplo |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,47 GB | 0,000076 | 100,00% (75/75) | 0,999978 | 3/3 |
| MLX 6-bit | 3,42 GB | 0,000278 | 100,00% (75/75) | 0,999905 | 3/3 |
| MLX 4-bit | 2,53 GB | 0,005883 | 100,00% (75/75) | 0,997696 | 3/3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo no es generativo y esas metricas no aplican directamente.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,53 GB de pesos en 4-bit; con overhead de runtime, encaja en equipos Apple Silicon con 8-16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra). No hay soporte CUDA en esta variante; para NVIDIA habria que usar el modelo base con su loader original.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o mas; no esta pensado para RTX 4090 ni A100/H100 en este formato.
- Opciones de despliegue: runtime nativo MLX incluido (`lemondecider_mlx.py`) con `mlx>=0.24`, `numpy`, `tokenizers`, `jinja2` y `huggingface_hub`; no requiere PyTorch ni transformers. Para el modelo base, `modeling_lemondecider.LemonDeciderForDecisionClassification` con `trust_remote_code=True`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LemonDecider-4B-preview-MLX-4bit | 4,21 B | 262.144 tokens | MLX safetensors 4-bit | Apache 2.0 + MIT | Hugging Face (Xylolabs) |
| LemonDecider-4B-preview-MLX-6bit | 4,21 B | 262.144 tokens | MLX safetensors 6-bit | Apache 2.0 + MIT | Hugging Face (Xylolabs) |
| LemonDecider-4B-preview-MLX-8bit | 4,21 B | 262.144 tokens | MLX safetensors 8-bit | Apache 2.0 + MIT | Hugging Face (Xylolabs) |
| inclusionAI/LemonDecider-4B-preview (base) | 4,21 B | 262.144 tokens | safetensors BF16 | Apache 2.0 + MIT | Hugging Face (inclusionAI) |

No se dispone de informacion sobre modelos comparables de otros autores en la misma categoria (clasificadores de decision con cabeza lineal sobre backbone Qwen3.5) en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta chat multi-turno ni tool calling; usarlo fuera de su protocolo de decision dara resultados sin sentido.
- Solo acepta texto y JSON estructurado; rechaza imagenes y video.
- Cobertura multilinguee limitada a EN, ZH y KO segun la calibracion; el rendimiento en otros idiomas no esta documentado.
- La evaluacion se hizo sobre 75 peticiones reservadas, un conjunto pequeno; la coincidencia top-1 del 100% no garantiza el mismo comportamiento en dominios alejados de la distribucion de calibracion.
- La cuantizacion 4-bit incrementa la KL de decision a 0,005883 frente a 0,000076 en 8-bit; para aplicaciones sensibles a la calibracion conviene usar la variante de 6 u 8 bits.
- Si una peticion excede los 262.144 tokens, el modelo lanza error en lugar de truncar; hay que gestionar ese caso en el pipeline.
- Licencia Apache 2.0 para el backbone y MIT para los componentes del protocolo de decision; revisar el fichero NOTICE para obligaciones de atribucion.
- No se han publicado datos sobre sesgos, tasa de alucinacion ni robustez frente a entradas adversarias en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Variante 8-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-6bit
- Repositorio del runtime de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit/blob/main/accuracy-by-size.csv
