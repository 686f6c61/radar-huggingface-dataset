# Zesearch/Zevo-Legal-L3

## Resumen

Zevo-Legal-L3 es un adaptador LoRA de tipo SFT para el modelo base meta-llama/Llama-3.1-8B-Instruct, especializado en tareas de derecho y publicado por Zesearch bajo el marco de "evolución autónoma de modelos" de Zevo. El adaptador se generó mediante un proceso automatizado en el que el propio sistema Zevo selecciona datos de entrenamiento, método y detalles de ejecución (nivel de autonomía L3), partiendo de un modelo base especificado por el usuario. El checkpoint liberado es la iteración 8, seleccionada por validación y no necesariamente la última entrenada.

El modelo resuelve el problema de adaptar un LLM generalista de 8B parámetros a razonamiento jurídico y respuesta a preguntas legales de tipo opción múltiple, con un enfoque claro en benchmarks como MMLU-Law, MMLU-Pro-Law y CaseHOLD. Su relevancia radica en que documenta públicamente un experimento de evolución autónoma de modelos, con journal de ejecución y métricas de validación y test separadas, lo que permite auditar el proceso además del resultado.

Arquitectónicamente hereda todo del base: transformer decoder-only de 8B parámetros con 128K tokens de contexto nominal, y el adaptador LoRA añade un conjunto reducido de pesos entrenables sobre el modelo congelado. El repositorio ocupa 0,4 GB y contiene únicamente el adaptador, no los pesos completos del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA (PEFT) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA añade un conjunto reducido de parámetros (no disponible el recuento exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama-3.1-8B-Instruct) |
| Tipos de cuantizacion | no disponible en la información proporcionada (el adaptador puede combinarse con cuantizaciones del base, pero no se documentan) |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base meta-llama/Llama-3.1-8B-Instruct por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante SFT (supervised fine-tuning) sobre meta-llama/Llama-3.1-8B-Instruct, un transformer decoder-only de 8B parámetros con atención GQA, RoPE y ventana de contexto de 128K tokens. El adaptador no modifica la arquitectura del base: se inyectan matrices de bajo rango en las capas del transformer y se entrena únicamente ese subconjunto de pesos, manteniendo el resto congelado. El repositorio pesa 0,4 GB, coherente con un adaptador de rango bajo para un modelo de 8B.

El entrenamiento fue ejecutado por el sistema Zevo en modo de autonomía L3, lo que significa que la selección de datos, el método de entrenamiento y los detalles de ejecución fueron decididos por el sistema, no por el autor humano. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO; el método declarado es SFT en la etapa seleccionada. El checkpoint liberado corresponde a la iteración 8, elegida por validación; los resultados de test se evaluaron de forma independiente y no se usaron para seleccionar el checkpoint. El journal público de la ejecución está disponible en el enlace al run de Zevo.

## Capacidades

- Generación de texto y razonamiento jurídico en inglés, orientado a preguntas de opción múltiple sobre derecho (MMLU-Law, MMLU-Pro-Law, CaseHOLD).
- Análisis estructurado de casos: el prompt de ejemplo pide identificar la regla o doctrina aplicable, aplicarla a los hechos y descartar las opciones competidoras antes de comprometerse con una respuesta final.
- Formato de respuesta controlado: el adaptador está entrenado para emitir una línea final con el formato "Final Answer: <LETRA>", lo que facilita el parseo automático en evaluaciones.
- Conversación multi-turno mediante la plantilla de chat de Llama 3.1 (roles system/user/assistant).
- Soporte de tool calling / function calling: no documentado específicamente para este adaptador (el base Llama 3.1 lo soporta, pero no hay evidencia de que el adaptador lo preserve o refuerce).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés según la model card (idioma declarado: en).
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Evaluación académica de razonamiento jurídico: el adaptador puede usarse para responder preguntas de opción múltiple de MMLU-Law y MMLU-Pro-Law en pipelines de investigación, con parseo automático de la línea "Final Answer".
- Clasificación y respuesta en tareas de retención de casos (CaseHOLD): útil para experimentos sobre comprensión de precedentes judiciales y selección de la holding correcta entre opciones.
- Estudio de evolución autónoma de modelos: el adaptador sirve como artefacto de investigación para reproducir y auditar el proceso Zevo de nivel L3, comparando el checkpoint seleccionado con el baseline inicial.
- Asistente de análisis jurídico en inglés para prototipos: con prompts de sistema que exijan razonamiento explícito y descarte de opciones, puede integrarse en herramientas internas de apoyo a la revisión de cuestiones legales.
- Generación de explicaciones jurídicas estructuradas: el formato de salida entrenado (regla, aplicación a los hechos, descarte de alternativas) es adecuado para generar borradores de análisis que un jurista revisa después.
- Benchmarking de adaptadores LoRA legales: como referencia para comparar técnicas de fine-tuning (SFT frente a otras) sobre Llama-3.1-8B-Instruct en dominios jurídicos.
- Filtrado y pre-clasificación en pipelines de documentos legales: puede usarse para etiquetar o priorizar consultas legales antes de derivarlas a un revisor humano, siempre con validación posterior.

