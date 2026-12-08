# Xylolabs/gemma-4-31B-it-MLX-6bit

## Resumen

Gemma 4 31B IT MLX 6-bit es una conversión cuantizada a 6 bits del modelo instructivo google/gemma-4-31B-it de Google DeepMind, empaquetada en formato MLX para su ejecución en Apple Silicon mediante la librería mlx-lm. El trabajo lo firma Xylolabs, que aplica cuantización de precisión mixta con OBS de Hessiano completo y reconstrucción por bloques, manteniendo en bfloat16 las normas y parámetros no cuantizados. El resultado ocupa 24,943 GB, lo que permite ejecutar un modelo de aproximadamente 30.700 millones de parámetros en equipos con 48 GB de memoria unificada.

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts, soporta hasta 256K tokens de contexto, más de 140 idiomas y entrada multimodal de texto, imagen, vídeo y audio (audio nativo solo en E2B, E4B y 12B). Esta conversión concreta omite la torre de visión, por lo que es estrictamente de texto. Incorpora modos de razonamiento configurables y function calling nativo, orientados a cargas agénticas y de código.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo de 31B en hardware de consumo Apple con una degradación de calidad medida y acotada: KL de 0,007726 frente a BF16 y 97,676% de coincidencia top-1, con 7/7 respuestas correctas en el conjunto de evaluación del autor. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4), conversión MLX; torre de visión omitida |
| Parámetros totales | 30.697.345.280 (~30,7B) |
| Parámetros activos | no disponible (variante densa, no MoE) |
| Longitud de contexto | hasta 96K tokens en esta build de 6 bits según tabla de hardware; el modelo base soporta hasta 256K |
| Tipos de cuantización | 6-bit affine con group_size=64, escalas y sesgos en bfloat16; normas en bfloat16; 6,48 bpw efectivos |
| Idiomas soportados | no disponibles en la model card de la conversión; el modelo base declara más de 140 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), librería mlx-lm 0.32.2 |

## Arquitectura y entrenamiento

La conversión parte de google/gemma-4-31B-it (revisión @842da3794eaa), un transformer denso de la familia Gemma 4. Xylolabs no reentrena el modelo: transforma los pesos a MLX y los cuantiza con precisión mixta. Las clases de tensores embed_tokens (LM head atada), las proyecciones de atención (q, k, v, o en 60 capas, con 50 v_proj) y las proyecciones MLP (gate, up, down en 60 capas) se cuantizan a 6 bits affine con group_size=64 y escalas/sesgos en bfloat16; las normas y el resto de parámetros permanecen en bfloat16. La torre de visión se elimina para producir una build text-only compatible con mlx-lm.

El método de cuantización emplea OBS de Hessiano completo y reconstrucción por bloques, según el NOTICE del autor. El modelo base, por su parte, se distribuye en variantes preentrenada e instructiva, con modos de pensamiento configurables y soporte multimodal; los detalles de composición del dataset de entrenamiento, número de tokens y uso de RLHF/DPO no se especifican en la información disponible para esta conversión.

## Capacidades

- Generación de texto conversacional con plantilla de chat del modelo base.
- Razonamiento con modos de pensamiento configurables (etiquetas think), heredados del modelo base.
- Generación de código y tareas de razonamiento matemático propias de la familia Gemma 4.
- Function calling y tool calling nativo del modelo base.
- Capacidades agénticas y razonamiento multi-paso.
- Multilingüismo amplio según el modelo base (más de 140 idiomas); la evaluación de esta build usa conversaciones en inglés y coreano.
- Sin visión: la torre de imagen está omitida en esta conversión.
- Sin audio: el audio nativo solo existe en E2B, E4B y 12B del modelo base.

## Casos de uso

