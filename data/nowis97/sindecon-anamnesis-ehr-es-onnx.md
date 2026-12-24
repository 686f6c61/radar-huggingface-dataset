# nowis97/sindecon-anamnesis-ehr-es-onnx

## Resumen

SINDECON anamnesis EHR ES ONNX es un clasificador de texto clinico en castellano desarrollado por el usuario nowis97 a partir del modelo base `PlanTL-GOB-ES/bsc-bio-ehr-es` de la Secretaria de Estado de Digitalizacion e Inteligencia Artificial y el Barcelona Supercomputing Center. Su tarea es clasificar segmentos de anamnesis clinica en espanol (con enfasis en el espanol clinico de Chile) para el sistema SINDECON, es decir, ordenar y categorizar automaticamente fragmentos de notas medicas.

Se trata de un RoBERTa biomedical fine-tuneado y posteriormente cuantizado a ONNX INT8 (QUInt8), con el objetivo declarado de permitir inferencia 100 % local en navegador mediante `@huggingface/transformers` u `onnxruntime-web`. Esta orientacion a despliegue en cliente, sin envio de datos a servidores externos, es lo que resulta relevante: encaja en entornos donde los datos clinicos no pueden salir de la organizacion.

El modelo se ha entrenado exclusivamente con datos sinteticos en espanol clinico chileno, sin fichas reales ni PII, y se presenta como herramienta de apoyo al ordenamiento de notas clinicas, no como sistema de diagnostico. El repositorio ocupa 0,3 GB y acumula 55 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder, base de `PlanTL-GOB-ES/bsc-bio-ehr-es`) |
| Parametros totales | no disponible (modelo base de tipo RoBERTa; el repo pesa 0,3 GB en ONNX) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX INT8 (QUInt8) |
| Idiomas soportados | espanol (variante clinica chilena en los datos de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuantizado INT8) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un encoder RoBERTa heredado de `PlanTL-GOB-ES/bsc-bio-ehr-es`, un modelo preentrenado sobre corpus biomedical y de historias clinicas en espanol del proyecto BSC/PlanTL. Sobre esa base se ha realizado un fine-tuning de clasificacion de texto para la tarea de anamnesis de SINDECON, y el resultado se ha exportado y cuantizado a ONNX INT8 (QUInt8) para ejecucion en navegador.

El entrenamiento utilizo exclusivamente datos sinteticos de espanol clinico chileno, sin fichas reales ni informacion personal identificable. El autor publica parametros de calibracion en `sindecon_meta.json`: temperatura T = 0,49605, umbral minimo `min_score` = 0,45 y margen minimo `min_margin` = 0,12. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (ambas no disponibles).

## Capacidades

- Clasificacion de segmentos de anamnesis clinica en espanol (pipeline `text-classification`).
- Apoyo al ordenamiento y categorizacion de notas clinicas, segun el uso declarado por el autor.
- Inferencia 100 % local en navegador con `@huggingface/transformers` y `onnxruntime-web`.
- Salida con puntuacion calibrada (post-temperatura) y umbrales configurables, lo que permite descartar predicciones de baja confianza.
- Procesamiento de espanol clinico con variante chilena procedente de datos sinteticos.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Ordenamiento de notas clinicas en un HIS/EMR: el clasificador puede etiquetar segmentos de anamnesis para reconstruir la estructura de la nota dentro de un sistema tipo SINDECON, reduciendo la revision manual previa a la consulta.
- Triage documental en atencion primaria: dado un bloque de texto libre generado durante la consulta, el modelo asigna una categoria con umbrales `min_score` y `min_margin` para separar fragmentos con confianza suficiente de los que requieren revision humana.
- Despliegue en navegador con privacidad de datos: al ejecutarse en ONNX INT8 local, permite procesar anamnesis en el cliente sin enviar texto clinico a servidores externos, lo que facilita el cumplimiento de requisitos de proteccion de datos.
- Etiquetado previo en proyectos de investigacion: puede usarse para preclasificar corpus sinteticos o anonimizados antes de un etiquetado humano, acelerando la construccion de datasets clinicos.
- Filtrado previo en pipelines de extraccion de informacion: como etapa anterior a un NER o a un LLM, clasifica y ordena segmentos para que el extractor reciba secciones coherentes.
- Sistemas de soporte a la documentacion clinica en entornos con recursos limitados: el formato ONNX INT8 permite ejecutar la inferencia en CPU o en dispositivos modestos, sin GPU dedicada ni infraestructura de servidor de modelos.
- Comparacion de rendimiento contra heuristicas: los resultados frente a `rules_baseline` permiten justificar la sustitucion de reglas por un clasificador aprendido en el mismo corpus.

