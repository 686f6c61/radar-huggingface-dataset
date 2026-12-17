# WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-all

## Resumen

Qwen3.8-Flash-Next es un modelo de mezcla de expertos (MoE) de 125.000 millones de parámetros totales con unos 6.000 millones activos por token, desarrollado dentro de la familia Qwen y distribuido en formato GGUF por Unsloth. La ficha corresponde a un artefacto concreto de cuantización mixta (UD-IQ2_XS, Dynamic v3.1) publicado por WaveCut para el motor de inferencia NInfer-all, un fork de NInfer. El modelo combina 48 capas de expertos enrutados (512 expertos por capa, 10 activos por token) con una arquitectura híbrida que alterna 12 capas de atención dispersa (QSA) y 36 capas Gated DeltaNet, además de una torre de visión.

El interés inmediato de este artefacto es que permite ejecutar un modelo multimodal de 125B con cuantización agresiva de 2 bits por tensor y decodificación especulativa (DFlash2 + bloque MTP) en hardware de consumo, en concreto una RTX 5090, según las etiquetas del repositorio. El repositorio pesa 50,9 GB e incluye la torre de visión en BF16, el bloque MTP en Q8_0 y el borrador DFlash2 en Q4_0.

La licencia es la Qwen Community License 1.0, con condiciones adicionales de uso comercial que deben revisarse antes de cualquier despliegue en producción. El artefacto solo funciona con builds de NInfer-all, no con NInfer estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 48 capas con 512 expertos enrutados (10 activos por token), 12 capas de atención dispersa (QSA) y 36 capas Gated DeltaNet |
| Parámetros totales | 125.000 millones |
| Parámetros activos | Aproximadamente 6.000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Cuantización mixta por tensor: IQ2_S, IQ2_XXS, IQ4_NL, Q2_0, Q5_0, Q8_0, Q6_K, IQ4_XS y BF16/FP32 en componentes sensibles |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF, empaquetado para el motor NInfer (librería `ninfer`) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos de 48 capas con 512 expertos enrutados por capa y 10 activos por token, lo que da unos 6.000 millones de parámetros activos sobre 125.000 millones totales. La capa de atención no es homogénea: 12 capas usan atención dispersa (QSA) con proyecciones cuantizadas en Q6_K e indexador en BF16, mientras que 36 capas usan Gated DeltaNet con query, key, value y output en Q8_0 y compuerta (`z`) en Q6_K. Los expertos enrutados se almacenan en formato expert-major, de modo que cada experto ocupa un rango contiguo de bytes, lo que facilita la carga selectiva durante la inferencia.

