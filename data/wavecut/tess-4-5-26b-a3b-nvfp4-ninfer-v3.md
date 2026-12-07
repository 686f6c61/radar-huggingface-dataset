# WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-v3

## Resumen

Tess-4.5-26B-A3B-NVFP4-NInfer-v3 es un artefacto de cuantización publicado por WaveCut para el motor de inferencia NInfer, construido sobre el modelo Tess-4.5-26B-A3B de Migel Tissera. Tess es a su vez un ajuste fino orientado a coding agéntico del modelo Inkling 2 Mini de Thinking Machines, con 26,4 mil millones de parámetros totales y 3,4 mil millones activos por token (arquitectura MoE). El artefacto empaqueta en un único fichero `.ninfer` los pesos del modelo, la torre de visión, el drafter DSpark y el drafter DFlash2 de incoai, lo que permite decodificación especulativa y entrada de imagen y texto en un solo despliegue.

El problema que resuelve es la distribución de un modelo MoE multimodal de 26B en un formato que cabe y funciona en GPUs de consumo: el fichero ocupa 17,7 GiB y se ha validado en una RTX 3090 de 24 GB, con opción de mantener los expertos enrutados en memoria de host fijada. La relevancia actual está en la combinación de cuantización NVFP4 para expertos, decodificación especulativa integrada y soporte de tool calling y razonamiento, orientada a flujos agénticos de programación.

La licencia es Apache 2.0 y el idioma declarado es únicamente inglés. El autor del artefacto advierte explícitamente de que no se ejecutaron benchmarks de tarea sobre este fichero concreto, por lo que las puntuaciones del modelo base no son extrapolables a esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y capas en bucle (looped transformer); 24 capas almacenadas ejecutadas como 48 visitas, con las capas centrales 6-17 repetidas tres veces |
| Parametros totales | 26,4 mil millones |
| Parametros activos | 3,4 mil millones por token |
| Longitud de contexto | Hasta 65.536 tokens configurable en el servidor (`--max-context 65536`) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados (capas 0-19), Q8_0 en atención, cabeza, tabla de tokens y expertos de capas 20-23, FP32 en router, convoluciones, controladores de bucle y normas; torre de visión Q8_0 con proyección de parches BF16; drafter DSpark IQ4_NL; drafter DFlash2 Q8_G32 |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor propio de NInfer; 1.246 objetos: 856 FP32, 246 Q8_0, 48 BF16, 40 NVFP4, 36 Q8_G32, 15 IQ4_NL) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura de mezcla de expertos con capas en bucle: almacena 24 capas pero ejecuta 48 visitas, repitiendo tres veces las capas centrales 6-17. Los expertos enrutados de las capas 0-19 se almacenan en NVFP4, mientras que la atención, la cabeza de salida y los expertos de las capas 20-23 se mantienen en Q8_0; el router, las convoluciones, los controladores de bucle y las normas permanecen en FP32. Tess es un ajuste fino de este modelo base orientado a coding agéntico, con soporte de tool calling y razonamiento, según los tags del autor.

El artefacto no reentrena ni modifica los pesos: según la model card, los pesos son los del GGUF del autor byte a byte. La torre de visión es idéntica tensor a tensor a la del modelo base y procede de `mmproj-Inkling-2-Mini-Q8_0.gguf` de ggml-org, con 346 MB frente a 642 MB en BF16. Se incorporan dos drafters para decodificación especulativa: DSpark, re-cuantizado de BF16 a IQ4_NL (373 MB frente a 749 MB), y DFlash2 de incoai, entrenado para el modelo base, con proyecciones Q8_G32 y convoluciones y codebooks en BF16. La verificación de fidelidad del GGUF se limitó a los expertos 0 y 77 de las capas 0 y 20: los valores NVFP4 de la capa 0 coinciden bit a bit con el checkpoint, mientras que los expertos de la capa 20, MXFP8 en el checkpoint, son Q8_0 en el GGUF del autor y difieren un 0,54-0,55 % en RMS relativo.

## Capacidades

- Generación de texto y razonamiento, con control de esfuerzo de razonamiento (`reasoning_effort` en `high` o `xhigh`).
- Generación de código y flujos de coding agéntico, según el ajuste fino del modelo base.
- Entrada de imagen y texto (pipeline `image-text-to-text`) mediante torre de visión Q8_0 integrada.
- Tool calling y function calling: el autor recomienda pasar las definiciones reales de herramientas en el campo `tools`.
- Razonamiento multi-paso y uso en agentes, con la recomendación de incluir el directorio de trabajo en el system prompt.
- Decodificación especulativa integrada con dos drafters seleccionables (DSpark por defecto, DFlash2 con `--spec dflash2 --draft-min-p 0.5`, o desactivada con `--spec none`).
- Servidor compatible con los protocolos OpenAI y Anthropic en el puerto 8080.
- Capacidades multilingües: no disponibles más allá del inglés declarado.

## Casos de uso

