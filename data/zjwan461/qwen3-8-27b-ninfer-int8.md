# zjwan461/Qwen3.8-27B-NInfer-int8

## Resumen

Qwen3.8-27B-NInfer-int8 es una compilación comunitaria del modelo multimodal Qwen3.8-27B de Alibaba, cuantizado a int8 y empaquetado en el formato nativo `.ninfer` del motor de inferencia NInfer (desarrollado por Neroued). No se trata de un checkpoint estándar de `transformers`, `safetensors` o `sglang`: el artefacto solo puede consumirse con el motor `ninfer.exe` / `ninfer-serve.exe`, y en concreto con la bifurcación `zjwan461/ninfer-sm89-windows` (rama `main`), orientada a GPUs de arquitectura SM89 como la RTX 4080.

El repositorio agrupa en un único paquete el artefacto principal de texto, visión y MTP (`qwen3_8_27b_a8.ninfer`, 20,44 GB) junto con dos borradores de decodificación especulativa: un bloque MTP interno que corresponde al borrador DFlash2 (activado por defecto con `--spec dflash2`) y un borrador independiente DSpine (`qwen3_8_27b_dspine-drafter.ninfer`, 2,43 GB), convertido desde `tencent/Qwen3.8-27B-DSpine-b16`. La propuesta es relevante para desarrolladores que quieran ejecutar un modelo de 27B con capacidades multimodales y contexto de hasta 262 144 tokens en una única GPU de consumo con ayuda de decodificación especulativa y KV cache en int8.

El modelo base pertenece a la familia Qwen3.8 de Alibaba y la licencia declarada es Apache 2.0. El autor del repositorio no está afiliado a Alibaba, z-lab ni Tencent, y la model card indica explícitamente que el formato de artefacto y la receta de cuantización pertenecen a NInfer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión + MTP) del modelo base Qwen3.8-27B; no se detalla la arquitectura interna en la información disponible |
| Parametros totales | 27B (según el nombre del modelo base Qwen/Qwen3.8-27B); no disponible el desglose exacto |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262 144 tokens (`--max-context 262144`) |
| Tipos de cuantizacion | int8 (pesos); KV cache en int8 (`--kv-dtype int8`); borrador DSpine con receta `dspine_q8` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor nativo de NInfer; no es safetensors, GGUF ni compatible con transformers) |

## Arquitectura y entrenamiento

El artefacto redistribuye un modelo base Qwen3.8-27B de 27 000 millones de parámetros con soporte multimodal (pipeline `image-text-to-text`) y un bloque MTP (multi-token prediction) integrado en el propio artefacto principal, que actúa como borrador DFlash2 para decodificación especulativa. Adicionalmente se incluye un borrador independiente DSpine convertido desde `tencent/Qwen3.8-27B-DSpine-b16` (revisión `5f54174d`, clase `DFlashDraftModel`) con la receta de cuantización `dspine_q8`; el motor deriva la tabla dependiente de la cabeza de salida al cargar ambos artefactos juntos, manteniendo el embedding y la cabeza de salida en el artefacto objetivo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Las innovaciones técnicas destacables del empaquetado son la decodificación especulativa con dos opciones de borrador (DFlash2 integrado o DSpine externo, con `--draft-tokens` de 1 a 15), la KV cache en int8, el soporte de concurrencia (`--max-concurrency 2`) y la orientación a GPUs SM89 (RTX 4080). El motor NInfer es de un solo GPU y no requiere runtime de Python.

## Capacidades

- Generación de texto y razonamiento (heredadas del modelo base Qwen3.8-27B).
- Comprensión de imágenes: el pipeline declarado es `image-text-to-text`, con visión integrada en el artefacto principal.
- Decodificación especulativa con dos borradores: DFlash2 (bloque MTP interno, activo por defecto) y DSpine (borrador externo, `--spec dspine --draft-model ...`).
- Contexto largo de hasta 262 144 tokens con KV cache en int8.
- Inferencia concurrente limitada (`--max-concurrency 2` en los ejemplos de la model card).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling, agentes o modo de razonamiento explícito: no disponible en la información proporcionada (depende de las capacidades del modelo base Qwen3.8-27B, no documentadas aquí).

## Casos de uso

