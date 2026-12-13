# Swight5/Moonburst-CTX-Sovereign-3.0

## Resumen

Moonburst-CTX-Sovereign-3.0 es un adaptador DoRA (variante de LoRA con descomposicion de magnitud y direccion) para vision-lenguaje, publicado por el usuario Swight5 en Hugging Face. No es un modelo autonomo: se trata de un paquete de pesos de adaptador de 132.341.760 parametros que debe fusionarse con un modelo padre cuantizado de Moonburst (9.504.129.426 parametros logicos combinados antes de la fusion) mediante un runtime DoRA compatible. El modelo resuelve tareas de lectura visual de texto (OCR) y clasificacion de imagenes dentro del sistema de razonamiento "Wave 3" de Moonburst, donde un motor separado llamado Strata razona sobre la respuesta visual.

La relevancia de esta publicacion es limitada y experimental: el autor reporta 82,4 % de acierto en OCRBench tras solo 100 pasos de entrenamiento en un Mac Apple Silicon de 32 GB, con un pico de 14,825 GB de memoria. Sin embargo, el propio autor advierte de fallos graves: en la prueba de clasificacion de emergencias el modelo respondio siempre `NORMAL` (0 de 60 casos positivos detectados), por lo que desaconseja explicitamente su uso en alertas de seguridad. El paquete no incluye los pesos del modelo padre, el runtime de inferencia ni el motor Strata, lo que lo hace inutilizable de forma autonoma sin infraestructura adicional no publicada.

La licencia es Apache 2.0 y la libreria declarada es MLX (Apple), con formato safetensors y empaquetado en partes binarias que requieren un script de restauracion (`restore_weights.py`) para reconstruir los pesos y verificar sus digests SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador DoRA sobre modelo padre vision-lenguaje Moonburst (transformer multimodal, detalles del padre no disponibles) |
| Parametros totales | 132.341.760 (adaptador); 9.504.129.426 combinados antes de fusion |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El padre debe estar cuantizado y coincidir con `required_parent_index_sha256`; formatos concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (solo el adaptador) |
| Formato de pesos | safetensors (756 tensores de adaptador; empaquetado en partes binarias con `weights.json` y `SHA256SUMS`) |

## Arquitectura y entrenamiento

El adaptador emplea DoRA con rango 48, escala 2.0 y dropout 0.05, entrenado durante 100 pasos sobre 252 proyecciones objetivo, generando 756 tensores. El entrenamiento se realizo en un Mac Apple Silicon de 32 GB con un pico de asignacion de 14,825 GB. El programa de entrenamiento utilizo el dataset PixMo y selecciones especificas de tareas de COCO y FineGym; el autor senala que los derechos de los medios individuales siguen en revision, incluidas etiquetas corregidas de COCO en el segundo shard. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovacion principal es el empaquetado: los pesos se dividen en partes binarias que permiten reanudar transferencias interrumpidas, y un script de restauracion (`restore_weights.py`, Python 3.10+) une las partes y verifica cada digest safetensors original contra `weights.json`. El adaptador requiere un runtime DoRA que soporte el vector de magnitud y ambas matrices de bajo rango para cada proyeccion; un cargador generico de modelos no puede ejecutar este paquete.

## Capacidades

- Lectura visual de texto (OCR) sobre imagenes, con 82,4 % de acierto en OCRBench (824/1000).
- Clasificacion de modalidad de imagen (distingue imagen termica de RGB con 100 % en la prueba realizada, 160/160).
- Respuesta a preguntas sobre texto visible en imagenes (image-text-to-text).
- Integracion en un sistema de razonamiento de multiples etapas mediante el motor Strata (no incluido en la descarga).
- No se documentan capacidades de tool calling, function calling, agentes, matemáticas, codigo ni multilingues.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Digitalizacion de carteles y senales: el adaptador puede extraer texto visible de una imagen y devolverlo como respuesta; adecuado para tareas de lectura simple donde se valide el resultado contra la imagen, dado el 82,4 % de acierto en OCRBench.
- Preprocesado de documentos escaneados en pipelines de OCR: podria actuar como lector visual de primera pasada antes de un motor de razonamiento externo (Strata), aunque el autor advierte de que se comprueben numeros y nombres exactos.
- Clasificacion de modalidad de imagen en conjuntos de datos mixtos: la prueba termica vs. RGB sugiere utilidad para etiquetar o filtrar imagenes por tipo de sensor, no para medir temperatura ni severidad.
- Prototipado en Apple Silicon: al entrenarse y ejecutarse en MLX sobre un Mac de 32 GB, sirve para experimentar con adaptadores DoRA multimodales en hardware de consumo Apple.
- Investigacion sobre adaptadores de bajo rango en vision-lenguaje: el paquete incluye recibos de entrenamiento, conteos de parametros y checksums, util para reproducir o auditar el proceso.
- No debe usarse en alertas de emergencia, deteccion de caidas ni decisiones de seguridad: el modelo respondio `NORMAL` a los 120 casos de la prueba de clasificacion de emergencias.