- Asistente de programación agéntico en local: el modelo puede ejecutar bucles de razonamiento con tool calling sobre un contexto de hasta 65.536 tokens, adecuado para tareas de refactorización o depuración que requieren leer varios ficheros y llamar a herramientas del sistema.
- Automatización de revisión de código en pipelines de CI/CD: el servidor expone la API de OpenAI, de modo que puede conectarse a herramientas existentes para analizar diffs o generar parches con las definiciones de herramientas inyectadas en `tools`.
- Análisis de capturas de pantalla e imágenes técnicas: la torre de visión integrada permite pasar imágenes junto al texto, útil para interpretar errores en pantalla, diagramas de arquitectura o documentación visual.
- Despliegue en estación de trabajo con GPU de consumo: con 17,7 GiB de fichero y un consumo planificado de 18,0-18,7 GiB en una RTX 3090, sirve para prototipado y uso individual sin infraestructura de centro de datos.
- Servicio interno con memoria limitada: la opción `--expert-residency host` mantiene los expertos enrutados en 14,7 GiB de memoria de host fijada, lo que permite ejecutar el modelo en tarjetas de 24 GB con menos margen de VRAM.
- Inferencia de baja latencia con decodificación especulativa: los drafters DSpark o DFlash2 aceleran la generación en cargas de un solo flujo, apropiado para asistentes interactivos donde importa el tiempo hasta el primer token y la velocidad por token.
- Evaluación comparativa de cuantizaciones: al conservar los tensores del GGUF y publicar comprobaciones de fidelidad, sirve para estudiar el impacto de NVFP4 frente a Q8_0 en expertos dentro de un MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se ejecutaron benchmarks de tarea sobre este artefacto y que las puntuaciones de la ficha de Tess fueron medidas por su autor sobre otros ficheros. Las únicas comprobaciones publicadas son de fidelidad de pesos y de aceptación del drafter:

| Comprobacion | Resultado |
|---|---|
| Expertos NVFP4, capa 0, frente al checkpoint | Idénticos bit a bit |
| Expertos capa 20 (Q8_0 en GGUF, MXFP8 en checkpoint) | Diferencia de 0,54-0,55 % RMS relativo |
| Drafter (cuatro prompts retenidos: agéntico con herramientas, código, prosa, ruso) | Todas las variantes generaron el mismo texto que `--spec none` |

## Requisitos de hardware

- VRAM estimada: 16,4 GiB de pesos en GPU con `--spec none` y contexto de 8.192 tokens (18,0 GiB planificados); 16,8 GiB con DSpark (18,4 GiB); 17,0 GiB con DFlash2 (18,7 GiB); 17,1 GiB con visión y contexto de 65.536, dejando 2,64 GiB libres tras el arranque.
- GPU validadas: RTX 3090 de 24 GB según las mediciones publicadas; el contenedor Docker ofrece variantes `cuda13.4` y `cuda12.9` (esta última para Tesla V100).
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como la RTX 3090; con `--expert-residency host` los expertos enrutados ocupan 14,7 GiB de memoria de host fijada, probado solo en una tarjeta de 24 GB.
- Sistemas operativos: Linux y Windows con GPUs NVIDIA.
- Opciones de despliegue: NInfer-all (rama `master`, release `2026-11-27.5` o posterior) mediante `ninfer-serve` o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las compilaciones estándar de NInfer rechazan el fichero.
- Latencia y throughput: no disponibles; no se publican cifras de velocidad, solo la aceptación del drafter sin valores numéricos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-NVFP4-NInfer-v3 | 26,4B | 3,4B | 65.536 | Apache 2.0 | `.ninfer` | Artefacto con visión y dos drafters; sin benchmarks de tarea |
| migtissera/Tess-4.5-26B-A3B (base) | 26,4B | 3,4B | No disponible | Apache 2.0 | No disponible | Checkpoint original; puntuaciones medidas por el autor sobre otros ficheros |
| migtissera/Tess-4.5-26B-A3B-GGUF | 26,4B | 3,4B | No disponible | Apache 2.0 | GGUF | Fuente de los pesos de este artefacto; drafter DSpark en BF16 |
| thinkingmachines/Inkling-2-Mini | 26,4B | 3,4B | No disponible | No disponible | No disponible | Modelo base de Tess; torre de visión idéntica tensor a tensor |

## Limitaciones y advertencias

- No se han ejecutado benchmarks de tarea sobre este artefacto; las puntuaciones publicadas para Tess corresponden a otros ficheros y no son extrapolables.
- La verificación de fidelidad del GGUF se limitó a los expertos 0 y 77 de las capas 0 y 20, no al conjunto de los pesos.
- El idioma declarado es únicamente inglés; el rendimiento en castellano no está documentado.
- Requiere una compilación específica de NInfer (release `2026-11-27.5` o posterior); las compilaciones estándar rechazan el fichero, lo que limita la portabilidad frente a GGUF o safetensors.
- Solo se ha probado en GPUs NVIDIA con Linux y Windows; no hay soporte documentado para otras plataformas.
- El autor recomienda un formato de prompt concreto (directorio de trabajo en el system prompt, herramientas reales en `tools`, `reasoning_effort` en `high` o `xhigh`); desviarse de él puede degradar el comportamiento agéntico.
- Riesgo de alucinación y sesgos: no documentados en la información disponible para este artefacto.
- La licencia Apache 2.0 permite uso comercial, pero el artefacto depende de componentes de terceros (torre de visión de ggml-org, drafter DFlash2 de incoai) cuyas condiciones deben verificarse por separado.
- El proyecto depende de patrocinio para costear las GPU de desarrollo, según indica el propio autor, lo que supone un riesgo de mantenimiento a medio plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-v3
- Modelo base Tess-4.5-26B-A3B: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- GGUF del autor: https://huggingface.co/migtissera/Tess-4.5-26B-A3B-GGUF
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release 2026-11-27.5: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-11-27.5
- Contacto del autor: https://selit.ski/#contact
