# Xylolabs/gemma-4-E2B-it-MLX-4bit

## Resumen

Gemma 4 E2B IT es un modelo multimodal de Google que acepta entrada de imagen y texto y genera texto conversacional. Esta ficha corresponde a la cuantización a 4 bits en formato MLX publicada por Xylolabs, pensada para ejecutarse en Apple Silicon mediante la librería `mlx-lm`. El repositorio ocupa 3,2 GB y los pesos cargados en memoria ocupan 3,160 GB, un 36 % menos que la variante de 8 bits del mismo publicador.

El modelo resuelve la necesidad de ejecutar localmente un modelo conversacional multimodal con 32K tokens de contexto en equipos con memoria unificada limitada, sin depender de GPU dedicadas ni de servicios en la nube. La cuantización a 4 bits se ha calibrado para mantener la fidelidad respecto a los pesos BF16: el publicador reporta una divergencia KL media de 0,0615 y una concordancia Top-1 del 91,4 % frente a BF16, muy por encima de la cuantización RTN estándar de mlx-lm (0,8476 y 68,9 %).

Es relevante ahora porque demuestra que una cuantización agresiva (por debajo de 4,5 bits por peso) puede conservar calidad utilizable en tareas reales, y porque el ecosistema MLX permite desplegar modelos multimodales de Google en portátiles y estaciones de trabajo Mac sin reentrenamiento. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base gemma-4-E2B-it, cuantizado en formatos MLX) |
| Parámetros totales | No disponible; el recuento de parámetros del repositorio no está verificado |
| Parámetros activos | No disponible |
| Longitud de contexto | 32K tokens |
| Tipos de cuantización | 4 bits (variantes disponibles del mismo publicador: 3-bit y 8-bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (librería `mlx-lm`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna, el volumen de datos de entrenamiento ni el proceso de alineación del modelo base. El modelo deriva de `google/gemma-4-E2B-it`, un modelo multimodal de Google con capacidad image-text-to-text y pipeline conversacional. El publicador no aporta datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

La innovación técnica destacable de esta variante es el procedimiento de cuantización a 4 bits aplicado por Xylolabs, que reduce el tamaño de los pesos de 4,918 GB (8-bit) a 3,160 GB (4-bit) manteniendo la calidad de salida. El repositorio publica métricas de fidelidad frente a BF16 sobre WikiText-2, chat y texto reservado, y referencias a un método de cuantización propio denominado «tensix-bfp-gptq» en la organización del publicador. El changelog indica que los pesos de 4 bits se sustituyeron el 1 de diciembre de 2026 por una construcción de 3,16 GB.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas no especificados.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento y diálogo multi-turno con ventana de contexto de 32K tokens.
- Ejecución local en Apple Silicon mediante `mlx-lm`, con comandos de generación y chat.
- Cuantización de 4 bits compatible con el ecosistema MLX, por debajo de 4,5 bits por peso.
- No hay información en la documentación disponible sobre tool calling, function calling, agentes, modo de razonamiento explícito ni capacidades de audio.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx_lm.chat` y ocupa 3,160 GB de memoria unificada, lo que permite mantener conversaciones de 32K tokens de contexto en portátiles Apple Silicon sin conexión a la nube.
- Análisis de imágenes con preguntas en lenguaje natural: la pipeline image-text-to-text admite describir capturas, resolver dudas sobre diagramas o extraer información de fotografías en flujos de trabajo personales o de prototipado.
- Prototipado rápido de aplicaciones de IA generativa: el tamaño reducido (3,2 GB) permite iterar sobre prompts y pipelines de chat en un equipo de desarrollo antes de pasar a producción.
- Evaluación de cuantizaciones para ingenieros de ML: las métricas publicadas (KL 0,0615, Top-1 91,4 %) sirven como referencia reproducible para comparar estrategias de cuantización sobre el mismo modelo base.
- Despliegue en entornos con memoria unificada limitada: la variante de 4 bits es una alternativa equilibrada entre la de 3 bits (2,017 GB, Top-1 76,6 %) y la de 8 bits (4,918 GB, Top-1 97,0 %) cuando la memoria disponible no permite la de 8 bits.
- Demostraciones educativas de modelos multimodales: la instalación con `pip install mlx-lm` y un único comando de generación facilita talleres y tutoriales sobre inferencia local de modelos de Google.

## Benchmarks y rendimiento

El publicador reporta métricas de fidelidad de cuantización respecto a BF16 sobre WikiText-2, chat y texto reservado (no se trata de benchmarks de tareas como MMLU o HumanEval, que no se han publicado):

| Modelo | Tamaño (GB) | KL media | Top-1 media |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 2,017 | 0,4550 | 76,6 % |
| mlx-lm RTN (2b PLE) | 2,017 | 0,8476 | 68,9 % |
| Xylolabs MLX 4-bit | 3,160 | 0,0615 | 91,4 % |
| Xylolabs MLX 8-bit | 4,918 | 0,0088 | 97,0 % |

Interpretación: valores menores de KL indican mayor proximidad a BF16, y Top-1 es la concordancia en el token más probable. Las construcciones de 3 y 4 bits quedan por debajo de 4,5 bits por peso. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria necesaria en inferencia: 3,160 GB para los pesos de 4 bits según el publicador; a ello hay que añadir la caché KV para el contexto de hasta 32K tokens.
- Hardware objetivo principal: Apple Silicon con memoria unificada (Mac con chip M), dado que el formato es MLX y la librería `mlx-lm` está diseñada para ese ecosistema.
- GPUs NVIDIA: no hay información sobre compatibilidad con CUDA ni con GPUs como A100, H100 o RTX 4090; el formato MLX no es el nativo de esas plataformas.
- Rango orientativo de memoria unificada: con 3,2 GB de pesos más la caché KV, equipos con 8 GB o más de memoria unificada deberían poder cargarlo, aunque el publicador no especifica requisitos mínimos. No se infiere tamaño de pesos ni VRAM a partir del recuento de parámetros no verificado.
- Opciones de despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`); no hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la documentación proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño (GB) | Contexto | Fidelidad frente a BF16 (KL / Top-1) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs gemma-4-E2B-it MLX 4-bit | 3,160 | 32K | 0,0615 / 91,4 % | Apache 2.0 | Hugging Face y Model Zoo de Xylolabs |
| Xylolabs gemma-4-E2B-it MLX 3-bit | 2,017 | 32K | 0,4550 / 76,6 % | Apache 2.0 | Hugging Face |
| Xylolabs gemma-4-E2B-it MLX 8-bit | 4,918 | 32K | 0,0088 / 97,0 % | Apache 2.0 | Hugging Face |
| mlx-lm RTN (2b PLE) | 2,017 | No disponible | 0,8476 / 68,9 % | No disponible | Librería mlx-lm |

La comparativa se limita a las variantes del mismo modelo base publicadas por Xylolabs y a la cuantización por defecto de mlx-lm; no hay información sobre modelos de otros proveedores.

## Limitaciones y advertencias

- El modelo solo admite el formato de pesos MLX y la librería `mlx-lm`; no hay información sobre compatibilidad con otros runtimes (GGUF, vLLM, TGI).
- No se detallan los idiomas soportados; la documentación no permite confirmar cobertura multilingüe más allá del inglés.
- No hay información sobre sesgos, alucinación ni evaluación de seguridad y alineación del modelo base.
- La cuantización a 4 bits reduce el tamaño un 36 % frente a 8 bits, pero introduce una divergencia medible (KL 0,0615, Top-1 91,4 %) frente a BF16; en tareas sensibles a la precisión conviene evaluar la variante de 8 bits.
- La licencia Apache 2.0 permite uso comercial, pero los cambios sobre el modelo se documentan en un archivo `NOTICE` que debe conservarse; no se ha revisado el contenido de ese aviso en la información disponible.
- Los pesos de 4 bits se sustituyeron el 1 de diciembre de 2026; conviene verificar la versión exacta al reproducir resultados.
- El recuento de parámetros del repositorio no está verificado, por lo que no se deben inferir requisitos de memoria a partir de esa cifra.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-3bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-mlx-4bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de métodos de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Métricas y método de benchmarks: ./BENCHMARKS.md (en el repositorio del modelo)
