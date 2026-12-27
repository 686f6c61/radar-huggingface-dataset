# RonTon05/shieldnet-phobert-02-single-task2-7class-s42

## Resumen

El modelo `RonTon05/shieldnet-phobert-02-single-task2-7class-s42` es un ajuste fino (fine-tuning) de `vinai/phobert-base-v2`, un transformer tipo RoBERTa preentrenado en vietnamita, destinado a una tarea concreta de clasificacion multiclase en 7 categorias dentro del ambito de la seguridad de dominios (domain security). Lo desarrolla el usuario `RonTon05` como parte del proyecto ShieldNet, con identificador de experimento `ST2_multiclass` y semilla 42.

El modelo resuelve un problema de categorizacion a nivel de segmento: clasificar contenido en una de 7 clases etiquetadas de 0 a 6, en el contexto de un corpus de dominios separado por dominio entre train, validacion y test (domain-disjoint). Se entrena sobre 61.654 filas de entrenamiento (5.381 dominios), 9.322 de validacion (1.152 dominios) y 9.160 de test (1.159 dominios), lo que indica un diseno encaminado a evaluar generalizacion entre dominios no vistos.

Con 135.003.655 parametros y una longitud maxima de contenido de 256 tokens, es relevante como ejemplo de pipeline de ajuste fino reproducible y con separacion estricta por dominio, asi como por la brecha considerable entre accuracy/weighted F1 (~0,95) y macro F1 (~0,75), que refleja un fuerte desequilibrio de clases en los datos. La model card no describe capacidades generativas: es un modelo exclusivamente discriminativo de clasificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo RoBERTa (base: vinai/phobert-base-v2) |
| Parametros totales | 135.003.655 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_content_length en entrenamiento; no se indica ampliacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer encoder tipo RoBERTa con 135 millones de parametros, inicializado desde `vinai/phobert-base-v2` (PhoBERT, preentrenado en vietnamita). La cabeza de clasificacion se ajusta a 7 clases para la tarea "Task 2" (categorizacion multiclase a nivel de segmento) dentro del experimento `ST2_multiclass`. El modo de entrenamiento es `st2` con peso `w2 = 1.0` y `w1 = 0.0` en la configuracion de la model card.

El ajuste fino emplea un batch de 64 con acumulacion de gradiente de 2 (batch efectivo de 256), 10 epocas, tasa de aprendizaje de 2e-5, sin congelado de capas (`freeze_epochs = 0`), sin label smoothing y sin aprendizaje diferencial por capa. La longitud maxima de contenido es 256 tokens. El tiempo de entrenamiento reportado es de 8.578,5 segundos (aproximadamente 2,4 horas). No se documenta en la informacion disponible el uso de RLHF, DPO ni datos de preentrenamiento propios; los datos son un conjunto etiquetado de segmentos de dominios con split separado por dominio.

## Capacidades

- Clasificacion de texto en 7 clases (etiquetadas de 0 a 6) a nivel de segmento.
- Especializacion en contenido en vietnamita del ambito de seguridad de dominios.
- Funciona como encoder discriminativo: no genera texto ni razonamiento libre.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de pensamiento (thinking), vision, audio ni otras modalidades.
- No se documenta soporte multilingue mas alla del vietnamita.

## Casos de uso

- Moderacion o analisis de contenido de dominios en vietnamita: el modelo clasifica segmentos de texto en 7 categorias y puede integrarse en pipelines de filtrado o etiquetado automatico donde interese una unica pasada de 256 tokens.
- Sistemas de alerta temprana de seguridad de dominios: dado un segmento extraido de un dominio (descripciones, cadenas de texto asociadas), asignar la clase correspondiente para priorizar revisiones manuales.
- Clasificacion a nivel de segmento en corpus web: con 256 tokens por segmento, es adecuado para tareas de extraccion y etiquetado de contenido almacenado en bases de datos o archivos de registro.
- Generacion de etiquetas para entrenamiento posterior: el modelo puede usarse como anotador debil para construir datasets de mayor tamano, siempre revisando las clases con bajo F1 (clases 0 y 1).
- Investigacion reproducible sobre generalizacion entre dominios: el split domain-disjoint permite reutilizar el modelo como linea base en experimentos de evaluacion fuera de dominio.
- Despliegue ligero en entornos con restricciones de memoria: 135 millones de parametros y peso safetensors de ~0,5 GB permiten inferencia en CPU o GPU modesta para aplicaciones de clasificacion en lote.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test separado por dominio (domain-disjoint held-out set):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9508 |
| Macro F1 | 0,7568 |
| Weighted F1 | 0,9496 |
| Mejor val Macro F1 | 0,7738 |

F1 por clase en test:

| Clase | F1 |
|---|---:|
| Clase 0 | 0,2857 |
| Clase 1 | 0,5256 |
| Clase 2 | 0,7500 |
| Clase 3 | 0,9505 |
| Clase 4 | 0,8889 |
| Clase 5 | 0,9245 |
| Clase 6 | 0,9721 |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,54 GB solo de pesos, mas activaciones y overhead (aproximadamente 1 a 1,5 GB en secuencias de 256 tokens).
- Entrenamiento o evaluacion en fp16/bf16: pesos de ~0,27 GB; el entrenamiento completo realista puede requerir del orden de 4 a 8 GB con batch pequeno, aunque no se documenta el consumo real.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y en GPU de datacenter (A100, H100) sin problema.
- Opciones de despliegue: no se documentan en la model card. Por formato (safetensors) y arquitectura RoBERTa, es compatible con librerias de transformers, servidores de inferencia tipo TGI o vLLM aunque no se confirme su uso.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| RonTon05/shieldnet-phobert-02-single-task2-7class-s42 | 135.003.655 | 256 tokens | Clasificacion 7 clases (vi) | no disponible | Hugging Face, 0 descargas, 0 likes |
| vinai/phobert-base-v2 (modelo base) | ~135 M | 256 tokens | Encoder preentrenado en vietnamita | no disponible | Hugging Face |
| Otros modelos comparables de clasificacion en vietnamita | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa con alternativas de la misma tarea no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Fuerte desequilibrio de clases: el Macro F1 (0,7568) queda muy por debajo del Accuracy (0,9508) y del Weighted F1 (0,9496); las clases 0 (0,2857) y 1 (0,5256) tienen un rendimiento pobre, por lo que no son fiables en produccion sin revisar.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; es una caveat critica antes de desplegar en productos.
- Idioma unico: solo vietnamita; no se ha validado en otros idiomas ni se documenta comportamiento fuera de dominio linguistico.
- Contexto limitado a 256 tokens: segmentos mas largos requieren truncado o troceado, lo que puede degradar la clasificacion.
- Modelo de investigacion con 0 descargas y 0 likes: sin evidencia de uso en produccion ni validacion externa.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si de errores de clasificacion en clases minoritarias y en dominios fuera de la distribucion de entrenamiento.
- No se documenta calibracion de probabilidades ni umbrales de confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RonTon05/shieldnet-phobert-02-single-task2-7class-s42
- Modelo base: https://huggingface.co/vinai/phobert-base-v2