## Benchmarks y rendimiento

| Split | Motor | Macro-F1 | Accuracy | ECE (post-T) |
|---|---|---:|---:|---:|
| `test.jsonl` | Modelo ONNX/PyTorch | 0.9031 | 0.9025 | 0.0238 |
| `test.jsonl` | `rules_baseline` | 0.3575 | 0.3765 | - |
| `adversarial.jsonl` | Modelo ONNX/PyTorch | 0.8658 | 0.8905 | 0.0294 |
| `adversarial.jsonl` | `rules_baseline` | 0.1441 | 0.0952 | - |

No hay comparaciones publicadas frente a otros modelos de la misma tarea; los datos disponibles solo contrastan el modelo frente a una linea base de reglas.

## Requisitos de hardware

- El modelo esta cuantizado a ONNX INT8 (QUInt8), lo que reduce el peso del repositorio a 0,3 GB; el peso en memoria de los pesos seria en torno a 0,3 GB (estimacion a partir del tamano del repo, no confirmada por el autor).
- VRAM estimada para inferencia en GPU: no disponible en la informacion proporcionada; en CPU el consumo de RAM se corresponde aproximadamente con el tamano cuantizado.
- GPU recomendadas: no aplica de forma especifica; el objetivo declarado es la ejecucion local en navegador mediante `onnxruntime-web`.
- Cabe en GPU de consumo: si, en cualquier GPU con ONNX Runtime disponible, y especialmente en CPU y navegador; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime Web (`onnxruntime-web`), `@huggingface/transformers` en navegador, y ONNX Runtime en Python para servidor; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un encoder de clasificacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| nowis97/sindecon-anamnesis-ehr-es-onnx | RoBERTa cuantizado ONNX INT8 | no disponible | no disponible | Apache 2.0 | Macro-F1 0.9031 en `test.jsonl` |
| PlanTL-GOB-ES/bsc-bio-ehr-es | RoBERTa biomedical espanol (base) | no disponible | no disponible | no disponible en la informacion | no disponible |
| Heuristica `rules_baseline` (referencia del autor) | Reglas | no aplica | no aplica | no disponible | Macro-F1 0.3575 en `test.jsonl` |

No hay datos suficientes para comparar frente a otros clasificadores clinicos en espanol.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos en espanol clinico chileno: el comportamiento sobre notas clinicas reales, con otras variantes de espanol o con terminologia institucional distinta, no esta validado.
- El propio autor advierte de que la herramienta es de apoyo al ordenamiento de notas clinicas y no reemplaza el criterio medico ni realiza diagnostico; no debe usarse para decisiones clinicas autonomas.
- Riesgo de alucinacion: al ser un clasificador, no genera texto, pero puede asignar categorias incorrectas con puntuaciones confiables; los umbrales `min_score` (0,45) y `min_margin` (0,12) y la temperatura (0,49605) son parte del contrato de uso y deben respetarse.
- La calibracion (ECE 0,0238 en test y 0,0294 en adversarial) se midio sobre los splits sinteticos del autor; no hay garantia de que se mantenga en datos reales.
- No se documentan sesgos especificos, pero la dependencia de datos sinteticos introduce el sesgo propio del generador de esos datos.
- Restricciones de licencia: Apache 2.0, heredada del modelo base `PlanTL-GOB-ES/bsc-bio-ehr-es`, permite uso comercial con atribucion y aviso de licencia.
- Al ser un clasificador de una tarea concreta (anamnesis de SINDECON), no sirve como modelo generativo ni para preguntas y respuestas clinicas.
- El modelo tiene un uso muy reducido (55 descargas, 0 likes) y una antiguedad de dos dias en el momento de la consulta; no existe validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nowis97/sindecon-anamnesis-ehr-es-onnx
- Modelo base: https://huggingface.co/PlanTL-GOB-ES/bsc-bio-ehr-es
- Paper del modelo base: no disponible
- Blog o demo del autor: no disponible
- Repositorio de codigo de SINDECON: no disponible
