# WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-v3

## Resumen

Qwen3.8-Flash-Next es un modelo de mezcla de expertos (MoE) de 125.000 millones de parámetros totales y aproximadamente 6.000 millones de parámetros activos por token, con 48 capas y 512 expertos enrutados por capa (10 activos por token). Esta ficha corresponde a un artefacto cuantizado publicado por WaveCut: una conversión del GGUF Unsloth Dynamic v3.1 UD-IQ2_XS de Qwen3.8-Flash-Next al formato propietario NInfer v3, pensado para ejecutarse en el fork NInfer-all del motor NInfer.

El artefacto conserva los bloques ggml del GGUF original tensor a tensor (con la excepción de las matrices de inyección de hyper-connection, recuantizadas de BF16 a Q8_0) y añade componentes auxiliares: torre de visión en BF16 (0,9 GB), bloque MTP en Q8_0 (2,8 GB) y un drafter DFlash2 de incoai en Q4_0 (339 MB) para decodificación especulativa. El repositorio ocupa 50,9 GB y la pipeline declarada es image-text-to-text.

Su relevancia es práctica: permite ejecutar un MoE de 125B con solo ~6B activos en una GPU de consumo (el autor lo etiqueta para RTX 5090) gracias a una cuantización mixta agresiva (IQ2_S, IQ2_XXS, Q2_0, IQ4_NL) combinada con decodificación especulativa DFlash2 y reutilización de prefijos. La contrapartida es que solo funciona con el fork NInfer-all, no con NInfer estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 48 capas, 512 expertos enrutados por capa (10 activos), 36 capas Gated DeltaNet y 12 capas de atención dispersa (QSA) |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | ~6.000 millones (~6B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: IQ2_S, IQ2_XXS, Q2_0, IQ4_NL, Q4_0, Q5_0, Q6_K, IQ4_XS, Q8_0, BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF adaptado a NInfer v3 (bloques ggml por tensor) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas y 512 expertos enrutados por capa, de los cuales 10 se activan por token, lo que da un total de 125B parámetros con ~6B activos. La arquitectura no es un transformer denso convencional: combina 36 capas Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) con 12 capas de atención dispersa QSA (sparse attention), lo que reduce el coste de atención en contextos largos. Incluye además proyecciones de hyper-connection, un router en BF16 y un bloque MTP (multi-token prediction).