## Benchmarks y rendimiento

| Tarea | Correctos | Precision | Invalidos | Tiempo p95 |
|---|---:|---:|---:|---:|
| OCRBench | 824 / 1.000 | 82,4 % | 0 | 6.757,4 ms |
| Termica vs. RGB | 160 / 160 | 100 % | 0 | 676,5 ms |
| Clasificacion de emergencias | 60 / 120 | 50,0 % | 0 | 1.451,9 ms |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. Los tiempos excluyen la etapa de razonamiento separada (Strata).

## Requisitos de hardware

- Entrenamiento: Mac Apple Silicon de 32 GB, con pico de 14,825 GB de asignacion.
- Inferencia: requiere el modelo padre cuantizado (cuyo hash de indice debe coincidir con `required_parent_index_sha256`) y un runtime DoRA compatible; el peso del padre no se incluye y su tamano no se detalla.
- VRAM estimada para inferencia: no disponible (depende del padre cuantizado, no publicado).
- GPU recomendadas: no disponible; la libreria declarada es MLX, orientada a Apple Silicon.
- Cabe en GPU de consumo: no confirmado; el entrenamiento cupo en un Mac de 32 GB de memoria unificada.
- Opciones de despliegue: runtime DoRA de Moonburst con MLX; no compatible con cargadores genericos (vLLM, llama.cpp, Ollama, TGI no confirmados).
- Latencia: p95 de 6.757,4 ms en OCRBench, 676,5 ms en termica vs. RGB y 1.451,9 ms en clasificacion de emergencias, bajo los ajustes de evaluacion del autor.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores DoRA de vision-lenguaje sobre padres Moonburst) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el padre cuantizado y el runtime DoRA no se puede ejecutar inferencia; el paquete no incluye ninguno de los dos.
- Fallo grave en clasificacion de emergencias: respondio `NORMAL` a los 120 casos, con 0 de 60 positivos detectados; el autor prohibe su uso en alertas de seguridad, deteccion de caidas y decisiones de emergencia.
- Precision OCR limitada: fallo 176 de 1.000 preguntas de OCRBench; se debe verificar el texto extraido contra la imagen antes de fiarse de numeros o nombres exactos.
- La prueba termica vs. RGB solo midio la modalidad presente, no temperatura, severidad ni deteccion de peligros.
- Algunas entradas visuales de la evaluacion tenian etiquetas contradictorias.
- Licencia Apache 2.0 solo para el adaptador; los derechos de los medios de entrenamiento (PixMo, COCO, FineGym) siguen en revision y no se incluye material de entrenamiento ni de evaluacion.
- Riesgo de alucinacion no cuantificado; una respuesta valida puede ser incorrecta.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Longitud de contexto no disponible.
- El hash del indice del padre debe coincidir exactamente o la carga debe detenerse; no hay margen para variantes cuantizadas no previstas.

## Enlaces

- Hugging Face: https://huggingface.co/Swight5/Moonburst-CTX-Sovereign-3.0
- Discusiones y feedback: https://huggingface.co/Swight5/Moonburst-CTX-Sovereign-3.0/discussions
- Benchmarks: benchmarks.json (en el repositorio)
- Casos de fallo: FAILURE_CASES.md (en el repositorio)
- Recibo de entrenamiento: training_receipt.json (en el repositorio)
- Conteo de parametros: params_verified.json (en el repositorio)
- Checksums: SHA256SUMS (en el repositorio)
- Creditos de datasets: THIRD_PARTY_NOTICES.txt (en el repositorio)
- Licencia: LICENSE (en el repositorio)
