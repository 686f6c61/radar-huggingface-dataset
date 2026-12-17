# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-all

## Resumen

Qwen3.8-Flash-Next GSQ-RCO IQ3_S (artefacto NInfer v3) es una cuantización mixta de precisión del modelo Qwen3.8-Flash-Next, un mixture of experts (MoE) de 125.000 millones de parámetros totales con unos 6.000 millones de parámetros activos por token, publicado por el usuario WaveCut a partir del GGUF de ISTA-DASLab. El artefacto está empaquetado específicamente para NInfer-all, un fork de NInfer, y no funciona con builds estándar de NInfer ni con otros motores de inferencia habituales.

La relevancia de esta ficha radica en que documenta un formato de cuantización extremadamente agresivo (3,50 bits por peso en los pesos del transformer) diseñado para ejecutar un modelo MoE de 125B en GPUs de consumo como la RTX 3090, RTX 5090 o RTX Pro 6000. Incluye además la torre de visión en BF16 (0,9 GB) y un bloque MTP con el drafter DFlash2 para decodificación especulativa, lo que lo convierte en un caso de estudio de optimización de inferencia sobre hardware limitado.

El modelo base es multimodal (image-text-to-text), con 48 capas que combinan 36 capas Gated DeltaNet y 12 capas de atención dispersa (QSA), y se distribuye bajo la licencia qwen-community-license-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 48 capas (36 Gated DeltaNet + 12 sparse-attention QSA), 512 expertos enrutados por capa, 10 activos por token |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | ~6.000 millones (6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (3,50 bits por peso en pesos del transformer); mezcla por tensor: IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL, Q2_0, Q4_K, Q5_K, Q6_K, Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (license: other) |
| Formato de pesos | GGUF (NInfer v3) |
| Tamano del repo | 397,7 GB |
| Torre de vision | mmproj-Qwen3.8-Flash-Next-BF16.gguf (0,9 GB, 27 bloques, ancho 1152, merge 2×2 a 2560) |
| Libreria / motor | ninfer (requiere NInfer-all, rama master, commit 5395ec30b o posterior) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es un mixture of experts de 48 capas con 512 expertos enrutados por capa y 10 activos por token, lo que da unos 6B de parámetros activos sobre un total de 125B. La combinación de capas no es uniforme: 36 capas usan Gated DeltaNet (un mecanismo de estado recurrente lineal) y 12 capas usan sparse-attention (QSA), lo que da un modelo híbrido entre atención dispersa y capas recurrentes lineales. El router se mantiene en BF16, igual que en el GGUF original.

La cuantización GSQ-RCO distribuye tipos de cuantización por tensor y por capa: los expertos enrutados usan IQ2_S (20 capas), IQ3_XXS (17), IQ3_S (10) e IQ4_XS (1) en gate/up, y IQ4_NL (39) o Q2_0 (9) en down; los expertos compartidos mezclan IQ4_NL, Q8_0, Q4_K, Q5_K, Q6_K e IQ4_XS. Las proyecciones de hyper-connection se recuantizan de BF16 a Q8_0, y los controles GDN, normas, convolución, A_log y dt_bias se restauran en BF16/FP32 siguiendo las convenciones del exportador de llama.cpp. El artefacto incluye el bloque MTP y el drafter DFlash2 para decodificación especulativa. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con un MoE de 6B parámetros activos, lo que reduce el coste computacional por token frente a un modelo denso de 125B.
- Capacidad multimodal image-text-to-text: la torre de visión BF16 procesa imágenes y vídeo con preprocesador configurado, con merge 2×2 de parches a dimensión 2560.
- Decodificación especulativa mediante el drafter DFlash2 incluido en el artefacto (NInfer usa DFlash2 por defecto salvo que `--spec` indique lo contrario).
- Bloque MTP (multi-token prediction) incluido en el archivo.
- Salida estructurada (structured output) soportada por el motor NInfer.
- Reutilización de prefijo de prompt (prompt-prefix reuse) y hasta ocho peticiones concurrentes en NInfer.
- Capacidades de tool calling, agentes, razonamiento multi-paso y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de 125B en GPU de consumo: el artefacto está pensado para RTX 3090, RTX 5090 y RTX Pro 6000, permitiendo ejecutar un modelo de gran tamaño con cuantización de 3,50 bits por peso en hardware que de otro modo no podría alojarlo.
- Servicio multimodal de imagen y texto: la torre de visión BF16 integrada permite clasificar, describir o responder preguntas sobre imágenes y vídeo en un único pipeline image-text-to-text.
- Despliegue con concurrencia moderada: NInfer sirve hasta ocho peticiones concurrentes con reutilización de prefijo de prompt, adecuado para entornos de desarrollo o equipos pequeños con cargas intermitentes.
- Generación con salida estructurada: el soporte de structured output del motor facilita integrar el modelo en pipelines que requieren JSON o esquemas fijos, como extracción de datos o formularios.
- Aceleración mediante decodificación especulativa: el drafter DFlash2 incluido reduce la latencia de generación en cargas de texto largo, útil en asistentes interactivos donde el tiempo de respuesta es crítico.
- Investigación en cuantización extrema: el artefacto documenta una mezcla de tipos de cuantización por tensor (IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q2_0, Q4_K, Q5_K, Q6_K, Q8_0) que sirve como referencia para estudiar el impacto de la precisión mixta en modelos MoE.
- Evaluación de arquitecturas híbridas Gated DeltaNet + QSA: las 36 capas Gated DeltaNet y 12 capas QSA permiten estudiar el comportamiento de modelos híbridos recurrentes-atención en tareas de contexto largo, aunque la longitud de contexto no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 397,7 GB en disco; la cuantización es de 3,50 bits por peso en los pesos del transformer, con torre de visión de 0,9 GB en BF16. No se proporciona una cifra exacta de VRAM de inferencia.
- GPU objetivo declaradas en los tags: RTX 3090, RTX 5090 y RTX Pro 6000.
- Cabe en GPU de consumo: sí, según los tags del autor, en RTX 3090, RTX 5090 y RTX Pro 6000 (no se detalla el reparto de capas entre GPU y host).
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer, rama master, commit 5395ec30b o posterior), disponible en releases de GitHub o como imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Los builds estándar de NInfer rechazan estos archivos.
- Latencia y throughput: no disponible. El artefacto incluye el drafter DFlash2 para decodificación especulativa, que el autor indica que NInfer usa por defecto con expertos en host.
- Dependencia adicional: la tabla n-gram no está en este archivo; el componente `ngram` referencia la tabla publicada en WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all (SHA-256 dd55c289…6cc3), legible por NInfer-all desde el commit 57395b20b.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La comparación se limita a los aspectos estructurales conocidos:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next GSQ-RCO IQ3_S (NInfer-all) | 125B | ~6B | no disponible | qwen-community-license-1.0 | NInfer-all |
| Qwen3.8-Flash-Next GSQ-RCO GGUF (ISTA-DASLab) | 125B | ~6B | no disponible | no disponible | llama.cpp / GGUF genérico |
| Qwen3.8-Flash-Next (modelo base) | 125B | ~6B | no disponible | qwen-community-license-1.0 | no disponible |

