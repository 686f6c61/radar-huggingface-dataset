# Rickychem0701/orgchem-mech

## Resumen

orgchem-mech es un conjunto de pesos de inferencia publicado por Rickychem0701 para la prediccion de reacciones organicas y mecanismos de reaccion. Segun la model card, se trata de los artefactos del denominado "QEM-Flow forward organic reaction and mechanism predictor", que incluye modelos de inferencia de niveles L4, L5 y L6 junto con modelos de ranking utilizados por el proyecto local del autor. El repositorio esta pensado como distribucion de pesos; el codigo y los scripts de evaluacion se alojan en un repositorio de GitHub externo.

El modelo se enmarca en el ambito de la quimica computacional aplicada, con etiquetas que apuntan a prediccion de reacciones, prediccion de mecanismos y uso de RDKit. El repositorio tiene un tamano de 1,2 GB y se distribuye con licencia MIT, lo que facilita su reutilizacion tanto en investigacion como en desarrollos comerciales.

La informacion publica disponible es muy limitada: no se detallan la arquitectura interna, el numero de parametros, la longitud de contexto ni los datos de entrenamiento. Esta ficha recoge exclusivamente lo que puede verificarse en la model card y en los metadatos de Hugging Face, indicando de forma explicita los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefactos de inferencia L4, L5 y L6 mas modelos de ranking) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la documentacion disponible. La model card unicamente indica que el repositorio contiene pesos de inferencia organizados en tres niveles (L4, L5 y L6) y modelos de ranking asociados al predictor "QEM-Flow forward organic reaction and mechanism predictor". El nombre "Flow" podria sugerir el uso de modelos generativos de flujo, pero no se confirma en la informacion proporcionada.

Tampoco se detallan los datos de entrenamiento: no hay referencias al numero de tokens, a la composicion del corpus, ni a si se emplearon tecnicas de alineacion como RLHF o DPO. El repositorio incluye un fichero `manifest_hf.json` que registra los hashes SHA-256 de los ficheros principales de la release, lo que permite verificar la integridad de las descargas.

## Capacidades

- Prediccion de reacciones organicas: el modelo esta disenado para anticipar productos de reacciones quimicas organicas.
- Prediccion de mecanismos de reaccion: segun la model card, cubre tambien la prediccion de mecanismos, no solo de productos finales.
- Integracion con RDKit: la etiqueta `rdkit` indica que el flujo de trabajo esta pensado para combinarse con esta libreria de quimioinformatica para la manipulacion de moleculas.
- Modelos de ranking: el repositorio incluye modelos de ranking que probablemente se usan para ordenar o filtrar candidatos generados por los modelos de inferencia.
- Artefactos multi-nivel (L4, L5, L6): la existencia de tres niveles sugiere distintos compromisos entre coste computacional y calidad de prediccion, aunque no se detalla su significado.
- Formatos de despliegue: se distribuyen pesos en safetensors y ONNX, lo que facilita la inferencia en entornos Python y en runtimes ONNX.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible.

## Casos de uso

- Prediccion de productos de reaccion en sintesis organica: el modelo puede recibir reactivos y condiciones y devolver los productos probables, lo que resulta util para planificar rutas sinteticas antes de ejecutar experimentos en laboratorio.
- Elucidacion de mecanismos de reaccion: en docencia o investigacion, el modelo puede proponer mecanismos plausibles que ayuden a interpretar resultados experimentales o a preparar material didactico.
- Filtrado de candidatos en pipelines de descubrimiento: los modelos de ranking incluidos permiten ordenar propuestas generadas por otros modulos y priorizar las mas verosimiles.
- Integracion en flujos quimioinformaticos con RDKit: al estar etiquetado para RDKit, el modelo puede insertarse en scripts que ya manipulan moleculas con esta libreria, por ejemplo para preprocesar estructuras y lanzar predicciones por lotes.
- Despliegue en entornos con restricciones de runtime: la disponibilidad de pesos ONNX permite ejecutar la inferencia en entornos donde no se dispone de PyTorch o donde se prefiere un runtime ligero.
- Prototipado academico y reproduccion de experimentos: con licencia MIT y hashes de integridad publicados, el modelo es adecuado para trabajos de investigacion que necesiten reproducir o comparar predicciones.
- Verificacion de integridad en produccion: el fichero `manifest_hf.json` permite validar que los pesos descargados no han sido alterados, algo relevante en pipelines automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (1,2 GB) incluye todos los artefactos (L4, L5, L6 y modelos de ranking), por lo que la VRAM necesaria depende del subconjunto que se cargue en memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del repositorio sugiere que los pesos individuales podrian caber en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: al distribuirse en ONNX y safetensors, es compatible con ONNX Runtime y con frameworks Python que carguen safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| orgchem-mech | no disponible | no disponible | Prediccion de reacciones y mecanismos organicos | MIT | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con otros modelos de prediccion de reacciones organicas.

## Limitaciones y advertencias

- Ausencia de documentacion tecnica: no se detallan arquitectura, parametros, contexto ni datos de entrenamiento, lo que dificulta evaluar su idoneidad para produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Modelo con cero descargas y cero likes: no existe validacion por parte de la comunidad en el momento de redactar esta ficha.
- Ambito restringido: esta especializado en quimica organica; no debe emplearse como modelo de lenguaje general.
- Riesgo de alucinacion quimica: como cualquier predictor especializado, puede generar productos o mecanismos quimicamente invalidos; se recomienda validacion con RDKit o criterio experto.
- Idiomas no declarados: se desconoce si el modelo procesa texto en castellano o solo representaciones quimicas.
- Dependencia de codigo externo: la logica de inferencia y evaluacion vive en un repositorio de GitHub del autor, no en el repositorio de Hugging Face.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar las dependencias externas (RDKit y otras) por si imponen condiciones adicionales.
- Fecha de creacion futura en los metadatos (2026-12-01): conviene verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Rickychem0701/orgchem-mech
- Repositorio de codigo y scripts de evaluacion: https://github.com/Rickyshere/orgchem-mech
- Fichero de manifiesto con hashes SHA-256: https://huggingface.co/Rickychem0701/orgchem-mech/blob/main/manifest_hf.json
