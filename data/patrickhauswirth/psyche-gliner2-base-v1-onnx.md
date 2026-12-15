# patrickhauswirth/psyche-gliner2-base-v1-onnx

## Resumen

`psyche-gliner2-base-v1-onnx` es una exportación a ONNX del modelo `fastino/gliner2-base-v1` (licencia Apache-2.0), realizada por el usuario `patrickhauswirth`. Su propósito es ejecutar tareas de reconocimiento de entidades nombradas (NER) y extracción de relaciones sin depender de PyTorch, empleando únicamente ONNX Runtime. El modelo base está construido sobre la arquitectura GLiNER2, orientada a extracción de información estructurada mediante etiquetas definidas en tiempo de inferencia (zero-shot NER y relation extraction).

La exportación incluye el encoder en dos variantes (int8 cuantizado dinámicamente y fp32) y cuatro cabeceras específicas del modelo (`score`, `classifier`, `count_pred`, `count_embed`), además del tokenizador y un manifiesto con hashes SHA-256. Está pensado para despliegues ligeros en producción donde no se quiera cargar el stack de PyTorch, manteniendo fidelidad numérica respecto al modelo original (verificada sobre 150 registros sintéticos con diferencias de confianza inferiores a 1e-5).

La relevancia actual radica en la creciente demanda de pipelines de extracción de información ejecutables en entornos con recursos limitados (edge, CPU, contenedores mínimos), donde una exportación ONNX int8 reduce el peso y las dependencias sin sacrificar precisión apreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 (encoder transformer con cabeceras de span, clasificación y conteo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (QInt8 dinámico per-channel en MatMul y Gather) y fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), tokenizer.json, manifest.json |

## Arquitectura y entrenamiento

El modelo base `fastino/gliner2-base-v1` emplea la arquitectura GLiNER2, un enfoque de extracción de información basado en un encoder transformer que genera representaciones de spans y las puntúa frente a etiquetas de entidad y relaciones definidas dinámicamente en inferencia. La exportación conserva el encoder y separa las cabeceras en cuatro grafos ONNX independientes: `score.onnx` (puntuación de spans), `classifier.onnx` (clasificación de tipos), `count_pred.onnx` y `count_embed.onnx` (predicción y embedding de conteo de entidades).

La conversión se realizó con `torch.onnx.export` en opset 17 con Dynamo desactivado. La cuantización int8 se aplicó únicamente al encoder mediante cuantización dinámica de ONNX Runtime (QInt8, per-channel, en operadores MatMul y Gather); las cuatro cabeceras permanecen en fp32. No hubo reentrenamiento ni ajuste fino: se trata exclusivamente de conversión de formato y cuantización. La validación se hizo comparando las salidas del modelo ONNX frente al modelo PyTorch original sobre 150 registros sintéticos, obteniendo relaciones y tipo de registro idénticos y confianzas de entidad dentro de 1e-5.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento de entidades nombradas zero-shot: permite definir las etiquetas de entidad en tiempo de inferencia sin reentrenamiento.
- Extracción de relaciones entre entidades detectadas.
- Clasificación de registros y predicción de conteo de entidades (cabeceras `count_pred` y `count_embed`).
- Ejecución sin PyTorch mediante ONNX Runtime, con variante int8 para reducir huella.
- Inferencia en CPU y GPU compatible con ONNX Runtime (proveedores disponibles según plataforma).
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Extracción de entidades en documentos legales o contratos: el modelo permite definir etiquetas como "parte contratante", "fecha" o "importe" en tiempo de inferencia y extraerlas sin reentrenar, ejecutándose en CPU con la variante int8.
- Procesamiento de historiales clínicos: detección de fármacos, diagnósticos y dosis mediante NER zero-shot, con la ventaja de no requerir PyTorch en el entorno hospitalario.
- Análisis de noticias y monitorización de medios: extracción de personas, organizaciones y relaciones entre ellas en pipelines de streaming, usando ONNX Runtime para reducir dependencias y latencia.
- Enriquecimiento de bases de datos CRM: extracción de entidades y relaciones desde correos y notas de contacto para poblar campos estructurados, aprovechando la ligereza del formato ONNX en contenedores pequeños.
- Procesamiento en edge o entornos air-gapped: despliegue del encoder int8 en dispositivos sin GPU y sin stack de PyTorch, útil en entornos industriales o de defensa.
- Construcción de grafos de conocimiento: combinación de NER y extracción de relaciones para generar tripletas (sujeto, relación, objeto) que alimenten un grafo, con la ventaja de definir el esquema de relaciones dinámicamente.
- Filtrado y clasificación de registros: uso de las cabeceras de conteo y clasificación para validar la estructura de documentos extraídos antes de pasarlos a etapas posteriores del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica de validación reportada es la comparación entre el modelo ONNX y el modelo PyTorch original sobre 150 registros sintéticos: relaciones y tipo de registro idénticos, y confianzas de entidad con diferencia inferior a 1e-5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo "base" con encoder transformer y variante int8, se espera que quepa en GPUs consumer, pero no se han publicado cifras concretas.
- GPU recomendadas: no disponible; cualquier GPU compatible con ONNX Runtime (CUDA o ROCm) debería poder ejecutarlo.
- Cabe en GPU consumer: previsiblemente sí, especialmente en la variante int8, aunque no se confirma con datos del autor.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), integrable en servidores de inferencia compatibles con ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| psyche-gliner2-base-v1-onnx | no disponible | no disponible | NER + relation extraction zero-shot | Apache-2.0 | ONNX (int8/fp32) |
| fastino/gliner2-base-v1 | no disponible | no disponible | NER + relation extraction zero-shot | Apache-2.0 | PyTorch (safetensors) |
| GLiNER (versiones previas) | no disponible en la informacion | no disponible | NER zero-shot | Apache-2.0 (segun version) | PyTorch |

La comparativa directa más relevante es con el modelo base `fastino/gliner2-base-v1`, del que esta exportación deriva: misma arquitectura y capacidades, pero con formato ONNX y cuantización int8 opcional, lo que elimina la dependencia de PyTorch. No se dispone de datos de rendimiento comparativo frente a otras alternativas.

## Limitaciones y advertencias

- Al derivar de `fastino/gliner2-base-v1` sin reentrenamiento, hereda cualquier sesgo o limitación del modelo base, que no se detallan en la información disponible.
- La cuantización int8 puede introducir pequeñas degradaciones en la precisión de las puntuaciones; el autor reporta diferencias inferiores a 1e-5 en confianzas de entidad sobre datos sintéticos, pero no se ha validado sobre datos reales.
- No se especifican idiomas soportados; conviene verificar el comportamiento multilingüe antes de usarlo en producción con textos en castellano u otros idiomas.
- Riesgo de alucinación en extracción: como todo modelo de NER/relation extraction, puede producir entidades o relaciones espurias en textos ambiguos o con dominios muy alejados del entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y citar la autoría correspondiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.
- No se proporcionan datos sobre longitud máxima de secuencia, por lo que documentos largos pueden requerir troceado previo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickhauswirth/psyche-gliner2-base-v1-onnx
- Modelo base: https://huggingface.co/fastino/gliner2-base-v1
