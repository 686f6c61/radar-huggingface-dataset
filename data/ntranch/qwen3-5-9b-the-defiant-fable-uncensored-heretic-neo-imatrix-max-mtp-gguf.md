# NTRanch/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF

## Resumen

Este repositorio no contiene un modelo original, sino un espejo (mirror) de un único archivo GGUF procedente de la release upstream de DavidAU. Concretamente, replica sin modificaciones el archivo `Qwen3.5-9B-The-Defiant-Fable-Uncnr-Heretic-NEO-MAX-Q4_K_M.gguf`, de 6.828.993.824 bytes, con hash sha256 `d33db5e583b9c9251402e876443791bc979f12af934bfb0630eadfb456279f84`. El autor declara explícitamente que no se trata de un modelo suyo y que el objetivo es disponer de una copia descargable a largo plazo sin ocupar espacio en su almacenamiento principal.

El modelo subyacente es un Qwen3.5 de 9B (8.953.803.264 parámetros según los metadatos del Hub) afinado por DavidAU bajo la línea "The Defiant Fable Uncensored Heretic NEO IMATRIX MAX MTP", un fine-tune orientado a conversación sin restricciones de contenido y cuantizado con imatrix. La model card del espejo no aporta información sobre arquitectura interna, datos de entrenamiento ni benchmarks; toda la documentación técnica relevante reside en el repositorio upstream.

La relevancia de este repositorio es, por tanto, logística más que técnica: sirve como punto de descarga alternativo de una cuantización Q4_K_M lista para usar con llama.cpp u otros motores compatibles con GGUF. Cualquier evaluación seria del modelo debe hacerse contra la release original de DavidAU, no contra este espejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5; detalles en el repo upstream) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo alojado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (según la model card upstream) |
| Formato de pesos | GGUF |
| Tamano del archivo | 6.828.993.824 bytes (~6,8 GB) |
| Hash sha256 | d33db5e583b9c9251402e876443791bc979f12af934bfb0630eadfb456279f84 |
| Tipo de repositorio | espejo de un solo archivo, sin modificaciones |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna en la documentación de este repositorio. El nombre del modelo base indica que deriva de la familia Qwen3.5, con un fine-tune de DavidAU etiquetado como "The Defiant Fable Uncensored Heretic NEO IMATRIX MAX MTP". El sufijo "IMATRIX" sugiere que la cuantización se generó con una matriz de importancia (imatrix) para mejorar la calidad por bit, y "MTP" aparece en el nombre sin que la model card aclare su significado ni su función.

Tampoco hay datos sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas del fine-tune. El espejo se limita a reproducir el archivo cuantizado; no incluye pesos en precisión completa, tokenizador, configuración ni scripts. Para cualquier detalle de entrenamiento hay que consultar el repositorio de DavidAU.

## Capacidades

- Generación de texto conversacional: el tag `conversational` del Hub y el pipeline declarado apuntan a un uso de diálogo multi-turno.
- Generación de texto sin restricciones de contenido: el fine-tune se presenta como "uncensored" y "heretic", lo que implica la eliminación de filtros de rechazo del modelo base.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que el GGUF puede servirse a través de la infraestructura de Inference Endpoints del Hub.
- Ejecución local: al ser un GGUF Q4_K_M, es cargable en llama.cpp y derivados (Ollama, LM Studio, koboldcpp).
- Tool calling, agentes, visión, audio, modo thinking y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Descarga de respaldo a largo plazo: el caso de uso declarado por el autor es conservar una copia del archivo para poder re-descargarlo cuando la release upstream no esté disponible, sin consumir almacenamiento primario propio.
- Despliegue local en estaciones de trabajo: al ser un GGUF Q4_K_M de ~6,8 GB, puede cargarse en llama.cpp u Ollama en equipos con GPU de consumo para generar texto conversacional sin conexión.
- Experimentación con fine-tunes sin censura: útil para investigadores que estudian el comportamiento de modelos con filtros de rechazo eliminados, comparando respuestas frente al Qwen3.5 original.
- Prototipado de chatbots de dominio cerrado: el formato GGUF permite iterar rápidamente en local antes de decidir si se escala a un despliegue con vLLM o TGI.
- Servicio mediante Inference Endpoints: el tag `endpoints_compatible` permite desplegarlo como endpoint gestionado para pruebas de integración sin montar infraestructura propia.
- Verificación de integridad en cadena de suministro: el hash sha256 publicado permite comprobar que una copia descargada coincide byte a byte con la release upstream, útil en pipelines que auditan artefactos de modelos.
- Base para cuantizaciones adicionales: quien necesite Q5_K_M, Q8_0 o IQ4_XS puede partir de este archivo verificado y regenerar variantes con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~7-8 GB con Q4_K_M (6,8 GB de pesos más overhead de contexto y caché KV).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; en datacenter, A100 o H100 quedan sobredimensionadas para este tamaño y cuantización.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 8 GB o más de VRAM, con margen cómodo a partir de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp; vLLM y TGI requieren pesos en safetensors, no disponibles en este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este espejo (Qwen3.5-9B Defiant Fable Q4_K_M) | ~8,95 B | no disponible | Q4_K_M | Apache-2.0 | GGUF único, 0 descargas |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-...-GGUF (upstream) | ~8,95 B | no disponible | múltiples (repo completo) | Apache-2.0 | repo original con historial y card detallada |
| Qwen3.5-9B base (si publicado) | ~8,95 B | no disponible | safetensors y GGUF | según release oficial | no disponible en esta búsqueda |

La comparativa técnica con alternativas de la misma categoría no puede completarse con los datos proporcionados; la única diferencia verificable frente al upstream es que este repositorio aloja un solo archivo y carece de documentación propia.

## Limitaciones y advertencias

- No es un modelo original: es un espejo de un único archivo; no incluye tokenizador, configuración, pesos completos ni scripts de conversión.
- Documentación mínima: la model card no describe arquitectura, entrenamiento, idiomas ni benchmarks; evaluar el modelo exige acudir al repositorio de DavidAU.
- Modelo "uncensored": el fine-tune elimina filtros de rechazo, por lo que puede generar contenido ofensivo, ilegal o dañino; no es apto para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación: no cuantificado en la información disponible; en fine-tunes sin alineación reforzada suele aumentar.
- Licencia: Apache-2.0 según la card upstream, lo que en principio permite uso comercial, pero la responsabilidad sobre el contenido generado y sobre posibles obligaciones derivadas del modelo base recae en el usuario.
- Integridad: solo se garantiza si se verifica el sha256 publicado; cualquier re-cuantización o modificación invalida esa garantía.
- Sin señales de adopción: 0 descargas y 0 likes en el momento de la consulta, sin historial de uso que permita inferir calidad.
- Idiomas y contexto: no disponibles, lo que impide planificar despliegues multilingües o con ventanas largas sin consultar el upstream.

## Enlaces

- Repositorio espejo: https://huggingface.co/NTRanch/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Repositorio upstream (DavidAU): https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Modelo base del fine-tune: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
