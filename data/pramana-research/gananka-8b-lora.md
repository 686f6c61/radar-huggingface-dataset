# pramana-research/gananka-8b-lora

## Resumen

gananka-8b-lora es un adaptador LoRA de rango 16 desarrollado por pramana-research sobre el modelo base Qwen/Qwen3-8B, orientado a tareas de investigación de renta variable (equity research) y respuesta a preguntas sobre tablas de estados financieros presentados ante la SEC. El adaptador se publica sin los pesos del modelo base, de modo que varios adaptadores puedan servirse sobre una misma instancia del modelo Qwen3-8B, lo que reduce el coste de memoria en despliegues multi-tarea.

La versión documentada es la v0.2, idéntica en comportamiento al modelo completo pramana-research/gananka-8b en su revisión v0.2, pero distribuida únicamente como pesos PEFT en formato safetensors. El repositorio ocupa 0,2 GB, coherente con un adaptador de rango 16 sobre un transformer denso de 8 mil millones de parámetros.

Su relevancia actual radica en la especialización vertical: el autor declara una precisión global del 99,23 % en un conjunto de evaluación de preguntas y respuestas sobre tablas XBRL de EDGAR con empresas no vistas durante el entrenamiento, con métricas desglosadas para extracción, variación interanual (yoy) y ratios. Es un ejemplo de adaptación eficiente de un modelo generalista a un dominio financiero regulado mediante PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-8B |
| Parametros totales | 8 mil millones en el modelo base; el adaptador LoRA tiene rango 16 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible; al ser un adaptador PEFT, la cuantizacion depende del modelo base servido (por ejemplo, FP16, BF16, AWQ o GPTQ sobre Qwen3-8B) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer denso de 8 mil millones de parámetros. El adaptador en sí es un LoRA de rango 16, lo que implica que solo se entrenan las matrices de baja dimensionalidad inyectadas en las capas del modelo base, manteniendo congelados los pesos originales. El repositorio no incluye los pesos del modelo base, solo los del adaptador.

El entrenamiento se orienta a un dominio concreto: preguntas y respuestas sobre tablas de filings financieros en formato XBRL registrados en EDGAR. El conjunto de evaluación empleado, forge EDGAR XBRL Q&A, se particiona por empresas retenidas (held-out companies), de modo que la evaluación mide generalización a compañías no vistas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card remite a la ficha del modelo completo gananka-8b para los detalles de configuración de servicio, evaluación y changelog.

## Capacidades

- Generación de texto conversacional en inglés, con foco en el dominio financiero.
- Respuesta a preguntas sobre tablas de estados financieros y datos XBRL de filings de la SEC.
- Extracción de valores numéricos concretos a partir de tablas de filings.
- Cálculo de variaciones interanuales (yoy) a partir de series de datos financieros.
- Cálculo de ratios financieros a partir de magnitudes extraídas.
- Soporte de tool calling mediante el parser hermes y la opción de auto tool choice en vLLM, según la configuración de servicio indicada por el autor.
- Capacidad de servirse junto a otros adaptadores sobre una misma instancia del modelo base gracias a LoRA.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Automatización de research sobre filings: el adaptador responde preguntas del tipo "¿cuál fue el ingreso de la compañía X en el ejercicio fiscal Y?" extrayendo el valor directamente de las tablas XBRL, lo que encaja con la métrica de extracción del 100 % declarada por el autor.
- Cálculo de variaciones interanuales en pipelines de análisis: el modelo puede generar comparativas yoy a partir de dos ejercicios consecutivos, una tarea que el autor evalúa de forma específica con una precisión declarada del 98,83 %.
- Cálculo de ratios financieros: útil para generar indicadores derivados (márgenes, apalancamiento, liquidez) a partir de magnitudes extraídas de los estados financieros, con una precisión declarada del 96,49 % en la métrica de ratio.
- Asistente interno para analistas: desplegado detrás de una interfaz conversacional, permite consultar tablas de filings sin navegar manualmente por los documentos originales, reduciendo tiempo de extracción en tareas repetitivas.
- Servicio multi-adaptador en producción: al ser un adaptador LoRA, puede cargarse junto a otros adaptadores sobre una única instancia de Qwen3-8B con vLLM (`--enable-lora --max-lora-rank 16`), lo que abarata el despliegue de varias especializaciones sobre la misma GPU.
- Integración en pipelines con tool calling: la configuración recomendada por el autor habilita auto tool choice y el parser hermes, lo que permite que el modelo decida cuándo invocar herramientas externas (por ejemplo, una API de datos de mercado) dentro de un flujo agéntico.
- Generación de borradores de informes de análisis: el modelo puede redactar respuestas estructuradas en inglés a partir de datos tabulares, como punto de partida para revisión humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Equity-research Q&A over filing tables | forge EDGAR XBRL Q&A (held-out companies), split eval | accuracy overall | 0,9923 |
| Equity-research Q&A over filing tables | forge EDGAR XBRL Q&A (held-out companies), split eval | accuracy extraction | 1,0000 |
| Equity-research Q&A over filing tables | forge EDGAR XBRL Q&A (held-out companies), split eval | accuracy yoy | 0,9883 |
| Equity-research Q&A over filing tables | forge EDGAR XBRL Q&A (held-out companies), split eval | accuracy ratio | 0,9649 |

