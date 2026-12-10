# ssc-dsai/gc-llm-apertus-70b-instruct-2509

## Resumen

gc-llm-apertus-70b-instruct-2509 es un ajuste fino del modelo suizo `swiss-ai/Apertus-70B-Instruct-2509` realizado por Shared Services Canada — Data Science and Artificial Intelligence (SSC-DSAI). Se trata de un modelo de lenguaje causal decoder-only de aproximadamente 70.600 millones de parámetros, adaptado al dominio del Gobierno de Canadá mediante LoRA (rank 24) fusionado en los pesos base y entrenado sobre datos sintéticos de preguntas y respuestas derivados del Archivo Web del Gobierno de Canadá, mezclados con datos de instrucción abiertos para preservar capacidades generales.

El modelo es bilingüe inglés-francés, con un vocabulario de 131.072 tokens y una arquitectura que soporta hasta 65.536 posiciones (RoPE scaling estilo Llama-3, factor 8.0, base 8192, `rope_theta` 12.000.000). Sin embargo, el ajuste fino se entrenó exclusivamente con secuencias de 2048 tokens, por lo que el comportamiento en contexto largo es heredado del modelo base y no fue verificado en este entrenamiento.

Su relevancia radica en dos factores: es un ejemplo de adaptación de dominio de un modelo de pesos abiertos para el sector público canadiense, entrenado íntegramente en infraestructura gubernamental (nodos A100-40GB en el clúster HPC Science de SSC en Montreal y un nodo H100 80GB en Ottawa), sin uso de GPUs comerciales en la nube; y está publicado bajo licencia Apache 2.0, lo que facilita su reutilización e investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (`ApertusForCausalLM`) |
| Parametros totales | 70.599.864.480 (~70,6 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 posiciones en arquitectura; entrenado con 2048 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en bfloat16) |
| Idiomas soportados | Inglés y francés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Capas / hidden / intermediate | 80 / 8192 / 43008 |
| Atencion | 64 cabezas de query, 8 cabezas key-value (GQA), QK-norm |
| Funcion de activacion | xIELU |
| Vocabulario | 131.072 tokens |
| Precision | bfloat16 (~140 GB) |
| Tamano del repo | 706 GB |
| Metodo de adaptacion | LoRA rank 24, fusionado en los pesos base |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Apertus de 70B: transformer decoder-only con 80 capas, dimensión oculta de 8192, dimensión intermedia de 43008, atención con 64 cabezas de query y 8 cabezas key-value (GQA), normalización QK y activación xIELU. Incorpora RoPE scaling estilo Llama-3 con factor 8.0 sobre una base de contexto de 8192 y `rope_theta` de 12.000.000, lo que habilita hasta 65.536 posiciones.

