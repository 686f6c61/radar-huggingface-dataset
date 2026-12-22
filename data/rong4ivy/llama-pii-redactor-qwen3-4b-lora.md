# rong4ivy/Llama-pii-redactor-qwen3-4b-lora

## Resumen

Llama-pii-redactor-qwen3-4b-lora es un adaptador LoRA para el modelo base Qwen/Qwen3-4B, entrenado por Rong Wang (rong4ivy) para detectar datos personales identificativos (PII) en textos en inglés y alemán. El adaptador devuelve las entidades encontradas en formato JSON, de modo que un pipeline externo pueda localizarlas y sustituirlas antes de que el texto salga de la organización. Forma parte del proyecto pii-redactor, que lo compara con reglas, Microsoft Presidio, un modelo grande vía API y un encoder XLM-R ajustado.

El modelo resuelve un problema concreto de cumplimiento normativo (RGPD): la anonimización de documentos antes de su procesado o envío a terceros. Sobre el conjunto de test TAB (127 sentencias judiciales no vistas), el adaptador detecta el 98,2 % de identificadores directos y el 82 % de cuasi-identificadores, con una precisión del 88 % y un 3,7 % de documentos con fugas. Su rendimiento es comparable al del encoder XLM-R ajustado (99,3 % / 82 % / 88 % / 2,0 %), aunque es aproximadamente 14 veces más lento, por lo que el autor recomienda el encoder para la mayoría de usos.

