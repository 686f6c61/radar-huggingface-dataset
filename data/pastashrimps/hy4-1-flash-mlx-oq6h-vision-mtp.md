# pastashrimps/Hy4.1-flash-MLX-oQ6h-Vision-MTP

## Resumen

Hy4.1-flash-MLX-oQ6h-Vision-MTP es una conversión cuantizada del modelo Tencent Hy4.1-flash, publicada por el usuario pastashrimps en formato MLX con cuantización propietaria oQ6h (trellis v2 de oMLX). Se trata de un modelo multimodal de tipo Mixture of Experts (MoE) para tareas image-text-to-text, con 220,26B parámetros lógicos (incluidos ~63,36B de parámetros de tabla Engram) y aproximadamente 11,3B de parámetros activos de texto por token según Tencent. La conversión reduce el tamaño de los pesos de 440,53 GB a 185,05 GB (un 57,99 % menos) repartidos en 28 shards.

Su relevancia radica en que permite ejecutar en Mac con Apple Silicon (entorno MLX) un modelo MoE multimodal de gran escala con hasta 1M de tokens de contexto, manteniendo los pesos de visión y el drafter especulativo nativo DFly2.1 de cinco capas. La cuantización oQ6h (6 bits, grupo 64, con 415 overrides) no es un formato estándar de `mlx-lm` ni `mlx-vlm`: requiere oMLX 0.8.6rc2 o superior y el soporte de DFly2.1 introducido por el PR #7000 del proyecto oMLX.

Al ser un checkpoint derivado, no incorpora abliteración, poda ni edición de comportamiento respecto al modelo instructivo original de Tencent, pero la cuantización es con pérdida y puede alterar las predicciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal de texto e imagen (familia Hy4 / Hunyuan), con drafter especulativo DFly2.1 de cinco capas |
| Parametros totales | 220.257.630.765 lógicos (~63,36B en tabla Engram; ~63,46B con proyecciones Engram) |
| Parametros activos | ~11,3B activos de texto por token (según Tencent) |
| Longitud de contexto | Hasta 1M tokens (según la model card del autor) |
| Tipos de cuantizacion | oQ6h / oQh trellis v2: plan afín por defecto de 6 bits con grupo 64; 415 overrides (411 a 8 bits y 4 a 6 bits con grupo 32); 96 tensores BF16 del drafter DFly2.1 |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license (etiqueta Hub `license: other`) |
| Formato de pesos | safetensors (28 shards, 185.050.128.949 bytes en MLX oQh) |

## Arquitectura y entrenamiento

El modelo base es el checkpoint instructivo tencent/Hy4.1-flash (revisión 0db369642c550cab91645d0c4a6bc1739da2ac0c), de 132 shards y 440,53 GB en BF16. Es un MoE multimodal de la familia Hunyuan que combina un backbone textual MoE con codificador y pesos de visión y una tabla Engram de 63,36B parámetros lógicos. La model card del autor no detalla datos de entrenamiento (tokens, composición del dataset ni uso de RLHF/DPO); esa información debe consultarse en la tarjeta de Tencent.

La conversión a MLX se realizó con oMLX 0.8.9 (build 4515) usando cuantización oQh trellis v2, un formato exclusivo de oMLX que almacena los pesos como códigos trellis con transformadas Hadamard, búsqueda de tiles en GPU y propagación de error entre tiles. La calibración reutilizó caché imatrix con el dataset `oqe_code_multilingual`, 128 muestras de 512 tokens, 616 entradas imatrix y cobertura completa de 65.280 exp ertos (ningún experto con conteo cero). El proceso tardó unas 27.634,1 s (~7 h 40 min), generó 427.456.512 tiles trellis, 272 tensores oQh y 301 tensores afines refinados, y no omitió capas. Se preservaron los pesos de visión mediante la cadena de saneamiento de mlx-vlm. Los 96 tensores del drafter DFly2.1 se restauraron en BF16 desde el shard nativo de Tencent.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `image-text-to-text`, etiqueta `conversational`).
- Comprensión de imágenes y texto combinados: el checkpoint conserva el procesador de imágenes y los pesos de visión.
- Predicción multi-token especulativa mediante el drafter DFly2.1 nativo ("Lightning MTP" en oMLX), activable con profundidad fija (la recomendación no verificada es Fixed 4).
- Contexto de hasta 1M tokens, adecuado para documentos extensos y conversaciones largas.
- Modelo MoE con ~11,3B parámetros activos por token, orientado a latencia reducida frente a modelos densos de tamaño similar.
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni modo de razonamiento extendido.

## Casos de uso

