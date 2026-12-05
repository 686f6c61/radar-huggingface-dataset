# Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit

## Resumen

Llama-3.1-8B-Instruct MLX 4-bit es una conversión cuantizada a 4 bits del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs para su ejecución sobre el framework MLX de Apple. El modelo base es un transformer decoder-only denso de 8.030.261.248 parámetros (8B) desarrollado por Meta, afinado para instrucciones y conversación, con una ventana de contexto nativa de 128.000 tokens. Esta variante concreta reduce el peso de los pesos a 4.64 GB mediante cuantización de 4 bits, lo que permite ejecutar el modelo en equipos Apple Silicon con memoria unificada moderada.

La relevancia de esta ficha reside en que es una cuantización de terceros con métricas de fidelidad publicadas frente al modelo original en BF16: el autor reporta divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out, lo que permite evaluar la pérdida de calidad introducida por la cuantización de forma cuantitativa y no solo cualitativa. El repo tiene 148 descargas y 0 likes en el momento de la consulta, y fue creado el 26 de noviembre de 2026 con una actualización de pesos el 1 de diciembre de 2026.

El modelo hereda la licencia Llama 3.1 Community License y está pensado para inferencia local en Mac mediante la librería `mlx-lm`. No incorpora capacidades multimodales ni modos de razonamiento extendido; es un modelo de generación de texto conversacional con soporte multilingüe declarado para ocho idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (nativo del modelo base); la model card indica 122K-128K segun hardware en la tabla de ficheros |
| Tipos de cuantizacion | 4-bit (esta variante, 4.64 GB); el autor publica tambien una variante 8-bit (8.53 GB) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de la familia Llama 3.1, con 8B de parámetros, atención con RoPE y ventana de contexto de 128.000 tokens. Meta entrenó el modelo base sobre un corpus multilingüe y posteriormente lo afinó con instrucciones y preferencias (SFT y RLHF/DPO según la documentación pública de Llama 3.1). Esta variante no modifica la arquitectura ni el entrenamiento: Xylolabs convirtió los pesos a formato MLX y aplicó cuantización de 4 bits, según indica la propia model card ("We converted the weights to MLX and quantized them").

La innovación técnica relevante de esta publicación es la evaluación de fidelidad de la cuantización. El autor reporta divergencia KL y acuerdo top-1 frente al modelo en BF16 sobre tres conjuntos: WikiText-2, un conjunto de chat y un conjunto held-out. Para la variante 4-bit de este repo, los valores son KL 0.049026 / top-1 88.53% en WikiText-2, KL 0.045901 / top-1 91.61% en chat y KL 0.046646 / top-1 89.28% en held-out. La variante 8-bit del mismo autor alcanza KL 0.000373 y top-1 99.15% en WikiText-2. No se detalla en la información disponible el algoritmo exacto de cuantización (grupo, bits por peso, calibración) más allá de la etiqueta "4-bit".

## Capacidades

- Generación de texto conversacional multi-turno en ocho idiomas declarados (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).
- Seguimiento de instrucciones y respuesta a preguntas, heredado del afinado Instruct de Llama 3.1.
- Razonamiento y matemáticas de nivel medio, limitado por el tamaño de 8B del modelo base.
- Generación de código y explicación de código, sin garantías de calidad en tareas complejas de ingeniería.
- Soporte de tool calling / function calling: el modelo base Llama 3.1-Instruct lo incorpora de forma nativa; esta conversión no documenta cambios al respecto.
- Capacidad de contexto largo: hasta 128.000 tokens, útil para resumir documentos extensos o mantener conversaciones largas.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode); la model card no menciona etiquetas think.

## Casos de uso

