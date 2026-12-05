# yonlyyone/Inkling-2-Mini-g13-q4-affine-fp16

## Resumen

Inkling-2-Mini-g13-q4-affine-fp16 es una compilación cuantizada en formato MLX del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario yonlyyone. El artefacto está generado con la herramienta `g13 convert` del motor g13-engine y está orientado específicamente a GPUs de Apple Silicon (M1, M2 y M3) con pesos en FP16 afinados para cuantización de 4 bits. El repositorio contiene 26.388.641.280 parámetros en safetensors (unos 26,4 mil millones) y ocupa 16,1 GB, lo que lo sitúa en la gama de modelos de tamaño medio-grande pensados para ejecución local en hardware de Apple.

La relevancia de esta ficha radica en que no se trata de un modelo original, sino de un derivado cuantizado: el interés está en la cadena de herramientas (g13) y en la posibilidad de ejecutar un modelo de ~26B en Macs de 16 a 24 GB de memoria unificada mediante cuantización q4-affine. El modelo base pertenece a la familia Inkling-2 de Thinking Machines, e incorpora un codificador de visión completo (`vision_tower.*`, 422 tensores) con su proyector, lo que indica capacidades multimodales.

La información pública disponible es limitada: la model card del derivado es muy escueta y no documenta arquitectura interna, datos de entrenamiento, idiomas ni benchmarks. Por tanto, esta ficha distingue en todo momento entre lo que consta en los metadatos del repositorio y lo que no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini; transformer multimodal con vision encoder, detalles no publicados) |
| Parametros totales | 26.388.641.280 (~26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4-affine con pesos FP16 (build MLX); el repo incluye pesos de vision en el mismo formato |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |
| Tamano del repositorio | 16,1 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Herramienta de conversion | g13 convert (g13-engine) |
| Hardware objetivo | Apple Silicon M1/M2/M3, Macs de 16-24 GB |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo base thinkingmachines/Inkling-2-Mini en la documentación proporcionada. Los metadatos del derivado indican que se trata de un modelo multimodal: el repositorio incluye pesos completos del codificador de visión y del proyector (`vision_tower.*`, 422 tensores), lo que confirma la presencia de una torre visual acoplada a un modelo de lenguaje. El tag `inkling2_loop` sugiere algún mecanismo de bucle o recurrencia interna, pero no se detalla su funcionamiento.

Respecto al entrenamiento, no consta el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco hay información sobre innovaciones técnicas como decodificación especulativa o atención lineal. Lo único documentado es el proceso de conversión: la herramienta `g13 convert` transforma los pesos del modelo base a un formato MLX con cuantización q4-affine y pesos en FP16, optimizado para GPUs de Apple Silicon. El motor g13 permite desactivar la torre de visión por defecto en Macs de 16 a 24 GB para ahorrar aproximadamente 620 MiB de VRAM, reactivable con `g13 serve --vision on`.

## Capacidades

- Generación de texto y razonamiento: capacidades inferidas del modelo base, no documentadas explícitamente en la model card del derivado.
- Procesamiento de imágenes: incluye codificador de visión completo (422 tensores `vision_tower.*`) y proyector, por lo que soporta entrada multimodal.
- Ejecución local en Apple Silicon: pensado para Macs con GPU M1, M2 o M3 mediante el motor g13.
- Modo visión conmutable: la visión puede activarse o desactivarse para ajustar el consumo de memoria.
- Tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: no disponible en la documentación.
- Modo thinking u otras capacidades especiales: no disponible en la documentación.

## Casos de uso

- Inferencia local en Mac: ejecutar un modelo de ~26B en un MacBook con 16-24 GB de memoria unificada usando `g13 serve --model yonlyyone/Inkling-2-Mini-g13-q4-affine-fp16`; la cuantización q4-affine reduce el peso a 16,1 GB, lo que encaja en esos equipos.
- Análisis de imágenes en local: con la visión activada (`--vision on`), el modelo puede procesar capturas de pantalla, documentos escaneados o fotografías sin enviar datos a la nube, útil para flujos de trabajo con datos sensibles.
- Prototipado de asistentes multimodales: desarrolladores que quieran validar un pipeline de visión-lenguaje en hardware de consumo Apple antes de desplegar en servidores.
- Investigación en cuantización: comparar el comportamiento del modelo base frente a la versión q4-affine para estudiar la degradación de calidad en tareas de razonamiento y visión.
- Automatización de escritorio en macOS: integrar el modelo en scripts locales que requieran describir imágenes o resumir texto sin depender de APIs externas.
- Evaluación de la cadena g13: probar el motor g13-engine y su comando de conversión como alternativa a llama.cpp u Ollama en el ecosistema MLX.
- Uso educativo: desplegar un modelo multimodal de gran tamaño en aulas o laboratorios con equipos Apple sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 16,1 GB en q4-affine; en Macs de 16-24 GB la torre de visión se desactiva por defecto para ahorrar ~620 MiB, quedando un consumo aproximado de 15,5 GB sin visión.
- GPU recomendadas: Apple Silicon M1, M2 y M3 (objetivo explícito del build). No está pensado para GPUs NVIDIA ni AMD.
- Cabe en consumer GPU: sí, en Macs con memoria unificada de 16 GB o superior; en 16 GB conviene mantener la visión desactivada.
- Opciones de despliegue: motor g13 (`g13 serve --model ...`), con la librería `mlx`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que el formato es MLX específico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-g13-q4-affine-fp16 (este) | ~26,4B | no disponible | MLX safetensors q4-affine | apache-2.0 | Build para Apple Silicon con vision |
| thinkingmachines/Inkling-2-Mini (base) | ~26,4B (presumible) | no disponible | no disponible | no disponible | Modelo original sin cuantizar |
| Alternativas de ~26B en MLX | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría; los datos del modelo base y de posibles rivales no están publicados en la documentación proporcionada.

## Limitaciones y advertencias

- La model card del derivado es mínima: no documenta arquitectura, entrenamiento, idiomas ni evaluación, lo que dificulta valorar su calidad real.
- Al ser una cuantización de 4 bits, es esperable cierta degradación frente al modelo base en tareas sensibles a la precisión, aunque no se han publicado mediciones.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación específica disponible.
- Sesgos conocidos: no documentados.
- Limitaciones de idioma y contexto: no disponibles; no se puede confirmar el soporte del castellano.
- Restricción de plataforma: el build es exclusivo para Apple Silicon con MLX; no funciona en CUDA ni en CPU genérica sin conversión adicional.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini, que no se detalla en la información proporcionada.
- El autor del repositorio (yonlyyone) es un tercero, no el desarrollador original; la trazabilidad y el mantenimiento no están garantizados (0 likes, 202 descargas en el momento de la consulta).
- En Macs de 16 GB, la visión está desactivada por defecto; quien la necesite debe activarla y asumir el consumo extra de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yonlyyone/Inkling-2-Mini-g13-q4-affine-fp16
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor g13-engine: https://gitlab.com/karulab/g13-engine
