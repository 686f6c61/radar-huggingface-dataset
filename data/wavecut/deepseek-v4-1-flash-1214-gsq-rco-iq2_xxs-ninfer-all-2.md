# WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all

## Resumen

DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all es un artefacto cuantizado en formato GGUF del modelo DeepSeek-V4.1-Flash-1214 (actualización del 14 de diciembre de 2026 de DeepSeek-V4.1-Flash), publicado por el usuario WaveCut. No es un modelo entrenado desde cero, sino una conversión específica para NInfer-all, un fork de NInfer mantenido por iamwavecut: el artefacto solo funciona con esa bifurcación y las builds estándar de NInfer lo rechazan.

El interés de este artefacto reside en que permite ejecutar un modelo MoE de gran tamaño (con expertos enrutados, drafter DSpark de decodificación especulativa y torre de visión) en GPUs de consumo y de gama de estación de trabajo como RTX 3090, RTX 4090, RTX 5090 o RTX Pro 6000, mediante cuantización mixta IQ1_M/IQ2_XXS/IQ2_XS con importance matrix y asignaciones RCO adaptadas de ISTA-DASLab. El repositorio ocupa 147,5 GB y el fichero principal pesa 137,34 GiB.

La licencia declarada es MIT y el pipeline es image-text-to-text, por lo que el artefacto cubre tanto texto como visión. No se dispone de información sobre idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer, con drafter DSpark para decodificacion especulativa y torre de vision; inferida a partir de los tags y la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: expertos enrutados en IQ1_M (60 de 120 bancos), IQ2_XXS (42) e IQ2_XS (18); drafter DSpark en Q8_0 con expertos enrutados MXFP4; tabla Engram en IQ4_NL; cabecera de salida seleccionada por GSQ; importance matrix medida sobre 1214 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (formato NInfer v3, con bloques ggml y formatos `gguf_*` exclusivos de NInfer-all) |
| Tamano del repositorio | 147,5 GB |
| Tamano del fichero principal | 137,34 GiB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Libreria | ninfer |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El artefacto deriva de DeepSeek-V4.1-Flash-1214, un modelo MoE de DeepSeek con expertos enrutados organizados en 40 bloques de 384 expertos cada uno. La cuantización conserva los bloques ggml del GGUF de Atomic Chat tal como están almacenados: los expertos enrutados se reparten entre IQ1_M, IQ2_XXS e IQ2_XS (123,0 GiB en total), y las filas de gate de cada experto van seguidas de sus filas de up, de modo que cada experto ocupa un rango contiguo de bytes. La cabecera de salida se selecciona mediante GSQ y las asignaciones RCO de ISTA-DASLab (originalmente para la versión 1017) se adaptaron a 1214 con una importance matrix medida sobre 1214.

Junto al modelo de texto, el artefacto incluye un drafter DSpark (para decodificación especulativa) en Q8_0 con expertos enrutados MXFP4, tomado de la release, y una torre de visión también procedente de la release. La tabla Engram es la de 1214 (IQ4_NL), con sus propias filas y digest; cada modelo lee únicamente la tabla de su release. El encoder de la release 1214 cambió respecto a 1017: conserva los tokens de control solo donde los escribe la plantilla, de modo que la grafía de un token especial dentro de un mensaje es texto plano. El frontend DeepSeek de NInfer renderiza los prompts del encoder de 1017 (idénticos para mensajes ordinarios) y todavía no hace esa distinción.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran escala, ejecutable en GPUs de consumo mediante cuantización IQ1/IQ2.
- Capacidades de visión: el pipeline es image-text-to-text y el artefacto incluye la torre de visión de la release.
- Decodificación especulativa mediante el drafter DSpark incluido, orientada a reducir la latencia de generación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Memoria externa tipo Engram (tabla Engram de 1214 en IQ4_NL) integrada en el artefacto.

## Casos de uso

- Inferencia local en GPU de consumo: el artefacto está diseñado y probado para GPUs como RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000, lo que permite ejecutar un MoE de gran tamaño en hardware de escritorio sin recurrir a clústeres.
- Asistentes multimodales de escritorio: al incluir torre de visión y pipeline image-text-to-text, puede usarse para descripción de imágenes, preguntas sobre capturas o análisis de documentos escaneados en aplicaciones locales.
- Generación de código asistida en local: la model card reporta métricas de perplejidad y acuerdo top-1 específicas sobre código, lo que indica que el artefacto se ha evaluado para cargas de trabajo de programación.
- Investigación sobre cuantización extrema: sirve como caso de estudio reproducible de cuantización mixta IQ1_M/IQ2_XXS/IQ2_XS con importance matrix y asignaciones RCO, útil para quienes estudian el compromiso entre tamaño y calidad.
- Experimentación con decodificación especulativa: el drafter DSpark en Q8_0 con expertos MXFP4 permite medir aceleraciones de decodificación especulativa en NInfer-all.
- Despliegue en entornos con restricciones de memoria: con 137,34 GiB de pesos, es una de las representaciones más compactas del modelo base, adecuada para máquinas con VRAM limitada o con offload parcial.
- Evaluación comparativa de releases: la model card compara este artefacto con el IQ1_M de la release 1017, por lo que puede emplearse para validar diferencias entre versiones del modelo base.

