# TEDI-AI/GLM-LORA

## Resumen

GLM-LORA es un adaptador LoRA publicado por TEDI-AI sobre el modelo base ATH-MaaS/OvisOCR3, un modelo multimodal orientado a OCR. El adaptador está especializado en una tarea muy concreta: convertir imágenes de testigos de sondeo (borehole logs, registros geológicos de perforación) en representaciones JSON estructuradas. El repositorio se distribuye como pesos PEFT en formato safetensors bajo licencia Apache 2.0.

El modelo no es un modelo fundacional independiente, sino un ajuste fino de bajo rango que debe cargarse junto al modelo base OvisOCR3. Su relevancia es acotada: cubre un nicho técnico (digitalización de registros de perforación en el ámbito de ingeniería geotécnica y minera) donde los pipelines de OCR genéricos suelen fallar por la naturaleza tabular y la simbología específica de estos documentos.

La información pública disponible es muy limitada. La model card está mayoritariamente en vietnamita y remite a subdirectorios con README específicos por ejecución de entrenamiento. No se publican especificaciones de arquitectura del adaptador, número de parámetros entrenados, composición del dataset ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base multimodal OvisOCR3 |
| Parametros totales | no disponible (adaptador LoRA; el total corresponde al modelo base, no publicado en esta ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se publican en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (la model card está en vietnamita; no se declaran idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (Low-Rank Adaptation) entrenado mediante la librería PEFT sobre el modelo base ATH-MaaS/OvisOCR3. No se dispone de información sobre el rango del adaptador, las capas objetivo, el learning rate, el número de pasos ni el tamaño del dataset de entrenamiento. La model card menciona que cada ejecución de entrenamiento se organiza en un directorio con fecha (fecha vietnamita al inicio del entrenamiento) y que cada directorio contiene su propio README con la tabla de métricas y las instrucciones de uso; el único directorio referenciado es `2026-12-08_ovis_0812_moi/`.

La tarea de entrenamiento es la transcripción estructurada de imágenes de testigos de sondeo a JSON, lo que implica aprendizaje de layout, simbología geológica y campos tabulares específicos del dominio. No se documentan técnicas de RLHF, DPO ni innovaciones de decodificación.

## Capacidades

- Conversión de imágenes de registros de perforación (borehole logs) a JSON estructurado.
- Reconocimiento óptico de caracteres (OCR) sobre documentos técnicos del dominio geotécnico.
- Extracción de campos tabulares y simbología específica de testigos de sondeo.
- Capacidades generales heredadas del modelo base OvisOCR3 (OCR multimodal), no documentadas en esta ficha.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; la model card está en vietnamita pero no se declaran idiomas soportados.
- Modo thinking, visión general, audio: no documentado (el modelo base es multimodal de OCR, pero el adaptador está especializado en una única tarea).

## Casos de uso

- Digitalización de archivos geotécnicos: convertir escaneos de testigos de sondeo en JSON para su ingestión en bases de datos de proyectos de ingeniería civil y minería, evitando la transcripción manual.
- Migración de datos históricos: procesar lotes de registros de perforación antiguos en papel para poblar sistemas de información geológica.
- Control de calidad de sondeos: extraer campos estructurados (profundidad, litología, descripción) y compararlos automáticamente con los datos de campo registrados.
- Automatización de informes técnicos: generar entradas JSON que alimenten generadores de informes geotécnicos o visores de secciones estratigráficas.
- Integración en pipelines de exploración minera: extraer datos de campañas de perforación para modelos de recursos o visualización 3D.
- Archivado y búsqueda: indexar registros de sondeo en formato JSON para permitir búsquedas por litología, profundidad o tipo de material.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende enteramente del modelo base OvisOCR3, cuyas especificaciones no se detallan en esta ficha. El adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: no disponible para el adaptador; para el modelo base habría que consultar la documentación de ATH-MaaS/OvisOCR3.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT (transformers + peft). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada adaptadores LoRA comparables para la tarea específica de conversión de borehole logs a JSON, ni se dispone de datos de rendimiento del modelo base OvisOCR3 que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Especialización extrema: el adaptador está entrenado para una única tarea (borehole logs a JSON) y no debe esperarse un comportamiento generalista.
- Dependencia del modelo base: requiere cargar ATH-MaaS/OvisOCR3; el adaptador por sí solo no es funcional.
- Documentación insuficiente: no se publican métricas, tamaño del dataset, hiperparámetros ni evaluación, lo que impide validar su calidad antes de desplegarlo.
- Idiomas: no se declaran idiomas soportados; la model card en vietnamita sugiere un contexto de entrenamiento vietnamita, con posible sesgo hacia ese idioma y formato documental.
- Riesgo de alucinación: como todo modelo generativo aplicado a OCR estructurado, puede inventar valores de campos ausentes o mal interpretados; se recomienda validación posterior y umbrales de confianza.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base OvisOCR3, que puede imponer restricciones adicionales.
- Fecha de creación futura (2026-12-01) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo en producción.
- Tamaño del repositorio (149.1 GB) desproporcionado para un adaptador LoRA típico: revisar qué contiene realmente el repo antes de descargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/TEDI-AI/GLM-LORA
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- Directorio de entrenamiento referenciado: `2026-12-08_ovis_0812_moi/README.md` (dentro del repositorio de Hugging Face)
