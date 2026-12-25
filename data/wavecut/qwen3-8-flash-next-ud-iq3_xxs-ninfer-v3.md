# WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3

## Resumen

Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3 es un artefacto cuantizado en formato GGUF de Qwen3.8-Flash-Next, un modelo de mezcla de expertos (MoE) de 125.000 millones de parámetros con unos 6.000 millones activos por token, publicado por el usuario WaveCut. Se trata de una conversión específica para NInfer-all, un fork del motor de inferencia NInfer mantenido por el propio autor, que además integra el bloque MTP, el borrador especulativo DFlash2 y la torre de visión.

El modelo parte del GGUF Dynamic v3.1 UD-IQ3_XXS de Unsloth y conserva los bloques de cuantización GGML originales tensor a tensor, con la excepción de las matrices de inyección de hiperconexión, re-cuantizadas de F32 a Q8_0. Incluye soporte image-text-to-text (visión), decodificación especulativa con DFlash2 y una tabla n-gram externa para acelerar la decodificación.

Es relevante porque demuestra el despliegue de un MoE de 125B en GPU de consumo (el autor lo etiqueta para RTX 5090) gracias a la cuantización IQ3_XXS combinada con expertos en host, además de exponer el ecosistema fragmentado de motores de inferencia alternativos a llama.cpp y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con 48 capas; 12 capas de atención dispersa (QSA) y 36 capas Gated DeltaNet; hiperconexiones; bloque MTP |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | Aproximadamente 6.000 millones (6B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF mixto: expertos enrutados IQ2_S, IQ3_XXS, IQ4_XS (gate/up) e IQ4_NL, Q2_0 (down); expertos compartidos Q8_0/Q6_K; Q6_K en proyecciones QSA, Gated DeltaNet y cabeza de salida; router en BF16; hiperconexiones Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (librería ninfer), más mmproj-BF16.gguf (torre de visión, 0,9 GB), MTP en Q8_0 (2,8 GB) y borrador DFlash2 en Q4_0 (339 MB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer MoE de 48 capas con 512 expertos enrutados por capa de los que se activan 10 por token. La arquitectura híbrida alterna 12 capas de atención dispersa (QSA) con 36 capas Gated DeltaNet, e incorpora proyecciones de hiperconexión entre capas. El router se mantiene en BF16 y cada experto ocupa un rango contiguo de bytes para facilitar la carga bajo demanda.

Este artefacto no es un entrenamiento nuevo, sino una reempaquetado de pesos: conserva los bloques de cuantización GGML del GGUF de Unsloth, re-cuantiza las matrices de inyección de hiperconexión de F32 a Q8_0 y añade tres componentes auxiliares: la torre de visión en BF16 (procedente de mmproj-BF16.gguf), el bloque MTP en Q8_0 (2,8 GB) y el borrador DFlash2 de incoai en Q4_0 (339 MB) para decodificación especulativa. La tabla n-gram no se incluye en el fichero: se referencia por hash SHA-256 y se publica por separado.

No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineamiento.

## Capacidades

- Generación de texto autoregresiva con arquitectura MoE de 125B y ~6B activos por token.
- Capacidades de visión: soporte image-text-to-text mediante torre de visión en BF16 (0,9 GB), con preprocesadores de imagen y vídeo del checkpoint.
- Decodificación especulativa accelerated: integra el borrador DFlash2 (Q4_0, 339 MB) y el bloque MTP para reducir la latencia de generación.
- Reutilización de prefijos de prompt y hasta 64 peticiones concurrentes según las notas de la release 2026-11-09.2 de NInfer-all.
- Salida estructurada (structured output) soportada por el motor.
- Expertos en host: posibilidad de descargar expertos a memoria host (offload) cuando la VRAM es insuficiente.
- Razonamiento y agentes: no disponible de forma explícita en la documentación proporcionada; las capacidades de tool calling y multi-step reasoning no se detallan.
- Multilingüismo: no disponible (la lista de idiomas no está publicada).

## Casos de uso

- Inferencia multilingüe de alta calidad en un solo nodo de consumo: el modelo, con ~6B activos en un MoE de 125B, ofrece a un desarrollador con una RTX 5090 la posibilidad de ejecutar un modelo de clase frontier cuantizado a IQ3_XXS, útil para prototipos de investigación y evaluación sin acceso a clústeres.
- Asistentes de visión para imagen y vídeo: la torre de visión en BF16 permite describir, clasificar o extraer información de imágenes y fotogramas de vídeo, integrable en pipelines de análisis de contenido o automatización de documentación visual.
- Generación de texto de baja latencia: el borrador DFlash2 y el bloque MTP permiten decodificación especulativa, adecuada para aplicaciones interactivas donde la latencia por token es crítica y el motor está optimizado para ello (NInfer-all).
- Servicio concurrente de hasta 64 peticiones: la reutilización de prefijos de prompt y la concurrencia máxima del motor lo hacen apto para backends de API internos con múltiples usuarios compartiendo un único despliegue.
- Salida estructurada en pipelines de datos: la capacidad de structured output facilita la extracción de JSON u otros formatos desde texto libre o imágenes, útil para clasificación de tickets, digitalización de formularios o etiquetado automático.
- Investigación sobre motores de inferencia alternativos: este artefacto está diseñado específicamente para NInfer-all (fork de NInfer), por lo que es un caso de estudio para desarrolladores que estudian cuantización mixta, offload de expertos y decodificación especulativa en hardware de consumo.
- Evaluación comparativa de cuantizaciones GGUF mixtas: al conservar bloques GGML por tensor y exponer la configuración exacta de cuantización por capa y proyección, sirve como referencia para medir el impacto de IQ2_S/IQ3_XXS/IQ4_NL en calidad frente al modelo de Unsloth.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita, pero el repositorio ocupa 58,7 GB, por lo que la carga completa de pesos en memoria en GPU (incluidos torre de visión, MTP y borrador) supera esa cifra y requeriría GPU de gran memoria o división entre VRAM y RAM host.
- El autor etiqueta el artefacto para RTX 5090, lo que indica que está pensado para GPU de consumo de gama alta (24-32 GB) con expertos en host (offload de expertos a RAM).
- GPU recomendadas: no se especifican en la documentación; el autor menciona RTX 5090 y el uso de un Docker con CUDA 13.4 (CUDA 12.9 para Pascal y Volta).
- Cabe en GPU de consumo: sí, con expertos en host, según la etiqueta rtx-5090 y el soporte de host experts del motor.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer), disponible como binario en GitHub releases o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (12.9 para Pascal/Volta). Las builds estándar de NInfer rechazan este fichero.
- Latencia y throughput: no se publican cifras. El motor soporta hasta 64 peticiones concurrentes, reutilización de prefijos y decodificación especulativa con DFlash2/MTP, lo que previsiblemente mejora el throughput frente a decodificación convencional, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Motor compatible |
|---|---|---|---|---|---|
| WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3 | 125B totales / ~6B activos | No disponible | Sí (torre BF16) | qwen-community-license-1.0 | NInfer-all (fork específico) |
| unsloth/Qwen3.8-Flash-Next-GGUF | 125B totales / ~6B activos | No disponible | No disponible | No disponible en la información | llama.cpp, NInfer y compatibles GGUF |
| incoai/Qwen3.8-Flash-Next-DFlash2 | Borrador especulativo (no MoE completo) | No disponible | No | No disponible | Componentes de decodificación especulativa |
| nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF | Borrador en Q4_0 (339 MB) | No disponible | No | No disponible | GGUF / NInfer |

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: las builds estándar de NInfer, llama.cpp y otros motores GGUF rechazan este artefacto porque la familia de modelo y los formatos `gguf_*` solo existen en el fork del autor. Esto limita la portabilidad y el soporte comunitario.
- Licencia: qwen-community-license-1.0, etiquetada como "other". Es necesario revisar los términos antes de uso comercial; las restricciones exactas no están detalladas en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos generativos; no hay documentación de mitigaciones específicas en la información disponible.
- Idiomas soportados: no disponibles; no se puede confirmar la cobertura idiomática.
- Longitud de contexto: no disponible; no se puede garantizar el rendimiento en ventanas largas.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Cuantización agresiva: los expertos enrutados usan IQ2_S e IQ3_XXS en la mayoría de capas, lo que introduce pérdida de calidad frente a cuantizaciones mayores; no hay benchmarks en la información para cuantificar el impacto.
- Componentes externos: la tabla n-gram se publica por separado (WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all) y se referencia por hash SHA-256, por lo que es necesario descargarla aparte para las optimizaciones asociadas.
- Modelo en desarrollo activo: el artefacto se actualizó el 24 de diciembre de 2026 y depende de releases concretas del fork (por ejemplo, 2026-11-09.2); cambios de versión pueden romper la compatibilidad.
- El autor solicita patrocinadores para costear el alquiler de GPUs del proyecto; esto no afecta al uso técnico pero indica un proyecto personal con recursos limitados para mantenimiento.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3)
- [Modelo base: unsloth/Qwen3.8-Flash-Next-GGUF](https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF)
- [Repositorio NInfer](https://github.com/Neroued/ninfer)
- [Fork NInfer-all](https://github.com/iamwavecut/ninfer-all)
- [Releases de NInfer-all](https://github.com/iamwavecut/ninfer-all/releases/latest)
- [Release 2026-11-09.2 (rama)](https://github.com/iamwavecut/ninfer-all/tree/2026-11-09.2)
- [Commit 57395b20b (soporte de tabla n-gram reemplazable)](https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b)
- [Borrador DFlash2 de incoai](https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2)
- [Borrador DFlash2 en GGUF Q4_0](https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF)
- [Tabla n-gram NInfer-all](https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all)
- [Contacto del autor para patrocinio](https://selit.ski/#contact)
