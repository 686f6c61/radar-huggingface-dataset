# Xylolabs/Nanbeige4.3-3B-MLX-8bit

## Resumen
Nanbeige4.3-3B-MLX-8bit es una cuantizacion en 8 bits en formato MLX del modelo Nanbeige4.3-3B, publicada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base lo desarrolla Nanbeige y es un modelo compacto de 3B parametros orientado a tareas agente (agentic), construido a partir de Nanbeige4.2-3B con una arquitectura Looped Transformer.

El modelo base cubre programacion, uso de herramientas, trabajo de oficina, investigacion profunda y razonamiento, y segun su model card supera a las referencias de 4B o menos y compite con modelos de 9B a 15B. La cuantizacion de Xylolabs aplica OBS (optimizacion basada en observaciones) para reducir el peso a 4,4 GB manteniendo un acuerdo top-1 del 97 % frente al BF16 original segun sus mediciones.

Esta ficha documenta la version MLX 8-bit, que es una variante de despliegue del modelo base: no incorpora entrenamiento adicional, solo conversion de formato y cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer |
| Parametros totales | 3B (parametros sin contar embeddings, segun el modelo base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8-bit (esta version); el autor ofrece tambien versiones MLX 6-bit, 4-bit, GGUF y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); tamano del repositorio 4,4 GB |

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura Looped Transformer con 3B de parametros sin contar los embeddings. Segun la model card, su entrenamiento incluye una fase de destilacion on-policy (OPD) desde Nanbeige4.3-33B, aplicada entre el SFT y el RL, combinando alineamiento denso a nivel de token con ponderacion de recompensa a nivel de respuesta y seleccion de turnos dificiles o propensos a error. Ademas, dispone de un modo Non-Thinking orientado a flujos locales de baja latencia.

La version documentada aqui no aporta cambios en el entrenamiento: Xylolabs convierte a MLX y cuantiza a 8 bits con OBS usando como base la revision 3c941ac5 de Nanbeige/Nanbeige4.3-3B, cuyos pesos, tokenizer y configliguracion de configuracion son identicos a los de la revision e46ac262 usada para la calibracion. Las mediciones de fidelidad frente al BF16 se realizaron en una NVIDIA H200 con MLX CUDA.

## Capacidades
- Generacion de texto y razonamiento en un modelo agentico de 3B.
- Programacion y uso de herramientas (tool use), segun la model card.
- Tareas de investigacion profunda, trabajo de oficina y agentes de multiples pasos.
- Modo Non-Thinking para respuestas rapidas en flujos locales, segun el modelo base.
- Multilingue: no se detalla en la informacion disponible.
- Vision o audio: no disponible.
- La cuantizacion mantiene un 97 % de acuerdo top-1 con el BF16 segun las mediciones del autor de la cuantizacion.

## Casos de uso
- Asistentes de programacion en local: el modelo base soporta tool use y generacion de codigo; esta version MLX 8-bit de 4,4 GB cabe en un portatil con Apple Silicon y ejecuta `mlx-lm generate` directamente.
- Agentes multi-paso en entornos de escritorio Apple: con un modelo de 3B y modo Non-Thinking, se puede integrar en harnesses de agente con baja latencia local.
- Atencion al cliente o chat automatizado en local: generacion de texto en `mlx-lm` sin depender de servidores externos, con la licencia Apache 2.0 para uso comercial.
- Automatizacion de trabajo de oficina: redaccion, resumenes y flujos profesionales segun las capacidades declaradas del modelo base.
- Investigacion y busqueda asistida: el modelo base declara capacidad de deep research y uso de herramientas, util en pipelines de extraccion y sintesis.
- Prototipado e investigacion en MLX: la cuantizacion 8-bit permite evaluar el comportamiento del modelo base con fidelidad cercana al BF16 (KL medio 0,005864) en un entorno de desarrollo en Apple Silicon.
- Benchmarking de cuantizaciones: el repositorio publica CSV y graficas de KL por tamano, utiles para comparar 4, 6 y 8 bits en el mismo modelo.

## Benchmarks y rendimiento
Solo hay datos de fidelidad de la cuantizacion frente al BF16 (WikiText-2, chat y texto held-out) medidos en H200 con MLX CUDA. No se publican resultados de MMLU, HumanEval o GSM8K para esta variante.

| Version | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,40 GB | 0,008645 | 97,07 % | 0,002017 | 97,74 % | 0,006929 | 97,12 % | 0,005864 | 25/33 + 6/7 |
| Xylolabs MLX 6-bit | 3,39 GB | 0,027166 | 94,32 % | 0,012319 | 96,18 % | 0,030699 | 93,68 % | 0,023394 | 24/33 + 5/7 |
| Xylolabs MLX 4-bit | 2,49 GB | 0,178019 | 84,17 % | 0,106447 | 87,32 % | 0,204412 | 82,04 % | 0,162959 | 26/33 + 6/7 |

El modelo base, según su model card, supera a todos los baselines de 4B o menos en los 41 benchmarks que reporta, aunque las cifras concretas no se incluyen en la informacion proporcionada.

## Requisitos de hardware
- Tamanos de peso: 4,40 GB (8-bit); 3,39 GB (6-bit) y 2,49 GB (4-bit) en otras variantes del mismo autor.
- Esta cuantizacion esta pensada para MLX y, por tanto, para Apple Silicon (Mac con chip serie M); la model card cita pruebas en NVIDIA H200 con MLX CUDA.
- Caben en GPU de consumo: las tres variantes (2,49 a 4,40 GB) son compatibles con Mac de memoria unificada moderada; no se proporciona VRAM minima ni GPU especificas.
- Despliegue: `mlx-lm` es la libreria indicada; el autor enlaza ademas versiones GGUF y NVFP4 para otros entornos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | notas |
|---|---:|---|---|---|
| Nanbeige4.3-3B-MLX-8bit | 3B | no disponible | Apache 2.0 | Cuantizacion OBS; 4,40 GB; MLX |
| Nanbeige4.3-3B-MLX-6bit | 3B | no disponible | Apache 2.0 | 3,39 GB; KL medio 0,023394 |
| Nanbeige4.3-3B-MLX-4bit | 3B | no disponible | Apache 2.0 | 2,49 GB; KL medio 0,162959 |
| Nanbeige4.3-3B (BF16, base) | 3B | no disponible | Apache 2.0 | Referencia de fidelidad; sin cuantizar |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Es una cuantizacion: introduce una perdida de fidelidad medible (KL medio 0,005864; acuerdo top-1 del 97 % aprox.) frente al BF16; en escenarios sensibles a errores de token, preferir el BF16 o el 6-bit.
- La cuantizacion 8-bit pesa 4,40 GB y es la variante mas fiel de las tres, pero tambien la mas grande.
- Uso restringido a entornos MLX; para otros runtimes usar las variantes GGUF o NVFP4 del autor.
- Sesgos, riesgos de alucinacion y limitaciones de idioma: no se documentan en la informacion disponible.
- Longitud de contexto y comportamiento multilingue no disponibles; verificar la ficha del modelo base antes de produccion.
- El recuento de parametros del repositorio no esta verificado; el tamano de pesos y la VRAM no deben inferirse a partir de el.
- La licencia Apache 2.0 permite uso comercial, pero el autor del modelo base publica archivos LICENSE y NOTICE que deben revisarse.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision base citada: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Version GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Version NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Version MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Version MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Nanbeige4.2-3B: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Nanbeige4.3-33B: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
