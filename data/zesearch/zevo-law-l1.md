# Zesearch/Zevo-Law-L1

## Resumen

Zevo-Law-L1 es un adaptador LoRA de tipo PEFT desarrollado por Zesearch sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. Está especializado en tareas de derecho (law) y se ha generado mediante un proceso que el autor denomina "evolución autónoma de modelos" en nivel de autonomía L1, en el que el sistema Zevo selecciona los detalles de ejecución mientras el usuario especifica el conjunto de datos, el método y el modelo base. El resultado es un adaptador de aproximadamente 0,4 GB que se carga sobre los pesos originales de Llama 3.1 8B Instruct.

El modelo resuelve el problema de adaptar un LLM generalista a razonamiento jurídico y respuesta a preguntas legales de opción múltiple, con un formato de respuesta estructurado en IRAC (Issue, Rule, Application, Conclusion). Es relevante porque ilustra una metodología de generación automática de adaptadores especializados y porque publica resultados de validación y test sobre benchmarks jurídicos como CaseHOLD, MMLU-Law y MMLU-Pro-Law.

Se trata de un adaptador, no de un modelo completo: requiere descargar y cargar los pesos de Llama 3.1 8B Instruct (licencia Llama 3.1) y aplicar el adaptador encima. La arquitectura subyacente es la de Llama 3.1 8B Instruct (transformer decoder-only denso de 8.000 millones de parámetros), con una ventana de contexto de 128.000 tokens heredada del modelo base. El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter sobre transformer decoder-only denso (Llama 3.1 8B Instruct) |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA de tamano no especificado (repo de 0,4 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar de Llama 3.1) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 (sujeta a los terminos del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere pesos base de Llama 3.1 8B Instruct |
| Libreria | peft |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct (revision 0e9e39f249a16976918f6564b8830bc894c89659) |
| Iteracion seleccionada | 3 |
| Metodo de entrenamiento | SFT |
| Run ID | 95bff91d-5d65-4b04-8e60-fa79bae5c5fc |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.1 8B Instruct, un transformer decoder-only denso de 8.000 millones de parámetros con atención por grupos (GQA) y ventana de contexto de 128.000 tokens. El adaptador es de tipo LoRA (Low-Rank Adaptation) y se distribuye en formato PEFT, por lo que no contiene una copia de los pesos base: es necesario cargar el modelo base exacto indicado (revision `0e9e39f249a16976918f6564b8830bc894c89659`) y aplicar el adaptador encima.

El entrenamiento se realizó mediante SFT (supervised fine-tuning) dentro de un proceso de "evolución autónoma" gestionado por Zevo en nivel de autonomía L1. El checkpoint liberado es el seleccionado por validación de la iteración 3, que no tiene por qué ser la última iteración entrenada. Los resultados de test se evaluaron de forma independiente y no se usaron para la selección del checkpoint. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se detalla la configuración del adaptador (rango, alpha, módulos objetivo).

## Capacidades

- Generación de texto y razonamiento jurídico en inglés, con formato estructurado IRAC (Issue, Rule, Application, Conclusion).
- Respuesta a preguntas legales de opción múltiple con formato de salida controlado ("Final Answer: <letter>").
- Razonamiento multi-paso dentro de una misma respuesta (análisis jurídico encadenado).
- Comprensión de casos judiciales y aplicación de doctrina (evaluado vía CaseHOLD).
- Conocimiento jurídico general y avanzado (evaluado vía MMLU-Law y MMLU-Pro-Law).
- Capacidades conversacionales heredadas del modelo base Llama 3.1 8B Instruct (chat template incluido en el repositorio).
- Soporte de tool calling y function calling: no confirmado explícitamente para este adaptador; heredable del base pero no garantizado tras el fine-tuning.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking explícito: no disponible; el razonamiento se induce vía prompt de sistema (IRAC), no mediante etiquetas think nativas.

## Casos de uso

- Asistencia en exámenes y formación jurídica: el modelo responde preguntas de opción múltiple de derecho con razonamiento IRAC, útil para generar material de práctica o para evaluar la comprensión de doctrina por parte de estudiantes.
- Clasificación y etiquetado de casos judiciales: dado su rendimiento en CaseHOLD (60,24 % en test), puede emplearse para tareas de holding identification en pipelines de análisis de jurisprudencia.
- Pre-análisis de consultas legales: como primer filtro para estructurar una consulta en Issue/Rule/Application/Conclusion antes de la revisión por un profesional humano.
- Generación de borradores de razonamiento jurídico: apoyo a la redacción de memorandos internos con estructura IRAC, siempre con revisión humana posterior.
- Evaluación comparativa de adaptadores: sirve como referencia en experimentos sobre evolución autónoma de modelos y fine-tuning especializado en dominios verticales.
- Investigación en NLP jurídico: base para estudiar la eficacia de SFT sobre Llama 3.1 8B en benchmarks como MMLU-Law y MMLU-Pro-Law.
- Prototipado de asistentes legales en inglés: al ser un adaptador ligero (0,4 GB) sobre un base de 8B, permite iterar rápidamente en entornos de investigación con una sola GPU.

## Benchmarks y rendimiento

| Benchmark | Validacion (%) | Test (%) |
|---|---:|---:|
| CaseHOLD | 60,96 | 60,24 |
| MMLU-Law | 56,47 | 60,74 |
| MMLU-Pro-Law | 34,97 | 36,24 |
| Promedio del suite | 50,80 | 52,41 |

| Comparativa de referencia | Score (%) |
|---|---:|
| Initial baseline Test (paper comparison) | 51,27 |
| Human Ref. Test (paper comparison) | 48,63 |

Nota: los promedios de validación y test usan conjuntos de evaluación distintos y no son intercambiables. La comparación con baseline y Human Ref. sigue las tablas del paper de referencia; "Human Ref." designa un checkpoint de referencia entrenado por humanos, no la precisión humana, y las comparaciones pueden involucrar modelos base distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa aproximadamente 0,4 GB; los pesos base de Llama 3.1 8B Instruct requieren alrededor de 16 GB en FP16/BF16, unos 8 GB en cuantización de 8 bits y unos 5-6 GB en 4 bits.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de producción con contexto largo; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado; RTX 3090 (24 GB) también viable.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB, justo en cuantización) y GPUs con 8 GB o más si se cuantiza el base a 4 bits.
- Opciones de despliegue: transformers + peft (flujo indicado en la model card), vLLM (requiere fusionar el adaptador o usar soporte LoRA), llama.cpp/Ollama (previo merge del adaptador en los pesos base y conversión a GGUF), TGI con soporte de adaptadores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Law-L1 | 8B (base) + LoRA | 128k | Adaptador jurídico SFT | llama3.1 | Hugging Face (adaptador) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Generalista instruct | llama3.1 | Hugging Face |
| Modelos jurídicos especializados de 7-8B (p. ej. adaptadores legales sobre Llama/Mistral) | 7-8B | variable | SFT jurídico | variable | Hugging Face |

