# TetoMo/gen-ai-15gb-hub

## Resumen
TetoMo/gen-ai-15gb-hub es un repositorio agregador publicado por el usuario TetoMo que indexa y organiza 73 modelos generativos multimodales independientes (imagen, vídeo, texto a voz/clonación de voz y música) orientados a flujos de trabajo que caben en 15 GB de VRAM, junto con 3 componentes auxiliares. No se trata de un modelo entrenado de forma unitaria, sino de un catálogo con metadatos por familia, perfiles de instalación compartidos basados en `uv` y una API JSON de catálogo (`catalog/models_catalog_api.json`). Los pesos de cada carpeta son o bien réplicas alojadas en el propio repositorio o bien un `source_manifest.json` que enlaza al repositorio original de Hugging Face según la política de redistribución `skip_restricted`.

El repositorio declara 11.891.178.560 parámetros en los metadatos del Hub y un tamaño total de 6,8 GB, lo que sugiere que la suma de pesos declarada corresponde a metadatos agregados y no a un único modelo cargable en memoria de una sola pasada. El pipeline declarado en el Hub es text-to-speech y las etiquetas incluyen gguf, image-generation, video-generation, text-to-speech, music-generation y 15gb-vram. El runtime base reutilizable referenciado es `TetoMo/hunyuan3d-linux-runtime`, apuntado desde `shared_envs/runtime_pointer.json`.

Su relevancia actual es de tipo práctico: ofrece un punto de entrada unificado para desplegar modelos generativos de distintas modalidades en GPUs de consumo con 15 GB de VRAM (por ejemplo, RTX 4080/4070 Ti Super), evitando la gestión manual de entornos por familia. No hay información pública sobre entrenamiento propio, benchmarks ni licencia unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio agregador; cada modelo indexado tiene su propia arquitectura, no detallada en la información disponible) |
| Parametros totales | 11.891.178.560 (metadatos del Hub, suma agregada del repositorio; no corresponde a un único modelo) |
| Parametros activos | No disponible (no es un modelo MoE unitario) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (etiqueta declarada); cuantizaciones concretas por modelo no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | No disponible a nivel de repositorio; cada modelo incluido puede tener licencia distinta y se indica consultar la licencia upstream antes de uso comercial (`LICENSE_POLICY=skip_restricted`) |
| Formato de pesos | GGUF y pesos replicados o manifiestos `source_manifest.json` con enlace al repositorio original |
| Tamano del repositorio | 6,8 GB |
| Modelos indexados | 73 modelos independientes (máximo 4 por familia) + 3 componentes auxiliares |
| Runtime base compartido | `TetoMo/hunyuan3d-linux-runtime` |
| Pipeline declarado en el Hub | text-to-speech |
| Descargas / Likes | 0 / 0 |
| Fecha de creacion / actualizacion | 2026-12-28 / 2026-12-28 |

## Arquitectura y entrenamiento
No hay información sobre una arquitectura única: el repositorio es un hub de catálogo que agrupa 73 modelos independientes de cuatro familias (generación de imagen, generación de vídeo, texto a voz con clonación de voz y generación de música) más 3 componentes auxiliares. Cada familia dispone de metadatos de entorno y perfiles de instalación compartidos mediante `uv`, y todos los flujos están dimensionados para un presupuesto de 15 GB de VRAM. El runtime base reutilizable es `TetoMo/hunyuan3d-linux-runtime`, referenciado desde `shared_envs/runtime_pointer.json`.

No se documentan datos de entrenamiento, número de tokens, composición del dataset, procesos de RLHF/DPO ni innovaciones técnicas propias. Los pesos incluidos son réplicas o manifiestos de enlace a los repositorios originales según la política `skip_restricted`, y no hay evidencia de entrenamiento o ajuste realizado por el autor del hub. Tampoco se especifican detalles de cuantización GGUF (tipos Q4_K_M, Q5_K_M, Q8_0, etc.) por modelo.

