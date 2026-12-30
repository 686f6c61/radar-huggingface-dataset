# Xylolabs/Qwen3.5-4B-Base-MLX-6bit

## Resumen

Qwen3.5-4B-Base-MLX-6bit es una version cuantizada a 6 bits del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs y empaquetada en el formato MLX para ejecucion en Apple Silicon mediante la libreria `mlx-lm`. El modelo es un language model causal de 4.000 millones de parametros con arquitectura hibrida (Gated Delta Networks y Mixture-of-Experts disperso) y soporte multimodal de vision y lenguaje, entrenado con fusion temprana de tokens multimodales.

La relevancia de esta ficha radica en que ofrece una variante de precision reducida (grupo de cuantizacion 64, 6-bit affine) con pesos en safetensors, pensada para desarrolladores que quieren ejecutar un modelo Qwen3.5 de 4B en hardware Apple con un equilibrio razonable entre tamano (3,559 GB) y fidelidad respecto al BF16 de referencia, con una divergencia KL de 0,002718 en WikiText-2 y un 96,88 % de coincidencia top-1.

Ademas, el repo incluye desde el 20 de diciembre de 2026 un drafter MTP en 8 bits (`model-mtp.safetensors`, 140 MB, 29 tensores `language_model.mtp.*`) para decodificacion especulativa en oMLX >= 0.8.6rc1. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con vision encoder; hibrida Gated Delta Networks + Mixture-of-Experts disperso |
| Parametros totales | 4B (segun la model card del modelo base; el recuento de parametros del repo MLX no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine con group_size=64 (pesos principales); BF16 / FP32 para norm weights y GatedDeltaNet A_log/dt_bias/conv1d; drafter MTP en 8 bits |
| Idiomas soportados | 201 idiomas y dialectos segun Qwen (la ficha de HF no lista idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx-lm`) |
| Tamano del repo | 3,6 GB (3,559 GB segun tabla de accuracy) |
| Hidden dimension | 2560 |
| Numero de capas | 32 |
| Token embedding | 248320 (padded) |
| Modelo base | Qwen/Qwen3.5-4B-Base (commit `1001bb4d826a` / `1001bb4d82`) |
| Pipeline | image-text-to-text |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base emplea una arquitectura hibrida que combina Gated Delta Networks (una variante de attention lineal recurrente) con capas de Mixture-of-Experts disperso. La model card original describe un "Hidden Layout: 8 x (...)" que no aparece completo en la informacion disponible, por lo que no es posible detallar el patron de capas. La dimension oculta es 2560, con 32 capas y un vocabulario de 248320 tokens (con padding). El modelo incluye un vision encoder y fue entrenado con fusion temprana de tokens multimodales.

En cuanto al entrenamiento, Qwen indica que el modelo ha pasado por pre-training y post-training, con RL escalado "a traves de millones de entornos de agentes" y una infraestructura de RL asincrona para scaffolds de agentes a gran escala. Se menciona una eficiencia de entrenamiento multimodal cercana al 100 % respecto al entrenamiento solo de texto. Los tokens de control como los marcadores de chat `<|im_start|>` y `<|im_end|>` fueron entrenados para permitir LoRA-style PEFT eficiente con la plantilla oficial, mitigando la necesidad de reentrenar embeddings dado el gran vocabulario.

La version MLX-6bit aplica cuantizacion affine de 6 bits con `group_size=64` a los embeddings (con lm_head atado), a las proyecciones de self-attention (q, k, v, o) y linear_attn, y a las proyecciones MLP (gate, up, down), manteniendo en BF16/FP32 los pesos de normalizacion y las constantes especificas de GatedDeltaNet (A_log, dt_bias, conv1d). El drafter MTP (multi-token prediction) para decodificacion especulativa se anadio el 2026-12-20 en 8 bits.

## Capacidades

- Generacion de texto y modelado de lenguaje causal en modo base (pre-trained, no instruct).
- Comprension de imagenes y texto (pipeline image-text-to-text) gracias al vision encoder integrado.
- Razonamiento y codigo, segun los benchmarks que Qwen cita para la familia Qwen3.5 (supera a Qwen3-VL en razonamiento, codigo, agentes y comprension visual).
- Soporte de 201 idiomas y dialectos, segun la model card de Qwen.
- Capacidad base para fine-tuning con LoRA/PEFT usando la plantilla de chat oficial, con tokens de control preentrenados.
- Base para in-context learning y experimentos de investigacion.
- Decodificacion especulativa via MTP en oMLX >= 0.8.6rc1 (flag `mtp_enabled = true`).
- No es un modelo instruct: la model card de Qwen indica explicitamente que los casos de uso previstos son fine-tuning, in-context learning y otros propositos de investigacion/desarrollo, no interaccion directa.

## Casos de uso

- **Fine-tuning con LoRA/PEFT en Apple Silicon:** el modelo base admite LoRA-style PEFT con la plantilla oficial (los tokens `<|im_start|>` y `<|im_end|>` se entrenaron para ello), por lo que se puede adaptar a dominios concretos (soporte interno, extraccion de datos) sin reentrenar embeddings del vocabulario de 248320 tokens.
- **Investigacion de in-context learning en local:** con 4B de parametros y 3,559 GB en 6 bits, cabe en un Mac con Apple Silicon y sirve para experimentos de few-shot prompting y evaluacion de estrategias de prompting antes de pasar a modelos mayores.
- **Prototipado multimodal en local:** la arquitectura con vision encoder permite construir y validar pipelines de image-text-to-text (por ejemplo, extraccion estructurada de informacion de capturas o documentos escaneados) en un Mac antes de desplegar en servidor.
- **Generacion de codigo asistida en un editor local:** como base preentrenada, se puede integrar en un editor con `mlx-lm` para autocompletado o continuacion de codigo de forma local; su tamano y el drafter MTP reducen la latencia en decodificacion especulativa.
- **Evaluacion comparativa de cuantizaciones:** la tabla de accuracy publicada (KL y top-1) permite usar este repo como referencia para validar el impacto de 6 bits frente a 8 bits y 4 bits en tareas de continuacion de texto (WikiText-2 y prosa held-out).
- **Generacion aumentada por recuperacion (RAG) en local:** el modelo base es adecuado como generador en pipelines RAG sobre documentos propios en un Mac, con ajuste posterior mediante LoRA a las instrucciones y el formato de salida deseados.
- **Despliegue de pruebas en entorno controlado sin GPU NVIDIA:** permite montar un servidor de prueba con `omlx serve --model-dir` para validar el comportamiento de Qwen3.5-4B antes de pasar a la imagen BF16 en vLLM o SGLang.

## Benchmarks y rendimiento

La model card proporciona la siguiente comparativa de fidelidad de cuantizacion frente a la referencia PyTorch BF16 (evaluada en fp16), medida en WikiText-2 (80x512) y prosa held-out (40x512), con comprobaciones de continuacion en decodificacion greedy en `mlx-lm` (BF16 = 7/7):

| Version | Tamano (GB) | WikiText-2 KL | top-1 WikiText-2 | Held-out KL | top-1 Held-out |
|---|---:|---:|---:|---:|---:|
| **Xylolabs MLX 6-bit** | 3,559 | 0,002718 | 96,88 % | 0,002808 | 96,92 % |
| Xylolabs MLX 8-bit | 4,610 | 0,000744 | 97,96 % | 0,000733 | 98,17 % |
| Xylolabs MLX 4-bit | 2,508 | 0,033138 | 89,56 % | 0,035189 | 89,90 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para esta cuantizacion en la informacion disponible. La model card remite a `BENCHMARKS.md` del propio repo para la lista completa de archivos.

## Requisitos de hardware

- **Hardware objetivo:** Apple Silicon (procesadores M1/M2/M3/M4 y variantes Pro/Max/Ultra) mediante la libreria MLX. El repo depende de `mlx-lm`.
- **VRAM efectiva / memoria unificada:** los pesos en 6-bit ocupan 3,559 GB; el repo completo pesa 3,6 GB. Hay que sumar la memoria del runtime para buffers de atencion, KV cache y el drafter MTP (140 MB en 8 bits), por lo que en la practica se necesitan varios GB adicionales de memoria unificada.
- **Compatibilidad con consumer GPU:** si, en Mac con Apple Silicon; no esta pensado para GPUs NVIDIA (para esas hay que usar el modelo base BF16 en vLLM o SGLang).
- **Opciones de despliegue:**
  - `mlx-lm` con `mlx_lm.generate --model Xylolabs/Qwen3.5-4B-Base-MLX-6bit`.
  - `oMLX >= 0.8.6rc1` con `omlx serve --model-dir ./models` y `mtp_enabled = true` para decodificacion especulativa MTP.
  - No aplica llama.cpp, vLLM ni TGI con estos pesos (safetensors MLX), salvo conversion previa.
- **Latencia y throughput:** no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Licencia | Contexto | Disponibilidad |
|---|---|---:|---:|---|---|---|
| Xylolabs MLX 6-bit | 4B (base) | 6-bit affine, group_size=64 | 3,559 GB | apache-2.0 | no disponible | Hugging Face (repo), MLX |
| Xylolabs MLX 8-bit | 4B (base) | 8-bit | 4,610 GB | apache-2.0 | no disponible | HF, enlace en model card |
| Xylolabs MLX 4-bit | 4B (base) | 4-bit | 2,508 GB | apache-2.0 | no disponible | HF, enlace en model card |
| Qwen/Qwen3.5-4B-Base (BF16) | 4B | BF16 | no disponible | apache-2.0 | no disponible | HF, formato Transformers |

La comparativa dentro de la propia familia Xylolabs muestra los compromisos entre tamano y precision: 6-bit supone un 23 % menos de tamano que 8-bit con un aumento de KL de 0,0020 en WikiText-2 y una caida de top-1 de ~1,1 puntos; frente a 4-bit, 6-bit supone un ~42 % mas de tamano pero reduce la KL en un factor de ~12 y mejora el top-1 en ~7,3 puntos. No se dispone de comparativas con modelos de otros laboratorios en la informacion proporcionada.

## Limitaciones y advertencias

- **Modelo base, no instruct:** la model card de Qwen indica que estos pesos preentrenados estan pensados para fine-tuning, in-context learning e investigacion; no son adecuados para interaccion directa sin ajuste posterior.
- **Longitud de contexto:** no disponible en la informacion; conviene consultar la configuracion del modelo base antes de asumir un contexto concreto.
- **Idiomas:** la ficha de HF no lista idiomas; el dato de 201 idiomas y dialectos proviene de la model card de Qwen. La calidad en idiomas distintos del ingles o del chino puede variar y no esta medida en esta cuantizacion.
- **Sesgos y alucinacion:** no hay informes de sesgos especificos en la informacion disponible; como todo LM preentrenado, puede generar contenido plausible pero incorrecto, especialmente en modo in-context learning sin verificacion.
- **Cuantizacion:** la perdida por 6-bit es medible (KL 0,0027, top-1 96,88 %); para tareas sensibles a precision podria convenir 8-bit.
- **Dependencia de Apple Silicon:** los pesos son MLX safetensors y no se pueden cargar directamente con frameworks de servidor convencionales (vLLM, TGI, SGLang) sin conversion.
- **Licencia:** Apache 2.0 permite uso comercial, pero se deben conservar los avisos de licencia y atribucion; la model card remite al archivo `LICENSE` del repo.
- **Recuento de parametros sin verificar:** la ficha de HF advierte de que el alcance del recuento de parametros del repo no esta verificado; el dato de 4B se toma de la model card del modelo base.
- **MTP:** la decodificacion especulativa solo esta disponible en oMLX >= 0.8.6rc1 con el flag activado; en `mlx-lm` estandar no aplica.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-6bit
- Modelo base Qwen/Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Version 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Version 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- BENCHMARKS.md (repo): https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-6bit/blob/main/BENCHMARKS.md
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Xylolabs tensix-bfp-gptq (repo de referencia de assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
