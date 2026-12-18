# Wonny0725/kanana-1.5-8b-instruct-2505-Safe-DPO

## Resumen

`Wonny0725/kanana-1.5-8b-instruct-2505-Safe-DPO` es un ajuste fino (fine-tuning) publicado en Hugging Face por el usuario Wonny0725 sobre un modelo base del que hereda el nombre, aparentemente una variante instruct de la familia Kanana 1.5 de 8.000 millones de parametros. El repositorio contiene pesos en formato safetensors compatibles con la libreria `transformers` y con el pipeline de `text-generation`, y esta etiquetado como modelo conversacional en ingles bajo licencia Apache 2.0.

El modelo se presenta como un "finetuned model" generado con Unsloth y la libreria TRL de Hugging Face, lo que sugiere un entrenamiento de ajuste supervisado o preferencia (el sufijo "Safe-DPO" apunta a un paso de optimizacion por preferencias directas orientado a seguridad) realizado de forma acelerada sobre el checkpoint base. El repositorio tiene un tamano de 16,1 GB y 8.030.285.824 parametros totales segun los metadatos del Hub.

Su relevancia es limitada: se trata de un checkpoint derivado con cero descargas y cero "likes" en el momento de la consulta, sin model card tecnica detallada ni resultados de evaluacion publicados. Resulta util unicamente como ejemplo de un pipeline de fine-tuning ligero con Unsloth, no como un modelo recomendado para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (etiqueta `llama` en el Hub); detalles internos no disponibles |
| Parametros totales | 8.030.285.824 (~8,03 B) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser pesos safetensors en bf16/fp16, admite cuantizacion posterior con herramientas estandar (GPTQ, AWQ, GGUF) aunque no se documenta |
| Idiomas soportados | Ingles (`en`) segun los metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna; los metadatos del Hub lo etiquetan como `llama`, por lo que se asume un transformer decoder-only con atencion causal estandar, aunque no se confirman detalles como el numero de capas, dimensiones ocultas, tipo de atencion (GQA/MQA) ni funcion de activacion. El nombre del checkpoint indica 8B de parametros y una variante "instruct-2505", lo que sugiere una version instructiva fechada en mayo de 2025 dentro de la familia Kanana 1.5.

El entrenamiento se realizo, segun la propia model card, con Unsloth y la libreria TRL de Hugging Face, lo que indica un ajuste fino eficiente en memoria (probablemente LoRA o QLoRA fusionado en los pesos finales). El sufijo "Safe-DPO" sugiere una etapa de Direct Preference Optimization orientada a reducir respuestas inseguras, pero no se documentan el dataset, el numero de tokens de entrenamiento, la composicion de los datos ni hiperparametros. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational`.
- Ajuste orientado a seguridad mediante DPO (segun el nombre del modelo), aunque no hay evaluacion que lo respalde.
- Compatible con `transformers`, `text-generation-inference` y `endpoints-compatible`, lo que permite desplegarlo en infraestructura tipo Hugging Face Inference Endpoints.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun los metadatos; no se documenta soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de chatbots conversacionales en ingles: el modelo puede usarse como base para experimentar con respuestas de chat en un entorno de desarrollo, aunque su falta de benchmarks y de documentacion lo hace inadecuado para produccion sin evaluacion previa.
- Experimentacion con pipelines de fine-tuning: sirve como ejemplo reproducible de un flujo Unsloth + TRL para desarrolladores que quieran replicar el proceso de ajuste sobre un modelo de 8B.
- Evaluacion de tecnicas de DPO para seguridad: el sufijo "Safe-DPO" permite estudiarlo como caso de estudio de como el ajuste por preferencias afecta al comportamiento del modelo, comparandolo con su checkpoint base.
- Despliegue en endpoints compatibles: al estar marcado como `endpoints_compatible`, puede cargarse en Hugging Face Inference Endpoints para pruebas internas de generacion de texto.
- Generacion de texto en ingles para tareas de baja criticidad: borradores, resumenes o respuestas de chat en aplicaciones internas donde el riesgo de alucinacion sea aceptable.
- Base para cuantizacion y despliegue local: al estar en safetensors, puede convertirse a GGUF y probarse en equipos de consumo con llama.cpp u Ollama para validar su calidad antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 16-17 GB solo para pesos, mas overhead de activaciones y KV cache (del orden de 20-24 GB en total para contextos moderados).
- VRAM estimada con cuantizacion a 8 bits: en torno a 8-9 GB; en 4 bits: en torno a 4,5-5,5 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para precision completa; RTX 3090/4080 o inferiores con cuantizacion 4-8 bits.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 3090, 4090) en bf16, o en tarjetas de 8-12 GB con cuantizacion.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI), Hugging Face Inference Endpoints; con conversion previa, llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles (no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wonny0725/kanana-1.5-8b-instruct-2505-Safe-DPO | ~8,03 B | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tuning comunitario sin benchmarks |
| Llama 3.1 8B Instruct | ~8 B | 128K | Llama 3.1 Community License | Ampliamente disponible | Modelo de referencia de la misma escala, con evaluaciones publicadas |
| Mistral 7B Instruct | ~7,3 B | 32K | Apache 2.0 | Ampliamente disponible | Alternativa de escala similar con licencia permisiva |
| Qwen2.5 7B Instruct | ~7,6 B | 128K | Apache 2.0 | Ampliamente disponible | Alternativa multilingue con benchmarks publicados |

La comparativa se basa en caracteristicas publicas de modelos de la misma escala; no hay datos de rendimiento del checkpoint objeto de esta ficha para comparar numericamente.

## Limitaciones y advertencias

- No hay evaluaciones publicadas: se desconoce su rendimiento en MMLU, HumanEval, GSM8K u otras tareas.
- Riesgo de alucinacion: no cuantificado; al ser un fine-tuning comunitario sin validacion, el riesgo puede ser mayor que en el modelo base.
- Sesgos conocidos: no documentados; al entrenarse solo en ingles, puede presentar sesgos culturales y linguisticos propios de los datos en ingles.
- Limitaciones de idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base del que deriva podria tener condiciones adicionales no reflejadas en este repositorio; conviene verificar la licencia del checkpoint original de Kanana 1.5.
- La model card es generica (plantilla de Unsloth) y no documenta datos de entrenamiento, hiperparametros ni proceso de evaluacion.
- El campo `base_model` apunta al propio repositorio, lo que sugiere un posible error de configuracion en los metadatos; la trazabilidad del modelo base real no esta clara.
- Cero descargas y cero "likes": no hay evidencia de uso o validacion por parte de la comunidad.
- Para produccion se recomienda evaluar exhaustivamente frente al checkpoint base y frente a alternativas consolidadas de la misma escala.

## Enlaces

- Hugging Face: https://huggingface.co/Wonny0725/kanana-1.5-8b-instruct-2505-Safe-DPO
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
