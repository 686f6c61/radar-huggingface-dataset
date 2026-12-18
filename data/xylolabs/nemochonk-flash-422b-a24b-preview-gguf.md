# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-GGUF es un repositorio de cuantizaciones GGUF calibradas del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, publicado por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de mezcla de expertos (MoE) con 422,1B de parámetros totales y 24,1B activos por token, desarrollado por Mistral AI en preentrenamiento conjunto con NVIDIA a través de la Nemotron Coalition.

El modelo está orientado a cargas de trabajo agénticas y de programación, con una ventana de contexto de 1M de tokens y entrada multimodal (texto e imagen). El repositorio de Xylolabs ofrece cinco niveles de cuantización, desde MXFP4_MOE (233,34 GB, 4,42 bits por peso) hasta IQ1_S (91,70 GB, 1,74 bits por peso), pensados para hosts con memoria limitada. Es relevante porque permite ejecutar un modelo frontera de 422B en hardware que no puede alojar los pesos en precisión completa, manteniendo los expertos enrutados en 4,25 bits mediante MXFP4_MOE nativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido GDN + DSA (soporte `nemochonk` en llama.cpp) |
| Parámetros totales | 422,1B (metadatos del Hub: 422.234.747.987) |
| Parámetros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | MXFP4_MOE, Q3_K_XL, IQ3_XXS, IQ2_XS, IQ1_S (Q8_0 en preparación) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | GGUF (dividido en 3-6 partes según el nivel) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos con 422,1B de parámetros totales y 24,1B activos, y fue preentrenado conjuntamente por Mistral AI y NVIDIA en el marco de la Nemotron Coalition. La model card cita una arquitectura híbrida GDN + DSA (el build de llama.cpp requiere soporte `nemochonk` para esta combinación). El tokenizador es `n4-v6`, con un vocabulario de aproximadamente 262k tokens.

Las cuantizaciones de Xylolabs mantienen los expertos enrutados en 4,25 bits mediante `MXFP4_MOE` nativo, con proyecciones no enrutadas en `Q8_0`. Los niveles de menor precisión utilizan cuantización con matriz de importancia (imatrix) hasta llegar a `IQ1_S`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto con razonamiento configurable en tres niveles de esfuerzo (low, high, max; por defecto high).
- Programación y tareas agénticas, incluido uso de herramientas multi-paso y tareas de horizonte largo.
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agénticas prolongadas.
- Uso de herramientas y function calling en flujos agénticos.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Copilotos de programación: el modelo puede integrarse en IDE y pipelines de CI/CD para generación y revisión de código, aprovechando su rendimiento en tareas de programación y su soporte de tool calling.
- Flujos agénticos multi-paso: con 1M de contexto y niveles de esfuerzo de razonamiento ajustables, es adecuado para agentes que mantienen estado durante sesiones largas y llaman a múltiples herramientas.
- Análisis de documentos extensos: la ventana de 1M tokens permite procesar informes, contratos o bases de código completas sin fragmentación agresiva.
- Automatización de terminal y tareas de sistema: el modelo muestra resultados en Terminal-Bench 4.1 (44,4) y Terminal-Bench-Science 0.1 (22,9), lo que lo hace útil para agentes que operan entornos de línea de comandos.
- Procesamiento multimodal de documentos: la entrada de imagen permite extraer información de capturas, diagramas o documentos escaneados junto con texto.
- Despliegue en hosts con memoria limitada: las cuantizaciones IQ3_XXS (175,21 GB) e IQ2_XS (138,22 GB) permiten ejecutar el modelo en configuraciones que no admiten los pesos completos; en 2x NVIDIA DGX Spark sobre 200 GbE RoCEv2, IQ3_XXS alcanza 301 tokens/s de prefill y 8,59 tokens/s de decodificación.
- Atención al cliente y asistentes empresariales: con razonamiento low para respuestas rápidas y high/max para consultas complejas, el modelo puede ajustar latencia y precisión por petición.

## Benchmarks y rendimiento

Datos de la model card del modelo base (Artificial Analysis Intelligence Index v5.0.2):

