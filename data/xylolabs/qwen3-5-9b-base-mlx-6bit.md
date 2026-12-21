# Xylolabs/Qwen3.5-9B-Base-MLX-6bit

## Resumen

Qwen3.5-9B-Base-MLX-6bit es una cuantizacion en 6 bits, en formato MLX, del modelo base Qwen/Qwen3.5-9B-Base desarrollada por Xylolabs. Se trata de un modelo multimodal de tipo imagen-texto-a-texto (pipeline `image-text-to-text`) con 9.000 millones de parametros, pensado para ejecutarse en Apple Silicon mediante la libreria MLX y `mlx-lm`. La cuantizacion emplea OBS/GPTQ con grupos de tamano 64, y el repositorio ocupa 8,1 GB, lo que lo hace viable en equipos con memoria unificada de 16 GB o superior.

El modelo base Qwen3.5-9B-Base pertenece a la generacion Qwen3.5 de Alibaba, que introduce una arquitectura hibrida de Gated Delta Networks combinada con Mixture-of-Experts disperso, fusion temprana de tokens multimodales y cobertura de 201 idiomas y dialectos. La variante base (pre-entrenada, sin post-entrenamiento conversacional completo) esta orientada a fine-tuning, experimentos de in-context learning e investigacion, no a interaccion directa.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada y lista para Apple Silicon de un modelo multimodal de 9B con licencia Apache 2.0, con metricas de fidelidad frente a la referencia BF16 publicadas por el autor (KL de 0,001747 en WikiText-2 y 97,87 % de acuerdo top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated Delta Networks (linear attention) + Mixture-of-Experts disperso; transformer causal con encoder de vision |
| Parametros totales | 9B (modelo base); el recuento del repo cuantizado no esta verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine (group_size=64) con OBS/GPTQ; capas sensibles en 8-bit affine; normas en BF16/FP32 |
| Idiomas soportados | 201 idiomas y dialectos (segun Qwen3.5); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `model-mtp.safetensors` de 290 MB para decodificacion especulativa MTP |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base emplea una arquitectura hibrida que combina Gated Delta Networks (un mecanismo de atencion lineal con estado recurrente) con capas de Mixture-of-Experts disperso. Segun la model card del modelo base, esta combinacion busca alto throughput de inferencia con baja latencia y coste reducido. El modelo incluye un encoder de vision y fue entrenado con fusion temprana de tokens multimodales, lo que le permite alcanzar paridad con Qwen3 en razonamiento, codigo, agentes y comprension visual. La dimension oculta es 4096 y el vocabulario tiene 248.320 tokens (con padding). El entrenamiento del base incluye pre-entrenamiento y post-entrenamiento, con RL escalado en entornos de millones de agentes segun la documentacion de Qwen.

La version de Xylolabs aplica cuantizacion OBS/GPTQ sobre los pesos del base (`68c46c4b3498`). El mapa de precision asigna 8-bit affine (group_size=64) a `embed_tokens` y `lm_head` (no atados) y a `linear_attn.{in_proj_a,in_proj_b}`; 6-bit affine (group_size=64) a las proyecciones de `self_attn`, `linear_attn.{in_proj_qkv,in_proj_z,out_proj}` y a `mlp.{gate,up,down}_proj`; y mantiene en BF16/FP32 las normas y los parametros `A_log`, `dt_bias` y `conv1d` de GatedDeltaNet. Ademas, el 2026-12-20 se anadio un drafter MTP de 8 bits (290 MB, 29 tensores `language_model.mtp.*`) para decodificacion especulativa en `oMLX >= 0.8.6rc1`.

## Capacidades

- Generacion de texto y modelado de lenguaje causal (modelo base, no instruido).
- Comprension de imagen y texto (pipeline `image-text-to-text`) gracias al encoder de vision y la fusion temprana multimodal.
- Razonamiento, codigo, matematicas y tareas de agentes, segun los benchmarks declarados por Qwen para la familia Qwen3.5.
- Soporte multilingue amplio: 201 idiomas y dialectos declarados.
- Capacidad de fine-tuning eficiente con LoRA gracias a los tokens de control (`<|im_start|>`, `<|im_end|>`) entrenados con la plantilla de chat oficial.
- Decodificacion especulativa MTP opcional mediante el drafter incluido en el repo.
- No es un modelo conversacional por si mismo: al ser base, no incorpora alineamiento conversacional completo.

## Casos de uso

- Fine-tuning especifico de dominio en Apple Silicon: el modelo base con licencia Apache 2.0 y tokens de control permite aplicar LoRA sobre tareas de clasificacion, extraccion o generacion sin reentrenar embeddings, aprovechando la cuantizacion 6-bit para iterar en un Mac con 16-32 GB de memoria unificada.
- Experimentos de in-context learning: el modelo base es adecuado para evaluar few-shot prompting en tareas de razonamiento o codigo antes de decidir un fine-tuning, con la ventaja de ejecutarse localmente via `mlx-lm`.
- Prototipado multimodal local: tareas de descripcion de imagenes, VQA o extraccion de informacion de documentos en entornos sin GPU NVIDIA, usando el pipeline `image-text-to-text` sobre MLX.
- Generacion de codigo asistida en local: integracion en editores o scripts mediante `mlx_lm.generate`, aprovechando el rendimiento en codigo declarado para Qwen3.5 y la decodificacion especulativa MTP para reducir latencia.
- Investigacion sobre cuantizacion: el repo publica metricas KL y top-1 frente a BF16 en WikiText-2 y prosa held-out, lo que lo convierte en una referencia para estudiar el impacto de 6-bit affine con group_size=64 en arquitecturas hibridas.
- Despliegue en servidor MLX (`omlx serve`) para equipos de desarrollo con Apple Silicon que necesitan un endpoint multimodal interno sin depender de la nube.
- Evaluacion comparativa de arquitecturas hibridas: util para medir el comportamiento de Gated Delta Networks + MoE en tareas de contexto largo y agentes antes de escalar a variantes mayores.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion publicadas por Xylolabs frente a la referencia PyTorch BF16 (8-bit evaluado en fp16) en WikiText-2 (80x512) y prosa held-out (40x512):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 8,076 | 0,001747 | 97,87 % | 0,001935 | 97,92 % | 7/7 |
| Xylolabs MLX 8-bit | 9,805 | 0,000765 | 97,94 % | 0,000736 | 98,19 % | no disponible |
| Xylolabs MLX 4-bit | 5,328 | 0,026754 | 90,88 % | 0,032558 | 90,96 % | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante cuantizada ni para el modelo base Qwen3.5-9B-Base.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 8,1 GB; con overhead de ejecucion en MLX se recomienda al menos 12-16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4, especialmente variantes Pro/Max/Ultra). No esta pensado para GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en consumer hardware: si, en Mac con 16 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `omlx serve` (con soporte MTP en `>= 0.8.6rc1`), y descarga via `hf download`.
- Latencia y throughput: no disponibles; el autor no publica cifras. La decodificacion especulativa MTP puede reducir latencia, pero no se aportan numeros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Base-MLX-6bit | 9B | no disponible | MLX safetensors 6-bit | Apache 2.0 | Multimodal, hibrido GDN+MoE, orientado a Apple Silicon |
| Xylolabs Qwen3.5-9B-Base-MLX-8bit | 9B | no disponible | MLX safetensors 8-bit | Apache 2.0 | Mayor fidelidad (KL 0,000765), 9,8 GB |
| Xylolabs Qwen3.5-9B-Base-MLX-4bit | 9B | no disponible | MLX safetensors 4-bit | Apache 2.0 | Menor huella (5,3 GB), top-1 90,88 % |
| Qwen/Qwen3.5-9B-Base (original) | 9B | no disponible | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar; compatible con Transformers, vLLM y SGLang |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base pre-entrenado: no esta alineado para conversacion directa y puede producir respuestas incoherentes o no seguir instrucciones sin fine-tuning.
- Riesgo de alucinacion inherente a modelos base de 9B; no se han publicado evaluaciones de seguridad ni de sesgo.
- La cuantizacion 6-bit introduce una degradacion medible frente a BF16 (KL 0,001747 en WikiText-2; top-1 97,87 %), mayor que la de 8-bit pero muy inferior a la de 4-bit.
- La longitud de contexto no esta especificada en la informacion disponible; no debe asumirse un valor concreto sin consultar la configuracion del modelo base.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente compatible con vLLM, TGI ni llama.cpp.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede heredar restricciones o avisos adicionales de Qwen que no se detallan en la informacion disponible.
- El soporte de decodificacion especulativa MTP requiere `oMLX >= 0.8.6rc1`; en versiones anteriores no estara disponible.
- El recuento de parametros del repo cuantizado no esta verificado; no debe inferirse VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
