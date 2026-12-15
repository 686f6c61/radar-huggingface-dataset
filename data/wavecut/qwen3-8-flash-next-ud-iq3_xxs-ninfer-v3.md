# WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3

## Resumen

Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3 es un artefacto cuantizado en formato GGUF del modelo Qwen3.8-Flash-Next, publicado por el usuario WaveCut. Se trata de una cuantización dinámica de precisión mixta (UD-IQ3_XXS, variante v3.1 de Unsloth) empaquetada específicamente para NInfer-all, un fork del motor de inferencia NInfer desarrollado por iamwavecut. El modelo base es un mixture of experts (MoE) de 125.000 millones de parámetros totales con unos 6.000 millones activos por token, 48 capas y 512 expertos enrutados por capa (10 activos por token).

El artefacto conserva los bloques ggml de cada tensor byte a byte (salvo las matrices de inyección de hiperconexión, recuantizadas de F32 a Q8_0) e incluye el bloque MTP, el drafter DFlash2 de incoai y la torre de visión en BF16. Es relevante porque permite ejecutar un modelo MoE multimodal de 125B en hardware de consumo (el autor menciona específicamente la RTX 5090) mediante decodificación especulativa y atención dispersa, aunque con la restricción importante de que solo funciona en NInfer-all y no en builds estándar de NInfer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con 48 capas, 512 expertos enrutados por capa (10 activos por token), 12 capas de atención dispersa (QSA) y 36 capas Gated DeltaNet |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | Aproximadamente 6.000 millones (6B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_XXS (UD-IQ3_XXS v3.1); por capa: gate/up IQ2_S (26 capas), IQ3_XXS (21), IQ4_XS (1); down IQ4_NL (45), Q2_0 (3); shared experts Q8_0/Q6_K; QSA Q6_K + indexer BF16; Gated DeltaNet Q6_K; output head Q6_K; router BF16 |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (NInfer v3), con mmproj-BF16.gguf (0,9 GB), MTP Q8_0 (2,8 GB) y DFlash2 Q4_0 (339 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer MoE híbrido: 48 capas con 512 expertos enrutados cada una y 10 activos por token, lo que da unos 6B parámetros activos sobre 125B totales. Combina 12 capas de atención dispersa (QSA, con proyecciones Q6_K e indexador BF16) con 36 capas Gated DeltaNet (Q6_K, con una capa en Q8_0 para query, key, value y gate). Incluye proyecciones de hiperconexión (Q8_0), router en BF16 y cabezal de salida en Q6_K.

El artefacto añade componentes de inferencia acelerada: un bloque MTP (multi-token prediction, Q8_0, 2,8 GB), el drafter DFlash2 de incoai en cuantización Q4_0 de nazeshinjite (339 MB) para decodificación especulativa, y una torre de visión en BF16 (0,9 GB) con preprocesadores de imagen y vídeo. La tabla n-gram no está incluida en el archivo: se publica por separado en WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con arquitectura MoE de alta eficiencia (6B activos sobre 125B).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text, torre de visión BF16 con preprocesadores de imagen y vídeo).
- Decodificación especulativa mediante DFlash2 y MTP para acelerar la generación.
- Atención dispersa (QSA) y capas Gated DeltaNet para eficiencia en secuencias largas.
- Soporte de múltiples peticiones concurrentes (hasta ocho simultáneas según la model card de NInfer-all).
- Reutilización de prefijos de prompt (prompt-prefix reuse).
- Salida estructurada (structured output).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de 125B en GPU de consumo: el artefacto está diseñado para ejecutarse en una RTX 5090 gracias a la cuantización IQ3_XXS (repo de 58,7 GB) y a la decodificación especulativa con DFlash2, que reduce el coste por token al mantener solo 6B parámetros activos.
- Servicio de chat multimodal con salida estructurada: NInfer-all soporta structured output y hasta ocho peticiones concurrentes, lo que permite montar una API de generación de texto e imagen con respuestas en formato JSON validado.
- Atención al cliente con reutilización de prefijos: la función de prompt-prefix reuse acelera conversaciones multi-turno donde el system prompt y el contexto inicial se repiten entre peticiones.
- Generación asistida con decodificación especulativa: el drafter DFlash2 incluido (339 MB) permite acelerar la generación en escenarios de producción donde la latencia por token es crítica, sin necesidad de configurar un drafter externo.
- Procesamiento de documentos con imágenes: la torre de visión en BF16 con preprocesadores de imagen y vídeo permite tareas de comprensión de documentos escaneados o capturas, integrada en el mismo motor NInfer-all.
- Despliegue en contenedor: la imagen Docker ghcr.io/iamwavecut/ninfer-all facilita entornos reproducibles para equipos que necesitan servir el modelo sin compilar el fork desde fuente.
- Evaluación e investigación de cuantizaciones mixtas: el artefacto preserva los bloques ggml por tensor (con tipos distintos según capa y proyección), lo que sirve para estudiar el impacto de la cuantización mixta en la calidad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 58,7 GB, por lo que se necesita una GPU con al menos ~60 GB de VRAM para cargar el artefacto completo; el autor menciona la RTX 5090 (32 GB) como objetivo, lo que implica descarga parcial de expertos a host (host experts) o técnicas de offload no detalladas en la información disponible.
- GPU recomendadas: RTX 5090 (mencionada explícitamente en los tags); no se especifican otras GPU en la información proporcionada.
- Cabe en GPU de consumo: sí, según el tag rtx-5090, aunque con las reservas de memoria anteriores.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut), desde sus releases de GitHub o mediante la imagen Docker ghcr.io/iamwavecut/ninfer-all. Los builds estándar de NInfer rechazan este archivo porque la familia de modelo y los formatos gguf_* solo existen en NInfer-all. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card indica hasta ocho peticiones concurrentes y decodificación especulativa con DFlash2 por defecto cuando hay host experts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3 (este) | 125B totales / ~6B activos | No disponible | qwen-community-license-1.0 | Solo NInfer-all |
| unsloth/Qwen3.8-Flash-Next-GGUF (base) | 125B totales / ~6B activos | No disponible | No disponible | GGUF estándar |
| incoai/Qwen3.8-Flash-Next-DFlash2 (drafter) | No disponible | No disponible | No disponible | Hugging Face |
| nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF (drafter Q4_0) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparado ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: los builds estándar de NInfer rechazan este archivo; la familia de modelo y los formatos gguf_* solo existen en el fork iamwavecut/ninfer-all. No es portable a otros motores.
- Licencia qwen-community-license-1.0: es una licencia comunitaria con restricciones; deben revisarse los términos antes de uso comercial.
- La tabla n-gram no está incluida en el archivo; se publica por separado y es necesaria para el componente ngram del modelo (aunque NInfer-all desde el commit 57395b20b acepta tablas equivalentes con el mismo hash).
- La cuantización IQ3_XXS y los tipos por capa (IQ2_S, Q2_0, IQ4_NL) implican pérdida de precisión frente al modelo original en BF16; no se han publicado evaluaciones de calidad.
- Riesgo de alucinación: no se han publicado datos específicos; es un riesgo inherente a los modelos de lenguaje de gran escala.
- Idiomas soportados no disponibles en la información proporcionada.
- Longitud de contexto no disponible.
- El autor solicita patrocinio para costear las GPU de pruebas, lo que indica que el mantenimiento del fork puede no ser sostenible a largo plazo.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3
- https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- https://github.com/iamwavecut/ninfer-all
- https://github.com/iamwavecut/ninfer-all/releases/latest
- https://github.com/iamwavecut/ninfer-all/releases/tag/2026-11-09.2
- https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- https://github.com/Neroued/ninfer
- https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- https://selit.ski/#contact
