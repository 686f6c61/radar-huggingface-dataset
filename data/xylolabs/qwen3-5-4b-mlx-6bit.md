# Xylolabs/Qwen3.5-4B-MLX-6bit

## Resumen

Xylolabs/Qwen3.5-4B-MLX-6bit es una cuantizacion en 6 bits (formato affine, grupo de 64) de los pesos oficiales de Qwen/Qwen3.5-4B, empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo base, desarrollado por el equipo Qwen, es un modelo de lenguaje causal de 4.000 millones de parametros con arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y atencion gated con expertos Mixture-of-Experts dispersos. El trabajo de cuantizacion lo publica Xylolabs (revision `851bf6e806ef` del modelo base).

El modelo original destaca por una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000 tokens, soporte declarado de 201 idiomas y dialectos, entrenamiento con MTP (multi-token prediction) para decodificacion especulativa, y un encuadre multimodal de vision por fusion temprana. La cuantizacion a 6 bits reduce el peso del repositorio a 3,7 GB, lo que permite ejecutarlo en Macs con memoria unificada de gama alta manteniendo una alta fidelidad respecto al BF16 (KL de 0,002671 en WikiText-2 y 97,22 % de acuerdo top-1).

Es relevante ahora porque demuestra que modelos de 4B con contexto de 262K y arquitectura hibrida pueden desplegarse localmente en hardware Apple con perdida de calidad minimo, a traves de mlx-lm y oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM hibrido: Gated DeltaNet + Gated Attention + FFN (MoE disperso segun model card upstream), con codificador de vision en el modelo base |
| Parametros totales | 4B (modelo base); parametros activos no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | MLX 6-bit affine (grupo de 64, OBS/GPTQ) para proyecciones; embeddings y LM head en 8-bit affine; RMSNorms en BF16 |
| Idiomas soportados | 201 idiomas y dialectos segun la model card upstream (no verificados en el repo cuantizado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), formato de libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea un bloque hibrido repetido 8 veces: dentro de cada bloque hay 3 subcapas Gated DeltaNet seguida de FFN y 1 subcapa Gated Attention seguida de FFN. Las Gated DeltaNet tienen 32 cabezas lineales para V y 16 para QK con dimension de cabeza 128; las Gated Attention tienen 16 cabezas de Q y 4 de KV con dimension 256 y RoPE de 64. La dimension oculta es 2560, el FFN intermedio es 9216 y el vocabulario es de 248.320 tokens (con LM head atada al embedding). El modelo fue preentrenado y postentrenado con fusion temprana de tokens multimodales, RL escalado a entornos con millones de agentes y MTP multi-paso; la model card upstream menciona "sparse Mixture-of-Experts" en la arquitectura, sin especificar el numero de expertos.

La variante de Xylolabs no reentrena el modelo: aplica cuantizacion affine de 6 bits con OBS/GPTQ y grupo de 64 a las proyecciones de atencion, recurrencia y MLP, y mantiene embeddings y LM head en 8 bits y las RMSNorms en BF16. Segun su tabla de fidelidad, el 6-bit alcanza un KL de 0,002671 en WikiText-2 (top-1 97,22 %) y 0,002062 en conjunto held-out (top-1 97,76 %), frente a 0,001834 / 0,000964 del 8-bit y 0,036317 / 0,041188 del 4-bit.

## Capacidades

- Generacion de texto y razonamiento conversacional (pipeline `text-generation`).
- Razonamiento, codigo, matematicas y agentes, segun los benchmarks reportados por el modelo base.
- Capacidades de vision en el modelo base (encuadre unificado vision-lenguaje con fusion temprana); el repo cuantizado no declara ajustes especificos para ello.
- Decodificacion especulativa con MTP en oMLX >= 0.8.6rc1 (bandera `mtp_enabled = true`).
- Soporte multilingue declarado de 201 idiomas y dialectos en el modelo base.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Etiquetas think: no mencionadas en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac: ejecutar `mlx_lm.generate` o `omlx serve` sobre un Apple Silicon de 16 GB o mas para generacion de texto interactiva sin conexion.
- Procesado de documentos largos: aprovechar la ventana nativa de 262.144 tokens para resumir y hacer preguntas sobre libros tecnicos, contratos o informes completos en local.
- Generacion de codigo en editores y agentes locales: integrar el modelo en flujos tipo coding agent a traves de mlx-lm, con la ventaja de no enviar codigo a la nube.
- Clasificacion y extraccion estructurada en lotes: procesar colecciones de textos en un Mac Studio o MacBook Pro mediante scripts de mlx-lm para tareas de etiquetado.
- Prototipado de agentes con decodificacion especulativa: activar MTP en oMLX para reducir la latencia de generacion en tareas multi-paso.
- Despliegue en entornos con requisitos de privacidad: inferencia completamente local con pesos Apache-2.0, adecuada para entornos regulados que no admiten APIs externas.

