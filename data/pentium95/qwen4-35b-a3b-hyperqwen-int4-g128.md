# Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g128

## Resumen

Qwen4-35B-A3B-HyperQwen-int4-g128 es una cuantizacion comunitaria del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Pentium95. Se trata de una conversion realizada con el framework HyperQwen (de syv-ai) en la que los expertos enrutados del bloque MoE se almacenan en int4 GPTQ con grupo de 128, en lugar del formato NVFP4 del checkpoint original de HyperQwen. El objetivo es reducir el peso de los expertos de 16,9 GiB (NVFP4) a 15,5 GiB, permitiendo ejecutar el modelo en una unica GPU de 24 GB como la RTX 3090 o la RTX 4090.

El modelo mantiene el resto de componentes de la conversion HyperQwen: capas densas y LM head en int8, embeddings en NVFP4, capa MTP (multi-token prediction) con pesos del 7 de diciembre de 2026, tabla PLE n-gram en FP8, un sidecar int4 para las proyecciones GDN y la torre de vision en bf16. El pipeline declarado es image-text-to-text, por lo que el modelo conserva capacidades multimodales de entrada de imagen y texto. La licencia es Apache-2.0, heredada del modelo base.

Su relevancia radica en que permite desplegar un modelo MoE de gran tamano (con aproximadamente 35B de parametros totales y 3B activos, segun la nomenclatura del ID) en hardware de consumo, a costa de una perdida de calidad medida de 0,012 en NLL por token frente a la variante NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con capa MTP y torre de vision (familia Qwen4) |
| Parametros totales | 35B (segun nomenclatura del ID; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura del ID; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados: int4 GPTQ simetrico, grupo 128, sin act-order. Capas densas y LM head: int8. Embeddings: NVFP4. Proyecciones GDN: int4 (sidecar) o int8. Tabla PLE n-gram: FP8. Torre de vision: bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (GPTQ int4 para expertos, sidecar `w4_gptq.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con aproximadamente 35B de parametros totales y 3B activos por token. Incluye una capa MTP (multi-token prediction) para decodificacion especulativa, una tabla PLE n-gram en FP8 y proyecciones GDN (probablemente relacionadas con atencion lineal o mecanismos de estado, segun la nomenclatura de HyperQwen). El checkpoint tambien incorpora una torre de vision en bf16, lo que habilita la entrada de imagenes junto al texto.

El entrenamiento original del modelo base no esta documentado en la informacion disponible. La cuantizacion de este checkpoint se realizo con GPTQModel 7.14 sobre unos 600.000 tokens de calibracion con enrutamiento real: un 63% de peticiones de procesamiento de documentos con imagenes de paginas, un 27% de texto generico (prosa, Wikipedia, Python, documentacion Markdown) y un 10% de function calling. El sidecar GDN se calibro por separado con unos 194.000 tokens de texto generico, con aproximadamente un 14% en italiano. La cuantizacion es simetrica, sin act-order, con grupo de 128, y se genero con el script `qwen4/scripts/int4_experts.py` de HyperQwen.

## Capacidades

- Generacion de texto y razonamiento en el dominio del modelo base Qwen4.
- Procesamiento multimodal imagen-texto: la torre de vision en bf16 permite introducir imagenes junto al texto (requiere `VISION=1` o `--no-language-model-only` en el servidor).
- Soporte de function calling, segun la composicion del conjunto de calibracion (10% de peticiones de function calling).
- Decodificacion especulativa mediante la capa MTP incluida en el checkpoint.
- Procesamiento de documentos con imagenes de paginas, tal como refleja el 63% de peticiones de calibracion.
- Capacidades multilingues: no disponibles de forma explicita; el conjunto de calibracion incluye aproximadamente un 14% de italiano en el sidecar GDN.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con entrada de imagenes (por ejemplo, capturas o documentos adjuntos) gracias a la torre de vision y al pipeline image-text-to-text, desplegado en una unica GPU de 24 GB.
- Procesamiento de documentos con imagenes de paginas: el 63% del conjunto de calibracion corresponde a este escenario, por lo que la cuantizacion esta optimizada para extraccion y comprension de documentos escaneados.
- Generacion de codigo en produccion: el modelo soporta function calling y puede integrarse en pipelines de CI/CD o asistentes de codigo, con la ventaja de caber en una RTX 4090.
- Agentes multi-paso: la capa MTP y el soporte de function calling permiten construir agentes que encadenan llamadas a herramientas, aunque la calidad tras cuantizacion int4 debe validarse en el dominio concreto.
- Despliegue en estaciones de trabajo con una sola GPU: para equipos con RTX 3090 o RTX 4090 que necesitan un MoE de 35B con vision sin recurrir a clusters multi-GPU.
- Evaluacion e investigacion de tecnicas de cuantizacion: el checkpoint sirve como referencia para comparar int4 GPTQ grupo 128 frente a NVFP4 (variante original) y grupo 64 (variante g64), con una diferencia medida de 0,012 en NLL por token.
- Servicio de inferencia local con HyperQwen: mediante `MODE=mtp MODEL=<directorio> bash qwen4/serve.sh`, con la opcion `HQ_W4=` para mantener las proyecciones GDN en int8 si se prefiere mayor fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de calidad proporcionado es la NLL por token en un conjunto de evaluacion mixto:

| Metrica | int4 GPTQ g128 (este checkpoint) | NVFP4 (HyperQwen original) |
|---|---|---|
| NLL por token (eval mixta) | 1,9111 | 1,8991 |
| Peso de expertos | 15,5 GiB | 16,9 GiB |

La diferencia de 0,012 en NLL supone un coste de calidad pequeno a cambio de 1,4 GiB menos de peso en los expertos. Existe tambien una variante grupo 64 (Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g64) mas cercana a NVFP4 por 0,46 GiB adicionales.

## Requisitos de hardware

- VRAM estimada: el checkpoint esta disenado para caber en una GPU de 24 GB (RTX 3090, RTX 4090). El repo ocupa 42,6 GB en disco, pero el peso de expertos en int4 es de 15,5 GiB; el resto de componentes (densas int8, embeddings NVFP4, torre de vision bf16, MTP) se suman al presupuesto de VRAM. No se proporciona una cifra exacta de VRAM total en inferencia.
- GPU recomendadas: RTX 3090 y RTX 4090 (24 GB) son el objetivo declarado. No se mencionan A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 con 24 GB.
- Opciones de despliegue: HyperQwen (rama `main` desde el PR syv-ai/HyperQwen#521, que anade soporte de expertos int4). Comando: `MODE=mtp MODEL=<directorio> bash qwen4/serve.sh`. Para vision: `VISION=1` o `--no-language-model-only`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (NLL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HyperQwen-int4-g128 (este) | 35B totales / 3B activos (no verificado) | no disponible | 1,9111 | Apache-2.0 | Hugging Face (Pentium95) |
| Qwen4-35B-A3B-HyperQwen-int4-g64 | 35B totales / 3B activos (no verificado) | no disponible | no disponible (mas cercano a NVFP4) | Apache-2.0 | Hugging Face (Pentium95) |
| Qwen4-35B-A3B HyperQwen (NVFP4) | 35B totales / 3B activos (no verificado) | no disponible | 1,8991 | Apache-2.0 | HyperQwen / Qwen |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (no verificado) | no disponible | no disponible | Apache-2.0 | Hugging Face (Qwen) |

No se dispone de datos de benchmarks ni de contexto para comparar con modelos de otras familias.

## Limitaciones y advertencias

- La cuantizacion int4 de los expertos introduce una perdida de calidad medible (NLL 1,9111 frente a 1,8991 en NVFP4); en dominios fuera de la distribucion de calibracion la degradacion puede ser mayor.
- El conjunto de calibracion esta sesgado hacia procesamiento de documentos con imagenes (63%) y texto generico (27%); el rendimiento en otros dominios (por ejemplo, matematicas o codigo intensivo) no esta verificado.
- Requiere una version de HyperQwen con soporte de expertos int4 (PR #521 en `main`); no es compatible con servidores genericos que no reconozcan este formato.
- La torre de vision se omite por defecto salvo que se active `VISION=1` o `--no-language-model-only`, lo que puede provocar que el modelo ignore imagenes si no se configura correctamente.
- Los recuentos de parametros (35B totales, 3B activos) provienen de la nomenclatura del ID y no estan verificados; no deben usarse para inferir VRAM.
- La longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados especificamente para este checkpoint; heredados del modelo base Qwen4-35B-A3B.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen4-35B-A3B.
- El checkpoint tiene muy poca traccion (90 descargas, 1 like) y fue creado en diciembre de 2026; no hay evidencia de validacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g128
- Variante grupo 64: https://huggingface.co/Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g64
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio HyperQwen: https://github.com/syv-ai/HyperQwen
- PR de soporte int4 en HyperQwen: https://github.com/syv-ai/HyperQwen/pull/521
- Organizacion Qwen: https://huggingface.co/Qwen
