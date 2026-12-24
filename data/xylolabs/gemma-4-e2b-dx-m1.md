# Xylolabs/Gemma-4-E2B-DX-M1

## Resumen

Gemma-4-E2B-DX-M1 es un pack de cuantización INT8 en formato DXNN v9 del modelo multimodal `google/gemma-4-E2B-it` de Google, preparado por Xylolabs para ejecutarse en aceleradores NPU DEEPX DX-M1 a través de su runtime abierto `dx-open-runtime`. No es un modelo entrenado desde cero, sino una conversión del checkpoint oficial a grafos optimizados para hardware edge: 334 grafos para el decodificador de texto, 114 grafos (o 66 en la variante `vision-shared/`) para el codificador de visión y 123 grafos para el codificador de audio.

El modelo resuelve el problema de desplegar un modelo de visión-lenguaje-audio de clase "edge" sobre una NPU de bajo consumo en lugar de una GPU: las capas más costosas (bloques de decodificador, encoder de visión y encoder de audio) se ejecutan en la NPU DX-M1, mientras que embeddings, normalizaciones, atención y muestreo permanecen en la CPU del host. Según las mediciones del autor, el pack ocupa 2,14 GiB de memoria residente en la DX-M1 y decodifica a 12,81 tokens/s, con una fidelidad frente a FP32 de KL 0,079 en WikiText-2 y 30 de 33 respuestas greedy idénticas al modelo original en BF16.

Es relevante ahora porque demuestra una vía práctica de portar modelos Gemma 4 multimodales a NPUs edge con licencia Apache 2.0 y un runtime abierto, aunque con requisitos de integración manual (grafos, exportación de píxeles, tokens especiales de imagen y audio) y un rendimiento claramente inferior al de una GPU dedicada. El repositorio ocupa 9,0 GB y se publicó el 14 de diciembre de 2026, con actualización el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión + audio) cuantizado a INT8 en grafos DXNN v9 para NPU DX-M1; no se detalla la arquitectura interna del modelo base en la información disponible |
| Parametros totales | no disponible (el nombre del modelo base sugiere un tamaño "E2B" efectivo de 2 mil millones, pero no se confirma en la información proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como límite oficial; los ejemplos de uso emplean `--ctx 320` y `--ctx 384` |
| Tipos de cuantizacion | INT8 (grafos DXNN v9); se compara contra el modelo base en BF16 y FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de `google/gemma-4-E2B-it`) |
| Formato de pesos | Grafos DXNN v9 (librería `dxrt`), no safetensors ni GGUF |
| Pipeline | image-text-to-text (también soporta audio mediante `--embeds` y `--splice-token 258881`) |
| Memoria residente en NPU | 2,14 GiB en decodificación; 2,68 GiB con prefill `S = 16` |
| Tamaño del repositorio | 9,0 GB |

## Arquitectura y entrenamiento

El pack parte del modelo `google/gemma-4-E2B-it` y lo descompone en grafos independientes ejecutables en la NPU DX-M1: 334 grafos para el decodificador de texto, 114 grafos para el codificador de visión en `vision/` (157 MiB) o 66 grafos en `vision-shared/` (157 MiB, versión más rápida), y 123 grafos para el codificador de audio en `audio/` (286 MiB). Las operaciones de embeddings, normalizaciones, atención y muestreo se ejecutan en el host. No se proporcionan datos de entrenamiento, número de tokens, composición del dataset ni detalles de RLHF o DPO del modelo base en la información disponible; el pack no añade entrenamiento, solo cuantización y compilación de grafos.

La innovación destacable es la propia integración NPU-host: el runtime `dx-open-runtime` (v0.5.0 a v0.7.0 según la medición) orquesta prefill batcheado, decodificación y splice de embeddings multimodales mediante tokens especiales (`<|image>`, 256 tokens `<|image|>`, `<image|>` y `--splice-token 258881` para audio). La variante `vision-shared/` reduce los grafos del codificador de visión de 114 a 66 y mejora el tiempo de pared de 2,87 s a 1,59 s.

