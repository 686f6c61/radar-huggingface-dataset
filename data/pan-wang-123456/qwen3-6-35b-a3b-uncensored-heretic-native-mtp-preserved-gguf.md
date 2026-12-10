# Pan-Wang-123456/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved-GGUF

## Resumen

Este repositorio es un espejo de respaldo (mirror) del modelo `llmfan46/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved-GGUF`, publicado por el usuario Pan-Wang-123456. No se trata de un modelo original: el autor declara explícitamente que solo replica los archivos del repositorio de origen para preservar la disponibilidad de las descargas en caso de que el repositorio original sea retirado o cambie de licencia. La copia corresponde al commit `bb2cf9b41653f8d3d8d057c016acca7f1c596c79` y se realizó el 10 de diciembre de 2026.

Por el nombre se deduce que deriva de un supuesto Qwen3.6 de 35B en arquitectura MoE con 3B de parámetros activos (el sufijo A3B), sometido a un proceso de "uncensoring" o "abliteración" (etiquetado como heretic) y con preservación del mecanismo Native MTP (multi-token prediction). Sin embargo, la model card no aporta ninguna especificación técnica verificable: no documenta arquitectura, contexto, datos de entrenamiento ni benchmarks. El único dato duro disponible es el recuento de parámetros en safetensors del repositorio base, 446.571.248, que no concuerda con los 35B que sugiere el nombre.

La relevancia de esta ficha es por tanto limitada y fundamentalmente descriptiva: sirve para identificar qué contiene el repositorio, qué se puede descargar y qué precauciones tomar, más que para evaluar el modelo en sí. Cualquier uso en producción debería remitirse al repositorio de origen y a la documentación del Qwen3.6 base, que aquí no se incluye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer MoE con MTP nativo) |
| Parametros totales | 446.571.248 según safetensors del repo base; el nombre indica 35B (dato no verificado) |
| Parametros activos | no disponible (el sufijo A3B sugiere 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector multimodal mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M y mmproj BF16) |

## Arquitectura y entrenamiento

No hay información verificable en la documentación proporcionada. El nombre del modelo apunta a una arquitectura Mixture of Experts con aproximadamente 35B de parámetros totales y 3B activos, con soporte de multi-token prediction (MTP) preservado tras el proceso de modificación. El término "heretic" suele asociarse a técnicas de abliteración o fine-tuning orientadas a eliminar los comportamientos de rechazo del modelo base, pero no se documenta el método, el dataset ni el número de tokens empleados.

Tampoco se especifica si hubo RLHF, DPO u otra fase de alineamiento posterior, ni qué versión concreta de Qwen3.6 sirve de base. La presencia de un archivo `mmproj-BF16.gguf` indica que el modelo base incorpora capacidades multimodales (visión), pero no se detalla el codificador visual ni la resolución de imagen soportada.

## Capacidades

- Generación de texto y razonamiento: presumiblemente heredadas del modelo base Qwen3.6, aunque no documentadas.
- Procesamiento de imágenes: la inclusión del proyector multimodal `mmproj-BF16.gguf` sugiere soporte de entrada visual en llama.cpp.
- Multi-token prediction: el nombre indica que se preserva el mecanismo MTP nativo, que puede acelerar la decodificación.
- Comportamiento "uncensored": el proceso heretic busca reducir los rechazos del modelo alineado, lo que afecta a la política de contenido pero no añade capacidades nuevas.
- Tool calling, agentes, multilingüismo y modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de técnicas de abliteración: el modelo permite a investigadores comparar el comportamiento del Qwen3.6 base frente a la variante heretic en tareas sensibles, usando la cuantización Q4_K_M en hardware de consumo.
- Despliegue local con llama.cpp: el archivo GGUF Q4_K_M de 21,78 GB se puede cargar en llama.cpp u Ollama para experimentación offline en una estación de trabajo con GPU de 24 GB o con descarga parcial a CPU.
- Pruebas de inferencia multimodal en local: combinando el GGUF con el proyector mmproj BF16 se pueden hacer experimentos de descripción de imágenes o extracción de información visual sin depender de APIs.
- Investigación sobre MTP: útil para medir el impacto del multi-token prediction en latencia y throughput frente a la decodificación autorregresiva estándar.
- Archivo y preservación: el propósito declarado del repositorio es servir de respaldo si el original desaparece, por lo que encaja en flujos de conservación de artefactos de modelos.
- Prototipado de asistentes sin filtros para investigación de seguridad: permite estudiar cómo responde un modelo sin alineamiento ante prompts adversarios, siempre en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: en torno a 22-24 GB solo para los pesos, más overhead de contexto KV; con 8K de contexto se puede necesitar 26-30 GB en total.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M con contexto moderado; A100 40 GB, L40S o H100 para contextos largos o para el modelo en precisión mayor.
- GPU de consumo: cabe en RTX 3090/4090 con cuantización Q4_K_M y contexto limitado; en GPUs de 16 GB o menos habría que recurrir a offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio; vLLM y TGI requerirían pesos en safetensors, que este repositorio no incluye.
- Latencia y throughput: no disponibles; el MTP podría mejorar la velocidad de decodificación, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este repositorio (espejo) | 446M según safetensors; 35B según nombre | no disponible | apache-2.0 | GGUF Q4_K_M + mmproj |
| Qwen3.6-35B-A3B (base, no verificado) | ~35B totales / ~3B activos | no disponible | no disponible | no disponible |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved-GGUF (origen) | igual | no disponible | apache-2.0 | GGUF en varios niveles |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo "uncensored": el proceso heretic elimina o reduce los mecanismos de rechazo, por lo que puede generar contenido inapropiado, dañino o ilegal; no es apto para aplicaciones de cara al público sin filtros adicionales.
- Discrepancia de parámetros: el recuento de safetensors (446M) no coincide con el nombre (35B), lo que impide confirmar qué modelo se está sirviendo realmente.
- Documentación inexistente: no hay model card técnica, ni datos de entrenamiento, ni evaluación; el riesgo de comportamiento inesperado es alto.
- Licencia apache-2.0 declarada, pero la autoría real y los derechos sobre el modelo base Qwen3.6 no están claros; conviene verificar la licencia del repositorio de origen antes de uso comercial.
- Es un espejo no oficial: el autor no mantiene el modelo ni ofrece soporte; la integridad de los archivos depende del commit copiado.
- Sin datos sobre sesgos, alucinación o cobertura idiomática; no se puede garantizar calidad en producción.
- El uso de un modelo sin alineamiento puede infringir términos de servicio de plataformas y normativas locales.

## Enlaces

- Repositorio espejo: https://huggingface.co/Pan-Wang-123456/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved-GGUF
- Repositorio de origen: https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved-GGUF
- Commit replicado: `bb2cf9b41653f8d3d8d057c016acca7f1c596c79`