## Capacidades
- Generación de imágenes a partir de texto (etiqueta image-generation).
- Generación de vídeo (etiqueta video-generation), sin detalle de resolución, duración o framerate disponibles.
- Texto a voz y clonación de voz (etiqueta text-to-speech y pipeline declarado).
- Generación de música (etiqueta music-generation).
- Indexación de modelos en formato GGUF para ejecución en presupuestos de 15 GB de VRAM.
- Catálogo consultable por API JSON (`catalog/models_catalog_api.json`) y versión Markdown (`catalog/models_15gb_vram_catalog.md`).
- Seguimiento de estado de subida mediante `catalog/upload_status.json`.
- Gestión de entornos por familia con perfiles `uv` compartidos.
- Soporte de tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo agente: no disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Despliegue rápido de pipelines de generación de imagen en GPU de consumo de 15 GB: el usuario puede consultar `catalog/models_15gb_vram_catalog.md` y elegir un modelo GGUF compatible con su presupuesto de VRAM sin tener que evaluar manualmente decenas de repositorios.
- Generación de vídeo en local con presupuesto acotado: los modelos de vídeo indexados están dimensionados para 15 GB, por lo que encajan en estaciones de trabajo con RTX 4080 o 4070 Ti Super para prototipado y generación de clips cortos.
- Clonación de voz para producción de locuciones: el pipeline declarado (text-to-speech) y la familia correspondiente permiten generar audio narrado en local, útil para podcasts, audiolibros o doblaje interno.
- Generación musical para prototipado: los modelos de música incluidos permiten crear bocetos sonoros y pruebas de concepto sin depender de servicios en la nube.
- Montaje de entornos reproducibles para equipos de investigación: los perfiles `uv` y el runtime base compartido permiten estandarizar versiones de CUDA, PyTorch y dependencias entre los modelos del catálogo, reduciendo el coste de integración.
- Automatización de evaluación y comparación de modelos: la API JSON del catálogo permite construir scripts que enumeren modelos por familia, tamaño y requisitos, y comparen salidas de forma sistemática.
- Distribución controlada de pesos en entornos corporativos: la política `skip_restricted` con `source_manifest.json` permite usar el hub como índice interno sin redistribuir pesos cuya licencia lo impida, apuntando al repositorio upstream.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM objetivo declarada: 15 GB, aplicable a los flujos multimodales del catálogo.
- Tamaño del repositorio completo: 6,8 GB, pero el espacio en disco requerido crece al descargar selectivamente los pesos de cada modelo y sus dependencias.
- GPUs recomendadas: no especificadas en la información disponible. Por presupuesto de 15 GB encajan en GPUs de consumo como RTX 4080, RTX 4070 Ti Super, RTX 4060 Ti de 16 GB; no hay confirmación explícita del autor.
- GPUs de datacenter (A100, H100): compatibles por capacidad, pero sin datos de rendimiento proporcionados.
- Cabe en GPU de consumo: sí, el repositorio está diseñado explícitamente para un objetivo de 15 GB de VRAM.
- Opciones de despliegue: GGUF sugiere compatibilidad con llama.cpp y derivados (Ollama, LM Studio, entre otros) para los modelos de texto; los modelos de imagen, vídeo, TTS y música requieren sus stacks específicos, gestionados mediante los perfiles `uv` del hub y el runtime base `TetoMo/hunyuan3d-linux-runtime`. vLLM y TGI no están mencionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo | Modelos incluidos | VRAM objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TetoMo/gen-ai-15gb-hub | Hub agregador multimodal | 73 modelos + 3 auxiliares | 15 GB | No disponible (por modelo) | Hugging Face, 0 descargas |
| Repositorios upstream individuales (enlazados por `source_manifest.json`) | Modelos individuales | 1 por repositorio | Variable | Según cada modelo | Hugging Face |
| No disponible | — | — | — | — | — |

No se dispone de información para comparar con alternativas concretas de la misma categoría (otros hubs de modelos generativos para VRAM acotada).

## Limitaciones y advertencias
- El repositorio no es un modelo unitario: la cifra de parámetros totales del Hub (11.891.178.560) es agregada y no debe interpretarse como tamaño de un modelo individual cargable.
- Las licencias varían por modelo incluido; el propio autor advierte de consultar la licencia upstream antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- No hay benchmarks ni métricas de calidad publicadas para los modelos indexados.
- El autor declara `LICENSE_POLICY=skip_restricted`, por lo que algunos modelos no se redistribuyen y dependen de que el usuario descargue los pesos desde el repositorio original.
- Idiomas soportados no disponibles: no se puede asegurar cobertura multilingüe en las familias TTS y de texto.
- Los modelos de imagen, vídeo y audio requieren stacks y dependencias distintas entre sí; la gestión unificada con `uv` reduce el esfuerzo, pero no elimina conflictos potenciales de CUDA o versiones de librerías.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- La etiqueta `gguf` sugiere ejecución cuantizada, pero no se detallan los tipos de cuantización concretos ni las pérdidas de calidad asociadas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/TetoMo/gen-ai-15gb-hub
- Runtime base compartido: https://huggingface.co/TetoMo/hunyuan3d-linux-runtime
- Catálogo JSON (ruta dentro del repo): `catalog/models_catalog_api.json`
- Catálogo Markdown (ruta dentro del repo): `catalog/models_15gb_vram_catalog.md`
- Estado de subida (ruta dentro del repo): `catalog/upload_status.json`
- Puntero al runtime (ruta dentro del repo): `shared_envs/runtime_pointer.json`
