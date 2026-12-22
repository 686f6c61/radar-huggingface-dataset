# zelusmeetai/Bienenelfe-Mini-12B-onemunanoyo-Q4_0-GGUF

## Resumen

Bienenelfe-Mini-12B-onemunanoyo-Q4_0-GGUF es una cuantizacion pura en Q4_0, en formato GGUF, del modelo Bienenelfe-Mini-Abliterated, publicado por el usuario zelusmeetai en Hugging Face. Se trata de un derivado de un modelo base de aproximadamente 11.924.513.024 parametros (unos 12B), orientado a inferencia en dispositivo (on-device) mediante llama.cpp. El repositorio contiene un unico archivo de pesos de 6.780.843.232 bytes (aproximadamente 6,8 GB).

La motivacion declarada por el autor es tecnica: el backend Qualcomm Hexagon (NPU) de llama.cpp y las pruebas automaticas de GPU requieren pesos por bloques en Q4_0, mientras que los GGUF publicados del modelo original mezclan otros tipos de cuantizacion. Esta version reempaqueta todos los pesos cuantizables en Q4_0 para garantizar compatibilidad con esos backends. El proceso se realizo con `llama-quantize --allow-requantize --pure` a partir del archivo Q4_K_M del modelo base, usando la release b13368 de llama.cpp.

El modelo se distribuye bajo licencia Apache-2.0 y esta pensado para despliegues conversacionales locales con llama.cpp, con un tamano de archivo que permite ejecutarlo en equipos de consumo con suficiente memoria. No se dispone de informacion publicada sobre arquitectura interna, datos de entrenamiento ni evaluaciones de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer, no confirmado en la informacion) |
| Parametros totales | 11.924.513.024 (aproximadamente 12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 pura (todos los pesos cuantizables en Q4_0) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico archivo de 6.780.843.232 bytes) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo original (tipo de transformer, atencion, normalizacion, etc.) ni sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO. La model card del repositorio solo documenta el proceso de cuantizacion.

El unico detalle tecnico documentado es el pipeline de conversion: se parte del archivo `Bienenelfe-Mini-Abliterated-Q4_K_M.gguf` del repositorio `onemunanoyo/Bienenelfe-Mini-Abliterated-GGUF` (commit `d4934195a00dde3f22d2972afb61d85bd13df94f`, SHA-256 `2729e6d96eaedf1db91b36145f717c72157a8873aebfddb786f86178ff137cc0`) y se recuantiza con `llama-quantize --allow-requantize --pure` de llama.cpp release b13368. El resultado es un GGUF con todos los bloques cuantizables en Q4_0, requisito del backend Qualcomm Hexagon (NPU) y de las pruebas automaticas de GPU de llama.cpp. El nombre "Abliterated" sugiere que el modelo base ha sido sometido a un proceso de ablacion de rechazos, pero no hay documentacion en la informacion disponible que lo confirme ni describa el metodo.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y la etiqueta `endpoints_compatible` indican uso en chat multi-turno.
- Inferencia on-device: disenado para ejecutarse localmente con llama.cpp, incluido el backend NPU Qualcomm Hexagon.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con APIs de inferencia compatibles con llama.cpp.
- Razonamiento, codigo, matematicas, vision, audio: no disponible; no hay informacion que confirme estas capacidades.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Modo de razonamiento (etiquetas think): no disponible.

## Casos de uso

- Asistente conversacional local en portatil o sobremesa: con 6,8 GB de archivo y cuantizacion Q4_0, el modelo puede cargarse en llama.cpp en equipos con 8-16 GB de RAM o VRAM y gestionar conversaciones multi-turno sin conexion a la nube.
- Despliegue en dispositivos con NPU Qualcomm Hexagon: es el caso de uso explicito del autor; el formato Q4_0 puro permite usar el backend Hexagon de llama.cpp en plataformas Snapdragon.
- Pruebas y validacion de backends de llama.cpp: el archivo sirve como referencia reproducible (SHA-256 publicado) para las pruebas automaticas de GPU y NPU del proyecto llama.cpp.
- Prototipado rapido de aplicaciones de chat: la etiqueta `endpoints_compatible` facilita exponer el modelo mediante servidores compatibles con la API de llama.cpp para demos internas.
- Evaluacion de cuantizacion: permite comparar la calidad de Q4_0 pura frente al Q4_K_M original en tareas conversacionales, aunque no hay benchmarks publicados para respaldar la comparacion.
- Integracion en pipelines de inferencia offline: al ser un unico archivo GGUF con licencia Apache-2.0, puede empaquetarse en contenedores o imagenes para entornos sin acceso a red.
- Base para ajuste fino o experimentacion: la licencia permisiva permite derivar versiones propias, siempre que se respeten las condiciones de Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 6,8 GB solo para los pesos en Q4_0; con overhead de contexto y buffers de llama.cpp, se recomienda un minimo de 8 GB de memoria unificada o VRAM.
- GPU recomendadas: no hay datos especificos del autor; por tamano, encaja en GPUs de consumo con 8 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante) y en GPUs de datacenter (A100, H100) sin problema de capacidad.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM; en 8 GB exactos el margen para contexto sera reducido.
- Opciones de despliegue: llama.cpp (incluido el backend Qualcomm Hexagon NPU), servidores compatibles con endpoints de llama.cpp; Ollama y vLLM no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Bienenelfe-Mini-12B Q4_0 (este) | ~12B | no disponible | Q4_0 pura | Apache-2.0 | Derivado de Bienenelfe-Mini-Abliterated Q4_K_M |
| Bienenelfe-Mini-Abliterated-GGUF (base) | ~12B | no disponible | Q4_K_M y otras mezcladas | Apache-2.0 (segun model card) | Fuente de la recuantizacion |
| Otros modelos de ~12B en GGUF | ~12B | variable | Q4_0, Q4_K_M, etc. | variable | No se dispone de datos concretos para comparar en la informacion proporcionada |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentacion sobre sesgos del modelo base ni del proceso de ablacion.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni analisis publicados.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en el Hub ni en la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y avisos de licencia; el archivo `LICENSE` del repositorio contiene el texto canonico.
- Perdida de calidad por recuantizacion: el archivo se obtiene recuantizando un Q4_K_M a Q4_0 pura, lo que puede degradar la calidad respecto al original; no hay evaluaciones que cuantifiquen esa perdida.
- Trazabilidad limitada: no se documenta el modelo fundacional original, los datos de entrenamiento ni el metodo de "abliteration", lo que dificulta auditar su comportamiento en produccion.
- Adopcion baja: 485 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de soporte de la comunidad.
- Uso en produccion: al no haber benchmarks, contexto documentado ni garantias de calidad, se recomienda validacion propia antes de desplegarlo en entornos criticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/Bienenelfe-Mini-12B-onemunanoyo-Q4_0-GGUF
- Modelo base (GGUF): https://huggingface.co/onemunanoyo/Bienenelfe-Mini-Abliterated-GGUF
- Proyecto llama.cpp (herramienta de cuantizacion): no se proporciona URL en la informacion disponible
