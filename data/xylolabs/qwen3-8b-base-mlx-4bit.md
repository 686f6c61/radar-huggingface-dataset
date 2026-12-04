# Xylolabs/Qwen3-8B-Base-MLX-4bit

## Resumen

Qwen3-8B-Base-MLX-4bit es una versión cuantizada a 4 bits del modelo base Qwen/Qwen3-8B-Base, publicada por Xylolabs y empaquetada en formato MLX para su ejecución sobre Apple Silicon. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución de pesos optimizada para reducir el espacio en disco y la memoria necesaria durante la inferencia, manteniendo una fidelidad alta respecto al modelo original en bfloat16.

El modelo subyacente, Qwen3-8B-Base, es un transformer decoder-only de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) desarrollado por el equipo Qwen de Alibaba. Al ser la variante "Base", carece de ajuste por instrucciones ni de modo de razonamiento explícito; está pensado como punto de partida para fine-tuning o para generación de texto autocompletada.

La relevancia de esta ficha radica en la cuantización: Xylolabs aplica una estrategia de precisión mixta que asigna 4, 6 u 8 bits según la sensibilidad de cada proyección, logrando un repositorio de 5,0 GB con una divergencia KL de 0,024076 frente al BF16 en WikiText-2 y un 92,37% de acuerdo top-1. Es, por tanto, una opción práctica para desplegar un modelo de 8B en equipos con memoria unificada limitada, siempre que el stack sea MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado en formato MLX |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit group 64 (embeddings y 199 proyecciones del decoder), 4-bit group 32 (1 proyeccion), 6-bit group 64 (52 proyecciones seleccionadas por sensibilidad), 8-bit group 64 (cabeza de salida); escalas y normas en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 5,0 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente a Qwen3-8B-Base: un transformer decoder-only denso de unos 8,2 mil millones de parámetros. Xylolabs no entrena el modelo, sino que realiza una cuantización post-entrenamiento sobre los pesos originales (referencia `Qwen/Qwen3-8B-Base@49e3418f`). La innovación técnica de esta release es el esquema de asignación de precisión: se aplica cuantización afín de precisión mixta, con 4 bits en la mayoría de embeddings y proyecciones, 6 bits en 52 proyecciones seleccionadas por su sensibilidad y 8 bits en la cabeza de salida. El proceso se optimiza con un método OBS (Optimal Brain Surgeon) de Hessiano completo en dos pasadas, seguido de un reajuste de escalas y sesgos.

No se dispone de información sobre el dataset de entrenamiento del modelo base en la documentación proporcionada (número de tokens, composición, uso de RLHF/DPO, etc.). Al ser una variante "Base", se asume que no ha pasado por alineación por preferencias, aunque este extremo no se confirma en la información disponible. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de texto autoregresiva y autocompletado, propia de un modelo base sin ajuste por instrucciones.
- Razonamiento y conocimiento general heredados de Qwen3-8B-Base (sin datos de benchmarks en esta ficha).
- Generación de código y matemáticas como capacidad potencial del modelo base, no verificada en la documentación.
- Soporte de tool calling / function calling: no disponible (el modelo base no incluye plantilla de herramientas).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; requeriría fine-tuning.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Fine-tuning supervisado en Apple Silicon: al ser un modelo base cuantizado en MLX, sirve como punto de partida para adaptar el modelo a dominios concretos (legal, médico, técnico) en equipos Mac con memoria unificada, reduciendo el coste de almacenamiento a 5,0 GB.
- Generación de texto autocompletada en local: útil para prototipos de escritura asistida, resumen o parafraseo en entornos de desarrollo sobre macOS, donde MLX ofrece inferencia nativa sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de KL y top-1 frente a BF16, lo que permite medir el impacto de la cuantización en pipelines de investigación sobre compresión de modelos.
- Despliegue de bajo consumo en estaciones de trabajo Mac: con 5,0 GB de pesos, cabe en equipos con 16 GB de memoria unificada, habilitando asistentes de texto offline sin conexión.
- Base para destilación o experimentos de investigación: al mantener una fidelidad del 92,37% top-1 en WikiText-2, es adecuado para estudios que necesiten un modelo de 8B ligero sin reentrenar desde cero.
- Generación de código en entornos de desarrollo locales: aunque no se documenta un rendimiento específico, el modelo base Qwen3 tiene capacidad de código; se usaría como autocompletado en editores sobre macOS con MLX.
- Prototipado de chatbots conversacionales: el pipeline declarado es text-generation con tag "conversational", aunque al ser base requerirá una plantilla de chat o fine-tuning para un uso conversacional real.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de fidelidad de la cuantización frente al modelo BF16, no benchmarks de tareas.

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---:|---:|
| Tamano | 8,70 GB | 5,00 GB |
| WikiText-2 KL | 0,002972 | 0,024076 |
| WikiText-2 top-1 | 95,69% | 92,37% |
| Held-out KL | 0,001163 | 0,015168 |
| Held-out top-1 | 97,73% | 94,29% |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 5,0 GB de pesos en 4 bits; con overhead de MLX y contexto, se recomienda un mínimo de 8 GB de memoria unificada, siendo 16 GB el escenario cómodo.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada; no está pensado para GPU NVIDIA/AMD convencionales.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 16 GB o más de memoria unificada; en 8 GB puede ser ajustado según la longitud de contexto.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), integrable en scripts Python con la librería MLX; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI al estar en formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-MLX-4bit | 8,19 B | no disponible | 4/6/8-bit mixta | Apache-2.0 | MLX safetensors |
| Xylolabs/Qwen3-8B-Base-MLX-8bit | 8,19 B | no disponible | 8-bit | Apache-2.0 | MLX safetensors |
| Qwen/Qwen3-8B-Base (BF16) | 8,19 B | no disponible | BF16 | Apache-2.0 | safetensors |

La comparativa se limita a las variantes del mismo modelo base documentadas en la información disponible; no se dispone de datos de rendimiento de alternativas de otros autores para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Al ser un modelo "Base", no está alineado por instrucciones ni por preferencias humanas; puede producir texto incoherente o inapropiado sin fine-tuning previo.
- La cuantización introduce degradación medible: la KL frente a BF16 es de 0,024076 en WikiText-2 y el acuerdo top-1 cae al 92,37%, por lo que no es equivalente al modelo original en tareas sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el autor indica que los cambios están listados en `NOTICE`; conviene revisarlo antes de redistribuir.
- Dependencia del ecosistema MLX: no es portable a stacks CUDA ni a servidores de inferencia estándar (vLLM, TGI), lo que limita su uso en producción fuera de Apple Silicon.
- Repositorio con muy pocas descargas (33) y sin likes, lo que reduce la validación comunitaria frente a otras cuantizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Librería MLX: https://github.com/ml-explore/mlx
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit/blob/main/accuracy-by-size.csv
