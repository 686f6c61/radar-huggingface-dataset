# thiennhat/ALLIE-V2-2B-GGUF

## Resumen

ALLIE-V2-2B-GGUF es una colección de modelos cuantizados en formato GGUF derivada de un ajuste fino (fine-tuning) del modelo base openbmb/MiniCPM5-2B de OpenBMB. El autor, thiennhat, ha entrenado un adaptador sobre MiniCPM5-2B orientado a conversación multilingüe (inglés, coreano y vietnamita) y lo ha fusionado con el modelo base en la revisión `42433e90dad95123ab87729fd7011e7110629556` para después exportar todas las variantes cuantizadas mediante llama.cpp.

El ajuste se realizó con 30.000 conversaciones (10.000 en inglés, 10.000 en coreano y 10.000 en vietnamita), incluyendo 1.000 ejemplos vietnamitas reproducidos de una ejecución anterior. El modelo tiene 2.516.756.480 parámetros y se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial y su integración en pipelines de inferencia local.

Su relevancia radica en que ofrece una alternativa ligera y cuantizada (desde 2 bits hasta 16 bits en coma flotante) para tareas de conversación en tres idiomas, con un enfoque específico en casos de uso tipo bandeja de entrada o clasificación de intenciones en vietnamita, donde el adaptador original reportó un 95% de salida válida según esquema y un 70,8% de coincidencia de intención sobre un holdout de 120 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de openbmb/MiniCPM5-2B) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | inglés (en), coreano (ko), vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (exportado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-2B, un transformer de aproximadamente 2.500 millones de parámetros. Sobre él se entrenó un adaptador que posteriormente se fusionó con los pesos base en la revisión `42433e90dad95123ab87729fd7011e7110629556` de MiniCPM5-2B. No se dispone de información sobre la arquitectura interna detallada (número de capas, dimensión de atención, tipo de atención) ni sobre el número total de tokens de entrenamiento.

El conjunto de entrenamiento del adaptador consta de 30.000 conversaciones repartidas equitativamente entre inglés, coreano y vietnamita (10.000 cada uno), con 1.000 ejemplos vietnamitas reproducidos de una ejecución previa. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación. Tras la fusión, todas las variantes cuantizadas se exportaron a GGUF mediante llama.cpp, cubriendo desde Q2_K (clase de 2 bits) hasta F16 (coma flotante de 16 bits).

## Capacidades

- Generación de texto conversacional multilingüe en inglés, coreano y vietnamita.
- Clasificación de intenciones y generación de salidas estructuradas según esquema (el adaptador original reportó 95% de salida válida según esquema y 70,8% de coincidencia de intención en un holdout vietnamita de 120 ejemplos).
- Conversaciones multi-turno (etiqueta "conversational" en la model card).
- Compatible con endpoints de inferencia (etiqueta "endpoints_compatible").
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.

## Casos de uso

- Clasificación y enrutado de correo o mensajes entrantes en vietnamita: el adaptador fue evaluado específicamente sobre un holdout de bandeja de entrada en vietnamita, con un 70,8% de coincidencia de intención, lo que lo hace adecuado para triaje automático de mensajes donde se prioriza el idioma vietnamita.
- Generación de respuestas estructuradas según esquema: con un 95% de salida válida según esquema en la evaluación del adaptador, puede usarse para extraer campos concretos (intención, entidades, categorías) en flujos de automatización.
- Atención al cliente multilingüe en inglés, coreano y vietnamita: el modelo cubre los tres idiomas del entrenamiento y puede gestionar conversaciones multi-turno en entornos de soporte con volumen moderado.
- Despliegue en local con recursos limitados: al distribuirse en GGUF desde Q2_K hasta F16, puede ejecutarse con llama.cpp en equipos de consumo, lo que resulta útil para prototipos o entornos sin GPU dedicada.
- Asistentes conversacionales embebidos en aplicaciones de escritorio o móviles: el tamaño de 2,5B parámetros y las variantes de 4 bits (Q4_K_M) permiten integrar el modelo en aplicaciones con presupuesto de memoria reducido.
- Evaluación y experimentación académica: al estar bajo Apache-2.0 y derivar de un modelo base abierto, sirve como punto de partida para investigaciones sobre ajuste fino multilingüe y cuantización.

## Benchmarks y rendimiento

Los únicos datos de rendimiento proporcionados corresponden al adaptador original antes de la cuantización GGUF, evaluado sobre un holdout vietnamita de 120 ejemplos:

| Metrica | Valor |
|---|---|
| Salida valida segun esquema | 95% |
| Coincidencia de intencion | 70,8% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los valores anteriores describen el adaptador antes de la cuantización y no necesariamente reflejan el rendimiento de las variantes GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa basada en el tamaño de 2,5B parámetros, las variantes Q4_K_M ocuparían del orden de 1,5-2 GB, Q8_0 en torno a 2,5-3 GB y F16 alrededor de 5 GB; estos cálculos son estimaciones y no aparecen en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, aunque el formato GGUF y el tamaño del modelo sugieren que las variantes de 4 bits podrían ejecutarse en GPU de consumo; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (utilizado para la exportación GGUF); la etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia, pero no se detallan servidores concretos como vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ALLIE-V2-2B-GGUF | 2.516.756.480 | no disponible | en, ko, vi | Apache-2.0 | GGUF |
| openbmb/MiniCPM5-2B (modelo base) | no disponible en la información | no disponible | no disponible | no disponible en la información | no disponible |
| Alternativas de ~2-3B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (mismo tamaño o misma tarea). El único punto de comparación documentado es el modelo base openbmb/MiniCPM5-2B, del que no se detallan parámetros, contexto ni licencia en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; el modelo está orientado a conversación y clasificación, por lo que conviene validar sus salidas en producción.
- Limitaciones de idioma: solo se declara soporte para inglés, coreano y vietnamita; no se garantiza rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribución y las condiciones del modelo base openbmb/MiniCPM5-2B.
- Caveat de cuantización: las métricas reportadas (95% de salida válida según esquema y 70,8% de coincidencia de intención) corresponden al adaptador antes de la cuantización GGUF; el rendimiento de las variantes cuantizadas puede degradarse, especialmente en Q2_K y Q3_K_M.
- Longitud de contexto no documentada: no se especifica la ventana de contexto, lo que dificulta planificar casos de uso con conversaciones largas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación independiente.
- Fecha de creación del repositorio: 2026-12-17, según los metadatos del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/thiennhat/ALLIE-V2-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio llama.cpp (herramienta de exportación GGUF): https://github.com/ggerganov/llama.cpp
