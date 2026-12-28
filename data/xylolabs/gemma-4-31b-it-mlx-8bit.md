# Xylolabs/gemma-4-31B-it-MLX-8bit

## Resumen
`Xylolabs/gemma-4-31B-it-MLX-8bit` es una conversión a formato MLX y cuantización a 8 bits de `google/gemma-4-31B-it`, el modelo multimodal de Google DeepMind de 31.000 millones de parámetros perteneciente a la familia Gemma 4. Xylolabs publica estos pesos en su Model Zoo con el objetivo de que puedan ejecutarse en hardware Apple con memoria unificada (chips de la serie M) mediante la librería `mlx-lm`, con un tamaño de repositorio de 32,7 GB.

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y MoE, admite hasta 256K tokens de contexto y soporta más de 140 idiomas. Esta versión concreta es solo de texto y está cuantizada a 8 bits, lo que según la model card mantiene una divergencia KL de 0,003032 respecto a los pesos BF16 del modelo base y un 98,360 % de acuerdo top-1 en conversaciones en inglés y coreano.

Su relevancia radica en que permite ejecutar un modelo de 31B en Mac con 48-64 GB de memoria unificada (hasta 149K de contexto en 64 GB y 256K en configuraciones de 96 GB o superiores), sin GPU dedicada, conservando una fidelidad numérica cercana al modelo sin cuantizar. Es una alternativa práctica para desarrollo local, prototipado y despliegue en equipos Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 (el modelo base emplea variantes densas y MoE; la arquitectura exacta de la variante 31B no está detallada en la información disponible) |
| Parámetros totales | 31B (según la denominación del modelo base; el recuento no está verificado) |
| Parámetros activos | No disponible (no se especifica si la variante 31B es densa o MoE) |
| Longitud de contexto | Hasta 256K tokens en el modelo base; en esta cuantización varía según el hardware: 73K en 36 GB, 181K en 48 GB, 149K en 64 GB, 256K en 96 GB o más |
| Tipos de cuantización | 8 bits (MLX); la familia Xylolabs publica también versiones de 6, 4 y 3 bits |
| Idiomas soportados | Más de 140 en el modelo base; la model card de la cuantización solo detalla pruebas en inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx-lm`) |

## Arquitectura y entrenamiento

La ficha disponible no detalla el proceso de entrenamiento del modelo base: no se indica el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí se documenta del modelo base es que la familia Gemma 4 comprende cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B), con variantes densas y MoE, ventana de contexto de hasta 256K tokens, y capacidades multimodales (texto, imagen en todos los tamaños; audio y vídeo en E2B, E4B y 12B). Todos los modelos de la familia incorporan modos de razonamiento configurables, lo que en la documentación se describe como "configurable thinking modes" y que en otros modelos se implementa con etiquetas think.

El proceso de cuantización sí está descrito: Xylolabs convirtió los pesos BF16 de `google/gemma-4-31B-it` a MLX y los cuantizó a 8 bits. La model card reporta métricas de fidelidad frente a los pesos BF16 originales medidas en `mlx-lm` con conversaciones en inglés y coreano usando la plantilla de chat del modelo: divergencia KL de 0,003032 y acuerdo top-1 del 98,360 %. En el resto de niveles de cuantización de la misma serie, la divergencia KL crece hasta 0,007726 en 6 bits, 0,061549 en 4 bits y 0,215754 en 3 bits, con acuerdos top-1 respectivos del 97,676 %, 92,135 % y 84,779 %. Este modelo 8-bit es, por tanto, la variante de mayor fidelidad de la familia MLX publicada por Xylolabs.

## Capacidades
- Generación de texto conversacional en el modelo base, con soporte multilingüe de más de 140 idiomas.
- Razonamiento con modos de pensamiento configurables (la documentación menciona "configurable thinking modes"; la model card no detalla las etiquetas concretas).
- Capacidades de programación y agentes mejoradas en la familia Gemma 4, según la documentación del modelo base.
- Function calling nativo en la familia Gemma 4.
- Capacidades multimodales en el modelo base (imagen, vídeo y audio en ciertos tamaños); esta cuantización MLX es explícitamente solo de texto.
- Integración con la plantilla de chat del modelo para conversaciones multi-turno.
- Ejecución local en Apple Silicon mediante `mlx-lm` (`mlx_lm.generate` y `mlx_lm.chat`).

## Casos de uso
- Desarrollo local en Mac: sustituir llamadas a API en el ciclo de iteración gracias a la ejecución con `mlx-lm` y al tamaño de 32,6 GB, que cabe en un Mac Studio M5 Max con 64 GB de memoria unificada y 149K de contexto.
- Asistentes conversacionales multilingües: la herencia de más de 140 idiomas del modelo base permite atender usuarios en varios idiomas; conviene validar antes el rendimiento en los idiomas distintos del inglés y el coreano, que son los que reporta la model card.
- Procesamiento de documentos largos en local: el contexto de 256K disponible en configuraciones de 96 GB o más permite resumir, extraer información o hacer preguntas sobre documentos extensos sin salir de la máquina.
- Generación de código asistida: el modelo base incorpora mejoras en benchmarks de código y function calling, adecuado para completar código y tareas de programación en un entorno local con privacidad de datos.
- Evaluación y prototipado de aplicaciones agénticas: la cuantización 8-bit conserva el 98,36 % de acuerdo top-1 con BF16, lo que la hace adecuada para validar flujos con llamadas a herramientas antes de pasar a un despliegue con pesos completos.
- Investigación sobre cuantización: el repo documenta métricas KL y top-1 frente a BF16 y enlaza `BENCHMARKS.md`, útil como material de referencia para estudios comparativos de cuantización en MLX.
- Inferencia offline en entorno de escritorio: la ejecución con `mlx_lm.chat` permite usar el modelo sin conexión en equipos Apple con al menos 48 GB de memoria unificada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible. La model card publica únicamente métricas de fidelidad de la cuantización frente a los pesos BF16 del mismo modelo base, no comparativas con otros modelos.

| Variante MLX | Tamaño | KL (plantilla de chat) | Acuerdo top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 8-bit (este modelo) | 32,617 GB | 0,003032 | 98,360 % |
| Xylolabs MLX 6-bit | 24,943 GB | 0,007726 | 97,676 % |
| Xylolabs MLX 4-bit | 17,974 GB | 0,061549 | 92,135 % |
| Xylolabs MLX 3-bit | 14,726 GB | 0,215754 | 84,779 % |

## Requisitos de hardware
- VRAM/memoria unificada estimada: 32,62 GB para los pesos en formato MLX 8-bit; la model card recomienda configuraciones de 64 GB de memoria unificada para 149K de contexto, de 96 GB para 256K y de 128 GB o más para 256K en equipos de escritorio.
- GPU recomendadas: Apple Silicon exclusivamente. La model card documenta Mac Studio M5 Max (40 núcleos de GPU, 64 GB), Mac Studio M5 Ultra (96 GB y 256 GB) y Mac Studio M5 Ultra con 80 núcleos de GPU (512 GB).
- Compatibilidad con GPU de consumo: no está soportado en tarjetas gráficas NVIDIA o AMD, ya que el formato MLX y `mlx-lm` se diseñaron para Apple Silicon. En Mac de consumo, esta versión de 8 bits requiere al menos 48-64 GB de memoria unificada; para equipos con 32-36 GB se recomienda la versión de 4 bits (17,97 GB, 73K de contexto en un M5 Max con GPU de 32 núcleos).
- Opciones de despliegue: `mlx-lm==0.32.2` mediante `mlx_lm.generate` y `mlx_lm.chat`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Xylolabs/gemma-4-31B-it-MLX-8bit | 31B (cuantizado a 8 bits) | 256K en modelo base; variable según hardware | Apache 2.0 | MLX safetensors, 32,62 GB |
| google/gemma-4-31B-it (base original) | 31B | 256K | Apache 2.0 | Pesos originales de Google, formato no especificado |
| Xylolabs/gemma-4-31B-it-MLX-6bit | 31B (6 bits) | Variable según hardware | Apache 2.0 | MLX, 24,94 GB |
| Xylolabs/gemma-4-31B-it-MLX-4bit | 31B (4 bits) | 73K en 36 GB, 181K en 48 GB | Apache 2.0 | MLX, 17,97 GB |

## Limitaciones y advertencias
- Modelo solo de texto: a pesar de que Gemma 4 es multimodal en el modelo base, esta cuantización MLX no procesa imagen, audio ni vídeo.
- Restricción de plataforma: los pesos MLX solo se ejecutan en Apple Silicon con `mlx-lm`; no son directamente utilizables en servidores con GPU NVIDIA ni en pipelines de producción con vLLM o TGI.
- Riesgo de alucinación típico de los modelos de lenguaje: la cuantización 8-bit introduce además una divergencia KL de 0,003032 respecto a BF16, aunque el acuerdo top-1 del 98,36 % indica que el efecto de la cuantización es pequeño.
- Cobertura de idiomas: el modelo base soporta más de 140 idiomas, pero las métricas de fidelidad de la cuantización solo se midieron en inglés y coreano; el comportamiento en otros idiomas no está verificado.
- Memoria: con 32,62 GB de pesos, la versión 8-bit no cabe en Mac con 32-36 GB de memoria unificada; en esas configuraciones hay que bajar a 4 bits o menos.
- El recuento de parámetros no está verificado y el tamaño del modelo no se ha deducido a partir de él; los datos de 31B proceden de la denominación del modelo base.
- Licencia: Apache 2.0, tanto para esta cuantización como para el modelo base; no se indican restricciones de uso comercial adicionales en la información disponible.
- La fecha de creación del repositorio (2026-11-27) y las etiquetas de versión de `mlx-lm` (0.32.2) implican que el despliegue requiere una versión reciente de la librería; versiones anteriores pueden no soportar el formato.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Versión 6 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Versión 4 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Versión 3 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-mlx-8bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Informe técnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma 4: https://ai.google.dev/gemma/docs/core
- Colección de Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