- Asistente conversacional local en Mac: con 24,9 GB y contexto de hasta 96K en un Mac Studio de 48 GB, permite mantener sesiones multi-turno largas sin salir del equipo, útil para prototipado y uso personal con datos sensibles.
- Generación de código en estación de trabajo: el modelo base rinde en benchmarks de programación y soporta function calling, por lo que puede integrarse en asistentes de IDE o scripts de refactorización ejecutados en local.
- Agentes automatizados con herramientas: el soporte nativo de tool calling y razonamiento multi-paso permite construir agentes que consulten APIs o ejecuten comandos en un pipeline controlado.
- Procesamiento de documentación larga: con 96K tokens de contexto en esta build, cabe analizar contratos, informes o bases de código extensas en una sola pasada.
- Atención al cliente offline: despliegue en hardware Apple para entornos con requisitos de privacidad, gestionando conversaciones multi-turno con contexto amplio.
- Evaluación e investigación de cuantización: la tabla de calidad frente a tamaño (KL, top-1, respuestas correctas) la convierte en una referencia para estudiar el impacto de 3, 4, 6 y 8 bits en un modelo de 31B.
- Traducción y tareas multilingües: el modelo base cubre más de 140 idiomas, adecuado para traducción asistida o generación multilingüe en local.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversión, medidos sobre conversaciones en inglés y coreano con la plantilla de chat frente a los pesos MLX BF16:

| Cuantización | Tamaño | KL con plantilla de chat | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|
| MLX 8-bit | 32,617 GB | 0,003032 | 98,360% | 7/7 |
| MLX 6-bit (esta ficha) | 24,943 GB | 0,007726 | 97,676% | 7/7 |
| MLX 4-bit | 17,974 GB | 0,061549 | 92,135% | 7/7 |
| MLX 3-bit | 14,726 GB | 0,215754 | 84,779% | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta conversión en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 24,9 GB para los pesos en 6 bits; añadir margen para caché KV y contexto.
- Apple Silicon Mac con 24 GB: usar la build de 3 bits (14,7 GB) con contexto de 32K.
- Mac Studio M5 Max, GPU de 32 núcleos, 36 GB: build de 4 bits (18,0 GB), contexto de 73K.
- Mac Studio M5 Max, GPU de 40 núcleos, 48 GB: esta build de 6 bits (24,9 GB), contexto de 96K.
- Mac Studio M5 Max/Ultra, 64-512 GB: build de 8 bits (32,6 GB), contexto de 128K-256K.
- GPU NVIDIA: no soportada directamente por MLX; requeriría otra conversión (GGUF, safetensors estándar).
- Despliegue: mlx-lm 0.32.2 mediante mlx_lm.generate y mlx_lm.chat; no aplica vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B-it MLX 6-bit | ~30,7B | hasta 96K en esta build | MLX safetensors | Apache 2.0 | Hugging Face |
| Xylolabs gemma-4-31B-it MLX 8-bit | ~30,7B | hasta 128K-256K | MLX safetensors | Apache 2.0 | Hugging Face |
| Xylolabs gemma-4-31B-it MLX 4-bit | ~30,7B | hasta 73K | MLX safetensors | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it (BF16) | ~30,7B | hasta 256K | safetensors | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base publicadas por el autor; no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad respecto a BF16: KL de 0,007726 y top-1 de 97,676%; aceptable para la mayoría de usos, pero inferior a la build de 8 bits.
- Solo texto: la torre de visión está omitida, por lo que no procesa imágenes ni vídeo.
- Sin audio: esta variante no incluye capacidades de audio.
- Contexto efectivo reducido: 96K en esta build frente a los 256K del modelo base, dependiendo del hardware.
- Exclusivo de Apple Silicon: requiere MLX y mlx-lm 0.32.2; no es portable a CUDA sin reconversión.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de sesgo específicas para esta conversión.
- Idiomas: la evaluación de calidad se limita a inglés y coreano; el rendimiento en otros idiomas no está verificado.
- Uso comercial permitido por Apache 2.0, pero conviene revisar el NOTICE y las condiciones del modelo base de Google.
- Escasa tracción comunitaria (108 descargas, 0 likes) y publicación reciente (diciembre de 2026): menor validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Build de 8 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Build de 4 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Build de 3 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
