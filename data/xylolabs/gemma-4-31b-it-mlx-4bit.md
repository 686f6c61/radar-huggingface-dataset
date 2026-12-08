# Xylolabs/gemma-4-31B-it-MLX-4bit

## Resumen

Gemma 4 31B IT MLX 4-bit es una cuantización de 4 bits en formato MLX del modelo google/gemma-4-31B-it, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería `mlx-lm`. El modelo base es un transformer denso de 31B parámetros desarrollado por Google DeepMind, multimodal en entrada (texto e imagen) con salida de texto, y diseñado como razonador con modos de pensamiento configurables. Esta versión concreta elimina la torre de visión y conserva únicamente los pesos de texto, por lo que no procesa imágenes.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 31B en equipos de consumo con memoria unificada: el archivo de 4 bits ocupa 17,97 GB y, según la model card, cabe en un Mac Studio con 36 GB de memoria unificada manteniendo una ventana de contexto de 73K tokens, o en configuraciones de 48 GB con 181K tokens. La cuantización preserva un 92,135% de acuerdo top-1 con los pesos BF16 originales y una divergencia KL de 0,061549 sobre conversaciones en inglés y coreano.

La licencia Apache 2.0 facilita el uso comercial sin las restricciones adicionales de otras familias de modelos abiertos. La model card reporta 264 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún incipiente dentro del ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4), multimodal en el modelo base; esta cuantización conserva solo pesos de texto |
| Parametros totales | 30.697.345.280 (30,7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 256K tokens en el modelo base; en esta cuantización, 73K con 36 GB de memoria unificada y 181K con 48 GB |
| Tipos de cuantizacion | 4 bits (esta versión); la familia Xylolabs incluye también 3, 6 y 8 bits |
| Idiomas soportados | Más de 140 idiomas según el modelo base; la model card de la cuantización no detalla la lista |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (librería `mlx-lm`) |
| Tamano del repositorio | 18,0 GB (archivo de pesos de 17,974 GB) |
| Modelo base | google/gemma-4-31B-it |
| Version de mlx-lm recomendada | 0.32.2 |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que combina variantes densas y Mixture-of-Experts en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B). El 31B es una variante densa con soporte multimodal de entrada (texto, imagen, vídeo y audio según el tamaño) y salida exclusivamente de texto. La familia incorpora modos de pensamiento configurables, soporte nativo de system prompt y function calling nativo, y está optimizada para despliegue en dispositivos que van desde móviles hasta servidores. La model card del modelo base no detalla el número de tokens de entrenamiento ni la composición del dataset.

Esta cuantización concreta ha sido producida por Xylolabs mediante conversión de los pesos a MLX y cuantización a 4 bits, con la torre de visión omitida. La model card documenta el proceso de calibración comparando los pesos cuantizados contra los BF16 originales usando conversaciones en inglés y coreano con la plantilla de chat del modelo. Los resultados de fidelidad se recogen en la tabla de benchmarks. No se dispone de información sobre el método exacto de cuantización (GPTQ, group-wise, etc.) más allá de la referencia al repositorio `tensix-bfp-gptq` de Xylolabs.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think), heredados del modelo base.
- Capacidades de código y agentes mejoradas respecto a generaciones anteriores de Gemma, según el modelo base.
- Function calling nativo y soporte de system prompt nativo.
- Multilingüismo en más de 140 idiomas según el modelo base.
- Procesamiento de imagen y vídeo en el modelo base: no disponible en esta cuantización, que omite la torre de visión.
- Procesamiento de audio: no disponible en el modelo base de 31B (solo en E2B, E4B y 12B).
- Conversación multi-turno con plantilla de chat propia, validada en inglés y coreano.
- Ejecución local en Apple Silicon mediante `mlx_lm.generate` y `mlx_lm.chat`.

## Casos de uso

- Asistente de desarrollo en local para Mac: un equipo con 36-48 GB de memoria unificada puede ejecutar el modelo con `mlx_lm.chat` y mantener conversaciones multi-turno con contexto de 73K-181K tokens, útil para revisar repositorios o documentación extensa sin enviar código a servicios externos.
- Generación y revisión de código en flujos offline: el soporte de function calling y el modo de razonamiento permiten integrar el modelo en scripts de refactorización o generación de tests ejecutados íntegramente en la máquina del desarrollador.
- Análisis de documentos largos en castellano y otros idiomas: con 140 idiomas soportados y contexto de hasta 181K tokens en 48 GB, es adecuado para resumir contratos, informes o artículos extensos en local.
- Prototipado de agentes autónomos: el function calling nativo y el razonamiento multi-paso permiten construir agentes que consulten herramientas locales o APIs en entornos de desarrollo sin depender de la nube.
- Investigación en cuantización: el repositorio incluye comparativas de fidelidad (KL, top-1) entre 3, 4, 6 y 8 bits, lo que lo convierte en un caso de estudio práctico para medir el impacto de la cuantización en modelos de 31B.
- Despliegue en estaciones de trabajo Apple para equipos pequeños: un Mac Studio con 64-96 GB puede servir el modelo en 8 bits (32,6 GB) con contexto completo de 256K para tareas internas de asistencia técnica o generación de documentación.
- Evaluación comparativa de ecosistemas: sirve para contrastar el rendimiento de MLX frente a otras rutas de despliegue (llama.cpp, vLLM) en hardware Apple, dado que la model card publica métricas reproducibles de fidelidad.