La cuantización de este artefacto es mixta y por proyección: los expertos enrutados usan IQ2_S en 40 capas y IQ2_XXS en 8 para gate y up; para down se emplean IQ4_NL (24 capas), Q2_0 (23) y Q5_0 (1). Los expertos compartidos van en Q8_0, las proyecciones QSA en Q6_K con indexador BF16, las capas Gated DeltaNet con query/key/value/output en Q8_0 y gate en Q6_K, y la cabeza de salida en Q6_K con tabla de tokens IQ4_XS. El router se mantiene en BF16 y las matrices de inyección de hyper-connection se recuantizan de BF16 a Q8_0 con el redondeo de referencia de ggml.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con bloque MTP para predicción multi-token.
- Procesamiento de imagen y vídeo mediante la torre de visión incluida (mmproj-BF16, 0,9 GB) con los preprocesadores de imagen y vídeo del checkpoint.
- Decodificación especulativa mediante el drafter DFlash2 de incoai (Q4_0, 339 MB), que acelera la generación cuando los expertos residen en host.
- Soporte de salida estructurada (structured output) según las notas del motor NInfer-all.
- Reutilización de prefijos de prompt (prompt-prefix reuse), útil para conversaciones multi-turno y prompts repetidos.
- Hasta ocho peticiones concurrentes en NInfer-all.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de 125B en GPU de consumo: con ~6B parámetros activos y cuantización IQ2, el modelo cabe en una RTX 5090 (etiqueta del autor), lo que permite ejecutar un modelo de escala frontera en un equipo de escritorio para prototipado y experimentación.
- Asistente multimodal de escritorio: la torre de visión en BF16 permite describir imágenes y vídeo en local, integrándose en herramientas de accesibilidad o análisis de capturas sin enviar datos a la nube.
- Generación de código en pipelines de CI/CD: el bloque MTP y la decodificación especulativa DFlash2 reducen la latencia por token, lo que resulta adecuado para autocompletado y revisión de código en entornos con requisitos de privacidad.
- Servicio de chat multi-turno con reutilización de prefijos: NInfer-all soporta prompt-prefix reuse y hasta ocho peticiones concurrentes, lo que abarata conversaciones largas con un system prompt estable.
- Extracción estructurada de información: la salida estructurada del motor permite generar JSON validado a partir de documentos o imágenes, útil en procesos de digitalización y clasificación.
- Investigación en cuantización extrema: el artefacto documenta tensor a tensor los tipos ggml empleados, lo que lo convierte en una referencia reproducible para estudiar el impacto de IQ2_S/IQ2_XXS en un MoE de 125B.
- Evaluación de decodificación especulativa: la inclusión del drafter DFlash2 y del bloque MTP permite medir ganancias de throughput frente a decodificación autoregresiva estándar en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 50,9 GB, pero la cuantización IQ2 reduce el peso efectivo de los expertos; el autor etiqueta el artefacto para RTX 5090 (32 GB de VRAM), lo que sugiere que la mayor parte de los expertos reside en host o se descarga bajo demanda. No se proporciona un desglose exacto de VRAM residente.
- GPU recomendadas: RTX 5090 según la etiqueta del autor; no se documentan otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, según el autor, en RTX 5090; no hay datos para otras consumer GPU.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut), disponible en releases de GitHub o como imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan este archivo.
- Latencia y throughput: no disponible. El autor menciona decodificación especulativa con DFlash2 y hasta ocho peticiones concurrentes, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (este artefacto, NInfer v3 IQ2_XS) | 125B totales, ~6B activos | no disponible | no disponible | qwen-community-license-1.0 | Solo NInfer-all |
| unsloth/Qwen3.8-Flash-Next-GGUF (UD-IQ2_XS) | 125B totales, ~6B activos | no disponible | no disponible | qwen-community-license-1.0 | GGUF estándar, compatible con llama.cpp y derivados |
| incoai/Qwen3.8-Flash-Next-DFlash2 | drafter especulativo | no disponible | no disponible | no disponible | Hugging Face |
| nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF (Q4_0) | drafter especulativo, 339 MB | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de modelos de otra familia comparables en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el artefacto solo funciona con NInfer-all; las builds estándar de NInfer lo rechazan porque la familia del modelo y los formatos `gguf_*` existen únicamente en el fork.
- Dependencia de la tabla n-gram: la tabla n-gram no está incluida en este repositorio; el componente `ngram` referencia su hash SHA-256 y debe obtenerse de WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all o de una tabla equivalente publicada aparte.
- Cuantización extrema: los expertos usan IQ2_S e IQ2_XXS, tipos de 2 bits que degradan la calidad respecto al modelo en BF16; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos cuantizados a 2 bits suelen incrementar el riesgo en tareas de razonamiento y matemáticas.
- Licencia: qwen-community-license-1.0 (etiquetada como "other"), con posibles restricciones de uso comercial que deben revisarse antes de producción.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible; la arquitectura híbrida Gated DeltaNet + QSA sugiere ventajas en contexto largo, pero no hay cifra publicada.
- Mantenimiento: el autor solicita patrocinio para costear las GPU de pruebas, lo que introduce riesgo de continuidad del proyecto.
- Sesgos conocidos: no disponibles.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-v3
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork compatible): https://github.com/iamwavecut/ninfer-all
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Release 2026-11-09.2: https://github.com/iamwavecut/ninfer-all/tree/2026-11-09.2
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Tabla n-gram FP8 alternativa: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Drafter DFlash2 en GGUF: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- Contacto del autor para patrocinio: https://selit.ski/#contact