| Benchmark | Mistral 5 Flash Preview (Max) 422,1B total / 24,1B activo | DeepSeek V4.1 Flash 1214 (Max) 552B total / 8B prefill, 16B decode | GLM-5.3 744B total / 40B activo | Amazon Ergo 1,1T total / 55B activo |
|---|---|---|---|---|
| Intelligence Index total | 40,4 | 40,6 | 31,3 | 38,0 |
| AA-Briefcase v1.1 | 58,7 | 56,8 | 49,9 | 56,5 |
| AutomationBench-AA | 71,4 | 73,4 | 62,2 | 69,0 |
| GDP.pdf | 27 | 22,8 | 11,2 | 16,2 |
| FrontierCode 2.0-AA | 24,9 | 28,4 | 21,6 | 28,8 |
| Terminal-Bench 4.1 | 44,4 | 53,0 | 40,9 | 49,0 |
| Terminal-Bench-Science 0.1 | 22,9 | 30,5 | 9,5 | 19,5 |

La tabla de la model card está truncada en el benchmark CritP; no se dispone del resto de filas. Los benchmarks KL completos en GPU (`BENCHMARKS.md`) y la cuantización Q8_0 estaban pendientes de publicación según el autor del repositorio.

## Requisitos de hardware

- Hardware recomendado por Mistral para el modelo base: 8xH100, 4xH200, 2xB200 o 2xB300.
- VRAM estimada para inferencia según cuantización: MXFP4_MOE 233,34 GB; Q3_K_XL 196,70 GB; IQ3_XXS 175,21 GB; IQ2_XS 138,22 GB; IQ1_S 91,70 GB. El tamaño del repo completo es de 1128,7 GB.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de gama alta; requiere múltiples aceleradores o hosts con memoria agregada.
- Despliegue: llama.cpp con soporte `nemochonk` (llama-server o llama-cli). Ejemplo del autor: `llama-server -m IQ3_XXS/...-00001-of-00004.gguf -ngl 99 -fa on -c 32768`.
- Rendimiento medido por el autor en 2x NVIDIA DGX Spark sobre 200 GbE RoCEv2 con IQ3_XXS: 301 tokens/s de prefill y 8,59 tokens/s de decodificación.
- Los archivos divididos de cada nivel deben mantenerse en el mismo directorio; los checksums SHA-256 están en MANIFEST.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Intelligence Index (v5.0.2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Flash Preview (NemoChonk-Flash-422B-A24B) | 422,1B / 24,1B | 1M | 40,4 | Mistral 5 Ecosystem Open-Weight License | Pesos abiertos; GGUF vía Xylolabs |
| DeepSeek V4.1 Flash 1214 | 552B / 8B prefill, 16B decode | no disponible | 40,6 | no disponible | no disponible |
| GLM-5.3 | 744B / 40B | no disponible | 31,3 | no disponible | no disponible |
| Amazon Ergo | 1,1T / 55B | no disponible | 38,0 | no disponible | no disponible |

## Limitaciones y advertencias

- La model card indica que el modelo no está diseñado para diagnóstico médico, asesoramiento legal ni otras decisiones de alto riesgo sin revisión humana.
- Las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_XL, IQ3_XXS, IQ2_XS, IQ1_S) están destinadas a hosts con memoria limitada y previsiblemente degradan la calidad respecto a MXFP4_MOE; no había benchmarks KL completos publicados en el momento de la ficha.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones que deben revisarse en LICENSE.md y NOTICE antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.
- Los idiomas soportados no están documentados en la información disponible.
- El despliegue exige un build de llama.cpp con soporte `nemochonk` (GDN + DSA); las versiones estándar pueden no cargar el modelo.
- El tamaño mínimo de la cuantización más agresiva (91,70 GB) sigue requiriendo memoria agregada muy superior a la de una GPU de consumo.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
- Licencia (LICENSE.md) y NOTICE: referenciados dentro del repositorio GGUF
- MANIFEST (checksums SHA-256) y BENCHMARKS.md: referenciados dentro del repositorio GGUF
