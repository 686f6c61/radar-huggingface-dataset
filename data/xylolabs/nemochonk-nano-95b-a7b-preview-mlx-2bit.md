# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-2bit es una cuantizacion extrema en formato MLX de 2 bits (con capas mixtas de 4 y 8 bits) del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, realizada por Xylolabs. El modelo base, parte de la familia Mistral 5 Nano Preview fruto de un preentrenamiento conjunto con NVIDIA a traves de la Nemotron Coalition, es un transformer de mezcla de expertos (MoE) con 95,2B parametros totales y 6,7B activos, pensado para ofrecer capacidad de frontera en una sola GPU.

El objetivo de esta version cuantizada es llevar un modelo de 95B a equipos Apple Silicon con hasta 36 GB de memoria unificada: el repositorio ocupa 32,48 GB en disco. Es especialmente relevante para desarrolladores que trabajan en Mac y necesitan inferencia local de un modelo de contexto de 1M tokens con capacidades de vision y razonamiento configurable sin acceso a GPUs de datacenter.

Al ser una cuantizacion de 2 bits, hay una perdida medible de calidad frente al modelo original: la model card reporta un acuerdo Top-1 del 81,47% y una divergencia KL media de 0,23215 respecto a la referencia MXFP4 + BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mistral_large5) multimodal texto-imagen |
| Parametros totales | 95,2B (modelo base); recuento de parametros del repo sin verificar |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 2-bit affine (expertos MoE, group_size=128), 4-bit affine (atencion y FFN compartido, group_size=64), 8-bit affine (embeddings, cabeza y proyecciones latentes, group_size=64), BF16 (pesos de vision); 2,59 bits por peso de media |
| Idiomas soportados | Aproximadamente 50 (segun model card del modelo base) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Safetensors MLX + tekken.json |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `mistral_large5`, una mezcla de expertos con 95,2B parametros totales y 6,7B activos por token. Soporta entrada multimodal (texto e imagen) y salida de texto, e incorpora un mecanismo de esfuerzo de razonamiento configurable por peticion en tres niveles: low, high (por defecto) y max. El tokenizador es n4-v6, con un vocabulario de aproximadamente 262k tokens.

Segun la model card del modelo base, se trata del primer modelo preentrenado conjuntamente por Mistral y NVIDIA en el marco de la Nemotron Coalition. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Pese a etiquetarse como transformador MoE, el repositorio cuantizado se distribuye con un cargador Metal independiente (`mlx_mistral_large5.py`) porque el soporte de `mistral_large5` en `mlx-lm` sigue pendiente en la fecha de publicacion.

La cuantizacion aplica 2 bits calibrados solo a los expertos enrutados, mantiene capas criticas (embeddings, cabeza y proyecciones latentes) en 8 bits y deja los pesos de vision en BF16, lo que explica que la media se quede en 2,59 bpw en lugar de 2 exactos.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo ajustable (low, high, max).
- Entrada multimodal: procesa imagenes junto con texto y devuelve texto.
- Ventana de contexto de hasta 1M tokens, adecuada para documentos extensos y sesiones agenticas largas.
- Multilingue: aproximadamente 50 idiomas segun la model card del modelo base.
- Uso orientado a copilotos, generacion de codigo, resumenes, traduccion y flujos de agentes.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo thinking con etiquetas think, aunque el campo `reasoning_effort` sugiere razonamiento interno configurable.

## Casos de uso

- Inferencia local en Mac: modelos de 95B en un portatil o Mac Studio con 36 GB de memoria unificada gracias a la cuantizacion 2-bit; util para desarrolladores sin acceso a GPUs dedicadas.
- Resumen de documentos extensos: la ventana de 1M tokens permite procesar libros completos, expedientes o bases de codigo en una sola pasada sin trocear.
- Entrada multimodal en cliente: analisis de capturas y diagramas tecnicos desde aplicaciones de escritorio en Apple Silicon, con pesos de vision en BF16 preservados.
- Prototipado de agentes en local: sesiones largas con contexto persistente y razonamiento configurable a low para iteraciones rapidas y a max para tareas complejas.
- Traduccion multilingue de volumen medio: unos 50 idiomas soportados, con razonamiento low para minimizar latencia en tareas de traduccion directa.
- Evaluacion academica y experimental: investigar el impacto de cuantizaciones extremas (2-bit) en modelos MoE multiresolucion comparando contra la referencia MXFP4.

## Benchmarks y rendimiento

La model card del repositorio cuantizado incluye valores medidos frente a la referencia MXFP4 + BF16 sobre WikiText-2, Mistral v15 chat y texto retenido, con ventanas de 160x512 tokens:

| Variante | Tamano | bpw | KL media | Wiki KL | Chat KL | Retenido KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-2bit (2-bit + 4/8-bit) | 32,48 GB | 2,59 | 0,23215 | 0,23274 | 0,17620 | 0,28753 | 81,47% | 7/7 |

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: la model card indica que cabe dentro de 36 GB de memoria unificada de Apple Silicon; el repositorio pesa 32,48 GB.
- Hardware objetivo: Macs con Apple Silicon (M-series) con al menos 36 GB; la inferencia se realiza via Metal.
- GPU de datacenter: el modelo base en MXFP4 requiere una H100 o H200; la version 2-bit esta orientada a Apple Silicon, pero el cargador es especifico de MLX/Metal.
- Despliegue: `mlx` + `mistral-common` + `huggingface-hub`; no se documenta soporte con vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Precision / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (base MXFP4) | 95,2B / 6,7B | 1M | MXFP4, sin dato de tamano | Mistral 5 Ecosystem Open-Weight License | Hugging Face (mistralai) |
| NemoChonk-Nano-95B-A7B-Preview-MLX-2bit (este) | ~95,2B / ~6,7B | 1M | 2,59 bpw, 32,48 GB | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Xylolabs) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se disponen de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva de 2 bits: el acuerdo Top-1 es del 81,47% y la divergencia KL media frente a la referencia es de 0,23215, lo que implica degradacion de calidad perceptible respecto al modelo original, especialmente en el corpus retenido (KL 0,28753).
- S负责人 y sesgos: al ser una cuantizacion del modelo base, hereda sus sesgos; no se documentan analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: no se documenta evaluacion de factualidad en la ficha; un modelo de razonamiento cuantizado a 2 bits puede ampliar este riesgo.
- Idioma: no se proporciona la lista concreta de idiomas ni evaluaciones por idioma; solo se indica aproximadamente 50 idiomas en el modelo base.
- Licencia: la Mistral 5 Ecosystem Open-Weight License puede imponer restricciones de uso comercial; deben revisarse los terminos en LICENSE.md antes de usar en produccion.
- Uso indebido: el modelo base advierte explicitamente de que no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Infraestructura: el soporte upstream de `mistral_large5` en `mlx-lm` no esta disponible; el repositorio depende de un cargador propio (`mlx_mistral_large5.py`), lo que puede afectar a la portabilidad y mantenimiento.
- Modelo en estado reviewer/preview: el nombre "Preview" y el recuento de parametros sin verificar indican que los datos deben tratarse como provisionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (BENCHMARKS.md): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit/blob/main/BENCHMARKS.md
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
