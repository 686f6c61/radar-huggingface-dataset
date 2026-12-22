# tbhmohit/disc-xsum

## Resumen

DiSC on XSum es un conjunto de checkpoints de investigación publicados por Mohit Joshi y colaboradores (tbhmohit) que acompaña al artículo "Plans, Not Positions: Discrete Step Codes as Compact, Editable Text Latents". El modelo aborda la generación de resúmenes periodísticos de una sola frase sobre el conjunto de datos XSum mediante una arquitectura de latentes discretos: un codificador produce un "gist code" global y un "trace code" por cada bloque de 16 tokens, y un decodificador escribe todos los pasos en paralelo a partir de esos códigos.

La propuesta se enmarca en la línea de modelos de conceptos con difusión enmascarada y cuantización FSQ (Finite Scalar Quantization), y su interés radica en que los códigos latentes son compactos y editables: el resumen se puede reconstruir desde una representación de apenas unos cientos de bits. Los modelos son pequeños (entre 12 y 89 millones de parámetros) y se entrenan desde cero sobre 202.501 filas de una única tarea, por lo que su alcance es estrictamente de investigación.

El repositorio incluye los checkpoints de todas las variantes del artículo (autoencoders, planificadores, controles y líneas base como GPT, difusión enmascarada y VAE), lo que lo convierte en una referencia útil para reproducir experimentos sobre latentes discretos de texto, no para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder de latentes discretos con difusión enmascarada y cuantización FSQ; decodificador paralelo por pasos de 16 tokens |
| Parametros totales | Entre 12,5 M y 89,0 M según la variante (autoencoder principal: 48,3 M; planificador de gist: 17,2 M; planificadores de trace: 12,5 M; NCM generador: 88,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; los códigos de trace cubren bloques de 16 tokens |
| Tipos de cuantizacion | No disponible (checkpoints en precisión simple, safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (config.json + model.safetensors por carpeta; tokenizer.json compartido) |

## Arquitectura y entrenamiento

DiSC separa la generación en dos niveles. Un codificador de gist (31,2 M de parámetros, congelado en todos los modelos posteriores) produce un código global del texto, y un codificador de trace genera un código discreto por cada bloque de 16 tokens. El decodificador (48,3 M en la variante principal) escribe todos los pasos en paralelo a partir de los códigos, con dos variantes: `local`, donde cada paso lee su propio código de trace, y `shared`, donde cada paso lee todos los códigos. Los códigos se cuantizan con FSQ y el decodificador emplea difusión enmascarada, en la línea de LLaDA.

El entrenamiento se realiza desde cero sobre 202.501 filas del conjunto XSum (EdinburghNLP/xsum), en tres etapas: etapa 0 para el codificador de gist y el codificador de prompt, etapa 1 para el autoencoder (trace encoder y decodificador), y etapa 2 para los planificadores que generan los códigos a partir del prompt. El repositorio incluye controles (prompt_blind, position_chunks) y líneas base (GPT, difusión enmascarada, decodificador plano, autorregresivo, NCM y VAE al estilo Cola-DLM) entrenadas con el mismo protocolo, lo que permite aislar el efecto de los códigos discretos. No se menciona RLHF ni DPO.

## Capacidades

- Generación de resúmenes de una frase en inglés sobre noticias del dominio XSum.
- Codificación y decodificación de texto en latentes discretos (gist code y trace codes) con reconstrucción desde los códigos.
- Edición de latentes: al ser códigos discretos y compactos, permiten manipular la representación antes de decodificar.
- Decodificación paralela por pasos de 16 tokens mediante difusión enmascarada.
- Planificación de códigos a partir del prompt con planificadores dedicados (gist y trace).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación sobre latentes discretos de texto: el repositorio permite reproducir los experimentos del artículo comparando autoencoders, planificadores, controles y líneas base bajo el mismo protocolo de entrenamiento.
- Estudio de compresión de representaciones: el gist code ocupa 353 bits de entropía y reconstruye el resumen con ROUGE-L de 68,5, lo que sirve para analizar cuánta información semántica cabe en un código compacto.
- Análisis de editabilidad de latentes: al disponer de códigos discretos por paso, se pueden modificar códigos concretos y observar el efecto en la decodificación, algo útil en líneas de investigación sobre control de generación.
- Evaluación de decodificación paralela: la comparación con las líneas base de difusión enmascarada y autorregresiva permite medir el coste y la calidad de escribir todos los pasos a la vez.
- Docencia y divulgación: los modelos de 12 a 89 M de parámetros se pueden cargar en GPU de consumo para ilustrar arquitecturas de autoencoder discreto y difusión enmascarada.
- Reproducción de resultados de ROUGE-L: el artículo reporta puntuaciones desde 68,5 (solo gist) hasta 82,1 (gist + 8 slots) sobre 384 filas de desarrollo, lo que facilita validar implementaciones propias.

## Benchmarks y rendimiento

ROUGE-L de respuestas decodificadas a partir de la codificación de la referencia, 384 filas de desarrollo, semilla 0:

| Códigos | Bits con codificación entrópica | ROUGE-L |
|---|---:|---:|
| Solo gist code | 353 | 68,5 |
| Gist + 1 slot | 407 | 70,2 |
| Gist + 2 slots | 465 | 71,8 |
| Gist + 4 slots | 578 | 77,2 |
| Gist + 8 slots | 812 | 82,1 |

Desde el prompt únicamente, el sistema obtiene 10,7 y 11,1 en sus dos semillas con 20 llamadas secuenciales. No se han publicado en la información disponible resultados comparativos con modelos externos en MMLU, HumanEval, GSM8K u otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: los modelos de 12 a 89 M de parámetros en precisión simple ocupan entre aproximadamente 50 MB y 350 MB de pesos; con activaciones y el resto del pipeline, cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no se requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier RTX moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en GPU integradas con suficiente memoria.
- Opciones de despliegue: el paquete `disc` del repositorio `mhtjsh/plans-not-positions` (instalación con `pip install git+https://github.com/mhtjsh/plans-not-positions`) y PyTorch con safetensors. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ROUGE-L (dev, 384 filas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiSC autoencoder (local/shared) | 48,3 M | No disponible | 77,2 (gist + 4 slots) | MIT | Hugging Face |
| DiSC baseline GPT | 52,5 M | No disponible | No disponible | MIT | Hugging Face |
| DiSC baseline masked diffusion (LLaDA) | 52,5 M | No disponible | No disponible | MIT | Hugging Face |
| NCM generador | 88,0 M | No disponible | No disponible | MIT | Hugging Face |
| VAE (receta Cola-DLM) | 52,0-52,4 M | No disponible | No disponible | MIT | Hugging Face |

Todas las alternativas incluidas en el repositorio se entrenaron bajo el mismo protocolo y sobre la misma tarea, lo que permite comparar directamente el efecto de los códigos discretos frente a líneas base autorregresivas y de difusión. No se dispone de comparación con modelos externos de resumen en la información proporcionada.

## Limitaciones y advertencias

- Modelos de investigación de 12 a 89 M de parámetros entrenados desde cero sobre una única tarea estrecha; no producen resultados útiles fuera de ella.
- Desde el prompt, el rendimiento (ROUGE-L de 10,7-11,1) está por detrás de modelos autorregresivos del mismo tamaño; el artículo se centra en el latente leído a partir de respuestas codificadas.
- Solo inglés y solo dominio XSum (noticias); no hay capacidades multilingües ni de propósito general.
- Riesgo de alucinación y de resúmenes incorrectos inherente a modelos pequeños entrenados en un dominio acotado.
- No se han documentado sesgos específicos en la información disponible, pero el conjunto XSum refleja los sesgos de su corpus de noticias.
- Licencia MIT para los pesos; los datos de entrenamiento conservan sus propios términos. Las carpetas NCM contienen entrenamiento sobre código de modelo con licencia MIT de HazyResearch.
- No aptos para producción sin validación adicional; no hay soporte de tool calling, agentes ni despliegue en servidores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/tbhmohit/disc-xsum
- Artículo (arXiv): https://arxiv.org/abs/2612.34680
- Página del proyecto: https://mhtjsh.github.io/plans-not-positions/
- Código: https://github.com/mhtjsh/plans-not-positions
- Todos los modelos del autor: https://huggingface.co/tbhmohit
- Código de NCM (HazyResearch): https://github.com/HazyResearch/ncm
- Conjunto de datos: https://huggingface.co/datasets/EdinburghNLP/xsum