## Capacidades

- Generación de texto autoregresiva con el decodificador Gemma 4 cuantizado a INT8.
- Comprensión de imágenes (image-text-to-text): codificador de visión con entrada de 448x448 píxeles.
- Comprensión de audio: codificador de audio de 123 grafos integrado mediante embeddings y token de splice.
- Conversación multi-turno compatible con el chat template del modelo base (medido con 8 prompts de chat).
- Muestreo greedy y prefill batcheado soportados por `dx_open_vlm`.
- No se documenta soporte de tool calling, function calling ni uso agéntico en la información disponible.
- Idiomas y capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta modo de razonamiento extendido (etiquetas think) ni decodificación especulativa.

## Casos de uso

- Asistente multimodal en kiosco o dispositivo edge: el pack ejecuta visión (185-251 ms en NPU) y texto (12,81 tokens/s) sobre una DX-M1 M.2 sin GPU, adecuado para consultas puntuales con cámara integrada en un dispositivo de bajo consumo.
- Clasificación y descripción de imágenes en producción industrial: la entrada de 448x448 y la fidelidad coseno 0,997-0,998 frente a PyTorch FP32 permiten generar descripciones o etiquetas a partir de fotos de inspección usando `export_gemma4_pixels.py` y `dx_open_vision`.
- Transcripción y resumen de audio en local: el codificador de audio (42-125 ms NPU) junto con el token de splice permite resumir grabaciones cortas o responder preguntas sobre audio sin salir a la nube.
- Prototipado de VLM en hardware DEEPX: el pack sirve como referencia reproducible para validar el runtime `dx-open-runtime` y comparar latencias entre firmware 2.7.6 y 2.8.1 antes de optimizar una aplicación propia.
- Evaluación de fidelidad de cuantización en investigación: los pares de métricas (KL 0,079 en WikiText-2, KL 0,0307 en chat, 30/33 respuestas idénticas a BF16) permiten estudiar el impacto de INT8 en NPU sobre modelos multimodal.
- Escritorio o robot educativo con NPU: con 2,14 GiB de memoria residente y contexto de 320-384 tokens, el modelo puede atender consultas de imagen o audio en placas con DX-M1 sin depender de GPUs de consumo.

## Benchmarks y rendimiento

Los datos siguientes son los publicados por el autor en la model card, medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, host Ryzen 5 9600X, `dxm1-open 3.2.2`), con prompt de 128 tokens, 128 tokens greedy, media de 4 ejecuciones:

| Métrica | Valor |
|---|---|
| Velocidad de decodificación | 12,81 tok/s (78,07 ms/tok) |
| TTFT con prefill batcheado (128 tokens) | 433 ms (mediana de 4 ejecuciones, runtime v0.7.0) |
| Memoria residente DX-M1 | 2,14 GiB (decodificación) / 2,68 GiB (prefill `S = 16`) |
| KL en WikiText-2 (4.088 filas) | 0,07926 |
| Top-1 en WikiText-2 frente a FP32 | 89,41 % |
| KL en chat con 8 prompts (270 filas) | 0,03073 |
| Top-1 en chat frente a FP32 | 93,33 % |
| Chequeo de 33 respuestas greedy | 30/33 (BF16: 30/33) |
| `vision/` (448x448, 114 grafos, runtime v0.5.0) | 251 ms NPU / 2,87 s de pared (cos 0,997-0,998) |
| `vision-shared/` (66 grafos, runtime v0.6.0) | 185 ms NPU / 1,59 s de pared (cos 0,997-0,998) |
| `audio/` (123 grafos) | 42-125 ms NPU / 164-474 ms de pared (cos 0,977-0,992) |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni comparativas frente a otros modelos.

## Requisitos de hardware