## Benchmarks y rendimiento

Los resultados publicados en la model card son porcentajes sobre suites de validación y test separadas; no deben compararse entre sí como si fueran intercambiables.

| Benchmark | Validación (%) | Test (%) |
|---|---:|---:|
| MMLU-Law | 50,00 | 58,90 |
| MMLU-Pro-Law | 25,14 | 32,14 |
| CaseHOLD | 82,43 | 82,96 |
| Media de la suite | 52,52 | 58,00 |

| Comparación (test) | Puntuación (%) |
|---|---:|
| Zevo-Legal-L3 (media test) | 58,00 |
| Baseline inicial (comparación del paper) | 51,27 |
| Human Ref. (checkpoint de referencia diseñado por humanos) | 48,63 |

La comparación con baseline y Human Ref. sigue las tablas del paper citado; los baselines compartidos se promedian entre evaluaciones de referencia y se excluye el baseline marcado de Medicine L2. "Human Ref." denota un checkpoint de referencia diseñado por humanos, no la precisión humana, y las comparaciones pueden implicar modelos base distintos.

## Requisitos de hardware

- El adaptador solo pesa 0,4 GB, pero requiere cargar el base Llama-3.1-8B-Instruct completo para inferencia.
- VRAM estimada para el base en FP16/BF16: aproximadamente 16 GB de pesos, más overhead de activaciones y KV cache (en la práctica, 18-24 GB según longitud de contexto y batch).
- En cuantización de 8 bits: en torno a 8-9 GB de pesos; en 4 bits: en torno a 5-6 GB, aunque el adaptador no documenta cuantizaciones compatibles.
- GPU recomendadas: A100 40/80 GB o H100 para producción con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU consumer de 24 GB en FP16 con contexto limitado, y en GPUs de 8-12 GB solo con cuantización del base.
- Opciones de despliegue: transformers + peft (documentado en la model card), vLLM y TGI para servir el base con el adaptador fusionado, llama.cpp/Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Legal-L3 | 8B (base) + LoRA | 128K | Adaptador legal SFT sobre Llama 3.1 | llama3.1 | Hugging Face (adaptador) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | Generalista con instrucciones | llama3.1 | Hugging Face |
| Modelos legales de 7-8B basados en Llama/Mistral | 7-8B | variable | Fine-tuning legal completo o LoRA | variable | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks de modelos legales alternativos comparables con la misma suite, por lo que la comparación cuantitativa con terceros no está disponible.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; no se declara soporte para castellano ni otros idiomas.
- Las puntuaciones publicadas describen la suite de evaluación reportada y no establecen fiabilidad en entradas arbitrarias; los propios autores advierten de posibles errores y sesgos.
- No sustituye el juicio legal profesional: la model card lo declara explícitamente como no apto para asesoramiento jurídico real.
- Riesgo de alucinación inherente al base Llama 3.1 de 8B, agravado en un dominio de alta precisión como el derecho.
- El adaptador no incluye los pesos del base; es obligatorio aceptar los términos de Llama 3.1 en Hugging Face y cargar exactamente meta-llama/Llama-3.1-8B-Instruct.
- Uso comercial sujeto a la Llama 3.1 Community License del modelo base, con sus restricciones y obligaciones de atribución.
- El proceso de entrenamiento fue decidido de forma autónoma por Zevo (nivel L3); no se documentan la composición del dataset ni los detalles de ejecución, lo que limita la reproducibilidad.
- El checkpoint liberado es la iteración 8 seleccionada por validación, no necesariamente la última entrenada, y los resultados de test no se usaron para su selección.
- El formato de respuesta esperado ("Final Answer: <LETRA>") está orientado a opción múltiple; su uso en generación abierta puede producir salidas con formato inadecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Legal-L3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Run público de Zevo: https://console.zevoai.dev/runs/9bc84820-7f7f-4b41-a349-685e834b2992?from=public
- Colección Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Colección Law: https://huggingface.co/collections/Zesearch/zevo-law-6b14a9ed55c6efc2c72165ff
