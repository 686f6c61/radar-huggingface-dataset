# Xylolabs/Qwen3.5-9B-MLX-3bit

## Resumen

Qwen3.5-9B-MLX-3bit es una cuantizacion de 3 bits en formato MLX affine del modelo Qwen3.5-9B de Qwen (Alibaba), realizada por Xylolabs con el metodo OBS/GPTQ. Ocupa 5,205 GB en disco (4,65 bits por peso) y esta pensada para entornos de Apple Silicon con memoria limitada, donde el modelo base en BF16 no cabe con holgura. Se distribuye como pesos `safetensors` compatibles con `mlx-lm` y con `oMLX`.

El modelo base Qwen3.5-9B es un modelo causal con codificador de vision, de 9.000 millones de parametros, dimension oculta 4096, 32 capas y un vocabulario de 248.320 tokens. Su arquitectura es hibrida: combina Gated DeltaNet (atencion lineal) con Gated Attention en un patron de 8 bloques, y emplea FFN con mezcla dispersa de expertos segun la model card original. El entrenamiento incluye fusion temprana multimodal y RL a gran escala, con soporte declarado para 201 idiomas y dialectos.

La relevancia de esta ficha concreta es practica: permite ejecutar un modelo de 9B con capacidades multimodales, de razonamiento y de agentes en portatiles y equipos Apple Silicon de gama alta, a cambio de una perdida medible de fidelidad frente al BF16 (KL de 0,0625 en WikiText-2 y 88,67 % de acuerdo top-1). La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Gated Attention, con FFN MoE disperso; incluye codificador de vision |
| Parametros totales | 9B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits MLX affine (grupo 64, OBS/GPTQ); mapa de precision mixta: atencion y capas sensibles en 4/3 bits, proyecciones MLP en 3 bits, embeddings y LM head en 6 bits, RMSNorm en BF16 |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del modelo base; la ficha de la cuantizacion no detalla lista |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX `safetensors` (un unico `model.safetensors`, 5,205 GB, 4,65 bpw) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B usa una arquitectura hibrida con 32 capas organizadas en 8 bloques de la forma `3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)`. La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128; la Gated Attention usa 16 cabezas para Q y 4 para KV, con dimension de cabeza 256 y RoPE de dimension 64. La dimension oculta es 4096 y el vocabulario tiene 248.320 entradas con padding. La model card del modelo base menciona FFN con mezcla dispersa de expertos, pero no detalla el numero de expertos ni los parametros activos por token.

El entrenamiento del modelo base combina preentrenamiento con fusion temprana de tokens multimodales (paridad con Qwen3 y superioridad declarada sobre Qwen3-VL en razonamiento, codigo, agentes y comprension visual) y postentrenamiento con RL escalado a entornos de millones de agentes. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO de forma explicita.

La cuantizacion de Xylolabs aplica OBS/GPTQ sobre el checkpoint BF16 fijado en el commit `c20223623576`. El changelog indica que una reconstruccion de los pesos de 3 bits redujo la KL media de 0,0795 a 0,0724. La model card menciona soporte de decodificacion especulativa MTP en `oMLX >= 0.8.6rc1` mediante la opcion `mtp_enabled = true`.

## Capacidades

