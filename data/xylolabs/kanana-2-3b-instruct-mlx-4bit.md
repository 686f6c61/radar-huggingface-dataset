# Xylolabs/kanana-2-3b-instruct-MLX-4bit

## Resumen

kanana-2-3b-instruct-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo instructivo kakaocorp/kanana-2-3b-instruct, desarrollado originalmente por Kakao como parte de su segunda generación de modelos de lenguaje pequeños (Kanana-2 SLM). El repositorio lo publica Xylolabs, que ofrece versiones cuantizadas de 3, 4, 6 y 8 bits para su ejecución en Apple Silicon mediante la librería mlx-lm.

El modelo resuelve el problema de desplegar un instructivo de 3 mil millones de parámetros con capacidades de seguimiento de instrucciones en hardware con memoria limitada, reduciendo el peso del repositorio a 2,0 GB frente a los 3,38 GB de la variante de 8 bits. El modelo base fue preentrenado desde cero en clusters de TPU por Kakao y ajustado posteriormente con supervisión y aprendizaje por refuerzo.

Según la tabla de precisión publicada por Xylolabs, esta cuantización de 4 bits obtiene una divergencia KL media de 0,04791 y un acuerdo Top-1 del 88,79 % frente al modelo original en BF16, medido sobre 80 fragmentos de WikiText-2, 35 fragmentos sintéticos de chat y 39 fragmentos de prosa reservados, todos de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (etiqueta `qwen3` en los metadatos); el modelo base emplea atención con ventana deslizante en un esquema híbrido 3:1, aunque la cuantización MLX no detalla cambios estructurales |
| Parametros totales | 3B (según denominación del modelo base; el recuento del repositorio no está verificado) |
| Parametros activos | No procede (no es un modelo MoE) |
| Longitud de contexto | Hasta 32.768 tokens en el modelo base |
| Tipos de cuantizacion | 4 bits (MLX); el autor publica también variantes de 3, 6 y 8 bits |
| Idiomas soportados | No disponible (la model card destaca una mejora superior al 30 % en la tokenización de coreano respecto a la generación anterior, pero no enumera idiomas) |
| Licencia | Kanana Open License (`license: other`, `license_name: kanana-open-license`) |
| Formato de pesos | Safetensors en formato MLX (librería `mlx`, tamaño del repositorio 2,0 GB) |

## Arquitectura y entrenamiento

El modelo base Kanana-2-3B fue preentrenado desde cero por Kakao en clusters de TPU y después sometido a ajuste supervisado y aprendizaje por refuerzo para mejorar el seguimiento de instrucciones y el razonamiento. La familia Kanana-2 SLM incluye modelos de 3B, 1,3B y 0,9B; el modelo de 1,3B se obtiene mediante un pipeline en cascada de poda y destilación desde el de 3B, y adopta atención con ventana deslizante (SWA) en una disposición híbrida de tres capas de ventana deslizante por cada capa de atención completa, con ventana de 1024 tokens y YaRN aplicado a las capas de atención completa, lo que reduce el uso de KV-cache hasta un 72,7 % a 32K de contexto. Para el modelo de 3B, la model card no detalla si esas capas SWA están presentes, por lo que no se puede confirmar en esta cuantización.

La cuantización de 4 bits es obra de Xylolabs y se distribuye en el formato nativo de MLX para macOS y Apple Silicon. El repositorio incluye la tabla de fidelidad frente al modelo BF16 medida en una GPU NVIDIA H200, con métricas de divergencia KL y acuerdo Top-1 sobre tres conjuntos de evaluación. No se detalla en la información disponible la técnica exacta de cuantización empleada (por ejemplo, GPTQ, grupos de cuantización o calibración) más allá de la referencia al repositorio `tensix-bfp-gptq` de Xylolabs.

## Capacidades

- Generación de texto conversacional e instruccional en un modelo de 3B ajustado con SFT y RL.
- Razonamiento y seguimiento de instrucciones, según la model card del modelo base.
- Soporte de conversaciones multiturno con contexto nativo de hasta 32.768 tokens.
- Tokenización mejorada para coreano (más de un 30 % de eficiencia frente a la generación anterior de Kanana).
- Ejecución local en Apple Silicon mediante `mlx-lm`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con `mlx-lm` en un Mac con Apple Silicon y un peso de 2,0 GB, lo que permite mantener un chatbot privado sin conexión a servicios externos.
- Generación de texto en aplicaciones de escritorio para Mac: integrable en apps nativas mediante la librería MLX, con carga rápida al ocupar poco más de 2 GB en disco.
- Prototipado de pipelines de texto en portátiles: sirve para pruebas de prompts, clasificación y resumen sobre corpus de hasta 32K tokens antes de pasar a modelos mayores.
- Procesamiento de documentos largos en local: la ventana de 32.768 tokens del modelo base permite resumir o extraer información de informes extensos sin dividirlos en fragmentos.
- Aplicaciones en coreano o entornos bilingües coreano-inglés: la tokenización optimizada para coreano reduce el número de tokens necesarios y, con ello, el coste computacional en ese idioma.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas KL y Top-1 frente al BF16, lo que permite medir el impacto de bajar a 4 bits antes de decidir el despliegue en producción.
- Educación e investigación: modelo pequeño y ligero adecuado para experimentos de ajuste fino ligero, evaluación de prompts o estudios de cuantización en hardware de consumo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo. Sí incluye una tabla de fidelidad de la cuantización frente al modelo original en BF16, medida en una GPU NVIDIA H200 sobre 80 fragmentos de WikiText-2, 35 de chat sintético y 39 de prosa reservados, todos de 512 tokens:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,38 GB | 0,00296 | 0,00297 | 0,00296 | 0,00296 | 97,42 % |
| Xylolabs MLX 6-bit | 2,58 GB | 0,00645 | 0,00659 | 0,00651 | 0,00652 | 95,89 % |
| Xylolabs MLX 4-bit | 1,99 GB | 0,04280 | 0,05182 | 0,04911 | 0,04791 | 88,79 % |
| Xylolabs MLX 3-bit | 1,59 GB | 0,20069 | 0,22717 | 0,20392 | 0,21059 | 77,03 % |

