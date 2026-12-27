# nowis97/sindecon-anamnesis-ehr-es-onnx

## Resumen
`sindecon-anamnesis-ehr-es-onnx` es un clasificador de texto clínico en español desarrollado por el usuario `nowis97` para el proyecto SINDECON. Se obtiene mediante fine-tuning de `PlanTL-GOB-ES/bsc-bio-ehr-es`, un modelo RoBERTa entrenado sobre historiales clínicos en español por el Barcelona Supercomputing Center (PlanTL-GOB-ES), y se distribuye cuantizado a ONNX INT8 (QUInt8) para permitir inferencia totalmente local en navegador mediante `@huggingface/transformers` u `onnxruntime-web`.

Su tarea es clasificar segmentos de anamnesis en español clínico chileno, es decir, ordenar y etiquetar notas clínicas de forma automática como apoyo a la documentación médica. No es un modelo generativo ni de diagnóstico: funciona como clasificador de etiquetas con umbrales calibrados (`min_score = 0.45`, `min_margin = 0.12`) y un factor de temperatura `T = 1.108` definidos en `sindecon_meta.json`.

Es relevante por su enfoque de despliegue: un modelo base de tipo RoBERTa en su versión encuadrada en el ámbito biomédico español, convertido a ONNX INT8 (repo de 0.4 GB), orientado a ejecutarse íntegramente en el cliente sin envío de datos a servidores, algo especialmente relevante en contextos sanitarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder transformer) derivado de `PlanTL-GOB-ES/bsc-bio-ehr-es` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX INT8 (QUInt8) |
| Idiomas soportados | es (español, con enfasis en español clínico chileno) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
El modelo parte de `PlanTL-GOB-ES/bsc-bio-ehr-es`, un encoder basado en RoBERTa preentrenado por BSC/PlanTL-GOB-ES sobre corpus de historiales clínicos en español. Sobre esa base se aplico fine-tuning para la tarea concreta de clasificacion de segmentos de anamnesis en el dominio SINDECON, con datos sinteticos en espanol clinico chileno complementados con 390 clausulas reales revisadas manualmente procedentes de CodiEsp (CC BY 4.0, BSC TeMU / SciELO, Zenodo 3837305), sin PII.

Tras el entrenamiento, el modelo se convirtio a ONNX y se cuantizo a INT8 QUInt8 para reducir el tamano y habilitar ejecucion local en navegador. La model card describe un proceso de calibracion de la salida con temperatura `T = 1.108`, umbral minimo `min_score = 0.45`, margen minimo `min_margin = 0.12` y contexto posicional activado (`use_context = true`). No se detalla el numero exacto de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO, algo poco habitual en un clasificador de este tipo.

## Capacidades
- Clasificacion de texto clinico: etiqueta segmentos de anamnesis en espanol clinico chileno.
- Texto de apoyo para ordenamiento de notas clinicas y categorizacion de dominios de la anamnesis.
- Estandarizacion y apoyo al ordenamiento de notas clinicas como herramienta de soporte documental.
- Inferencia local en navegador mediante ONNX Runtime Web y `@huggingface/transformers`.
- Salidas calibradas con puntuaciones sujetas a umbrales (`min_score`, `min_margin`) para discriminar predicciones fiables.
- Salidas calibradas con puntuaciones sujetas a umbrales (`min_score`, `min_margin`) para discriminar predicciones fiables.
- Capacidad mono-idioma: espanol; no se indica soporte multilingue.
- No es un modelo generativo: no realiza chat, tool calling ni razonamiento multi-paso.

## Casos de uso
- Ordenamiento de notas clinicas en entornos con requisitos de privacidad: al ejecutarse 100% en el navegador del profesional mediante ONNX INT8, no requiere enviar datos de pacientes a un servidor, lo que ayuda a cumplir politicas de minimizacion de datos en contextos sanitarios como el chileno.
- Clasificacion de segmentos de anamnesis en aplicaciones de documentacion clinica: el modelo asigna etiquetas a fragmentos individuales con umbrales calibrados, y el sistema puede descartar automaticamente predicciones con baja confianza o bajo margen.
- Prellenado de formularios clinicos estructurados a partir de texto libre: los desarrolladores pueden enrutar segmentos clasificados hacia campos especificos del formulario y reservar solo los casos ambiguos para revision humana.
- Revision y auditoria de historiales: integrado en un visor de registros clinicos, el modelo puede etiquetar de forma retroactiva fragmentos de anamnesis y ayudar a detectar secciones vacias o mal clasificadas.
- Prototipado rapido de asistentes de historia clinica en dispositivos de baja capacidad: dado que el repositorio ocupa 0.4 GB en formato ONNX INT8, se puede desplegar en portatiles sin GPU y ofrecer un ordenamiento basico de notas sin infraestructura de inferencia.
- Soporte a sistemas de triaje documental: combinado con reglas o baselines, puede priorizar notas con mayor valor informativo, con mejora sustancial frente al `rules_baseline` en los splits reportados.
- Investigacion sobre procesamiento de lenguaje natural clinico en espanol: sirve como referencia reproducible (con datos de CodiEsp y split adversarial) para estudios de robustez de clasificadores clinicos en espanol.

## Benchmarks y rendimiento
Los datos publicados en la model card:

