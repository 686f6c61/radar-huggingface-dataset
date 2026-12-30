# rjevans/Muse-Glimmer-30B-NVFP4-assistant

## Resumen

Muse-Glimmer-30B-NVFP4-assistant es una cuantizacion W4A16_NVFP4, compatible con NVIDIA ModelOpt, del modelo `meta-models/Muse-Glimmer-30B-assistant` (licencia Apache-2.0), publicada por el usuario rjevans. Segun la model card, no se trata del modelo principal, sino de un borrador especulativo (speculative drafter) de 5 capas basado en la arquitectura DFlash1, pensado para acelerar la decodificacion especulativa del modelo `rjevans/Muse-Glimmer-30B-NVFP4`.

El artefacto pesa 1,44 GB en un unico fichero `model.safetensors` y cuantiza 36 capas lineales (encoder y bloques de atencion y MLP) a FP4 E2M1 con escalas de bloque FP8 E4M3 y escalas de tensor FP32, manteniendo en BF16 las ponderaciones de normalizacion (RMSNorm y QK-Norm). Es relevante para desarrolladores que despliegan el modelo Muse-Glimmer-30B en GPUs NVIDIA con soporte NVFP4 y quieren reducir latencia por token mediante decodificacion especulativa.

La publicacion es muy reciente (29 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la consulta, y no incluye informacion sobre idiomas, pipeline ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 5 capas (borrador especulativo DFlash1) sobre el modelo base Muse-Glimmer-30B-assistant; capas lineales cuantizadas a NVFP4 |
| Parametros totales | No disponible (los 30B corresponden al modelo base referenciado; el artefacto cuantizado pesa 1,44 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16_NVFP4: pesos FP4 E2M1 por bloques de 16, escala de bloque FP8 E4M3, escala de tensor FP32 (`weight_scale_2`); RMSNorm y QK-Norm en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1,44 GB) |

## Arquitectura y entrenamiento

La model card describe el artefacto como un borrador especulativo de 5 capas (DFlash1) derivado de `meta-models/Muse-Glimmer-30B-assistant`. La cuantizacion cubre 36 capas: `encoder.fc`, las proyecciones `q`, `k`, `v` y `o` de la atencion en cada capa y las proyecciones `gate`, `up` y `down` del MLP. Las escalas de tensor (`weight_scale_2`) estan compartidas (tied) entre `k`/`v` y entre `gate`/`up`. Las ponderaciones de RMSNorm y QK-Norm se mantienen en BF16.

El proceso de cuantizacion se realizo con el script `scripts/quantize_glimmer10_nvfp4.py` del repositorio `rje/smiddy`, usando el esquema de NVIDIA ModelOpt. La model card reporta una similitud coseno minima por tensor de 0,995458 (en `layers.0.mlp.down_proj`). No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo original o del borrador.

## Capacidades

- Generacion de texto y decodificacion especulativa como borrador del modelo `rjevans/Muse-Glimmer-30B-NVFP4`.
- Ejecucion de inferencia cuantizada en formato NVFP4 (W4A16) con escalas FP8/FP32.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo pensamiento, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia del modelo principal Muse-Glimmer-30B-NVFP4: integrar este borrador en un pipeline de decodificacion especulativa para proponer varios tokens por paso y verificar con el modelo grande, reduciendo la latencia por token en GPUs NVIDIA compatibles con NVFP4.
- Despliegue en servidores de produccion con vLLM u otros motores que soporten decodificacion especulativa: usar el borrador de 1,44 GB como modelo auxiliar para mejorar el throughput sin duplicar el coste de memoria del modelo principal.
- Evaluacion de recetas de cuantizacion NVFP4: servir como referencia reproducible (script `quantize_glimmer10_nvfp4.py`) para comparar perdida de calidad con la similitud coseno reportada (0,995458) frente a otras precisiones.
- Prototipado en entornos de investigacion con una unica GPU: el reducido tamano del artefacto permite cargar el borrador junto al modelo principal en configuraciones de memoria limitada.
- Ajuste fino o destilacion del borrador: al estar en safetensors y con licencia Apache-2.0, puede adaptarse a dominios concretos para mejorar la tasa de aceptacion de tokens especulativos.
- Benchmarking interno de latencia y aceptacion: medir la tasa de aceptacion del borrador en cargas de trabajo reales del equipo antes de fijar la configuracion de decodificacion especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica proporcionada es la similitud coseno minima por tensor tras la cuantizacion: 0,995458 (`layers.0.mlp.down_proj`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto pesa 1,44 GB en disco en formato NVFP4, por lo que la carga en memoria debe ser del orden de esa cifra mas overhead, pero no se confirma en la model card.
- GPU recomendadas: GPUs NVIDIA con soporte de NVFP4 (familia Blackwell); no se especifican modelos concretos en la informacion disponible.
- Compatibilidad con consumer GPU: no disponible.
- Opciones de despliegue: compatibilidad con NVIDIA ModelOpt; no se detallan motores concretos (vLLM, TensorRT-LLM, llama.cpp, Ollama, TGI) en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rjevans/Muse-Glimmer-30B-NVFP4-assistant (este) | 5 capas, borrador especulativo; 1,44 GB en NVFP4 | No disponible | Sin benchmarks publicados; similitud coseno minima 0,995458 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| meta-models/Muse-Glimmer-30B-assistant | 30B (segun nombre) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| rjevans/Muse-Glimmer-30B-NVFP4 | 30B (modelo principal cuantizado) | No disponible | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos suficientes para comparar con otros borradores especulativos o modelos de la misma categoria.

## Limitaciones y advertencias

- El artefacto es un borrador especulativo de 5 capas, no un modelo generativo autonomo: su utilidad depende del modelo principal `rjevans/Muse-Glimmer-30B-NVFP4` y de un motor que soporte decodificacion especulativa.
- La cuantizacion NVFP4 introduce error numerico; la model card solo reporta la similitud coseno minima (0,995458) y no evaluaciones de calidad downstream.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se deben mantener los avisos de atribucion a Meta como autor de los pesos originales.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano del modelo a partir del nombre "30B".
- Publicacion muy reciente (29 de diciembre de 2026) con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion de la comunidad.
- Requiere hardware y software compatibles con NVFP4/ModelOpt; en GPUs sin soporte NVFP4 puede no ser desplegable sin conversion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/rjevans/Muse-Glimmer-30B-NVFP4-assistant
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- Modelo principal cuantizado: https://huggingface.co/rjevans/Muse-Glimmer-30B-NVFP4
- Repositorio de cuantizacion: https://github.com/rje/smiddy