## Benchmarks y rendimiento

La model card de la cuantización publica métricas de fidelidad frente a los pesos BF16 del modelo base, medidas sobre conversaciones en inglés y coreano con la plantilla de chat:

| Variante | Tamano | KL de plantilla de chat | Acuerdo top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 4-bit | 17,974 GB | 0,061549 | 92,135% |
| Xylolabs MLX 6-bit | 24,943 GB | 0,007726 | 97,676% |
| Xylolabs MLX 8-bit | 32,617 GB | 0,003032 | 98,360% |
| Xylolabs MLX 3-bit | 14,726 GB | 0,215754 | 84,779% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta cuantización. La model card remite a BENCHMARKS.md para comparativas adicionales con otros archivos y competidores, pero su contenido no está incluido en la información proporcionada.

## Requisitos de hardware

- VRAM o memoria unificada mínima: 17,97 GB solo para los pesos en 4 bits; con overhead de contexto, la model card recomienda 36 GB para 73K tokens y 48 GB para 181K tokens.
- Para la variante de 8 bits: 32,62 GB de pesos; requiere 64 GB para 149K tokens y 96-128 GB para contexto completo de 256K.
- GPU recomendadas según la model card: Apple Silicon exclusivamente (Mac Studio M5 Max de 32 o 40 núcleos de GPU, Mac Studio M5 Ultra). No se documenta soporte para GPU NVIDIA o AMD en esta cuantización.
- Cabe en GPU de consumo: no en el sentido tradicional (NVIDIA/AMD); está pensada para memoria unificada de Apple Silicon. Un Mac con 36 GB de memoria unificada es el mínimo práctico.
- Opciones de despliegue: `mlx-lm` versión 0.32.2 mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este repositorio concreto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Xylolabs gemma-4-31B-it MLX 4-bit | 30,7B | 73K-181K según memoria | Apache 2.0 | MLX safetensors 4-bit | Objeto de esta ficha; top-1 92,1% frente a BF16 |
| Xylolabs gemma-4-31B-it MLX 8-bit | 30,7B | Hasta 256K con 96 GB | Apache 2.0 | MLX safetensors 8-bit | Misma familia, 32,6 GB, top-1 98,4% |
| Xylolabs gemma-4-31B-it MLX 3-bit | 30,7B | No disponible | Apache 2.0 | MLX safetensors 3-bit | 14,7 GB, top-1 84,8%, pensado para memoria limitada |
| google/gemma-4-31B-it (BF16) | 30,7B | 256K | Apache 2.0 | Safetensors BF16 | Modelo base de referencia; incluye torre de visión |

No se dispone en la información proporcionada de comparativas con modelos de otros fabricantes (por ejemplo, Llama, Qwen o Mistral) en el mismo rango de tamaño y formato MLX.

## Limitaciones y advertencias

- Esta cuantización omite la torre de visión: no procesa imágenes ni vídeo aunque el modelo base sí lo haga.
- La pérdida de fidelidad frente a BF16 es medible: 92,1% de acuerdo top-1 y KL de 0,0615, con degradación notable en la variante de 3 bits (84,8% top-1). Para tareas sensibles a la precisión, la variante de 8 bits es preferible.
- El contexto efectivo depende de la memoria disponible: 73K tokens con 36 GB y 181K con 48 GB, por debajo de los 256K del modelo base.
- La model card no detalla sesgos conocidos del modelo base; como modelo entrenado con datos web a gran escala, es previsible que herede sesgos sociales y culturales, aunque no se cuantifican en la información disponible.
- Riesgo de alucinación: no se documenta ninguna evaluación específica de veracidad o tasa de alucinación para esta cuantización.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio por si incluye atribuciones adicionales derivadas de la conversión.
- Solo se documenta compatibilidad con `mlx-lm` 0.32.2 y hardware Apple Silicon; no hay garantías de funcionamiento en otras rutas de despliegue.
- El repositorio tiene muy poca adopción (264 descargas, 0 likes) y los pesos de 4 bits fueron reemplazados el 2026-12-02, lo que sugiere posibles iteraciones adicionales; conviene fijar una revisión concreta en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