- Análisis de documentos extensos en Mac: con hasta 1M tokens de contexto, el modelo puede ingerir informes, contratos o libros completos y responder preguntas cruzadas sin trocear el contenido, aprovechando la ventana completa.
- Asistente multimodal local en Apple Silicon: para usuarios con equipos de memoria unificada amplia que quieran describir imágenes, extraer datos de capturas o diagramas y mantener el flujo 100 % en local sin depender de API en la nube.
- Prototipado de asistentes técnicos con contexto muy largo: el MoE de ~11,3B activos reduce el coste por token frente a un denso equivalente, permitiendo conversaciones iterativas sobre bases de código o documentación.
- Generación asistida con decodificación especulativa: activando el drafter DFly2.1 en oMLX se puede reducir la latencia en generaciones largas, útil en tareas batch de resumen y reescritura.
- Investigación sobre cuantización trellis: el checkpoint sirve como referencia reproducible de oQ6h/oQh v2 con manifiesto SHA256SUMS y métricas de conversión registradas para evaluar el impacto de la cuantización frente al original BF16.
- Evaluación de modelos MoE multimodales en entornos de desarrollo: usar la ruta Hy4/MLX VLM de oMLX con Trust Remote Code desactivado y visión activada para comparar calidad frente al checkpoint Tencent sin cuantizar.
- Aplicaciones de extracción de información de imágenes y documentos largos: combinar OCR implícito con ventana de 1M tokens para procesar archivos escaneados acompañados de apéndices extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la tarjeta de Tencent para los resultados de evaluación del modelo base y solo documenta el resultado de la prueba de humo del checkpoint convertido, sin métricas de precisión.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos ~185 GB para cargar los pesos oQ6h tal cual (185,05 GB) más overhead de KV cache, activaciones y drafter DFly2.1; con contexto de 1M tokens el coste de KV cache será muy superior y no se ha cuantificado en la información disponible.
- Equipos recomendados: Mac con Apple Silicon y memoria unificada muy grande (al menos configuraciones de 192–256 GB o superiores para contexto largo); no está pensado para GPU de consumo discretas por el requisito de memoria.
- Cabe en GPU de consumo: no; 185 GB de pesos exceden cualquier RTX 4090 (24 GB) o incluso H100 individual (80 GB).
- Opciones de despliegue: exclusivamente oMLX (versión con soporte oQh v2 y PR #7000 para DFly2.1). No es compatible con `mlx-lm`, `mlx-vlm`, llama.cpp, Ollama, vLLM ni TGI por el formato oQh.
- Latencia y throughput estimados: no disponibles; la model card solo menciona que el autor probó el arranque con la build 0.8.9 y un candidato con el PR #7000 aplicado, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tencent Hy4.1-flash (original) | 220,26B lógicos, ~11,3B activos | 1M | safetensors BF16, 132 shards, 440,53 GB | tencent-hy-license | Hugging Face (tencent/Hy4.1-flash) |
| Hy4.1-flash-MLX-oQ6h-Vision-MTP (este) | 220,26B lógicos, ~11,3B activos | 1M | safetensors MLX oQ6h trellis v2, 28 shards, 185,05 GB | tencent-hy-license | Hugging Face (pastashrimps) |
| Alternativas MoE multimodales oMLX comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa directa verificable es frente al checkpoint original de Tencent, del que este deriva como cuantización con pérdida. No se dispone en la información proporcionada de otros modelos de la misma categoría con datos contrastables.

## Limitaciones y advertencias

- La cuantización oQ6h/oQh trellis v2 es con pérdida; puede degradar la calidad frente al BF16 original en tareas de razonamiento, código o percepción visual.
- Compatibilidad muy restringida: exige oMLX con oQh v2 (0.8.6rc2+) y soporte DFly2.1 (PR #7000 o release posterior); las builds 0.8.9 sin parche rechazaron 17 parámetros del drafter en la primera prueba de carga.
- El recuento automático de parámetros de Hugging Face (119,58B) no refleja el total lógico (220,26B) por mezclar pesos expandidos, códigos trellis y metadatos; aun así, el autor verifica que no faltan pesos.
- El tamaño de 185 GB de pesos implica requisitos de memoria unificada muy elevados; el contexto de 1M no es práctico sin cuantizar KV cache y disponer de memoria masiva.
- Las capacidades multilingües y de tool calling/agentes no están documentadas en la información disponible; no deben asumirse.
- La licencia tencent-hy-license (etiqueta `license: other`) puede imponer restricciones al uso comercial; se debe revisar el fichero LICENSE y el NOTICE antes de desplegar.
- Es un checkpoint comunitario no oficial; el autor advierte de que no hizo abliteración ni edición de comportamiento, pero la calidad de la conversión conviene validarla con datos propios.
- No hay benchmarks publicados del checkpoint convertido; cualquier decisión de producción debe basarse en evaluaciones propias.
- La recomendación de profundidad Fixed 4 para MTP proviene de pruebas ajenas a este build oQ6h y no está verificada para él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pastashrimps/Hy4.1-flash-MLX-oQ6h-Vision-MTP
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash (revisión fijada: https://huggingface.co/tencent/Hy4.1-flash/tree/0db369642c550cab91645d0c4a6bc1739da2ac0c)
- Repositorio oMLX: https://github.com/jundot/omlx
- Release oMLX 0.8.6rc2 (trellis v2): https://github.com/jundot/omlx/releases/tag/v0.8.6rc2
- PR #7000 de oMLX (soporte DFly2.1): https://github.com/jundot/omlx/pull/7000
- Guía de cuantización oQ: https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
- Licencia del modelo: LICENSE dentro del repositorio de Hugging Face
