# Xylolabs/Qwen3.5-4B-MLX-6bit

## Resumen

Xylolabs/Qwen3.5-4B-MLX-6bit es una cuantizacion en formato MLX de 6 bits (afina, grupo 64) del modelo Qwen/Qwen3.5-4B, publicada por Xylolabs para ejecucion en Apple Silicon. El modelo base es un transformer causal hibrido de Qwen con 4B de parametros, 32 capas y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000. La cuantizacion emplea OBS/GPTQ para minimizar la perdida de precision, con un peso medio de 6,80 bits por parametro y un repositorio de 3,718 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4B con contexto de cientos de miles de tokens en hardware de consumo de Apple (Mac con chip M), algo inviable con los pesos BF16 originales. La cuantizacion de 6 bits mantiene una divergencia KL de 0,002671 frente al BF16 en WikiText-2 y una tasa de acuerdo top-1 del 97,22 %, lo que la sitúa cerca de la precision original a un coste de memoria notablemente menor.

Al estar basada en Qwen3.5-4B, hereda las capacidades del modelo base: arquitectura hibrida con Gated DeltaNet y atencion con compuertas, soporte multimodal (vision), 201 idiomas y entrenamiento con RL a gran escala. No obstante, la cuantizacion esta orientada a inferencia de texto en MLX, por lo que conviene verificar el soporte efectivo de vision en el runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet + Gated Attention, con FFN; 32 capas; layout 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | MLX 6-bit affine, group size 64 (OBS/GPTQ); embeddings y LM head en 8-bit; RMSNorms en BF16 |
| Idiomas soportados | 201 idiomas y dialectos (modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer causal hibrido que combina Gated DeltaNet (atencion lineal) con atencion con compuertas (Gated Attention). La dimension oculta es 2560, con 32 capas, dimension intermedia de 9216 y embedding de tokens de 248.320 (con padding, atado a la salida LM). Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK con dimension de cabeza 128; Gated Attention usa 16 cabezas para Q y 4 para KV con dimension de cabeza 256 y RoPE de dimension 64. Incluye MTP (multi-token prediction) entrenado en multiples pasos, lo que habilita decodificacion especulativa.

El entrenamiento del base incluye pre-entrenamiento y post-entrenamiento con RL escalado a entornos de millones de agentes, fusion temprana multimodal (vision-lenguaje) y cobertura de 201 idiomas. La cuantizacion de Xylolabs aplica OBS/GPTQ a las proyecciones de atencion, recurrencia y MLP (6-bit affine, grupo 64), mantiene embeddings y LM head en 8-bit y los RMSNorms en BF16. El pin de commit del modelo base es 851bf6e806ef.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto muy largo (262.144 tokens nativos).
- Razonamiento, codigo y matematicas heredados del modelo base Qwen3.5-4B.
- Capacidades multimodales (vision) del modelo base, sujetas a soporte efectivo en el runtime MLX.
- Soporte multilingue amplio (201 idiomas y dialectos).
- Decodificacion especulativa mediante MTP en oMLX >= 0.8.6rc1 (mtp_enabled = true).
- Inferencia optimizada para Apple Silicon mediante la libreria MLX.
- Tool calling y comportamiento de agente: no confirmado explicitamente en la informacion disponible para esta cuantizacion.

## Casos de uso

- Asistente local en Mac con contexto largo: procesar documentos extensos (contratos, informes, codigo) de hasta 262.144 tokens sin salir del equipo, aprovechando la cuantizacion de 6 bits para caber en memoria unificada de Apple Silicon.
- Generacion de codigo en el portatil: completar funciones y explicar repositorios usando mlx-lm, con la ventaja de no requerir GPU dedicada ni conexion a la nube.
- Analisis de documentos legales o tecnicos: resumir y responder preguntas sobre manuales o expedientes largos gracias a la ventana de contexto extendida.
- Prototipado de agentes conversacionales: iterar sobre prompts y flujos multi-turno en local con baja latencia en chips M, antes de desplegar en produccion.
- Traduccion y atencion multilingue: atender consultas en cualquiera de los 201 idiomas del modelo base en entornos sin acceso a APIs externas.
- Evaluacion comparativa de cuantizaciones: usar las variantes 3/4/6/8-bit de Xylolabs para medir el compromiso entre memoria y calidad (KL, top-1) en tareas propias.
- Inferencia con decodificacion especulativa: activar MTP en oMLX para reducir latencia en generaciones largas sobre Mac.

## Benchmarks y rendimiento

Datos de la model card de la cuantizacion (divergencia KL y acuerdo top-1 frente a Qwen3.5-4B BF16, step=1024):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,610 | 0,001834 | 97,71 | 0,000964 | 98,19 | no disponible |
| Xylolabs MLX 6-bit | 3,718 | 0,002671 | 97,22 | 0,002062 | 97,76 | 6/7 |
| Xylolabs MLX 4-bit | 2,556 | 0,036317 | 89,99 | 0,041188 | 90,05 | no disponible |
| Xylolabs MLX 3-bit | 2,389 | 0,095749 | 85,72 | 0,097673 | 85,25 | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion ni para el modelo base en la model card proporcionada.

## Requisitos de hardware

- Tamano del repositorio: 3,7 GB (pesos de 3,718 GB en 6-bit).
- VRAM/memoria unificada estimada para inferencia: en torno a 4-5 GB considerando pesos y overhead de contexto; el contexto de 262.144 tokens incrementa notablemente el consumo de KV cache.
- GPU recomendadas: Apple Silicon (chips M1/M2/M3/M4 y variantes Pro/Max/Ultra) mediante MLX. No esta pensado para GPUs NVIDIA; para esas plataformas habria que usar el modelo base en Transformers/vLLM/SGLang.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 8 GB o superior para contexto corto; para contexto muy largo se recomienda 16 GB o mas.
- Opciones de despliegue: mlx-lm (mlx_lm.generate), oMLX >= 0.8.6rc1 (con soporte MTP), y descarga via hf download.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-MLX-6bit | 4B | 262.144 (ext. 1.010.000) | MLX safetensors 6-bit | Apache-2.0 | Cuantizacion OBS/GPTQ, 3,718 GB |
| Xylolabs/Qwen3.5-4B-MLX-8bit | 4B | 262.144 | MLX safetensors 8-bit | Apache-2.0 | 4,610 GB, mayor fidelidad (KL 0,001834) |
| Xylolabs/Qwen3.5-4B-MLX-4bit | 4B | 262.144 | MLX safetensors 4-bit | Apache-2.0 | 2,556 GB, KL 0,036317 |
| Qwen/Qwen3.5-4B (base) | 4B | 262.144 | Transformers BF16 | Apache-2.0 | Referencia de calidad; requiere mas memoria |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: KL de 0,002671 y top-1 del 97,22 % en WikiText-2; en tareas sensibles conviene validar contra el BF16.
- El answer check de 6/7 indica que una de siete respuestas evaluadas difiere del modelo original.
- Orientado exclusivamente a Apple Silicon via MLX; no es directamente portable a CUDA sin reconvertir.
- El soporte multimodal (vision) del modelo base puede no estar operativo en el runtime MLX; verificar antes de usar en produccion.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en contextos muy largos donde la atencion efectiva puede degradarse.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de atribucion del modelo base Qwen.
- El recuento de parametros del repositorio figura como no verificado; el tamano de 4B proviene del modelo base.
- No hay datos publicados de benchmarks estandar ni de latencia/throughput en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