## Benchmarks y rendimiento

La model card del repo cuantizado reporta fidelidad respecto al BF16 de Qwen3.5-4B (`step=1024`), no evaluaciones de tarea del modelo base. Los resultados agregados publicados en la model card upstream estan en imagen y no aparecen como tabla de numeros en la informacion disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,610 | 0,001834 | 97,71 | 0,000964 | 98,19 | no disponible |
| Xylolabs MLX 6-bit | 3,718 | 0,002671 | 97,22 | 0,002062 | 97,76 | 6/7 |
| Xylolabs MLX 4-bit | 2,556 | 0,036317 | 89,99 | 0,041188 | 90,05 | no disponible |
| Xylolabs MLX 3-bit | 2,389 | 0,095749 | 85,72 | 0,097673 | 85,25 | 6/7 |

## Requisitos de hardware

- Repositorio de pesos: 3,7 GB en disco; la memoria unificada necesaria para cargar el modelo y una ventana de contexto corta se estima en torno a 5-6 GB, cifra no oficial.
- Plataforma: requiere Apple Silicon con libreria `mlx-lm` u `oMLX`; no es ejecutable directamente en GPUs NVIDIA sin conversion.
- Con 6 bits y 3,7 GB de pesos cabe en Macs con 16 GB de memoria unificada para contextos moderados; contextos de 262.144 tokens exigen hardware con 32 GB o mas, no confirmado por el autor.
- Despliegue recomendado: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Qwen3.5-4B-MLX-6bit`) y `oMLX >= 0.8.6rc1` con decodificacion especulativa MTP; para el modelo base en otros formatos, el autor cita compatibilidad con Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-MLX-6bit | 4B | 262.144 nativos (ext. 1.010.000) | 6-bit affine MLX | Apache-2.0 | Apple Silicon (MLX) |
| Xylolabs/Qwen3.5-4B-MLX-8bit | 4B | 262.144 nativos | 8-bit affine MLX (4,61 GB) | Apache-2.0 | Apple Silicon (MLX) |
| Xylolabs/Qwen3.5-4B-MLX-4bit | 4B | 262.144 nativos | 4-bit affine MLX (2,56 GB) | Apache-2.0 | Apple Silicon (MLX) |
| Qwen/Qwen3.5-4B | 4B | 262.144 nativos | BF16 | Apache-2.0 | Transformers, vLLM, SGLang |

Datos de rendimiento de tarea comparativos no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ejecutable en Apple Silicon: los pesos MLX no son compatibles con CUDA ni con llama.cpp sin conversion.
- Perdida de fidelidad medible frente a BF16: KL de 0,002671 en WikiText-2; la cuantizacion 4-bit cae a 89,99 % top-1, por lo que 6-bit es el minimo recomendado para calidad.
- La model card upstream menciona arquitectura MoE, pero no se detalla el numero de expertos ni de parametros activos; no se puede estimar coste activo.
- Riesgo de alucinacion no evaluado en la informacion proporcionada; los modelos de 4B tienen capacidad de razonamiento limitada comparada con modelos de mayor tamano.
- Idiomas: aunque el modelo base declara 201 idiomas, el repo cuantizado no verifica cobertura ni calidad por idioma.
- Las RMSNorms se mantienen en BF16 y embeddings en 8 bits: no toda la red esta en 6 bits.
- Licencia Apache-2.0 sin restricciones de uso comercial conocidas, sujeta a los terminos del modelo base.

## Enlaces

- Repo cuantizado: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks del repo: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit/blob/main/BENCHMARKS.md
- Recursos de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
