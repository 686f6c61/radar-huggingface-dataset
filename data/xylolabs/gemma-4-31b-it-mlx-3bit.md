# Xylolabs/gemma-4-31B-it-MLX-3bit

## Resumen

`Xylolabs/gemma-4-31B-it-MLX-3bit` es una cuantizacion a 3 bits (3,84 bits por peso, 14,726 GB) del modelo multimodal `google/gemma-4-31B-it` de Google DeepMind, convertida al formato MLX para su ejecucion con `mlx-lm` en hardware Apple Silicon. La model card la describe como una version orientada a entornos con memoria limitada, pensada para Mac con 24 GB de memoria unificada, donde el modelo BF16 original no cabria.

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts, admite entrada de texto e imagen (con audio nativo en las variantes E2B, E4B y 12B), soporta mas de 140 idiomas y ofrece una ventana de contexto de hasta 256K tokens en los modelos medianos. La variante de 31B es una de las cinco tallas publicadas (E2B, E4B, 12B, 26B A4B y 31B) y la model card la presenta con modos de razonamiento configurables, soporte nativo de function calling y rol `system`.

La relevancia de esta ficha concreta reside en la cuantizacion: Xylolabs aplica OBS y reconstruccion por bloques para reducir el coste de memoria manteniendo, segun sus mediciones, un 84,779 % de acuerdo top-1 con BF16 y 7/7 en una prueba de respuestas de 7 items, con una divergencia KL de plantilla de chat de 0,215754 frente a 0,436248 de la cuantizacion estandar de `mlx-lm`. Aun asi, la propia model card advierte que por debajo de 4,5 bits por peso el uso debe restringirse a escenarios con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen) de la familia Gemma 4; la model card del modelo base menciona variantes densas y MoE, sin especificar a cual corresponde la talla 31B |
| Parametros totales | 31B (segun el identificador del modelo base); recuento no verificado |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K tokens en el modelo base; la model card de la cuantizacion indica 32K para el fichero de 3 bits en 24 GB de memoria unificada |
| Tipos de cuantizacion | 3 bits (3,84 bits por peso); la familia de cuantizaciones Xylolabs incluye 4, 6 y 8 bits |
| Idiomas soportados | Mas de 140 idiomas en el modelo base; la model card de la cuantizacion no detalla lista |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (14,8 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-31B-it` es un modelo multimodal de Google DeepMind que procesa texto e imagen con soporte de relacion de aspecto y resolucion variable, y que genera texto. La documentacion de la familia indica que Gemma 4 incluye arquitecturas densas y Mixture-of-Experts, con ventanas de contexto de 128K en los modelos pequenos y 256K en los medianos, y que todos los modelos estan disenados como razonadores con modos de pensamiento configurables. La model card del modelo base no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La cuantizacion de Xylolabs se realizo convirtiendo los pesos del modelo base (revision `@842da3794eaa`) a MLX y aplicando cuantizacion con OBS y reconstruccion por bloques, segun la seccion de licencia y avisos de la model card. El resultado es un fichero de 14,726 GB con 3,84 bits por peso. La model card reporta que esta configuracion reduce a la mitad la divergencia KL de plantilla de chat respecto a la cuantizacion estandar de 3 bits de `mlx-lm` (0,215754 frente a 0,436248). No se detallan innovaciones de decodificacion especulativa ni mecanismos de atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think) en el modelo base.
- Entrada multimodal de imagen con soporte de relacion de aspecto y resolucion variable; la model card de esta cuantizacion la etiqueta como `image-text-to-text`.
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores de Gemma, segun la documentacion de la familia.
- Soporte nativo de function calling y de rol `system`.
- Capacidades multilingues en mas de 140 idiomas en el modelo base.
- Contexto de hasta 256K tokens en el modelo base; la model card de la cuantizacion recomienda 32K en el perfil de 24 GB de memoria unificada.
- Soporte de audio nativo solo en las variantes E2B, E4B y 12B, no en la talla 31B.

## Casos de uso

- Asistente local en Mac con 24 GB de memoria unificada: el fichero de 3 bits ocupa 14,7 GB y permite ejecutar un modelo de 31B en un portatil Apple Silicon donde BF16 no cabria, con una ventana practica de 32K tokens.
- Analisis de imagenes en local: al mantener la entrada de imagen del modelo base, puede describir capturas, diagramas o documentos escaneados sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Prototipado de agentes con function calling: el soporte nativo de llamadas a herramientas y de rol `system` permite construir flujos multi-paso en local antes de migrar a un despliegue en servidor.
- Generacion de codigo asistida en el portatil: con 31B de parametros y un 84,779 % de acuerdo top-1 con BF16, es adecuado para autocompletado y explicacion de codigo en editores locales, aunque con mayor riesgo de deriva que las cuantizaciones de 6 u 8 bits.
- Evaluacion comparativa de cuantizaciones: los ficheros de 3, 4, 6 y 8 bits de Xylolabs permiten medir el impacto de la compresion en tareas concretas antes de fijar una configuracion de produccion.
- Chat multilingue de uso personal: el soporte de mas de 140 idiomas del modelo base se conserva tras la cuantizacion, aunque la model card no publica evaluaciones por idioma.
- Razonamiento con contexto largo en Mac Studio: para ventanas de 73K a 256K tokens la model card recomienda las variantes de 4, 6 u 8 bits, no la de 3 bits.

## Benchmarks y rendimiento

La model card de la cuantizacion publica mediciones de fidelidad frente a BF16 realizadas en NVIDIA H200 con `mlx-lm` sobre WikiText-2, chat y texto reservado. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | KL plantilla de chat | Top-1 | Respuestas |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 32,617 GB | 0,003032 | 98,360 % | 7/7 |
| Xylolabs MLX 6-bit | 24,943 GB | 0,007726 | 97,676 % | 7/7 |
| Xylolabs MLX 4-bit | 17,974 GB | 0,061549 | 92,135 % | 7/7 |
| Xylolabs MLX 3-bit | 14,726 GB | 0,215754 | 84,779 % | 7/7 |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 14,7 GB de pesos en 3 bits; la model card indica un perfil de 24 GB de memoria unificada con contexto de 32K.
- GPU recomendadas: Apple Silicon con memoria unificada; la model card cita Mac de 24 GB para la variante de 3 bits y Mac Studio M5 Max o Ultra de 36 a 512 GB para las variantes de 4, 6 y 8 bits.
- Cabe en GPU de consumo: si, en Mac Apple Silicon de 24 GB o mas; no hay datos para GPU NVIDIA consumer en la informacion disponible.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 segun la model card) mediante `mlx_lm.generate` y `mlx_lm.chat`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B-it MLX 3-bit | 31B (no verificado) | 32K en perfil de 24 GB; hasta 256K en el base | MLX safetensors, 3 bits | Apache 2.0 | Hugging Face, 355 descargas |
| Xylolabs gemma-4-31B-it MLX 4-bit | 31B (no verificado) | 73K en perfil de 36 GB | MLX safetensors, 4 bits | Apache 2.0 | Hugging Face |
| Xylolabs gemma-4-31B-it MLX 6-bit | 31B (no verificado) | 96K en perfil de 48 GB | MLX safetensors, 6 bits | Apache 2.0 | Hugging Face |
| Xylolabs gemma-4-31B-it MLX 8-bit | 31B (no verificado) | 128K-256K en perfil de 64-512 GB | MLX safetensors, 8 bits | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it (BF16) | 31B (no verificado) | Hasta 256K | Safetensors BF16 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad: 84,779 % de acuerdo top-1 con BF16 y KL de plantilla de chat de 0,215754, muy superior a las variantes de 4, 6 y 8 bits.
- La propia model card la etiqueta como "for memory-limited use" y recomienda ficheros de mayor precision para contextos largos (73K a 256K tokens).
- El recuento de parametros de 31B procede del identificador del modelo base y no esta verificado; no debe inferirse VRAM a partir de el.
- La prueba de respuestas de la model card consta solo de 7 items, por lo que su valor estadistico es limitado.
- El formato MLX solo es ejecutable en Apple Silicon con `mlx-lm`; no hay soporte documentado para CUDA, vLLM o llama.cpp.
- No se publican evaluaciones por idioma ni mediciones de sesgo o alucinacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` de la cuantizacion y la licencia del modelo base de Google antes de redistribuir.
- Las mediciones de fidelidad se realizaron en NVIDIA H200 con `mlx-lm`, no en el hardware objetivo Apple Silicon, por lo que el rendimiento en Mac puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
