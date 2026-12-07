# Xylolabs/gemma-4-E4B-it-MLX-8bit

## Resumen

Xylolabs/gemma-4-E4B-it-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo google/gemma-4-E4B-it, publicada por Xylolabs. El modelo base pertenece a la familia Gemma 4 de Google, en su variante E4B con pipeline image-text-to-text, lo que indica capacidades multimodales de entrada (imagen y texto) y salida de texto. Esta versión concreta está pensada para ejecutarse con la librería mlx-lm sobre el framework MLX de Apple, es decir, sobre silicio de Apple (chips de la serie M).

El interés de esta ficha radica en que ofrece una alternativa cuantizada a 8 bits que preserva la fidelidad respecto a la referencia BF16 con una divergencia KL muy baja en WikiText-2 (0,006640) y una tasa de coincidencia top-1 del 96,75%, según los datos publicados por el autor. El repositorio ocupa 8,0 GB y los pesos suman 7.463.013.376 parámetros reales según safetensors.

La licencia declarada es apache-2.0, heredada del modelo base. No se dispone de información sobre idiomas soportados ni de benchmarks estándar de tareas (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4, variante E4B; multimodal image-text-to-text) |
| Parametros totales | 7.463.013.376 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); existe variante 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la información proporcionada. Los metadatos indican que se trata de un modelo image-text-to-text de la familia Gemma 4, variante E4B, con 7.463.013.376 parámetros reales. El pipeline declarado sugiere un transformer multimodal con codificador de imagen y decodificador de texto, aunque la model card no detalla la composición exacta ni la innovación técnica concreta.

Respecto al entrenamiento, esta publicación es una cuantización, no un modelo entrenado desde cero. El autor aplica cuantización de 8 bits sobre los pesos de google/gemma-4-E4B-it y reporta métricas de fidelidad frente a la referencia BF16: divergencia KL de 0,006640 en WikiText-2, 0,002836 en Chat y 0,004860 en held-out, con coincidencias top-1 de 96,75%, 98,28% y 97,49% respectivamente. La variante 4 bits del mismo autor presenta métricas peores (KL 0,037543 en WikiText-2, top-1 92,06%). No se documentan datos de entrenamiento del modelo base ni procesos de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto conversacional, según el pipeline conversational declarado en los tags.
- Entrada multimodal imagen-texto (pipeline image-text-to-text): el modelo acepta imágenes junto con texto.
- Conversación multi-turno mediante mlx_lm.chat.
- Generación de texto con contexto de hasta 32K tokens, según la tabla de hardware de la model card.
- Capacidades de razonamiento, código y matemáticas: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, audio): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con silicio de Apple: el formato MLX y el tamaño de 7,9 GB permiten ejecutar el modelo con mlx-lm en equipos con memoria unificada de 128 GB o superior, según la tabla del autor, sin necesidad de GPU dedicada.
- Prototipado de asistentes conversacionales multimodales: al aceptar entrada de imagen y texto, puede usarse para construir demos de descripción de imágenes, respuesta a preguntas sobre capturas o asistencia visual en entornos de desarrollo sobre macOS.
- Evaluación de cuantizaciones en pipelines de investigación: las métricas de divergencia KL y coincidencia top-1 publicadas permiten comparar el impacto de 8 bits frente a 4 bits y frente a BF16 en tareas de generación y chat.
- Chat interactivo con contexto largo: la ventana de 32K permite mantener conversaciones extensas o procesar documentos largos en local mediante mlx_lm.chat.
- Desarrollo y pruebas offline en estaciones de trabajo Apple: al no requerir servicios en la nube, es adecuado para entornos con requisitos de privacidad donde los datos no deben salir del equipo.
- Integración en herramientas de línea de comandos: la CLI de mlx-lm (mlx_lm.generate) facilita incorporar el modelo en scripts de generación por lotes o tareas de automatización locales.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas estándar.

| Metrica | Xylolabs MLX 8-bit | Xylolabs MLX 4-bit |
|---|---:|---:|
| Tamano | 7,93 GB | 5,28 GB |
| WikiText-2 KL | 0,006640 | 0,037543 |
| WikiText-2 top-1 | 96,75% | 92,06% |
| Chat KL | 0,002836 | 0,021029 |
| Chat top-1 | 98,28% | 94,96% |
| Held-out KL | 0,004860 | 0,031886 |
| Held-out top-1 | 97,49% | 93,65% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 7,9 GB para los pesos en 8 bits; se necesita memoria adicional para el contexto y el estado de inferencia. La model card recomienda equipos Apple silicon con 128 GB, 256 GB o 512 GB de memoria unificada para contexto de 32K.
- GPU recomendadas: Apple silicon con memoria unificada (series M). No se documenta soporte para GPU NVIDIA en esta publicación, al estar basada en MLX.
- ¿Cabe en GPU consumer? No aplica en el sentido habitual: está orientado a Mac con memoria unificada; no se indica compatibilidad con GPU consumer NVIDIA o AMD.
- Opciones de despliegue: mlx-lm (mlx_lm.generate, mlx_lm.chat). No se documenta vLLM, llama.cpp, Ollama ni TGI para estos pesos MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/gemma-4-E4B-it-MLX-8bit | 7.463.013.376 | 32K | 8 bits MLX | apache-2.0 | Hugging Face (94 descargas) |
| Xylolabs/gemma-4-E4B-it-MLX-4bit | no disponible | no disponible | 4 bits MLX | apache-2.0 | Hugging Face |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | BF16 | apache-2.0 (según el autor) | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Al ser una cuantización de 8 bits, introduce una divergencia respecto a BF16 (KL de 0,006640 en WikiText-2 y coincidencia top-1 del 96,75%), por lo que no es idéntica al modelo original.
- Solo es ejecutable con MLX sobre Apple silicon; no hay pesos GGUF ni compatibilidad declarada con CUDA, vLLM, llama.cpp u otros motores.
- La model card solo lista configuraciones de 128 GB, 256 GB y 512 GB de memoria unificada; no se documenta el comportamiento en equipos con menos memoria.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base.
- La licencia es apache-2.0 según los metadatos, pero el autor remite a la licencia de google/gemma-4-E4B-it y a un archivo NOTICE con los cambios; conviene verificar las condiciones exactas antes de uso comercial.
- No hay benchmarks de tareas publicados que permitan estimar el rendimiento real en código, matemáticas o razonamiento.
- El número de descargas (94) y de likes (0) es bajo, lo que limita la validación comunitaria de la publicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante 4 bits del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- Documentación de mlx-lm: no disponible como enlace directo en la información proporcionada
