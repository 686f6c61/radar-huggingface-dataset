# UraionLabs/MiniCPM5-2B-oQ5e

## Resumen

MiniCPM5-2B-oQ5e es una cuantización de precisión mixta en formato MLX del modelo OpenBMB/MiniCPM5-2B, publicada por Uraion Labs. El modelo base lo desarrolla OpenBMB y pertenece a la familia MiniCPM5, situándose en la escala de 2B parámetros con el objetivo de ofrecer un rendimiento de gama alta dentro de su categoría. Esta variante concreta está pensada para inferencia local en Macs con Apple Silicon, usando el flujo de cuantización oMLX oQe con asignación de sensibilidad guiada por matriz de importancia.

El checkpoint emplea una precisión base de 5 bits con un perfil mixto 5/6/8 bits: 19 capas elevadas a 6 bits, 6 capas a 8 bits y la cabeza de salida (lm_head) preservada a 6 bits, con un tamaño efectivo de aproximadamente 5,4 bits por peso. El resultado es un archivo de 1,67 GB que mantiene las capas críticas en mayor precisión, algo relevante cuando se comprime un modelo pequeño donde cada bit cuenta para conservar calidad.

La arquitectura subyacente es un transformer estándar LlamaForCausalLM con atención de consultas agrupadas (GQA, 16 cabezas de consulta y 2 de clave/valor, dimensión de cabeza 128), 42 capas y una ventana de contexto nativa de 131.072 tokens. El modelo está orientado a generación de texto, razonamiento, código, tool calling y flujos agénticos, con soporte de inglés y chino, y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 2.516.756.480 (~2,52B); 1.981.982.720 no-embedding (~1,98B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | oQ5e: base 5 bits, mixta 5/6/8 bits (19 capas a 6b, 6 capas a 8b, lm_head a 6b), grupo 64, modo affine; ~5,4 bits efectivos por peso; tensores no cuantizados en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (compatible con omlx y mlx-lm) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer decoder-only convencional de tipo Llama, con 42 capas y atención de consultas agrupadas que reduce drásticamente el coste de memoria de la caché KV: 16 cabezas de consulta frente a solo 2 de clave/valor con dimensión de cabeza 128. Esta configuración facilita el despliegue en runtimes estándar y hace viable el contexto largo de 131.072 tokens en hardware de gama consumer. Los pesos no cuantizados (LayerNorm, escalas y sesgos de embedding) se conservan en BF16.

El entrenamiento del modelo original, según la model card, emplea el currículo de datos UltraData de OpenBMB, que incluye Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets específicos de SFT y RL para agentes sugiere un ajuste orientado a tool calling, salida estructurada y razonamiento multi-paso, aunque la model card no detalla el número exacto de tokens de entrenamiento ni la composición porcentual del dataset. La cuantización de esta variante se calibró con `oqe_code_multilingual` (294 muestras), lo que orienta la preservación de precisión hacia casos de uso de código y multilingüe.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de 131.072 tokens.
- Razonamiento y resolución de problemas, con datos de entrenamiento específicos de matemáticas (UltraData-Math).
- Generación y razonamiento sobre código, incluyendo comprensión a nivel de repositorio gracias al contexto largo.
- Tool calling y function calling, con soporte para generación de salida estructurada.
- Flujos agénticos y razonamiento multi-paso, respaldados por datasets SFT y RL específicos de agentes.
- Capacidades multilingües limitadas a inglés y chino.
- Ejecución local en Apple Silicon mediante omlx y mlx-lm, con soporte de cuantización mixta.
- No se mencionan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en un editor o CLI en un Mac para autocompletado, explicación y refactorización de código, aprovechando el contexto de 131k tokens para cargar fragmentos amplios de un repositorio.
- Atención al cliente automatizada: gestión de conversaciones multi-turno con historial largo gracias a la ventana de 131k tokens, desplegado en local para evitar enviar datos sensibles a la nube.
- Agentes autónomos con tool calling: el modelo puede orquestar llamadas a funciones y APIs en flujos multi-paso, adecuado para automatizaciones internas donde la latencia y la privacidad importan.
- Procesamiento de documentos largos: resumen, extracción de entidades y preguntas sobre contratos o informes extensos que caben en el contexto nativo sin técnicas de chunking.
- Prototipado y experimentación en investigación: al ser un modelo de 2B con licencia Apache-2.0 y formato MLX, sirve para validar pipelines de agentes o evaluaciones de razonamiento en hardware de sobremesa.
- Generación de salida estructurada (JSON) para integración en backends: útil para extraer datos de texto libre y alimentar sistemas downstream, apoyándose en las capacidades de function calling.
- Inferencia en el borde (edge): despliegue en Macs con memoria unificada limitada gracias al archivo de 1,67 GB, permitiendo asistentes offline sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo base alcanza una media de 53,9 en el conjunto de evaluación propio de OpenBMB y que es competitivo con modelos de clase 3B y 4B, pero no se ofrecen cifras desglosadas por benchmark (MMLU, HumanEval, GSM8K u otros) para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el archivo de pesos ocupa 1,67 GB; con caché KV para contexto largo, se recomienda al menos 4-6 GB de memoria unificada libre para uso cómodo, y más si se aprovecha la ventana completa de 131k tokens.
- Plataforma objetivo: exclusivamente Apple Silicon (macOS) mediante omlx o mlx-lm; no es compatible de forma nativa con CUDA.
- GPU recomendadas: chips Apple M1, M2, M3 y M4 (incluidas variantes Pro, Max y Ultra); el modelo cabe holgadamente en cualquier Mac con 8 GB o más de memoria unificada.
- Cabe en GPU consumer: sí, en cualquier Mac con Apple Silicon; no aplica a GPUs NVIDIA o AMD por el formato MLX.
- Opciones de despliegue: omlx (https://github.com/jundot/omlx) y mlx-lm (https://github.com/ml-explore/mlx-examples/tree/main/llms/mlx_lm).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/plataforma | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-oQ5e (esta ficha) | ~2,52B | 131.072 | Apache-2.0 | MLX safetensors (Apple Silicon) | Cuantización mixta 5/6/8 bits, 1,67 GB |
| OpenBMB/MiniCPM5-2B | ~2,52B | 131.072 | Apache-2.0 | safetensors (BF16) | Modelo base sin cuantizar; mayor calidad, mayor tamaño |
| UraionLabs/MiniCPM5-2B-oQ8e | ~2,52B | 131.072 | Apache-2.0 | MLX safetensors | Cuantización uniforme 8 bits, 2,49 GB; mayor fidelidad |
| UraionLabs/MiniCPM5-2B-oQ4e | ~2,52B | 131.072 | Apache-2.0 | MLX safetensors | Cuantización mixta 4/5/6 bits, 1,38 GB; menor huella |

La comparación con modelos de otras familias (por ejemplo, Llama 3.2 1B/3B o Qwen2.5 1.5B/3B) no está disponible en la información proporcionada, por lo que no se incluyen cifras de rendimiento cruzadas.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Alucinación: como todo modelo de 2B, presenta mayor riesgo de fabricar datos en tareas de razonamiento complejo o contexto muy largo; conviene validar salidas en producción.
- Cuantización: la compresión a ~5,4 bits efectivos puede degradar ligeramente la calidad frente al modelo base BF16, especialmente en tareas sensibles a precisión numérica.
- Plataforma: el formato MLX limita el despliegue a Apple Silicon; no es portable directamente a CUDA sin reconversión.
- Contexto largo: aunque la ventana es de 131k tokens, el rendimiento efectivo en los extremos del contexto no está documentado y puede degradarse.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datasets de entrenamiento.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Madurez: el repositorio tiene pocas descargas (44) y ningún like, lo que sugiere poca validación comunitaria; conviene probarlo antes de adoptarlo en producción.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ5e
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Variante oQ8e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ8e
- Variante oQ6e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ6e
- Variante oQ4e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ4e
- Variante oQ3.5e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ3.5e
- Variante oQ3e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ3e
- Variante oQ2.7e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ2.7e
- Variante oQ2e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ2e
- omlx: https://github.com/jundot/omlx
- mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms/mlx_lm
- Paper referenciado (arXiv 2506.07900): https://arxiv.org/abs/2506.07900
- Paper referenciado (arXiv 2602.09003): https://arxiv.org/abs/2602.09003