- Acelerador obligatorio: NPU DEEPX DX-M1 (probado en tarjeta M.2 con PCIe Gen3 x4); el pack no está pensado para GPU.
- Memoria en NPU: 2,14 GiB en decodificación y 2,68 GiB con prefill `S = 16`.
- CPU host: Ryzen 5 9600X en las pruebas; el runtime se ejecuta con `--threads 6` en los ejemplos, por lo que se recomienda un host con al menos 6 hilos.
- Sistema operativo: Linux.
- Software: `dx-open-runtime` v0.5.0 a v0.7.0, firmware 2.7.6 a 2.8.1 y `dxm1-open` 3.2.2.
- No cabe en GPU de consumo porque los pesos están en formato DXNN v9 y dependen de la NPU DX-M1; se requiere el modelo base `google/gemma-4-E2B-it` para otros backends.
- Opciones de despliegue: `dx_open_vlm` y `dx_open_vision` del runtime `dx-open-runtime`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este pack.
- Rendimiento: 12,81 tok/s y 433 ms de TTFT en prefill; visión de 185-251 ms NPU y audio de 42-125 ms NPU según firmware.
- Almacenamiento: repositorio de 9,0 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Ctx | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-DX-M1 (este pack) | Cuantización INT8 DXNN de `google/gemma-4-E2B-it` para NPU DX-M1 | 320-384 tokens en ejemplos | 12,81 tok/s; KL WikiText-2 0,079; 30/33 respuestas greedy | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `google/gemma-4-E2B-it` (modelo base) | Modelo multimodal original de Google | no disponible | Referencia FP32/BF16 usada en las mediciones | Apache 2.0 (según el pack) | Hugging Face |
| NPUs de otros fabricantes (comparativa cruzada) | El autor publica datos en `npu-benchmarks` | no disponible | no disponible en esta ficha | no disponible | GitHub del autor |

No se dispone de datos de MMLU, HumanEval u otros benchmarks de este pack frente a alternativas, por lo que la comparación cuantitativa se limita a las métricas de fidelidad y velocidad publicadas por el autor.

## Limitaciones y advertencias

- Sesgos: no se documentan; al ser una cuantización del modelo base, hereda los sesgos de `google/gemma-4-E2B-it`, que no se describen en la información disponible.
- Alucinación: el top-1 frente a FP32 es del 89,41 % en WikiText-2 y 93,33 % en chat, lo que implica una deriva medible respecto al modelo original; no hay evaluación de alucinación publicada.
- Contexto e idiomas: no se declara longitud de contexto oficial ni lista de idiomas; los ejemplos usan 320-384 tokens, muy lejos de contextos largos.
- Restricciones de licencia: la ficha indica Apache 2.0 desde `google/gemma-4-E2B-it` y enlaza `license_link` a `https://ai.google.dev/gemma/docs/gemma_4_license`; conviene revisar ese enlace porque la licencia de Gemma puede imponer condiciones adicionales a un uso comercial aunque el repo declare Apache 2.0.
- Dependencia de hardware propietario: requiere NPU DEEPX DX-M1, firmware y runtime específicos; el autor declara no estar afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.
- Integración manual: hay que preparar tokens especiales de imagen (256 tokens `<|image|>`) y audio (token 258881), exportar píxeles a 448x448 y usar las variantes `vision/` o `vision-shared/` correctas.
- Uso en producción: 0 descargas y 0 likes en el momento de la ficha, proyecto comunitario independiente, sin benchmarks de tareas estándar; las métricas publicadas son del propio autor.
- Visión y audio: la similitud coseno del audio (0,977-0,992) es inferior a la de visión (0,997-0,998), y el tiempo de pared de visión (de hasta 2,87 s en `vision/`) puede ser un cuello de botella en aplicaciones interactivas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Gemma-4-E2B-DX-M1
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Licencia Gemma: https://ai.google.dev/gemma/docs/gemma_4_license
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio Tensix BFP GPTQ (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks cruzados de NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Detalles de benchmarks: BENCHMARKS.md (referenciado en la model card)
- NOTICE: NOTICE (referenciado en la model card)
- LICENSE: LICENSE (referenciado en la model card)