No se han publicado en la información disponible resultados en benchmarks generalistas como MMLU, HumanEval o GSM8K para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: depende enteramente del modelo base Qwen3-8B y de su cuantización. En BF16/FP16, los pesos del base rondan los 16 GB, a los que hay que sumar la caché KV y el adaptador (0,2 GB en el repositorio). En cuantizaciones de 8 bits o 4 bits, el requisito baja sustancialmente, aunque el autor no publica cifras concretas.
- GPU recomendadas: para servir el modelo base sin cuantizar se requieren GPU de 24 GB o más (RTX 4090, L40S, A100 40 GB, H100). Con cuantización, podría caber en GPU de consumo de 16 GB, aunque no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con el base en BF16; en tarjetas de 16 GB solo con cuantización, sin confirmación del autor.
- Opciones de despliegue: vLLM con soporte LoRA es la opción documentada por el autor, con la configuración `vllm serve Qwen/Qwen3-8B --enable-lora --max-lora-rank 16 --lora-modules gananka=./gananka-lora-v0.2 --enable-auto-tool-choice --tool-call-parser hermes`. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas para este adaptador en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| gananka-8b-lora (este) | 8B base + LoRA r=16 | no disponible | Equity research, tablas XBRL | Apache 2.0 | safetensors (PEFT) |
| pramana-research/gananka-8b | 8B | no disponible | Equity research, tablas XBRL | Apache 2.0 | pesos completos |
| Qwen/Qwen3-8B | 8B | no disponible en la informacion | Proposito general | Apache 2.0 | safetensors |

La comparación con alternativas de otros autores especializadas en finanzas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo se ha entrenado y evaluado en inglés; no se declara soporte para castellano ni otros idiomas.
- El dominio es estrecho: equity research y tablas XBRL de filings de la SEC. Fuera de ese ámbito, el comportamiento puede degradarse respecto al modelo base.
- Riesgo de alucinación en cifras financieras: aunque las métricas declaradas son altas, cualquier uso en producción debería incluir verificación contra la fuente original, especialmente en extracción de valores numéricos.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El adaptador no incluye los pesos del modelo base; es necesario descargar Qwen/Qwen3-8B por separado y cumplir su licencia (Apache 2.0).
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El número de descargas (26) y la ausencia de likes sugieren una adopción muy temprana; conviene tratar el modelo con cautela en entornos críticos.
- La model card remite a la ficha del modelo completo para detalles de evaluación y changelog, que no están incluidos en la información proporcionada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/pramana-research/gananka-8b-lora
- Modelo completo de referencia: https://huggingface.co/pramana-research/gananka-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