El adaptador tiene un tamaño de repositorio de 0,1 GB y se distribuye con la librería PEFT sobre el modelo base Qwen3-4B, con licencia derivada de la Llama Community License y CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-4B (transformer decoder-only) |
| Parametros totales | 4B en el modelo base; adaptador LoRA r=16, alpha=32 sobre todas las capas lineales (tamaño de repo 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; se recomiendan fragmentos de hasta 350 palabras y hasta 2.048 tokens de salida |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de |
| Licencia | llama-community-license-and-cc-by-4.0 (licencia "other" con textos incluidos en el repo) |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 16 y alpha 32 aplicado a todas las capas lineales de Qwen/Qwen3-4B. El entrenamiento usó SFT (supervisión directa) durante 2 épocas, con tasa de aprendizaje 2e-4 y planificador coseno, en una sola RTX 4090 durante aproximadamente 2,5 horas. El conjunto de entrenamiento consta de 24.570 ejemplos del split de train de TAB (una anotación por documento) y 20.000 filas del dataset ai4privacy/open-pii-masking-500k (inglés y alemán), troceados en fragmentos. Se probó también ajuste de preferencias (DPO, RPO) sobre el modelo, pero no se adoptó.

La innovación principal del enfoque está en el formato de salida: el modelo no reescribe el texto, sino que devuelve `{"entities": [{"text": "...", "type": "..."}]}` con los tipos NAME, LOCATION, ORG, DATE, ID, CONTACT, DEMOGRAPHIC, NUMBER y OTHER. El código del proyecto localiza cada cadena en la entrada mediante coincidencia exacta con límites de palabra y la sustituye; las cadenas que no aparecen en el texto se descartan. La inferencia debe hacerse con el prompt de sistema de `src/redactor/format.py` (`SYSTEM_PROMPT`), la plantilla de chat de Qwen3 con `enable_thinking=False` y fragmentos de hasta 350 palabras.

## Capacidades

- Detección y listado de datos personales (PII) en textos en inglés y alemán, devolviendo entidades tipificadas en JSON.
- Clasificación de entidades en nueve tipos: NAME, LOCATION, ORG, DATE, ID, CONTACT, DEMOGRAPHIC, NUMBER y OTHER.
- Soporte de identificadores directos y cuasi-identificadores.
- Integración con pipelines de anonimización mediante coincidencia exacta de cadenas en el texto original.
- Inferencia con vLLM y LoRARequest, con `enable_thinking=False` en la plantilla de chat de Qwen3.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito (el "thinking" de Qwen3 se desactiva).

## Casos de uso

- Anonimización previa al envío de documentos legales a terceros: el adaptador detecta nombres, fechas, identificadores y organizaciones en sentencias judiciales (dominio de entrenamiento TAB) y el pipeline del proyecto sustituye las cadenas antes de que el texto salga de la organización.
- Cumplimiento del RGPD en flujos documentales: permite preprocesar expedientes antes de almacenarlos o pasarlos a un modelo externo, reduciendo el riesgo de exposición de datos personales.
- Preprocesado de correos y cartas en alemán: aunque el rendimiento cae fuera de dominio (22-29 % de textos con fugas en el conjunto de comprobación alemán), puede usarse como primera capa de filtrado con revisión humana posterior.
- Auditoría de fugas en corpus existentes: el formato JSON de entidades facilita inventariar qué datos personales aparecen en un conjunto de documentos y comparar su cobertura frente a reglas o Presidio.
- Integración en pipelines de procesamiento por lotes con vLLM: el ejemplo de la model card muestra cómo cargar el adaptador con `LoRARequest` y procesar fragmentos de hasta 350 palabras con temperatura 0.
- Evaluación comparativa de métodos de anonimización: el proyecto pii-redactor usa este adaptador junto con reglas, Presidio, un modelo grande vía API y un encoder XLM-R para medir precisión y fugas.
- Redacción de documentos internos antes de compartirlos con proveedores: el modelo lista las entidades y el código del proyecto aplica las sustituciones, lo que permite dejar trazas auditables de qué se ha redactado.

## Benchmarks y rendimiento

Resultados en el conjunto de test TAB (127 sentencias judiciales no vistas), según la model card:

| Modelo | Identificadores directos detectados | Cuasi-identificadores detectados | Precision | Documentos con fuga |
|---|---|---|---|---|
| Este adaptador (SFT) | 98,2 % | 82 % | 88 % | 3,7 % |
| Encoder XLM-R | 99,3 % | 82 % | 88 % | 2,0 % |
| Mistral large, zero-shot | 88 % | 86 % | 46 % | 25 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es Qwen3-4B y el adaptador pesa 0,1 GB, por lo que en fp16 se sitúa en torno a 8-10 GB de VRAM (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: el entrenamiento se realizó en una RTX 4090; el ejemplo de inferencia usa vLLM con `enable_lora=True` y `max_lora_rank=16`.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y GPUs con 12 GB o más en cuantizaciones de 4-8 bits; no se detallan cuantizaciones soportadas.
- Opciones de despliegue: vLLM con LoRARequest (ejemplo oficial de la model card); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que el adaptador es aproximadamente 14 veces más lento que el encoder XLM-R en el mismo conjunto de evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TAB (fugas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-pii-redactor-qwen3-4b-lora | 4B base + LoRA r16 | no disponible (fragmentos ≤350 palabras) | 3,7 % de documentos con fuga | Llama Community License + CC BY 4.0 | Hugging Face (16 descargas) |
| Llama-pii-redactor-xlmr-base | Encoder XLM-R base | no disponible | 2,0 % de documentos con fuga | no disponible | Hugging Face |
| Mistral large (zero-shot) | no disponible | no disponible | 25 % de documentos con fuga | no disponible | API |

El encoder XLM-R ajustado es la alternativa más directa: misma precisión (88 %), mejor cobertura de identificadores directos (99,3 % frente a 98,2 %) y aproximadamente 14 veces más rápido. El modelo grande vía API obtiene peor precisión (46 %) y muchas más fugas (25 %) en modo zero-shot.

## Limitaciones y advertencias

- Los datos de entrenamiento en alemán son sintéticos, y el conjunto de comprobación en alemán también; fuera de dominio (cartas y correos cotidianos en alemán) el modelo deja pasar datos personales en el 22-29 % de los textos.
- TAB está compuesto por sentencias judiciales en inglés; los resultados pueden no transferirse a correos, chats o historiales médicos.
- Un redactor reduce el riesgo, pero no garantiza el anonimato; hay que revisar las salidas antes de confiar en ellas.
- La licencia combina Llama Community License y CC BY 4.0 porque el dataset ai4privacy se generó con Llama 3.1/3.3; el uso comercial puede requerir permiso por escrito de ai4privacy.
- El nombre del modelo empieza por "Llama-" por motivos de licencia, pero no es un modelo Llama: el modelo base es Qwen/Qwen3-4B.
- Riesgo de alucinación: el modelo puede devolver cadenas que no aparecen en el texto; el código del proyecto las descarta mediante coincidencia exacta, pero es necesario aplicar ese filtro.
- No se han publicado datos sobre sesgos, cuantizaciones soportadas ni latencia concreta.
- La licencia figura como "other" en los metadatos de Hugging Face; hay que revisar los textos incluidos en el repositorio antes de su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rong4ivy/Llama-pii-redactor-qwen3-4b-lora
- Repositorio del proyecto: https://github.com/rong4ivy/pii-redactor
- Encoder XLM-R comparado: https://huggingface.co/rong4ivy/Llama-pii-redactor-xlmr-base
- Dataset ai4privacy/open-pii-masking-500k: https://huggingface.co/datasets/ai4privacy/open-pii-masking-500k-ai4privacy
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia Llama 3.3: https://huggingface.co/rong4ivy/Llama-pii-redactor-qwen3-4b-lora/blob/main/LICENSE-llama-3.3.txt