El ajuste fino se realizó con LoRA de rank 24 posteriormente fusionado en los pesos. Los datos de entrenamiento combinan preguntas y respuestas sintéticas derivadas del Archivo Web del Gobierno de Canadá (`ssc-dsai/gc-web-en` y `ssc-dsai/gc-web-fr`) con mezclas de instrucción abiertas: `allenai/tulu-3-sft-mixture`, `CohereForAI/aya_dataset`, `AI-MO/NuminaMath-TIR` y `theblackcat102/evol-codealpaca-v1`. El entrenamiento se ejecutó de extremo a extremo en infraestructura del sector público canadiense (A100-40GB en Montreal, H100 80GB en Ottawa), sin que los datos salieran del departamento. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta de la mezcla ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional e instruccional en inglés y francés.
- Respuesta a preguntas y resumen fundamentados en contenido web público del Gobierno de Canadá.
- Generación como componente de sistemas RAG cuando el pasaje recuperado se proporciona en el prompt.
- Asistencia a la redacción de textos del sector público en cualquiera de las dos lenguas oficiales.
- Capacidades generales heredadas del modelo base, reforzadas con datos de instrucción abiertos (Tulu-3, Aya, NuminaMath, evol-codealpaca), incluyendo matemáticas y código.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente y orientación ciudadana: el modelo puede gestionar conversaciones multi-turno bilingües sobre servicios públicos, siempre que las respuestas se verifiquen contra canada.ca y no se presenten como declaraciones oficiales.
- Generador en sistemas RAG sobre documentos del Gobierno de Canadá: se le suministra el pasaje recuperado en el prompt y produce respuestas fundamentadas en inglés o francés, aprovechando su adaptación al dominio.
- Asistencia a la redacción administrativa: borradores de comunicaciones, resúmenes y notas en las dos lenguas oficiales, con revisión humana posterior.
- Resumen de contenido web gubernamental: condensación de páginas y documentos públicos del Archivo Web del GC para su revisión por analistas.
- Investigación sobre adaptación de dominio: sirve como referencia de cómo un ajuste LoRA sobre datos sintéticos de un dominio institucional afecta a un modelo base de 70B, y como línea base bilingüe para nuevos ajustes.
- Clasificación y extracción de información en flujos internos de análisis documental: con el contexto adecuado, puede estructurar información de textos públicos canadienses para tareas de triaje, sin tomar decisiones automatizadas sobre personas.
- Evaluación comparativa de modelos abiertos en entornos de computación pública: al haberse entrenado en infraestructura gubernamental, es un caso de referencia para equipos que necesitan reproducir flujos sin nube comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 140 GB solo para pesos, más overhead de activaciones y KV cache; requiere múltiples GPUs.
- En cuantización de 8 bits: en torno a 70-75 GB de pesos, viable en un nodo con 1× H100 80GB o 2× A100 40GB.
- En cuantización de 4 bits: en torno a 35-40 GB de pesos, viable en 1× A100 40GB o 1× RTX 6000 Ada 48GB; en GPUs de consumo de 24 GB no cabe sin offloading agresivo a CPU.
- GPUs recomendadas: H100 80GB, A100 80GB o A100 40GB en configuraciones multi-GPU; el propio autor entrenó en A100-40GB y H100-80GB.
- Cabe en GPU de consumo: no de forma nativa; solo con cuantización de 4 bits y offloading parcial, con latencia elevada.
- Opciones de despliegue: transformers (formato nativo), vLLM, TGI y llama.cpp/Ollama previa conversión a GGUF (no se proporcionan artefactos GGUF en el repositorio).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| gc-llm-apertus-70b-instruct-2509 | ~70,6 B | 65.536 en arquitectura; entrenado a 2048 | EN, FR | Apache 2.0 | Ajuste LoRA de dominio GC sobre Apertus-70B |
| swiss-ai/Apertus-70B-Instruct-2509 | ~70 B | 65.536 | Multilingüe (no detallado) | Apache 2.0 (con política de uso) | Modelo base; capacidades generales superiores en dominio abierto |
| Modelos instruct de ~70B de pesos abiertos (p. ej., familia Llama-3.1-70B-Instruct) | ~70 B | 128.000 | Multilingüe | Licencia comunitaria propia | Mayor ecosistema y benchmarks públicos; licencia menos permisiva |
| Modelos bilingües EN/FR de menor tamaño (7-13B) | 7-13 B | Variable | EN, FR | Variable | Menores requisitos de hardware; menor capacidad de razonamiento y conocimiento |

La comparación cuantitativa de rendimiento no está disponible: no se han publicado benchmarks del ajuste GC ni del modelo base en la información proporcionada.

## Limitaciones y advertencias

- No debe usarse como fuente autoritativa sobre políticas, programas, prestaciones, elegibilidad, plazos u obligaciones legales del Gobierno de Canadá; la salida no es un registro oficial y debe verificarse en canada.ca.
- Prohibido su uso en toma de decisiones automatizadas que afecten a personas (adjudicación de prestaciones, inmigración, aplicación de la ley, contratación).
- No apto para asesoramiento legal, médico, financiero ni migratorio.
- No debe emplearse con información clasificada, protegida o personal: se desarrolló únicamente con datos públicos no clasificados y carece de acreditación de tratamiento de datos.
- El ajuste fino se entrenó con secuencias de 2048 tokens; el comportamiento en contexto largo es heredado del modelo base y no fue verificado, por lo que puede degradarse más allá de esa longitud.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en datos sintéticos de preguntas y respuestas generados a partir de un archivo web.
- Sesgos potenciales derivados de los datos del Archivo Web del GC y de las mezclas de instrucción abiertas; no se documentan evaluaciones de sesgo en la información disponible.
- Cobertura lingüística limitada a inglés y francés; el rendimiento en otras lenguas no está garantizado.
- La licencia Apache 2.0 se aplica junto con la política de uso del modelo Apertus, que fluye a este derivado y puede restringir ciertos usos.
- El repositorio ocupa 706 GB y los pesos están en bfloat16, lo que exige infraestructura multi-GPU para su despliegue sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssc-dsai/gc-llm-apertus-70b-instruct-2509
- Modelo base: https://huggingface.co/swiss-ai/Apertus-70B-Instruct-2509
- Política de uso de Apertus: https://huggingface.co/swiss-ai/Apertus-70B-Instruct-2509/blob/main/USAGE_POLICY.md
- Paper de referencia (arXiv:2509.14233): https://arxiv.org/abs/2509.14233
- Dataset gc-web-en: https://huggingface.co/datasets/ssc-dsai/gc-web-en
- Dataset gc-web-fr: https://huggingface.co/datasets/ssc-dsai/gc-web-fr
- Dataset tulu-3-sft-mixture: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Dataset aya_dataset: https://huggingface.co/datasets/CohereForAI/aya_dataset
- Dataset NuminaMath-TIR: https://huggingface.co/datasets/AI-MO/NuminaMath-TIR
- Dataset evol-codealpaca-v1: https://huggingface.co/datasets/theblackcat102/evol-codealpaca-v1
- Portal del Gobierno de Canadá: https://www.canada.ca