El artefacto conserva los bloques ggml originales del GGUF de Unsloth, con una excepción: las matrices de inyección de hiperconexión se recuantizan de BF16 a Q8_0 con el redondeo de referencia de ggml. Los expertos compartidos van en Q8_0, la cabeza de salida en Q6_K y la tabla de tokens en IQ4_XS; el router permanece en BF16. Se incluye además la torre de visión en BF16 (0,9 GB), el bloque MTP en Q8_0 (2,8 GB) y el borrador DFlash2 de incoai en Q4_0 (339 MB) para decodificación especulativa. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con bloque MTP para decodificación especulativa.
- Procesamiento de imagen y vídeo mediante la torre de visión incluida (pipeline `image-text-to-text`), con configuraciones de preprocesador de imagen y vídeo del checkpoint.
- Decodificación especulativa con el borrador DFlash2, que acelera la generación en modo autoregresivo.
- Reutilización de prefijo de prompt y hasta ocho peticiones concurrentes en las builds de NInfer-all citadas.
- Salida estructurada (structured output) soportada por el motor.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local multimodal en una RTX 5090: el artefacto está etiquetado para esta GPU y, con cuantización IQ2_XS y decodificación especulativa, permite ejecutar un modelo de 125B con visión en hardware de consumo, algo inviable con pesos en BF16.
- Asistentes con entrada de imagen y vídeo: la torre de visión en BF16 (0,9 GB) permite describir imágenes, extraer texto de capturas o analizar fotogramas de vídeo en aplicaciones de escritorio.
- Servicio de chat con concurrencia moderada: las builds de NInfer-all citadas soportan hasta ocho peticiones concurrentes y reutilización de prefijo, adecuado para un servidor personal o de equipo pequeño con prompts de sistema largos compartidos.
- Generación con salida estructurada: el motor soporta structured output, útil para extraer campos concretos de documentos o imágenes en pipelines de automatización.
- Aceleración de generación con borrador DFlash2: en escenarios de generación larga (resúmenes, traducción, redacción), la decodificación especulativa reduce la latencia por token respecto a la generación autoregresiva pura.
- Experimentación con arquitecturas híbridas QSA + Gated DeltaNet: el artefacto permite a investigadores comparar el comportamiento de capas de atención dispersa frente a capas recurrentes en un modelo de 125B sin necesidad de clústeres multi-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 50,9 GB, de los cuales 0,9 GB son la torre de visión, 2,8 GB el bloque MTP y 339 MB el borrador DFlash2; el resto son los pesos cuantizados del modelo. Se necesita VRAM suficiente para los pesos más la caché KV y los buffers de inferencia, por lo que el objetivo declarado es una RTX 5090.
- GPU recomendadas: RTX 5090 (etiqueta explícita del repositorio). No se proporcionan recomendaciones para A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, según la etiqueta `rtx-5090`; no hay datos sobre otras GPU de consumo.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer, rama `master` de `iamwavecut/ninfer-all`), disponible en releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan este archivo.
- Latencia y throughput: no disponibles. Se menciona decodificación especulativa con DFlash2 y hasta ocho peticiones concurrentes, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next (este artefacto, UD-IQ2_XS) | 125B totales / ~6B activos | no disponible | qwen-community-license-1.0 | GGUF para NInfer-all, 50,9 GB |
| Qwen3.8-Flash-Next-GGUF (Unsloth, base) | 125B totales / ~6B activos | no disponible | qwen-community-license-1.0 | GGUF para motores compatibles con ggml |
| Qwen3.8-Flash-Next-DFlash2 (incoai) | Borrador especulativo | no aplica | no disponible | GGUF Q4_0 (339 MB) |
| Qwen3.8-Flash-Next-DFlash2-GGUF (nazeshinjite) | Borrador especulativo | no aplica | no disponible | GGUF Q4_0 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El artefacto solo funciona con NInfer-all; las builds estándar de NInfer lo rechazan porque la familia de modelos y los formatos `gguf_*` solo existen en el fork.
- La cuantización IQ2_XS en los expertos enrutados (IQ2_S en 40 capas, IQ2_XXS en 8) implica pérdida de precisión significativa; no hay benchmarks publicados que cuantifiquen el impacto en calidad.
- La licencia Qwen Community License 1.0 impone condiciones adicionales para uso comercial que deben revisarse antes de producción.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo.
- La tabla de n-gramas no está incluida en este archivo: el componente `ngram` referencia una tabla externa publicada aparte (`WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all`), y las builds de NInfer-all anteriores al commit `57395b20b` no la resuelven.
- El autor señala que el proyecto depende de financiación externa para alquiler de GPU; el mantenimiento de las builds puede verse afectado.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar despliegues con ventanas largas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-all
- Modelo base (GGUF de Unsloth): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Release 2026-11-09.2: https://github.com/iamwavecut/ninfer-all/tree/2026-11-09.2
- Commit con soporte de tablas n-gram: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Tabla n-gram (NInfer-all): https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Tabla n-gram FP8 (Edge0): https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Borrador DFlash2 (incoai): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Borrador DFlash2 GGUF (nazeshinjite): https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- Contacto del autor: https://selit.ski/#contact