- Asistente conversacional local en Mac: ejecutable con `mlx_lm.chat` sobre Apple Silicon, adecuado para prototipos de atención al cliente o asistentes personales que deban funcionar sin conexión y con datos que no salgan del equipo.
- Procesamiento de documentos largos: con 128K tokens de contexto, permite resumir contratos, informes o hilos de correo completos en una sola pasada, algo inviable en modelos con ventanas de 4K-8K.
- Generación y revisión de código en local: útil para autocompletado, explicación de fragmentos y generación de tests en entornos de desarrollo sobre Mac, con la ventaja de no enviar código a servicios externos.
- Traducción y redacción multilingüe: cubre ocho idiomas, incluido el español, para tareas de traducción informal, reescritura y adaptación de tono en equipos distribuidos.
- Extracción de información estructurada: combinado con tool calling, puede convertir texto libre en JSON o llamadas a funciones para pipelines de datos ligeros.
- Chatbot de soporte en prototipos: su tamaño de 4.64 GB permite desplegarlo en un MacBook o Mac mini para demos y pruebas de concepto antes de migrar a un modelo mayor en producción.
- Investigación sobre cuantización: las métricas KL y top-1 publicadas lo convierten en un caso de estudio útil para medir el impacto de la cuantización 4-bit frente a 8-bit en tareas de generación.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para esta variante. Lo que sí publica son métricas de fidelidad de la cuantización frente al modelo en BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (Xylolabs) | 8.53 GB | 0.000373 | 99.15% | 0.000300 | 99.02% | 0.000483 | 98.59% |
| mlx-community 8-bit | 8.53 GB | 0.000328 | 99.17% | 0.000335 | 99.10% | 0.000530 | 98.84% |
| MLX 4-bit (Xylolabs) | 4.64 GB | 0.049026 | 88.53% | 0.045901 | 91.61% | 0.046646 | 89.28% |
| mlx-community 4-bit | 4.52 GB | 0.072660 | 87.02% | 0.070731 | 87.47% | 0.113526 | 82.71% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4.64 GB de pesos en 4-bit, más overhead de KV cache y runtime; con contexto largo el consumo crece de forma notable.
- Hardware objetivo: Apple Silicon (familia M). La model card tabula Mac Studio M5 Max y M5 Ultra con 36 GB a 512 GB de memoria unificada para la variante 8-bit; para la 4-bit basta con menos memoria, aunque el autor no publica una tabla específica para esta variante.
- GPU dedicadas (A100, H100, RTX 4090): no es el objetivo de esta conversión, que usa el backend MLX de Apple; para CUDA conviene recurrir a una cuantización GGUF o AWQ del modelo base.
- Cabe en consumer GPU de Apple: sí, en equipos con al menos 8-16 GB de memoria unificada para contextos cortos y con margen para 32 GB o más si se usa contexto largo.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 recomendada en la model card) mediante `mlx_lm.generate` y `mlx_lm.chat`. Para otros backends (llama.cpp, Ollama, vLLM, TGI) sería necesario usar otra conversión del modelo base, no estos pesos MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct MLX 4-bit | 8B | 128K | 4-bit MLX, 4.64 GB | llama3.1 | Hugging Face, 148 descargas |
| mlx-community Llama-3.1-8B-Instruct 4-bit | 8B | 128K | 4-bit MLX, 4.52 GB | llama3.1 | Hugging Face (referencia en la propia model card) |
| Xylolabs Llama-3.1-8B-Instruct MLX 8-bit | 8B | 128K | 8-bit MLX, 8.53 GB | llama3.1 | Hugging Face (mismo autor) |
| meta-llama/Llama-3.1-8B-Instruct (BF16) | 8B | 128K | BF16 | llama3.1 | Hugging Face (modelo base) |

Frente a la cuantización 4-bit de mlx-community, la de Xylolabs muestra peor KL en WikiText-2 (0.049 frente a 0.073, es decir, mejor en este caso) y mejor top-1 en los tres conjuntos, con un tamaño ligeramente mayor (4.64 GB frente a 4.52 GB). La variante 8-bit del mismo autor es la opción de referencia si la memoria lo permite, con top-1 superior al 98.5% en los tres conjuntos.

## Limitaciones y advertencias

- La cuantización 4-bit introduce una pérdida medible de fidelidad: el acuerdo top-1 cae al 88.53% en WikiText-2 y al 91.61% en chat frente al modelo en BF16, lo que puede traducirse en errores en tareas sensibles a matices.
- Riesgo de alucinación inherente al modelo base de 8B; no se han publicado evaluaciones de veracidad para esta variante.
- Sesgos conocidos del modelo base Llama 3.1, no reevaluados en esta conversión.
- Cobertura multilingüe declarada para ocho idiomas, pero la calidad fuera del inglés no está cuantificada en la model card.
- Licencia Llama 3.1 Community License: uso comercial permitido con condiciones (política de uso aceptable, atribución "Built with Llama", umbral de 700 millones de usuarios mensuales para licencia adicional). Revisar `LICENSE` y `USE_POLICY.md` del repo.
- Los pesos están en formato MLX y solo son utilizables con `mlx-lm`; no son compatibles con vLLM, llama.cpp, Ollama ni TGI sin otra conversión.
- Repo con muy poca tracción (148 descargas, 0 likes) y actualización reciente de pesos (1 de diciembre de 2026): conviene fijar la revisión concreta para reproducibilidad.
- El contexto de 128K en la práctica está limitado por la memoria unificada del equipo; la model card tabula contextos de 122K-128K solo para la variante 8-bit en equipos de 36 GB o más.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-8bit
- Librería MLX: https://github.com/ml-explore/mlx
- Repositorio del autor citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gráfico de accuracy KL: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit/resolve/main/accuracy-kl-dark.png
- Gráfico de accuracy top-1: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit/resolve/main/accuracy-top1-dark.png