No se dispone en la información proporcionada de resultados de benchmarks de modelos comparables directos para establecer una comparación cuantitativa fiable; los únicos datos comparativos son el baseline inicial (51,27 %) y el Human Ref. (48,63 %) del paper de referencia.

## Limitaciones y advertencias

- El modelo es un adaptador, no un modelo autónomo: requiere descargar y aceptar los términos de Llama 3.1 8B Instruct en Hugging Face.
- Solo soporta inglés según la model card; no se garantiza calidad en castellano u otros idiomas.
- Riesgo de alucinación jurídica: la model card advierte explícitamente que las salidas pueden ser incorrectas o sesgadas y que el modelo no sustituye el juicio legal profesional.
- Los scores describen únicamente el suite de evaluación reportado y no establecen fiabilidad en entradas arbitrarias.
- El checkpoint liberado es el seleccionado por validación de la iteración 3, no necesariamente el último entrenado; puede no ser óptimo para todos los usos.
- Licencia llama3.1: uso comercial sujeto a los términos del modelo base de Meta; es necesario revisar las restricciones de la licencia Llama 3.1.
- Proyecto con muy poca tracción (20 descargas, 0 likes) y creado recientemente; no hay evidencia de uso en producción.
- No se especifican sesgos conocidos, composición del dataset de entrenamiento ni configuración del adaptador (rango, alpha, módulos), lo que dificulta la reproducibilidad.
- El formato de salida está fuertemente condicionado por el prompt de sistema (IRAC + "Final Answer: <letter>"); fuera de ese esquema el comportamiento puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Law-L1
- Run público: https://console.zevoai.dev/runs/95bff91d-5d65-4b04-8e60-fa79bae5c5fc?from=public
- Colección Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Colección Law: https://huggingface.co/collections/Zesearch/zevo-law-6b14a9ed55c6efc2c72165ff
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper de referencia: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