La variante de 3 bits se describe como destinada a entornos con memoria muy limitada. No se han publicado resultados de benchmarks en la información disponible para comparar esta cuantización con modelos de otros autores.

## Requisitos de hardware

- VRAM o memoria unificada estimada: alrededor de 2 GB para los pesos en 4 bits, más la memoria de la KV-cache y del estado de ejecución; con contexto de 32K la KV-cache puede añadir varios GB adicionales.
- Hardware objetivo: Apple Silicon (chips M1, M2, M3 y superiores) mediante `mlx-lm`; el formato MLX no está pensado para GPUs NVIDIA ni para CUDA.
- Cabe en GPU de consumo: en Mac con memoria unificada de 8 GB en adelante, siempre que se controle la longitud de contexto; no aplicable a GPU de consumo con CUDA porque el formato no es GGUF.
- Opciones de despliegue: `mlx-lm` (generación desde línea de comandos y API de Python). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La medición de precisión se realizó en una H200 con el modelo BF16 de referencia, pero no se publican tiempos de inferencia para esta cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs kanana-2-3b-instruct-MLX-4bit | 3B (base) | Hasta 32.768 tokens | 4 bits MLX | Kanana Open License | Hugging Face, 84 descargas |
| Xylolabs kanana-2-3b-instruct-MLX-8bit | 3B (base) | Hasta 32.768 tokens | 8 bits MLX | Kanana Open License | Hugging Face; 3,38 GB, KL media 0,00296 |
| Xylolabs kanana-2-3b-instruct-MLX-6bit | 3B (base) | Hasta 32.768 tokens | 6 bits MLX | Kanana Open License | Hugging Face; 2,58 GB, KL media 0,00652 |
| kakaocorp/kanana-2-3b-instruct | 3B | Hasta 32.768 tokens | BF16 | Kanana Open License | Hugging Face, modelo base oficial |

La comparación con modelos de otros fabricantes del mismo tamaño (por ejemplo, Qwen3 o Llama pequeños) no está disponible en la información suministrada; lo único documentado son las variantes de cuantización del mismo autor y el modelo base oficial de Kakao.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a un modelo de 3B; la cuantización a 4 bits introduce una degradación medible: KL media de 0,04791 y Top-1 de 88,79 %, lo que supone perder alrededor de un 11 % de acuerdo con el modelo BF16.
- La variante de 4 bits tiene una divergencia KL sustancialmente mayor que las de 6 y 8 bits; en tareas sensibles a precisión conviene validar la salida o considerar las variantes superiores.
- El contexto máximo de 32.768 tokens del modelo base no garantiza calidad uniforme en toda la ventana; los datos de fidelidad se midieron con fragmentos de solo 512 tokens, por lo que no hay evidencia publicada sobre el rendimiento en contextos largos cuantizados.
- Licencia Kanana Open License: el uso debe cumplir las leyes aplicables y las directrices de IA responsable de Kakao, y esas obligaciones se trasladan a cualquier persona a la que se redistribuyan los archivos. Conviene revisar el texto de la licencia antes de un uso comercial.
- No se enumeran los idiomas soportados; la model card del base enfatiza el coreano y el inglés, por lo que el rendimiento en castellano no está documentado.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en servidores con GPU NVIDIA sin reconvertir los pesos.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse en producción.
- La model card indica que no se usaron datos de usuarios de Kakao en el preentrenamiento ni en el postentrenamiento, pero no se detalla la composición del dataset.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-4bit
- Modelo base original: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Variante de 8 bits: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-8bit
- Variante de 6 bits: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-6bit
- Variante de 3 bits: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-3bit
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/kanana-2-3b-instruct-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Colección Kanana-2 SLM en Hugging Face: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog de Kakao sobre Kanana-2 SLM: https://tech.kakao.com/posts/826
- Directrices de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Tabla completa de benchmarks: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-4bit/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-4bit/blob/main/accuracy-by-size.csv
