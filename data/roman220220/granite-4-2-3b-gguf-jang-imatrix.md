# roman220220/granite-4.2-3b-GGUF-jang-imatrix

## Resumen

Granite 4.2 3B en formato GGUF es una conversión cuantizada del modelo de texto ibm-granite/granite-4.2-3b de IBM, publicada por el usuario roman220220 bajo el método JANG con matriz de importancia (imatrix). El modelo original es un transformer pequeño de 3.660 millones de parámetros con 128.000 tokens de contexto, modo de razonamiento opcional y soporte de llamadas a herramientas, entrenado para doce idiomas.

La aportación de este repositorio no es el modelo base, sino la cuantización: conserva atención, embedding y matriz de salida en Q8_0 y rebaja únicamente las capas MLP, con una matriz de importancia calculada sobre texto, código Python y prompts multilingües. El resultado son ficheros de entre 2,21 GB y 3,89 GB que permiten ejecutar el modelo en GPU de consumo con llama.cpp, manteniendo un aumento de perplejidad de entre el 0,3 % y el 3,8 % según el fichero y el dominio evaluado.

Es relevante ahora porque Granite 4.2 3B combina contexto muy largo (128K), razonamiento opcional y capacidades de agente en un tamaño que cabe en tarjetas de 4-8 GB, y esta conversión ofrece variantes documentadas con métricas de degradación explícitas, lo que facilita elegir el equilibrio entre memoria y calidad en despliegues locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Granite 4.2 3B); el repositorio contiene pesos cuantizados a GGUF |
| Parametros totales | 3.659.737.600 (según metadatos del Hub para los pesos completos) |
| Parametros activos | No aplica: el modelo no es MoE |
| Longitud de contexto | 128.000 tokens en el modelo base |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-jang, Q5_K-jang, Q4_K-jang y Q4_K-small (con matriz de importancia incluida) |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (12 idiomas declarados en el modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el repositorio incluye además imatrix-granite-4.2-3b.gguf |

## Arquitectura y entrenamiento

El modelo base es un transformer de 3B parámetros con atención estándar, embedding y matriz de salida; el autor declara que soporta razonamiento opcional (etiquetas think) y llamadas a herramientas, con 128K tokens de contexto y 12 idiomas evaluados por IBM. No se proporcionan en la información disponible detalles del número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO del modelo original.

La innovación de esta conversión reside en el esquema de cuantización JANG: atención, embedding y matriz de salida se mantienen en Q8_0 y solo se rebaja el bloque MLP; en Q4_K-jang la capa ffn_down del MLP se mantiene en Q5_K, y Q4_K-small usa embedding en Q4_K, matriz de salida en Q6_K y atención en Q5_K. La matriz de importancia se calculó sobre el modelo BF16 con un 25 % de wikitext-2, un 25 % de código de la librería estándar de Python y un 50 % de prompts y respuestas humanas del dataset Aya en inglés, ruso, chino, japonés y cinco idiomas europeos, en formato de chat del modelo. La pipeline utilizada es quant-ternary.

## Capacidades

- Generación de texto conversacional multilingüe en 12 idiomas declarados (inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino).
- Razonamiento opcional mediante etiquetas think activables o desactivables con el parámetro enable_thinking en el chat template.
- Llamadas a herramientas (tool calling), habilitadas con --jinja en llama.cpp.
- Razonamiento multi-paso y flujos de agente, según las pruebas informales del autor con SQL, JSON, diagnóstico de logs y llamadas a herramientas.
- Generación de código y tareas de aritmética, evaluadas cualitativamente en las pruebas del autor.
- Resumen de documentos y extracción de datos estructurados.
- Compatibilidad con endpoints tipo OpenAI a través de llama-server.
- Capacidad de comprensión de ruso no oficial: el autor indica que las respuestas fueron legibles y en su mayoría correctas, aunque el ruso no figura en la lista oficial de idiomas.

## Casos de uso

- Asistente local de código: el modelo puede ejecutarse en GPU de consumo con Q5_K-jang (2,95 GB) y usarse para autocompletado, explicación de fragmentos y generación de scripts, integrándose en herramientas de edición o en un servidor llama-server compatible con la API de OpenAI.
- Atención al cliente multilingüe: con 128K tokens de contexto puede mantener conversaciones largas con historial extenso y documentos adjuntos en los 12 idiomas soportados, sin recortar el contexto.
- Agentes con uso de herramientas: la combinación de tool calling y modo de razonamiento permite construir flujos secuenciales que consultan bases de datos, generan SQL y validan JSON, siempre que se controle la longitud del razonamiento (el autor observó respuestas de hasta 5.800 tokens en un acertijo lógico).
- Diagnóstico de logs y análisis técnico: el modelo recibió logs para diagnosticar y respondió de forma útil en las pruebas del autor, un caso típico de asistente de operaciones que resume errores y propone causas.
- Extracción de datos estructurados: generación de JSON a partir de texto libre, útil en pipelines ETL donde se necesita un modelo pequeño desplegado on-premise.
- Resumen de documentación técnica: resúmenes de informes o artículos largos aprovechando la ventana de 128K, aunque con presupuesto de memoria controlado (Q4_K-small con 32K de contexto requiere unos 3,60 GB de GPU).
- Despliegue en entornos con presupuesto de memoria muy ajustado: Q4_K-small (2,21 GB) cabe en GPUs de 3 GB con 8K de contexto (2,49 GB de buffers), lo que permite inferencia local en portátiles con GPU integrada o tarjetas de gama baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de degradación de la cuantización frente al BF16 GGUF (7,32 GB), medidas con llama-perplexity --kl-divergence sobre 20 × 1024 tokens de wikitext-2, código de la librería estándar de Python y WMT24++ en ruso, chino, alemán, español, francés y japonés:

| Archivo | Tamano | Cambio PPL texto / código / idiomas | KL texto / código / idiomas |
|---|---|---|---|
| Q8_0 | 3,89 GB | +0,7 % / +0,3 % / +0,7 % | 0,006 / 0,008 / 0,003 |
| Q6_K-jang | 3,28 GB | +0,7 % / +0,3 % / +0,3 % | 0,011 / 0,010 / 0,006 |
| Q5_K-jang | 2,95 GB | +1,1 % / +0,3 % / +1,0 % | 0,019 / 0,023 / 0,015 |
| Q4_K-jang | 2,74 GB | +2,9 % / +0,4 % / +2,2 % | 0,041 / 0,030 / 0,035 |
| Q4_K-small | 2,21 GB | +3,8 % / +1,4 % / +3,5 % | 0,063 / 0,049 / 0,052 |

El autor indica que estas cifras proceden de una comprobación rápida y no de un benchmark completo; las puntuaciones oficiales de IBM corresponden a los pesos originales. En la prueba informal con 18 prompts (código, aritmética, SQL, JSON, resumen, cinco hechos, diagnóstico de log y llamadas a herramientas) con Q4_K-small y razonamiento activado, el modelo respondió de forma útil a todos.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K-small con contexto de 8K y caché KV de 8 bits requiere 2,49 GB de buffers en GPU (2,67 GB si se reparte entre GPU y CPU); con 32K requiere 3,60 GB en GPU (3,81 GB con reparto). El autor advierte que el driver de GPU necesita memoria adicional.
- Tamaños de fichero por cuantización: Q8_0 3,89 GB, Q6_K-jang 3,28 GB, Q5_K-jang 2,95 GB, Q4_K-jang 2,74 GB, Q4_K-small 2,21 GB; el repo completo ocupa 15,1 GB.
- GPU recomendadas: no se indican modelos concretos; por capacidad, el modelo cabe en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y GPUs profesionales como A100 o H100, con margen amplio en las de 16 GB o más.
- Cabe en GPU de consumo: sí. Con Q4_K-small y 8K de contexto el requisito es de unos 2,5 GB, por lo que cabe en tarjetas de 3-4 GB; Q5_K-jang con contexto moderado cabe en 6-8 GB.
- Opciones de despliegue: llama.cpp (llama-server, probado con la build b13642), LLMTray (macOS y Windows, API compatible con OpenAI) e IPSupport Code. vLLM, Ollama y TGI no se mencionan en la documentación del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.
- Comando de referencia verificado por el autor: llama-server -m granite-4.2-3b-Q5_K-jang.gguf -ngl 99 -c 32768 -fa on -ctk q8_0 -ctv q8_0 --jinja --temp 1.0 --top-p 0.95.
- Recomendación del autor: Q5_K-jang como opción por defecto; Q4_K-small para presupuestos de 3 GB con 8K de contexto o 4 GB con 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite 4.2 3B GGUF JANG (este repositorio) | 3,66 B | 128K | PPL +1,1 % en Q5_K-jang frente a BF16; benchmarks de tarea no disponibles | Apache 2.0 | GGUF en Hugging Face por roman220220 |
| ibm-granite/granite-4.2-3b (BF16 original) | 3,66 B | 128K | Puntuaciones oficiales de IBM no incluidas en la información | Apache 2.0 | Pesos originales en Hugging Face (ibm-granite) |
| Granite 4.2 3B GGUF Q8_0 (incluido en este repositorio) | 3,66 B | 128K | PPL +0,7 % frente a BF16; 3,89 GB | Apache 2.0 | GGUF en este mismo repositorio |

No se dispone en la información proporcionada de datos comparativos con otros modelos de la misma categoría (por ejemplo, otros modelos de 3B con GGUF); únicamente se pueden comparar las variantes del propio modelo.

## Limitaciones y advertencias

- Las cuantizaciones introducen degradación medible: Q4_K-small sube la perplejidad un 3,8 % en texto y un 3,5 % en idiomas frente al BF16, con divergencia KL de hasta 0,063. Para tareas sensibles a la precisión se recomienda Q5_K-jang o superior.
- Riesgo de alucinación: no se han publicado evaluaciones rigurosas de fiabilidad; el autor solo realizó una comprobación informal con 18 prompts.
- El modo de razonamiento puede consumir mucho contexto: un acertijo lógico generó 5.800 tokens de razonamiento, casi todo un contexto de 8K. Conviene desactivarlo (enable_thinking: false) cuando no sea necesario o ampliar el contexto.
- El ruso no está entre los 12 idiomas oficiales; su calidad es informal y no garantizada.
- Benchmarks de tarea (MMLU, HumanEval, GSM8K) no disponibles; las puntuaciones de IBM corresponden a los pesos originales, no a esta cuantización.
- Licencia Apache 2.0 igual que el modelo base, lo que permite uso comercial, pero el autor no ofrece ninguna garantía: el repositorio es una conversión de terceros y no asume responsabilidad por salidas o daños.
- Para tool calling es imprescindible activar el chat template con --jinja; sin él, las llamadas a herramientas no funcionan.
- Despliegue probado solo con llama.cpp b13642; no hay garantía de compatibilidad con otras versiones o motores.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/granite-4.2-3b-GGUF-jang-imatrix
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Pipeline de cuantización: https://github.com/rromenskyi/quant-ternary
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- LLMTray: https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
