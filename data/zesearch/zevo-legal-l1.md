# Zesearch/Zevo-Legal-L1

## Resumen

Zevo-Legal-L1 es un adaptador LoRA de tipo SFT (supervised fine-tuning) publicado por Zesearch sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. El adaptador está especializado en tareas jurídicas y se distribuye como release de un proceso de "evolución autónoma de modelos" a nivel L1, en el que el sistema Zevo selecciona la iteración y el método de entrenamiento dentro de un espacio definido por el usuario. El checkpoint publicado es la iteración 3, seleccionada por validación, no necesariamente la última entrenada.

El modelo no introduce una arquitectura nueva: hereda íntegramente la de Llama 3.1 8B Instruct (transformer decoder-only denso de 8.000 millones de parámetros, contexto de 128.000 tokens) y añade un conjunto de pesos LoRA entrenados para responder preguntas jurídicas de opción múltiple siguiendo el formato IRAC (Issue, Rule, Application, Conclusion). El repositorio ocupa 0,4 GB, lo que corresponde únicamente a los pesos del adaptador, no a una copia del modelo base.

Su relevancia es doble: por un lado, demuestra un flujo de entrenamiento automatizado con selección de checkpoint basada en validación y evaluación test independiente; por otro, ofrece un adaptador jurídico ligero y fácil de integrar sobre un base ampliamente desplegado. Los resultados publicados (media de test del 52,41 %) sitúan al modelo por encima de la referencia humana del paper de comparación (48,63 %) y de la línea base inicial (51,27 %), aunque con diferencias moderadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1 8B Instruct) + adaptador LoRA |
| Parametros totales | 8.000 millones (modelo base); tamaño del adaptador no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | No disponible en la model card; el base admite cuantizaciones estándar (GGUF, AWQ, GPTQ) vía herramientas externas |
| Idiomas soportados | Inglés (en) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.1 8B Instruct, un transformer decoder-only con atención por grupos (GQA), RoPE y ventana de contexto de 128.000 tokens. El adaptador en sí es un LoRA entrenado mediante SFT (supervised fine-tuning) en la iteración 3 de un proceso de evolución autónoma a nivel L1. La model card no detalla el número de tokens de entrenamiento, la composición del dataset jurídico ni si se aplicaron técnicas de RLHF o DPO adicionales; esa información queda fuera del release público, que excluye estado del optimizador y logs internos de ejecución.

La innovación destacable no está en la arquitectura sino en el protocolo: selección de checkpoint por validación (no por ser la última iteración), evaluación test independiente no usada para la selección, y trazabilidad mediante un run público con journal de experimentos. El adaptador fija la revisión exacta del base (`0e9e39f249a16976918f6564b8830bc894c89659`) para garantizar reproducibilidad. El prompt de sistema del ejemplo de carga fuerza un razonamiento IRAC conciso y una línea final `Final Answer: <letter>`, lo que sugiere que el entrenamiento se orientó a preguntas jurídicas de opción múltiple.

## Capacidades

