# Xylolabs/gemma-4-31B-it-MLX-3bit

## Resumen

Gemma 4 31B IT es un modelo de lenguaje multimodal desarrollado por Google DeepMind, publicado en pesos abiertos bajo licencia Apache 2.0. Forma parte de la familia Gemma 4, que incluye variantes densas y MoE en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B). Este repositorio concreto, Xylolabs/gemma-4-31B-it-MLX-3bit, es una cuantizacion de 3 bits (3,84 bits por peso) del modelo base google/gemma-4-31B-it, convertida al formato MLX para su ejecucion con mlx-lm en hardware Apple Silicon. La torre de vision se ha omitido, por lo que se trata de una build exclusivamente de texto.

El modelo base resuelve tareas de generacion de texto, razonamiento, codigo y comprension multimodal (texto, imagen, video y audio segun la variante), con una ventana de contexto de hasta 256K tokens y soporte para mas de 140 idiomas. Esta version cuantizada reduce el peso a 14,8 GB para permitir su despliegue en Macs con 24 GB de memoria unificada, a costa de una perdida de fidelidad respecto a BF16 (KL de 0,215754 en la plantilla de chat y 84,779% de acuerdo top-1).

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de 31B parametros en equipos de consumo con memoria limitada, manteniendo segun el autor una puntuacion de 7/7 en su verificacion de respuestas y reduciendo a la mitad la divergencia KL frente a la cuantizacion estandar de mlx-lm de 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4; variante 31B densa) |
| Parametros totales | 30.697.345.280 (30,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K en esta build de 3 bits; hasta 256K en el modelo base |
| Tipos de cuantizacion | 3-bit affine con group_size=64 y escalas/sesgos en bfloat16; 3,84 bits por peso |
| Idiomas soportados | No disponible en esta ficha (el modelo base soporta mas de 140 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B IT emplea una arquitectura transformer densa con modos de razonamiento configurables (thinking modes) y capacidades multimodales nativas: procesa texto e imagen con soporte de relacion de aspecto y resolucion variable, ademas de video, y audio en las variantes E2B, E4B y 12B. La familia combina arquitecturas densas y MoE para cubrir desde dispositivos moviles hasta servidores. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni los detalles de RLHF/DPO del modelo base.

Esta version concreta es una conversion a MLX realizada por Xylolabs con cuantizacion por clases de tensor: embeddings y LM head ligado en 8 bits affine, proyeccion v de atencion en 6 bits, y proyecciones q, k, o, gate, up y down en 3 bits, con normas y parametros no cuantizados en bfloat16. El proceso de cuantizacion emplea OBS de Hessiano completo (full-Hessian OBS) y reconstruccion por bloques. La torre de vision se ha eliminado para producir una build text-only compatible con mlx-lm 0.32.2.

## Capacidades

- Generacion de texto y razonamiento con thinking modes configurables (heredados del modelo base).
- Generacion de codigo y resolucion de problemas matematicos.
- Capacidades multilingues del modelo base (mas de 140 idiomas), aunque no verificadas en esta cuantizacion.
- Soporte de conversacion multi-turno mediante plantilla de chat.
- En esta build: exclusivamente texto (la torre de vision esta omitida).
- Tool calling / function calling: no confirmado en la informacion disponible para esta build.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible para esta build.

## Casos de uso

- Ejecucion local en Mac con 24 GB de memoria unificada: la build de 3 bits (14,7 GB) permite cargar un modelo de 31B en un Apple Silicon de gama media, habilitando inferencia privada sin conexion.
- Prototipado de asistentes conversacionales: la plantilla de chat y la ventana de 32K permiten mantener conversaciones multi-turno con contexto moderado en entornos de desarrollo.
- Generacion de codigo en local: el modelo base esta orientado a tareas de codigo; esta build permite probar flujos de autocompletado o explicacion de codigo sin depender de la nube.
- Razonamiento asistido con thinking modes: util para tareas de analisis o planificacion donde el modelo base expone modos de razonamiento configurables.
- Procesamiento de documentos de hasta 32K tokens: resumenes, extraccion de informacion o preguntas sobre textos largos dentro del limite de contexto de esta build.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv, utiles para investigadores que estudien el impacto de la cuantizacion en la fidelidad del modelo.
- Despliegue en pipelines de investigacion con mlx-lm: integracion via CLI (mlx_lm.generate, mlx_lm.chat) para experimentos reproducibles en hardware Apple.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (fidelidad frente a pesos MLX BF16 del modelo base):

| Cuantizacion | Tamano | KL plantilla de chat | Top-1 | Respuestas |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 32,617 GB | 0,003032 | 98,360% | 7/7 |
| Xylolabs MLX 6-bit | 24,943 GB | 0,007726 | 97,676% | 7/7 |
| Xylolabs MLX 4-bit | 17,974 GB | 0,061549 | 92,135% | 7/7 |
| Xylolabs MLX 3-bit (esta build) | 14,726 GB | 0,215754 | 84,779% | 7/7 |

El autor indica que la build de 3 bits reduce a la mitad la KL de la plantilla de chat frente a la cuantizacion estandar de mlx-lm de 3 bits (0,215754 frente a 0,436248). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 14,7 GB para esta build de 3 bits; 18,0 GB para 4 bits; 24,9 GB para 6 bits; 32,6 GB para 8 bits.
- Hardware recomendado por el autor: Apple Silicon Mac con 24 GB de memoria unificada para la build de 3 bits (contexto 32K); Mac Studio M5 Max con 36-48 GB para 4 y 6 bits; Mac Studio M5 Max/Ultra con 64-512 GB para 8 bits (contexto 128K-256K).
- GPU NVIDIA: no disponible; el formato MLX esta pensado para Apple Silicon.
- Despliegue: mlx-lm 0.32.2 (comandos mlx_lm.generate y mlx_lm.chat). No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B-it-MLX-3bit | 30,7B | 32K | MLX safetensors | Apache 2.0 | Hugging Face |
| Xylolabs gemma-4-31B-it-MLX-4bit | 30,7B | 73K | MLX safetensors | Apache 2.0 | Hugging Face |
| Xylolabs gemma-4-31B-it-MLX-6bit | 30,7B | 96K | MLX safetensors | Apache 2.0 | Hugging Face |
| Xylolabs gemma-4-31B-it-MLX-8bit | 30,7B | 128K-256K | MLX safetensors | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- Perdida de fidelidad notable: 84,779% de acuerdo top-1 y KL de 0,215754 frente a BF16, muy superior a las builds de 4, 6 y 8 bits. Adecuada solo para uso con memoria limitada, segun el propio autor.
- Sin capacidades de vision: la torre de vision se ha omitido, por lo que no procesa imagenes ni video.
- Contexto reducido a 32K en esta build, frente a los 256K del modelo base.
- Dependencia exclusiva de mlx-lm y hardware Apple Silicon; no es portable a ecosistemas CUDA.
- Idiomas soportados no verificados en esta cuantizacion; el modelo base declara mas de 140, pero la cuantizacion agresiva puede degradar idiomas de bajos recursos.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion de 3 bits puede amplificarlo.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; se heredan los del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE y la licencia del modelo base de Google.
- Verificacion de calidad limitada a 7 items de respuesta; no sustituye a una evaluacion exhaustiva en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Build de 8 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Build de 6 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Build de 4 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