## Limitaciones y advertencias

- Compatibilidad restringida: el artefacto solo funciona con NInfer-all (fork de NInfer); los builds estándar de NInfer lo rechazan y otros motores como llama.cpp, vLLM u Ollama no están soportados según la model card.
- Dependencia de versión: requiere el commit 5395ec30b o posterior para el modelo y el commit 57395b20b o posterior para la tabla n-gram; versiones anteriores no cargarán el archivo.
- Cuantización muy agresiva: 3,50 bits por peso con expertos en IQ2_S e IQ3_XXS en 37 de las 48 capas, lo que implica pérdida de precisión frente al modelo en BF16; no se han publicado evaluaciones que cuantifiquen esa degradación.
- Tabla n-gram externa: el archivo no incluye la tabla n-gram y depende de un repositorio separado (WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all); sin ella el componente ngram no puede cargarse.
- Licencia: qwen-community-license-1.0 con cláusulas comunitarias; es necesario revisar el texto de la licencia antes de uso comercial.
- Idiomas y contexto: no disponibles en la información proporcionada, por lo que no se puede garantizar cobertura multilingüe ni una ventana de contexto concreta.
- Sesgos y alucinación: no se han documentado sesgos conocidos ni tasas de alucinación en la información disponible.
- Proyecto mantenido por un particular: el autor solicita patrocinio para costear las GPU de desarrollo, lo que supone un riesgo de continuidad del proyecto.
- Repo de gran tamaño (397,7 GB): requiere almacenamiento considerable y descarga lenta; la cuantización mixta por tensor complica el ajuste manual de precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-all
- Modelo base (GGUF): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit del modelo: https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d
- Commit de la tabla n-gram: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- NInfer upstream: https://github.com/Neroued/ninfer
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor: https://selit.ski/#contact
- Papers referenciados en los tags: arXiv:2604.18556 y arXiv:2605.00649
