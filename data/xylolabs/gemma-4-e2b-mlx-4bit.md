# Xylolabs/gemma-4-E2B-MLX-4bit

## Resumen

`Xylolabs/gemma-4-E2B-MLX-4bit` es una cuantizacion a 4 bits en formato MLX de `google/gemma-4-E2B`, el modelo mas pequeno de la familia Gemma 4 de Google DeepMind. Xylolabs convierte los pesos originales a MLX y los cuantiza para su uso con `mlx-lm` en hardware Apple Silicon, reduciendo el peso del repositorio a 3,2 GB. El modelo base pertenece a la gama Gemma 4, que combina arquitecturas densas y MoE, ventana de contexto de hasta 128K tokens en los modelos pequenos, soporte multimodal (texto, imagen, video y audio en E2B/E4B/12B) y mas de 140 idiomas.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Gemma 4 en portatiles y equipos con memoria unificada limitada, manteniendo una fidelidad alta respecto a los pesos BF16 de referencia: la cuantizacion 4-bit alcanza un 92,80 % de coincidencia top-1 en WikiText-2 y un 93,04 % en el conjunto de chat, con una divergencia KL de 0,0269. Es una opcion practica para prototipado local, inferencia en macOS y despliegues con restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion local por ventana deslizante intercalada con atencion global (la ultima capa siempre es global); familia Gemma 4 con variantes densas y MoE |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (modelos pequenos de Gemma 4); el modelo base soporta hasta 256K en modelos medianos |
| Tipos de cuantizacion | 4-bit (este repo); la familia Xylolabs ofrece tambien 3-bit, 6-bit y 8-bit en MLX |
| Idiomas soportados | Mas de 140 idiomas segun la model card del modelo base; el repo no detalla lista concreta |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E2B` emplea un transformer hibrido que intercala capas de atencion local con ventana deslizante y capas de atencion global, garantizando que la capa final sea global. Las capas globales usan claves y valores unificados para optimizar memoria en contextos largos. Gemma 4 introduce modos de razonamiento configurables (etiquetas think), soporte nativo del rol `system` y capacidades multimodales: texto e imagen en todos los modelos, y audio nativo en E2B, E4B y 12B. El modelo E2B esta disenado para ejecucion en dispositivos (portatiles y moviles).

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO en la informacion proporcionada. La cuantizacion de Xylolabs se realizo sobre los pesos MLX BF16 del modelo base, con evaluacion de fidelidad frente a esos pesos de referencia mediante divergencia KL y coincidencia top-1 en WikiText-2, conjunto de chat y conjunto held-out.

## Capacidades

- Generacion de texto, razonamiento y codigo con modos de pensamiento configurables (etiquetas think).
- Procesamiento multimodal: texto e imagen con soporte de relacion de aspecto y resolucion variable; audio nativo en el modelo base E2B (esta cuantizacion es text-only segun la model card).
- Soporte nativo de function calling y flujos agenticos multi-paso.
- Soporte del rol `system` para conversaciones estructuradas.
- Multilingue en mas de 140 idiomas.
- Ventana de contexto de 128K tokens en el modelo E2B.
- Optimizado para ejecucion local en dispositivos con memoria limitada.

## Casos de uso

- Asistente local en macOS: ejecutar el modelo con `mlx-lm` en un Mac con memoria unificada para tareas de generacion de texto y chat sin conexion, aprovechando los 3,2 GB del repo cuantizado.
- Prototipado de agentes: usar el soporte de function calling y el rol `system` para construir agentes que invocan herramientas en entornos de desarrollo locales antes de migrar a infraestructura en la nube.
- Generacion de codigo en editores locales: integrar el modelo en extensiones de IDE para autocompletado y explicacion de codigo con baja latencia en Apple Silicon.
- Analisis de documentos largos: aprovechar la ventana de 128K tokens para resumir o extraer informacion de documentos extensos en local.
- Atencion al cliente en prototipos: conversaciones multi-turno con contexto largo y soporte multilingue para validar flujos antes de produccion.
- Investigacion academica y evaluacion de cuantizacion: comparar la fidelidad de 4-bit frente a 3/6/8-bit usando las metricas KL y top-1 publicadas por Xylolabs.
- Procesamiento de imagen en local (si se usa el modelo base sin cuantizar): clasificacion y descripcion de imagenes en el dispositivo; esta cuantizacion MLX es text-only.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantizacion frente a los pesos MLX BF16 del modelo base (WikiText-2):

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (este repo) | 3,160 | 0,026901 | 92,80 % | 0,026750 | 93,04 % | 0,027896 | 92,06 % | 6/7 |
| Xylolabs MLX 8-bit | 4,918 | 0,002460 | 97,44 % | 0,002426 | 98,08 % | 0,002728 | 97,18 % | 6/7 |
| Xylolabs MLX 6-bit | 3,886 | 0,004603 | 96,39 % | 0,004071 | 97,02 % | 0,005087 | 95,94 % | 7/7 |
| Xylolabs MLX 3-bit | 2,542 | 0,189982 | 80,97 % | 0,166531 | 82,80 % | 0,173156 | 79,23 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 3,2 GB para los pesos en 4-bit, mas overhead de contexto y runtime de `mlx-lm`; el modelo cabe en equipos con 8 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no es compatible con CUDA sin conversion previa.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama base; no esta disenado para GPUs NVIDIA en su formato actual.
- Opciones de despliegue: `mlx-lm` (recomendado, version 0.32.2 en la model card); no se indica soporte para vLLM, llama.cpp, Ollama o TGI en este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-MLX-4bit | no disponible (base E2B) | 128K | MLX 4-bit | Apache 2.0 | Hugging Face, 295 descargas |
| Xylolabs/gemma-4-E2B-MLX-8bit | no disponible (base E2B) | 128K | MLX 8-bit | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-E2B-MLX-6bit | no disponible (base E2B) | 128K | MLX 6-bit | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B | no disponible | 128K | BF16 (MLX/Safetensors) | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de cuantizacion del mismo modelo base, ya que no se dispone de datos de modelos alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Esta cuantizacion es text-only: no incluye las capacidades de imagen y audio del modelo base Gemma 4 E2B.
- La fidelidad top-1 en 4-bit es del 92,80 % en WikiText-2 y 92,06 % en held-out; el answer check es 6/7, inferior al 7/7 de las variantes 3-bit y 6-bit, lo que indica posibles errores en tareas sensibles a la precision.
- La cuantizacion a 3-bit degrada notablemente el rendimiento (top-1 de 80,97 %), por lo que no se recomienda para tareas de razonamiento.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El recuento de parametros del repo no esta verificado y no debe inferirse del tamano de pesos.
- Requiere hardware Apple Silicon y la libreria `mlx-lm`; no es directamente desplegable en infraestructura CUDA.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse los avisos de la licencia y el archivo `NOTICE` del repo.
- El modelo base Gemma 4 tiene su propia licencia y documentacion; conviene revisar la model card de `google/gemma-4-E2B` para restricciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Model card del modelo base (commit): https://huggingface.co/google/gemma-4-E2B/blob/433813a669639fd7eaa83155828e9000ed357d53/README.md
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-3bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Google DeepMind Gemma: https://deepmind.google/models/gemma/