| Split | Motor | Macro-F1 | Accuracy | ECE (post-T) |
|---|---|---:|---:|---:|
| `test.jsonl` | Modelo ONNX/PyTorch | 0.9187 | 0.9159 | 0.0334 |
| `test.jsonl` | `rules_baseline` | 0.3575 | 0.3765 | - |
| `adversarial.jsonl` | Modelo ONNX/PyTorch | 0.8928 | 0.9143 | 0.0289 |
| `adversarial.jsonl` | `rules_baseline` | 0.1441 | 0.0952 | - |
| `real_eval.jsonl` | Modelo ONNX/PyTorch | 0.8754 | 0.8699 | 0.0650 |
| `real_eval.jsonl` | `rules_baseline` | 0.4097 | 0.3659 | - |

Las metricas muestran un comportamiento estable entre los tres splits, con un descenso moderado en `real_eval.jsonl`, cuyo ECE (0.0650) es notablemente superior al de los splits sintetico y adversarial. No se han publicado resultados de benchmarks en la informacion disponible sobre `MMLU`, `HumanEval`, `GSM8K` ni datasets similares de clasificacion.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el repo completo ocupa 0.4 GB en ONNX INT8, lo que sugiere un modelo de escala "base" en torno a 100-125M de parametros, pero la cifra exacta no esta indicada. Para inferencia en GPU se requeririan del orden de 0.5-1 GB incluyendo overheads de runtime.
- GPU recomendadas: no especificadas; por tamano, el modelo cabe en GPU consumer de gama baja-media (RTX 3060, RTX 4060) sin problemas. No equivale a necesidad de A100/H100.
- Cabe en consumer GPU: si, dada la cuantizacion INT8 y un repo de 0.4 GB.
- Cabe en CPU: si, disenado para inferencia local en navegador con `onnxruntime-web`; en CPU la latencia por segmento sera del orden de milisegundos a decenas de milisegundos segun el dispositivo, aunque esta cifra no se publica.
- Opciones de despliegue: `onnxruntime-web` / `@huggingface/transformers` en navegador, ONNX Runtime en local, y Python con `optimum` o `transformers` si se exporta/usa el modelo base.
- Latencia y throughput estimados: no disponibles en la documentacion. El uso previsto por segmento es por bloque de texto, no por lote alto.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| `nowis97/sindecon-anamnesis-ehr-es-onnx` | Clasificador RoBERTa ONNX INT8 | no disponible | no disponible | Macro-F1 0.8754-0.9187 en splits propios | Apache 2.0 |
| `PlanTL-GOB-ES/bsc-bio-ehr-es` | Encoder RoBERTa biomedico espanol (modelo base) | no disponible en la informacion | no disponible | no disponible | Apache 2.0 |
| `PlanTL-GOB-ES/bsc-bio-ehr-es` fine-tuned `NER` o `text-classification` equivalentes | Encoder RoBERTa biomedico espanol | no disponible | no disponible | no disponible | Apache 2.0 |
| `apache-2.0` | Clasificadores clinicos espanol basados en BETO/MARIA | no disponible | no disponible | no disponible | Apache 2.0 |

La comparativa directa con modelos publicados de clasificacion de anamnesis en espanol no esta disponible en la informacion proporcionada. El `rules_baseline` interno es el unico punto de referencia con cifras: el modelo supera el baseline en Macro-F1 en 0.47-0.75 puntos segun split.

## Limitaciones y advertencias
- No sustituye el criterio medico ni realiza diagnostico: la propia model card indica que es una herramienta de apoyo al ordenamiento de notas clinicas.
- Dependencia del espanol clinico chileno: el entrenamiento se realizo en dominios y variedades chilenos, y no se documenta su generalizacion a otras variedades del espanol.
- Datos de entrenamiento predominantemente sinteticos: con solo 390 clausulas reales revisadas manualmente de CodiEsp, el riesgo de sobreajuste al estilo sintetico no puede descartarse; el split `real_eval.jsonl` muestra el peor comportamiento y peor calibracion.
- Calibracion imperfecta en datos reales: ECE de 0.0650 en `real_eval.jsonl`, casi el doble que en los splits sintetico y adversarial.
- La salida debe filtrarse con los umbrales publicados (`min_score = 0.45`, `min_margin = 0.12`); usarla sin ellos puede mostrar falsos positivos.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial y modificacion, pero conviene revisar los terminos de CodiEsp (CC BY 4.0) y la documentacion de atribucion que proceda.
- No se documentan sesgos especificos, longitud maxima real de tokens soportada, ni si el modelo maneja texto con abreviaturas clinicas extremadamente raras.
- Riesgo de alucinacion: al ser un clasificador, no genera texto, pero si puede asignar etiquetas erroneas con alta confianza en segmentos fuera de distribucion; el modo de fallo no es alucinacion de texto sino clasificacion incorrecta.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No se publican datos sobre robustez ante errores tipograficos, negaciones clinicas o abreviaturas no vistas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nowis97/sindecon-anamnesis-ehr-es-onnx
- Modelo base: https://huggingface.co/PlanTL-GOB-ES/bsc-bio-ehr-es
- Dataset CodiEsp en Zenodo (identificador 3837305, citado en la model card): https://zenodo.org/record/3837305
- `@huggingface/transformers`: https://www.npmjs.com/package/@huggingface/transformers
- `onnxruntime-web`: https://www.npmjs.com/package/onnxruntime-web
- Repositorio SINDECON: no disponible
