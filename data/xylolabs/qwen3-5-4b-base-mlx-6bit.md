# Xylolabs/Qwen3.5-4B-Base-MLX-6bit

## Resumen

Qwen3.5-4B-Base-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs. El modelo original, desarrollado por el equipo Qwen (Alibaba), es un modelo de lenguaje causal de 4.000 millones de parametros con codificador de vision, disenado como base preentrenada para ajuste fino, experimentos de aprendizaje en contexto y desarrollo de investigacion, no para interaccion directa. Esta version cuantizada esta pensada para ejecutarse en Apple Silicon mediante la libreria MLX y mlx-lm.

La cuantizacion emplea OBS/GPTQ con precision de 6 bits y group_size=64 en los pesos de atencion, MLP y embeddings, manteniendo en BF16/FP32 las normas y los parametros especificos de GatedDeltaNet. El repositorio ocupa 3,6 GB e incluye un drafter MTP de 8 bits para decodificacion especulativa en oMLX.

Su relevancia radica en que permite desplegar un modelo multimodal de 4B con arquitectura hibrida (Gated DeltaNet + atencion dispersa) en equipos con memoria unificada limitada, con una perdida de fidelidad muy baja respecto a la referencia BF16 segun las metricas KL publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet + atencion dispersa (Gated Attention), con codificador de vision (fusion temprana) |
| Parametros totales | 4B (modelo base); 32 capas, dimension oculta 2560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine, group_size=64 (OBS/GPTQ); drafter MTP en 8 bits |
| Idiomas soportados | 201 idiomas y dialectos (segun el modelo base Qwen3.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 3,6 GB; pesos cuantizados 3,559 GB; drafter MTP 140 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base combina Gated Delta Networks con atencion dispersa (Gated Attention) en un diseno hibrido de 8 bloques de la forma 3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN), con 32 capas, dimension oculta 2560 y un vocabulario de 248.320 tokens (con padding). Integra un codificador de vision con entrenamiento de fusion temprana sobre tokens multimodales. El preentrenamiento y el postentrenamiento incluyen escalado de aprendizaje por refuerzo en entornos multimillonarios de agentes.

La cuantizacion de Xylolabs aplica OBS/GPTQ en 6 bits a los pesos de `self_attn.{q,k,v,o}_proj`, `linear_attn.*`, `mlp.{gate,up,down}_proj` y embeddings (con lm_head atado), mientras que las normas y los parametros `GatedDeltaNet A_log/dt_bias/conv1d` se conservan en BF16/FP32. El repositorio anade ademas un drafter MTP de 8 bits (140 MB, 29 tensores `language_model.mtp.*`) para decodificacion especulativa en oMLX >= 0.8.6rc1.

## Capacidades

- Generacion de texto y razonamiento en el modelo base; al ser una version preentrenada, no incluye ajuste conversacional completo, aunque los tokens de control `<|im_start|>` y `<|im_end|>` estan entrenados para facilitar PEFT LoRA con la plantilla oficial.
- Capacidades multimodales de vision (pipeline `image-text-to-text`), con fusion temprana de tokens visuales.
- Razonamiento, codigo, agentes y comprension visual segun los benchmarks del modelo base Qwen3.5.
- Cobertura linguistica de 201 idiomas y dialectos.
- Compatible con ajuste fino y aprendizaje en contexto (uso previsto del modelo base).
- Decodificacion especulativa mediante drafter MTP en oMLX.

## Casos de uso

- Ajuste fino con LoRA en Apple Silicon: el modelo base permite entrenar adaptadores PEFT con la plantilla oficial de chat sin reentrenar embeddings, gracias a los tokens de control preentrenados.
- Prototipado de asistentes multimodales en local: al incluir codificador de vision y fusion temprana, puede usarse para experimentos de descripcion de imagenes y preguntas sobre imagenes en equipos Mac con memoria unificada.
- Investigacion en aprendizaje en contexto: el modelo preentrenado es adecuado para experimentos de few-shot prompting y evaluacion de capacidades sin postentrenamiento adicional.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica metricas KL frente a BF16 en WikiText-2 y prosa reservada, lo que permite comparar 4/6/8 bits en condiciones controladas.
- Despliegue en pipelines de desarrollo con mlx-lm: mediante `mlx_lm.generate` o `omlx serve` se puede integrar en herramientas locales de generacion de texto y codigo.
- Experimentos de decodificacion especulativa: el drafter MTP incluido permite medir aceleraciones de inferencia en oMLX >= 0.8.6rc1.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a la referencia PyTorch BF16 (8-bit evaluado en fp16), en WikiText-2 (80x512) y prosa reservada (40x512), con decodificacion greedy en mlx-lm:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3,559 | 0,002718 | 96,88% | 0,002808 | 96,92% | 7/7 |
| Xylolabs MLX 8-bit | 4,610 | 0,000744 | 97,96% | 0,000733 | 98,17% | no disponible |
| Xylolabs MLX 4-bit | 2,508 | 0,033138 | 89,56% | 0,035189 | 89,90% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos cuantizados ocupan 3,559 GB; con overhead de ejecucion y cache KV se recomienda al menos 6-8 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (MLX requiere GPU de Apple); no esta pensado para GPUs NVIDIA/AMD en este formato.
- Cabe en Mac con 8 GB o mas de memoria unificada; en equipos de 16 GB o superior hay margen para contextos largos y el drafter MTP.
- Opciones de despliegue: `mlx_lm.generate`, `mlx-lm` como libreria, `omlx serve` (con MTP habilitado via `mtp_enabled = true` en oMLX >= 0.8.6rc1).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-MLX-6bit | 4B | no disponible | MLX 6-bit | Apache 2.0 | 3,559 GB, KL 0,002718 en WikiText-2 |
| Xylolabs/Qwen3.5-4B-Base-MLX-8bit | 4B | no disponible | MLX 8-bit | Apache 2.0 | 4,610 GB, KL 0,000744, mayor fidelidad |
| Xylolabs/Qwen3.5-4B-Base-MLX-4bit | 4B | no disponible | MLX 4-bit | Apache 2.0 | 2,508 GB, KL 0,033138, menor fidelidad |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | Transformers safetensors | Apache 2.0 | Modelo base original, BF16, compatible con vLLM/SGLang |

## Limitaciones y advertencias

- Es un modelo base preentrenado: no esta destinado a interaccion directa ni a uso conversacional sin ajuste fino o postentrenamiento.
- La cuantizacion de 6 bits introduce una divergencia medible frente a BF16 (KL 0,002718 en WikiText-2); para tareas sensibles a la precision puede ser preferible la version de 8 bits.
- Restringido a ecosistema MLX/Apple Silicon; no es directamente utilizable en vLLM, SGLang o llama.cpp en este formato.
- Riesgo de alucinacion propio de un modelo base sin alineacion conversacional.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; el modelo base cubre 201 idiomas, lo que puede implicar calidad desigual entre ellos.
- Longitud de contexto no disponible en la informacion proporcionada; verificar en la model card del modelo base antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base no incluye garantias de idoneidad para produccion sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Version 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Version 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
