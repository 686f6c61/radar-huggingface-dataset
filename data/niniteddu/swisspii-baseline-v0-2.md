# Niniteddu/swisspii-baseline-v0.2

## Resumen

SwissPII Baseline v0.2 es un modelo experimental de reconocimiento de entidades nombradas (NER) para la detección de información personal identificable (PII) en contextos suizos en francés, alemán e italiano. Lo desarrolla el usuario Niniteddu y se publica en Hugging Face bajo licencia MIT. Se trata de un ajuste fino (fine-tuning) de `FacebookAI/xlm-roberta-base`, un transformer encoder multilingüe de aproximadamente 277 millones de parámetros, orientado a la tarea de token classification.

El modelo cubre trece categorías de PII relevantes para el contexto administrativo suizo: PERSON, CITY, ADDRESS, STREET, POSTAL_CODE, CANTON, EMAIL, PHONE, AHV_AVS (número de seguro social suizo), UID (identificador de empresa), IBAN, ORGANIZATION y DATE. Su relevancia radica en la escasez de herramientas específicas para el multilingüismo suizo (fr/de/it) y para identificadores regulatorios propios del país.

No obstante, el propio autor lo marca explícitamente como experimental y no apto para producción. El entrenamiento se realizó sobre datos sintéticos con una única época, y los resultados en un conjunto de desafío independiente son muy bajos (F1 entre 0,25 y 0,67 según idioma), por lo que debe considerarse un punto de partida de investigación más que una herramienta desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) para token classification |
| Parametros totales | 277.473.819 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa base admite hasta 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fr, de, it |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | FacebookAI/xlm-roberta-base |
| Tamano del repositorio | 1,1 GB |
| Pipeline | token-classification |
| Etiquetas de entidad | PERSON, CITY, ADDRESS, STREET, POSTAL_CODE, CANTON, EMAIL, PHONE, AHV_AVS, UID, IBAN, ORGANIZATION, DATE |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-base`, un encoder transformer multilingüe preentrenado con enmascaramiento de tokens sobre 100 idiomas. Sobre esa base se aplicó un ajuste fino para token classification con esquema BIO, orientado a trece categorías de PII del contexto suizo.

Los hiperparámetros de entrenamiento documentados son: datos sintéticos SwissPII v5, semilla 42, 1 época, batch size 4, optimizador AdamW y learning rate 2e-5. La pérdida de entrenamiento fue 0,4128 y la de validación 0,0097. No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa. El autor incluye validadores de formato y checksum para AHV/AVS y UID, aunque aclara que estos solo verifican la estructura del identificador y no que corresponda a una persona real o asignada.

## Capacidades

- Detección de entidades nombradas de tipo PII en francés, alemán e italiano.
- Reconocimiento de trece categorías: PERSON, CITY, ADDRESS, STREET, POSTAL_CODE, CANTON, EMAIL, PHONE, AHV_AVS, UID, IBAN, ORGANIZATION y DATE.
- Validación de formato y checksum para identificadores AHV/AVS y UID (sin verificación de identidad real).
- Salida en formato BIO para integración en pipelines de token classification.
- Capacidad multilingüe limitada a los tres idiomas suizos oficiales (fr, de, it); no se declara soporte para romanche ni inglés.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación académica en detección de PII multilingüe: el modelo sirve como línea base reproducible (semilla 42, hiperparámetros documentados) para comparar enfoques de NER en contextos suizos.
- Evaluación de conjuntos de datos sintéticos: permite medir la brecha entre rendimiento en datos sintéticos (F1 1,0 declarado) y datos reales (F1 entre 0,25 y 0,67), útil para estudiar el problema de generalización en PII.
- Prototipado de pipelines de anonimización en entornos controlados: puede integrarse en un flujo de token classification para etiquetar preliminarmente documentos en fr/de/it antes de una revisión humana obligatoria.
- Educación y formación en privacidad de datos: útil para demostrar las limitaciones de los modelos NER sintéticos y la necesidad de validación humana en tareas de cumplimiento.
- Detección de identificadores suizos específicos: los validadores de AHV/AVS y UID permiten experimentar con reglas de checksum combinadas con NER en documentos administrativos de prueba.
- Benchmarking interno de herramientas de anonimización: como referencia de baja calidad frente a la cual medir modelos posteriores o comerciales en el mismo dominio.

## Benchmarks y rendimiento

El autor reporta resultados en dos conjuntos:

| Conjunto | Idioma | Precision | Recall | F1 | Invalid BIO |
|---|---|---:|---:|---:|---:|
| Sintético (test) | todos | no disponible | no disponible | 1.0000 | no disponible |
| Challenge v3 | Francés | 0.5000 | 0.1667 | 0.2500 | 1 |
| Challenge v3 | Alemán | 1.0000 | 0.5000 | 0.6667 | 1 |
| Challenge v3 | Italiano | 0.5000 | 1.0000 | 0.6667 | 0 |

El propio autor advierte que el F1 de 1,0000 en el conjunto sintético no es representativo del rendimiento en el mundo real. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo de pesos, más overhead de activaciones; en fp16/bf16 se reduce a unos 0,55 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp16; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (librería nativa), con posibilidad de exportar a ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos generativos, no a encoders de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwissPII Baseline v0.2 | 277 M | no disponible | NER PII fr/de/it | MIT | Hugging Face |
| XLM-RoBERTa base (sin ajuste) | 277 M | 512 tokens | Representaciones multilingües | MIT | Hugging Face |
| Modelos NER multilingües genéricos (p. ej. basados en XLM-R) | variable | variable | NER general | variable | Hugging Face |

No se dispone en la información proporcionada de comparativas cuantitativas con alternativas concretas de detección de PII en contexto suizo. La comparación con XLM-RoBERTa base es estructural (mismo backbone), no de rendimiento.

## Limitaciones y advertencias

- Estado experimental: el autor indica explícitamente "Not production-ready".
- Entrenado principalmente con datos sintéticos, lo que provoca una brecha muy grande entre rendimiento sintético (F1 1,0) y real (F1 0,25–0,67).
- Puede generar falsos positivos, falsos negativos, transiciones BIO inválidas y spans incompletos (se observan transiciones BIO inválidas en francés y alemán en el conjunto de desafío).
- No establece cumplimiento normativo, verificación de identidad ni anonimización segura; no debe usarse como único mecanismo de anonimización o cumplimiento.
- Los validadores de AHV/AVS y UID solo comprueban formato y checksum, no la existencia real de la persona o entidad.
- Cobertura lingüística limitada a fr, de, it; sin soporte declarado para romanche, inglés u otros idiomas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: aplicable en el sentido de etiquetado incorrecto de entidades; no se documentan métricas específicas de calibración.
- Licencia MIT: permite uso comercial, pero el estado experimental y las limitaciones técnicas desaconsejan su uso en producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Niniteddu/swisspii-baseline-v0.2
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