- Inferencia local multimodal en una RTX 4080: el artefacto está específicamente orientado a SM89 y cuantizado a int8, de modo que un modelo de 27B con visión y contexto de 262 144 tokens puede ejecutarse en una GPU de consumo de 16 GB de VRAM con el motor `ninfer-serve.exe`.
- Procesamiento de documentos largos con imágenes: la combinación de contexto de 262 144 tokens y entrada de imagen permite analizar informes, contratos o artículos con figuras en una sola pasada, sin trocear el documento.
- Servicio de chat multimodal de baja concurrencia: con `--max-concurrency 2` y KV cache en int8, el motor puede atender un pequeño número de sesiones simultáneas para uso personal, prototipado o equipos reducidos.
- Aceleración de generación mediante decodificación especulativa: en escenarios de generación de texto largo, el borrador DFlash2 (integrado) o DSpine (externo, hasta 15 tokens de borrador) reduce el número de pasos de decodificación del modelo objetivo.
- Evaluación comparativa de borradores especulativos: el repositorio permite alternar entre DFlash2 y DSpine con las mismas pesas objetivo, útil para medir tasas de aceptación y latencia en un entorno controlado.
- Investigación sobre cuantización int8 y KV cache int8: al ser un artefacto reproducible con checksums (`SHA256SUMS`) y registro de conversión (`conversion.json`), sirve para estudiar el impacto de la cuantización en calidad y rendimiento en GPUs SM89.
- Despliegue en entornos Windows sin Python: al consumirse con `ninfer.exe` / `ninfer-serve.exe`, encaja en estaciones de trabajo Windows donde no se quiere instalar un stack de Python ni CUDA toolkits complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto principal ocupa 20,44 GB en disco (int8) y el borrador DSpine 2,43 GB; con KV cache en int8 y contexto de 262 144 tokens, los requisitos reales de VRAM superan ampliamente los 16 GB de una RTX 4080 en configuraciones de contexto máximo. No se proporcionan cifras exactas de VRAM en la model card.
- GPU recomendadas: RTX 4080 (SM89, objetivo declarado del motor `ninfer-sm89-windows`); no se documentan otras GPU compatibles.
- GPU de consumo: sí, el empaquetado está orientado a la RTX 4080, aunque el contexto máximo de 262 144 tokens y la concurrencia de 2 pueden requerir reducir `--max-context` en GPUs de 16 GB.
- Opciones de despliegue: exclusivamente `ninfer.exe` / `ninfer-serve.exe` del motor NInfer (bifurcación `zjwan461/ninfer-sm89-windows`, rama `main`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers`.
- Latencia y throughput estimados: no disponible; la model card no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zjwan461/Qwen3.8-27B-NInfer-int8 | 27B | 262 144 tokens | `.ninfer` (motor NInfer, SM89) | Apache 2.0 | 20 descargas, 0 likes |
| Qwen/Qwen3.8-27B (modelo base) | 27B | no disponible en esta ficha | safetensors (presumiblemente, según el modelo base) | Apache 2.0 | Repositorio oficial de Alibaba |
| tencent/Qwen3.8-27B-DSpine-b16 | borrador DSpine | no disponible | no disponible | no disponible | Repositorio de Tencent en Hugging Face |

La comparativa se limita a las referencias citadas en la model card; no se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos solo funcionan con el motor compilado desde `zjwan461/ninfer-sm89-windows` (rama `main`); no son cargables por `transformers`, `safetensors`, `sglang`, vLLM, llama.cpp ni Ollama.
- Plataforma: el motor está orientado a GPUs SM89 (RTX 4080) y a Windows (`ninfer.exe`, `ninfer-serve.exe`); no se documenta soporte para otras arquitecturas ni sistemas operativos.
- Contexto máximo y VRAM: solicitar `--max-context 262144` con KV cache int8 en una GPU de 16 GB puede exceder la memoria disponible; no se publican cifras de consumo real.
- Concurrencia limitada: los ejemplos usan `--max-concurrency 2`, insuficiente para cargas de producción de alta concurrencia.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; depende del modelo base Qwen3.8-27B y de la cuantización int8.
- Idiomas soportados: no disponible.
- Licencia: Apache 2.0 según la model card; el autor del repositorio no está afiliado a Alibaba, z-lab ni Tencent, y el formato y la receta de cuantización pertenecen a NInfer (Neroued).
- Repositorio de baja adopción (20 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de mantenimiento continuado más allá de la actualización del mismo día.
- Los checksums (`SHA256SUMS`) y el registro de conversión (`conversion.json`) son la única garantía de integridad documentada; conviene verificarlos antes de usar el artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zjwan461/Qwen3.8-27B-NInfer-int8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Borrador DSpine de Tencent: https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Motor NInfer: https://github.com/Neroued/ninfer
- Bifurcación del motor para SM89 en Windows: https://github.com/zjwan461/ninfer-sm89-windows