## Benchmarks y rendimiento

Atomic Chat midió este GGUF con llama.cpp frente a la release (expertos MXFP4 nativos, pesos densos en BF16), en 12 ventanas de 4.096 tokens cada una:

| Metrica | GGUF cuantizado | Release (MXFP4/BF16) | Diferencia |
|---|---|---|---|
| Perplejidad en texto neutro | 2,854 | 2,515 | +0,339 |
| Acuerdo top-1 en texto neutro | 85,2 % | 100 % (referencia) | -14,8 pp |
| Perplejidad en codigo | 2,093 | 1,896 | +0,197 |
| Acuerdo top-1 en codigo | 90,3 % | 100 % (referencia) | -9,7 pp |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 137,34 GiB, por lo que se requiere un entorno con al menos esa capacidad entre VRAM y memoria del sistema; no se dispone de cifras de VRAM adicional para contexto o caché KV.
- GPUs recomendadas según los tags del repositorio: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000. No se mencionan A100 ni H100.
- Cabe en GPU de consumo: sí, según los tags, en RTX 3090, RTX 4090 y RTX 5090, presumiblemente con offload parcial dado el tamaño de los pesos.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` desde el commit `8b736a7a8` o release nativa posterior; build compatible 2026-12-17.4; imagen Docker `ghcr.io/iamwavecut/ninfer-all`). Las builds estándar de NInfer rechazan el fichero porque la familia de modelo y los formatos `gguf_*` solo existen en esa bifurcación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Versión base | Cuantizacion | Tamano | Drafter | Tabla Engram | Licencia |
|---|---|---|---|---|---|---|
| Este artefacto | DeepSeek-V4.1-Flash-1214 (2026-12-14) | GSQ-RCO IQ2_XXS mixta (IQ1_M/IQ2_XXS/IQ2_XS), imatrix sobre 1214 | 137,34 GiB | DSpark de la release en Q8_0 con expertos MXFP4 | 1214, IQ4_NL | MIT |
| WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all | DeepSeek-V4.1-Flash-1017 | GSQ-RCO IQ1_M de ISTA-DASLab (IQ1_S a IQ2_S) | 117,18 GiB | STQ de beamster | 1017 | no disponible en la información proporcionada |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | DeepSeek-V4.1-Flash-1214 | GSQ-RCO (GGUF de partida) | no disponible | no disponible | 1214 (revisión `ba936ab8`) | no disponible en la información proporcionada |

## Limitaciones y advertencias

- Compatibilidad restringida: el artefacto solo funciona con NInfer-all; las builds estándar de NInfer lo rechazan. Requiere la rama `master` desde el commit `8b736a7a8` o la release nativa correspondiente.
- Divergencia del encoder: NInfer renderiza los prompts del encoder de 1017 y no distingue los tokens de control como lo hace el encoder de 1214, lo que puede afectar a mensajes que contengan grafías de tokens especiales.
- Pérdida de calidad por cuantización: la perplejidad aumenta de 2,515 a 2,854 en texto neutro y el acuerdo top-1 baja al 85,2 %; en código, la perplejidad pasa de 1,896 a 2,093 con un acuerdo del 90,3 %. Son degradaciones medibles frente a la release.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación en la información disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible en los metadatos del repositorio.
- Restricciones de licencia: la licencia declarada es MIT, pero no se detallan términos adicionales del modelo base DeepSeek-V4.1-Flash-1214 en la información proporcionada.
- Dependencia de la tabla Engram: cada modelo lee solo la tabla de su release; mezclar tablas de 1017 y 1214 produce resultados incorrectos.
- Madurez del ecosistema: el soporte depende de un fork mantenido por un único desarrollador que declara buscar patrocinadores para costear las GPU de pruebas, lo que supone un riesgo de continuidad para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de origen (Atomic Chat): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Metricas de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/blob/main/metrics.json
- Artefacto 1017 GSQ-RCO IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Tabla Engram 1214: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Tabla Engram 1017: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- NInfer (upstream): https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