- Generación de texto jurídico en inglés con razonamiento estructurado en formato IRAC (Issue, Rule, Application, Conclusion).
- Resolución de preguntas jurídicas de opción múltiple (formato CaseHOLD, MMLU-Law, MMLU-Pro-Law).
- Razonamiento multi-paso guiado por prompt de sistema, con conclusión explícita en formato `Final Answer: <letter>`.
- Conversación multi-turno heredada del base Llama 3.1 8B Instruct (chat template incluido en el repositorio).
- Soporte de tool calling y function calling: no documentado en la model card; el base Llama 3.1 8B Instruct lo soporta, pero el adaptador no lo declara explícitamente.
- Capacidades de agente autónomo: no documentadas para este adaptador.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`; no se declaran otros idiomas.
- Capacidades especiales (visión, audio, modo thinking explícito): no disponibles.

## Casos de uso

- Asistencia en formación jurídica: el adaptador responde preguntas de opción múltiple con razonamiento IRAC, útil para simulacros de exámenes tipo bar exam o para generar explicaciones didácticas de doctrina.
- Clasificación y etiquetado de holdings judiciales: el formato CaseHOLD encaja con tareas de identificación de la regla jurídica en textos de sentencias, aprovechando el contexto de 128.000 tokens para documentos largos.
- Pre-triaje de consultas legales: primera capa de respuesta estructurada en un pipeline de atención, derivando a revisión humana los casos que el modelo marque como dudosos.
- Generación de borradores de memorandos internos: el esquema IRAC produce borradores organizados que un jurista puede revisar y completar, reduciendo tiempo de redacción inicial.
- Evaluación comparativa de modelos jurídicos: al ser un adaptador ligero sobre un base estándar, sirve como referencia reproducible en experimentos de benchmarking legal.
- Investigación sobre evolución autónoma de modelos: el run público y la selección por validación permiten estudiar metodologías de entrenamiento automatizado con trazabilidad.
- Integración en asistentes de documentación legal: combinado con un sistema RAG sobre normativa, el adaptador puede redactar respuestas citando el marco aplicable dentro de su ventana de contexto.

## Benchmarks y rendimiento

Los resultados publicados en la model card son porcentajes sobre suites de validación y test independientes. La media de suite otorga el mismo peso a cada benchmark dentro del split.

| Benchmark | Validación (%) | Test (%) |
|---|---:|---:|
| CaseHOLD | 60,96 | 60,24 |
| MMLU-Law | 56,47 | 60,74 |
| MMLU-Pro-Law | 34,97 | 36,24 |
| Media de suite | 50,80 | 52,41 |

| Referencia comparativa | Test (%) |
|---|---:|
| Línea base inicial (comparación del paper) | 51,27 |
| Referencia humana del paper | 48,63 |
| Zevo-Legal-L1 (media test) | 52,41 |

La model card advierte que la comparación con baseline y referencia humana sigue las tablas del paper, que las baselines se promedian entre evaluaciones de referencia, que se excluye la baseline marcada de Medicine L2 y que las comparaciones pueden involucrar modelos base distintos. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia del base en fp16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica 18-24 GB para contexto moderado.
- VRAM con cuantización de 8 bits: en torno a 8-10 GB; con 4 bits (GGUF/AWQ/GPTQ): aproximadamente 5-6 GB, más KV cache.
- El adaptador LoRA añade un overhead mínimo (repo de 0,4 GB), por lo que no altera sustancialmente los requisitos del base.
- GPU recomendadas: A100 40/80 GB o H100 para contexto largo (128.000 tokens) y throughput alto; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con fp16 y contexto moderado, y en GPUs de 8-12 GB con cuantización 4 bits.
- Opciones de despliegue: transformers + peft (flujo oficial del repositorio), vLLM y TGI fusionando el adaptador en el base, llama.cpp/Ollama tras conversión a GGUF del modelo fusionado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Legal-L1 | 8B (base) + LoRA | 128.000 | Adaptador jurídico SFT sobre Llama 3.1 8B Instruct | llama3.1 | Hugging Face (adaptador) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128.000 | Modelo generalista instruct | llama3.1 | Hugging Face |
| Modelos jurídicos especializados de 7-8B (p. ej. variantes sobre Llama/Mistral) | 7-8B | Variable | Fine-tuning completo o adaptadores | Variable | Variable |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada; la model card solo ofrece las referencias internas del paper (baseline inicial y referencia humana) sin identificar los modelos empleados.

## Limitaciones y advertencias

- El modelo está entrenado y declarado únicamente para inglés; su uso en castellano u otros idiomas no está validado.
- No sustituye el juicio profesional jurídico; la propia model card lo indica explícitamente.
- Riesgo de alucinación: los scores de MMLU-Pro-Law (34,97 % en validación, 36,24 % en test) indican un rendimiento limitado en preguntas jurídicas complejas, lo que aumenta la probabilidad de errores en casos no triviales.
- Los resultados publicados describen la suite de evaluación reportada y no garantizan fiabilidad en entradas arbitrarias.
- Sesgos: no se documentan sesgos específicos, pero hereda los del base Llama 3.1 8B Instruct y los del corpus jurídico de entrenamiento (no detallado).
- Restricciones de licencia: sujeta a la Llama 3.1 Community License; el acceso al modelo base requiere aceptar los términos upstream en Hugging Face. Uso comercial permitido bajo condiciones de dicha licencia, con obligaciones de atribución ("Built with Llama").
- El repositorio contiene solo el adaptador; es imprescindible cargar la revisión exacta del base indicada para reproducir el comportamiento.
- El número de descargas (20) y likes (0) sugiere adopción muy temprana; no hay evidencia de validación independiente por terceros.
- El proceso de "evolución autónoma" no detalla la composición del dataset ni el volumen de tokens, lo que dificulta auditar el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Legal-L1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Run público del experimento: https://console.zevoai.dev/runs/95bff91d-5d65-4b04-8e60-fa79bae5c5fc?from=public
- Colección Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Colección Law: https://huggingface.co/collections/Zesearch/zevo-law-6b14a9ed55c6efc2c72165ff