- Generacion de texto conversacional y de proposito general en modo causal.
- Razonamiento, codigo y matematicas segun las capacidades declaradas del modelo base Qwen3.5-9B.
- Comprension visual: el modelo base integra codificador de vision con fusion temprana; la cuantizacion no documenta si el codificador se conserva en el paquete MLX.
- Soporte multilingue amplio: 201 idiomas y dialectos declarados en el modelo base.
- Capacidades de agentes y razonamiento multi-paso derivadas del entrenamiento con RL en entornos multiagente.
- Compatibilidad con `mlx-lm` y `oMLX` para inferencia local en Apple Silicon.
- Decodificacion especulativa MTP opcional en `oMLX >= 0.8.6rc1`.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, modo thinking ni audio.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx-lm` o `oMLX` sobre Apple Silicon, ocupando unos 5 GB de pesos, lo que permite mantener un asistente de 9B en memoria junto a otras aplicaciones en equipos de 16 GB o 32 GB unificados.
- Generacion de codigo en editor local: con 9B de parametros y licencia Apache 2.0, puede integrarse en extensiones de editor o servidores locales de autocompletado sin depender de la nube, aceptando la perdida de precision del 3 bits en tareas de baja criticidad.
- Procesamiento de documentos con componente visual: si el codificador de vision se conserva en la conversion MLX, el modelo puede resumir capturas, diagramas o paginas escaneadas en flujos locales; conviene validar esta capacidad antes de desplegarla.
- Prototipado de agentes en portatil: el entrenamiento del modelo base con RL multiagente lo hace adecuado para probar bucles de razonamiento multi-paso y orquestacion de herramientas en entornos de desarrollo locales.
- Traduccion y atencion multilingue: los 201 idiomas declarados permiten usarlo como traductor o asistente multilingue en aplicaciones de escritorio, con la advertencia de que la cuantizacion de 3 bits degrada mas los idiomas de bajos recursos.
- Evaluacion comparativa de cuantizaciones: el paquete incluye metricas KL y acuerdo top-1 frente al BF16, por lo que sirve como referencia reproducible para medir el impacto de la cuantizacion en tareas propias antes de elegir entre las variantes de 3, 4, 6 y 8 bits.
- Educacion e investigacion sin GPU: al ejecutarse en Apple Silicon sin CUDA, facilita experimentos de inferencia y ajuste ligero en laboratorios o aulas con equipos Mac.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo base `Qwen/Qwen3.5-9B` en BF16 (step=1024), no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,805 | 0,000573 | 99,05 | 0,000343 | 98,65 | 7/7 |
| Xylolabs MLX 6-bit | 7,566 | 0,003068 | 97,27 | 0,002201 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 5,990 | 0,024386 | 92,22 | 0,027930 | 92,30 | 7/7 |
| Xylolabs MLX 3-bit | 4,98 | 0,062546 | 88,667 | 0,082314 | 87,720 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: los pesos ocupan 5,205 GB (4,98 GB segun la tabla de la model card); con cache KV y overhead de ejecucion conviene disponer de al menos 8-10 GB de memoria unificada.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) mediante MLX; no es compatible con CUDA.
- Cabe en consumer GPU: si, en Mac con 16 GB o mas de memoria unificada; en equipos de 8 GB el margen es muy ajustado.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y `oMLX >= 0.8.6rc1` con `omlx serve`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que requieren conversiones a otros formatos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card solo indica que la decodificacion especulativa MTP puede habilitarse en `oMLX` para acelerar la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-3bit | 9B | no disponible | MLX safetensors, 3 bits | Apache 2.0 | 5,205 GB, KL WikiText-2 0,0625, top-1 88,67 % |
| Xylolabs/Qwen3.5-9B-MLX-4bit | 9B | no disponible | MLX safetensors, 4 bits | Apache 2.0 | 5,990 GB, KL 0,0244, top-1 92,22 %, answer check 7/7 |
| Xylolabs/Qwen3.5-9B-MLX-6bit | 9B | no disponible | MLX safetensors, 6 bits | Apache 2.0 | 7,566 GB, KL 0,0031, top-1 97,27 % |
| Qwen/Qwen3.5-9B (BF16) | 9B | no disponible | Transformers safetensors | Apache 2.0 | Referencia de fidelidad; requiere mucha mas memoria |

La model card menciona una comparacion con "community rivals y baselines RTN" en `BENCHMARKS.md`, pero esos datos no estan incluidos en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion de 3 bits degrada la fidelidad de forma notable: KL de 0,0625 en WikiText-2 y acuerdo top-1 del 88,67 %, frente a 0,0244 y 92,22 % de la variante de 4 bits. Para tareas sensibles a la precision conviene usar 4, 6 u 8 bits.
- El answer check de la variante de 3 bits es 6/7, inferior al 7/7 de las variantes de 4 y 8 bits, lo que indica fallos ocasionales en respuestas verificables.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo base es un LLM de 9B y la cuantizacion agrava los errores en contextos largos o idiomas de bajos recursos.
- La longitud de contexto no esta documentada en la informacion disponible, por lo que no debe asumirse una ventana concreta en produccion.
- La cuantizacion solo funciona en Apple Silicon con MLX; no es portable a CUDA sin reconversion.
- No se documenta si el codificador de vision del modelo base se conserva en el paquete MLX; las capacidades visuales deben validarse antes de usarse.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y las obligaciones de atribucion.
- El repo tiene 730 descargas y 0 likes, con creacion en diciembre de 2026; es una cuantizacion reciente con poca validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
