# Xylolabs/MiniCPM5-1B-NVFP4

## Resumen

MiniCPM5-1B-NVFP4 es una cuantización de precisión FP4 (formato NVFP4 de NVIDIA) del modelo openbmb/MiniCPM5-1B, publicada por Xylolabs. Se trata de una conversión de pesos orientada a inferencia eficiente en memoria sobre hardware NVIDIA, no de un modelo entrenado desde cero: el checkpoint base es MiniCPM5-1B, un transformer denso de aproximadamente 1.080 millones de parámetros (1,08 B) según los pesos safetensors del repositorio.

El problema que resuelve es el despliegue de un modelo de lenguaje pequeño en GPUs con memoria limitada o en escenarios donde el ancho de banda de memoria es el cuello de botella. Al almacenar los pesos en FP4 (4 bits), el repositorio ocupa 1,2 GB, frente a los aproximadamente 2,2 GB que ocuparía el mismo modelo en BF16, lo que facilita su carga y ejecución en GPUs de consumo y en nodos Hopper o Blackwell.

La relevancia actual reside en la combinación de dos factores: por un lado, la familia MiniCPM5 de OpenBMB es conocida por ofrecer modelos compactos con buen rendimiento en relación a su tamaño; por otro, el formato NVFP4 es el que NVIDIA está impulsando para aceleración nativa en sus arquitecturas más recientes. Xylolabs documenta el proceso de cuantización (Full-Hessian Block-OBS e intra-block GPTQ con grupos de 16 pesos) y publica métricas de divergencia respecto a BF16, lo que permite evaluar el coste de precisión de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de openbmb/MiniCPM5-1B; detalles completos de la arquitectura del modelo base no disponibles en la informacion proporcionada) |
| Parametros totales | 1.080.632.832 (1,08 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 1024`) |
| Tipos de cuantizacion | NVFP4 (4 bits) con escalas globales FP4 compartidas entre proyecciones fusionadas; variantes W4A16 (pesos FP4, activaciones BF16) y W4A4 (pesos y activaciones FP4) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM con `--quantization modelopt_fp4`) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del checkpoint openbmb/MiniCPM5-1B en la revisión `ac83f813ba7d`. La arquitectura subyacente es la del modelo base MiniCPM5-1B, un transformer denso de 1,08 B de parámetros; la información proporcionada no detalla el número de capas, dimensión oculta, mecanismo de atención ni el dataset de entrenamiento original, por lo que esos datos deben consultarse en la model card upstream.

La innovación técnica está en el procedimiento de cuantización: Xylolabs emplea Full-Hessian Block-OBS combinado con GPTQ intra-bloque con grupos de 16 pesos, y hace que las proyecciones que vLLM fusiona compartan sus escalas globales FP4. El resultado son dos configuraciones: W4A16 (pesos en FP4, activaciones en BF16, ejecutable en Hopper mediante el kernel `HummingNvFp4LinearKernel` con GEMM weight-only FP4) y W4A4 (pesos y activaciones en FP4, que requiere aceleración nativa en Blackwell). No se documenta entrenamiento adicional, RLHF ni DPO: es exclusivamente una conversión de precisión.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es `text-generation` y el modelo incluye la etiqueta `conversational`.
- Razonamiento y generación de texto general: heredado del modelo base MiniCPM5-1B (capacidades específicas del base no detalladas en la información proporcionada).
- Compatibilidad con text-generation-inference y endpoints compatibles (`endpoints_compatible`).
- Inferencia cuantizada en FP4 con dos modos: weight-only (W4A16) y weight+activation (W4A4).
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling, agentes, visión o audio: no disponible en la información proporcionada para este checkpoint.

## Casos de uso

- Despliegue en GPUs de consumo con memoria ajustada: con 1,2 GB de pesos, el modelo cabe holgadamente en tarjetas de 8 GB o menos, dejando margen para KV cache y contexto, lo que permite ejecutar un LLM conversacional en estaciones de trabajo modestas.
- Servicio de generación de texto de baja latencia: al reducir el tamaño de pesos a 4 bits, se disminuye la presión sobre el ancho de banda de memoria, lo que se traduce en mayor throughput por GPU en despliegues vLLM con muchas peticiones concurrentes.
- Prototipado rápido de asistentes conversacionales: la licencia Apache 2.0 y el formato transformers estándar permiten integrarlo en pipelines de experimentación sin fricción legal ni de tooling.
- Evaluación de cuantización FP4 en producción: sirve como banco de pruebas para medir la degradación real (KL, top-1) al pasar de BF16 a NVFP4 antes de aplicar la técnica a modelos mayores.
- Inferencia en nodos Hopper con vLLM: el kernel `HummingNvFp4LinearKernel` permite ejecutar el checkpoint en A100/H100 con activaciones BF16, útil en clústeres ya existentes que no disponen de Blackwell.
- Aceleración nativa en Blackwell: la variante W4A4 aprovecha la aceleración FP4 de las GPU Blackwell para maximizar throughput en cargas de generación de texto de alto volumen.
- Componente de pipelines de agents o RAG ligeros: como generador de respuestas en sistemas donde el modelo grande se reserva para tareas complejas y este modelo cubre el tráfico de baja complejidad.

## Benchmarks y rendimiento

Los datos publicados por el autor miden la fidelidad respecto a BF16 (KL y top-1), no benchmarks de tarea estándar como MMLU o HumanEval, que no están disponibles en la información proporcionada.

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL medio | Respuestas greedy correctas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NVFP4-W4A16 | 1,185 GB | 0,049090 | 87,37 % | 0,056729 | 88,88 % | 0,049635 | 87,65 % | 0,051818 | 20/33 + 4/7 |
| NVFP4-W4A4 | 1,185 GB | 0,178348 | 76,44 % | 0,187053 | 79,51 % | 0,172801 | 77,13 % | 0,179400 | 19/33 + 4/7 |

El auto-KL en BF16 sobre GPU completa es 0,000000 en los tres conjuntos (wiki, chat, held-out), como referencia de partida. En pruebas de generación con vLLM 0.34.0 sobre Hopper, el modelo produjo texto coherente en dos prompts greedy, con 8 y 9 tokens coincidentes antes de divergir de BF16 respectivamente. La variante W4A16 conserva claramente mejor la distribución del modelo base que W4A4.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB solo para pesos; con KV cache y overhead de runtime, un presupuesto de 2-4 GB es realista para contextos moderados.
- GPU recomendadas: NVIDIA Hopper (H100, H200) para la variante W4A16 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleración nativa W4A4.
- GPU de consumo: sí cabe en tarjetas de 8 GB o más (RTX 3060/4060 y superiores); la aceleración FP4 nativa depende de la generación de la GPU.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4` (opción documentada); transformers como librería declarada. Compatibilidad con llama.cpp, Ollama o TGI no está confirmada en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo reporta coherencia cualitativa en dos prompts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-1B-NVFP4 | 1,08 B | No disponible | NVFP4 W4A16 / W4A4 | Apache 2.0 | Cuantizacion FP4 para Hopper/Blackwell |
| openbmb/MiniCPM5-1B (base) | 1,08 B | No disponible | BF16 original | Apache 2.0 | Referencia de precision completa |
| Alternativas de ~1 B (p. ej. Qwen2.5-1.5B, Llama-3.2-1B) | 1-1,5 B | 32K-128K (segun modelo) | Multiples (GGUF, AWQ, GPTQ) | Apache 2.0 / licencia Llama | Datos de benchmark de este checkpoint no disponibles para comparacion directa |

La comparación cuantitativa con otras alternativas no está disponible en la información proporcionada; los únicos datos verificables son las métricas de fidelidad frente a BF16 del propio autor.

## Limitaciones y advertencias

- La variante W4A4 presenta una degradación notable: KL medio de 0,179 frente a 0,052 de W4A16, y top-1 de 76-80 % frente a 87-89 %. Para tareas sensibles a la precisión, W4A16 es la opción recomendada.
- La aceleración nativa FP4 requiere GPU Blackwell; en Hopper solo funciona el modo weight-only con activaciones BF16.
- El contexto máximo no está documentado en la información proporcionada; el ejemplo de despliegue limita a 1024 tokens, lo que sugiere precaución con ventanas largas hasta confirmar el límite real del modelo base.
- Sesgos y riesgo de alucinación: no documentados específicamente para este checkpoint; hereda los del modelo base MiniCPM5-1B, que deben consultarse en su model card.
- Idiomas soportados no confirmados; no asumir cobertura multilingüe sin verificar el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los avisos incluidos que acreditan al modelo upstream y a Xylolabs.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 8 de diciembre de 2026; es un artefacto reciente y poco validado por la comunidad.
- Las pruebas de generación reportadas son solo dos prompts greedy; la evidencia de calidad en producción es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Revisión upstream fijada: https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- Model card upstream: https://huggingface.co/openbmb/MiniCPM5-1B/blob/ac83f813ba7da263c51a9f3ec37c2072597e54af/README.md
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks referenciado: BENCHMARKS.md dentro del repositorio del modelo
