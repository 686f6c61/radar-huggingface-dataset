# WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-v3

## Resumen

Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-v3 es un artefacto cuantizado en formato `.ninfer` (v3) del modelo Tess-4.5-26B-A3B-Prime-heretic, una variante "decensored" de Duckets/Tess-4.5-26B-A3B-Prime (Inkling 2 Mini) con el LoRA Prime de nokeep fusionado. El modelo original tiene 26,4B parametros totales con 3,4B activos por token, lo que lo situa en la categoria MoE de razonamiento eficiente. Lo publica el usuario WaveCut y esta pensado para ejecutarse exclusivamente en NInfer-all, un fork de NInfer mantenido por el propio autor.

El artefacto empaqueta en un unico fichero de 17,7 GiB el modelo cuantizado, la torre de vision, dos drafters de decodificacion especulativa (DSpark y DFlash2) y el tokenizador. La cuantizacion es mixta: NVFP4 en los expertos enrutados de las capas 0-19, Q8_0 en atencion, head, tabla de tokens y expertos de las capas 20-23, y FP32 en router, convoluciones, controladores de bucle y normas. Es relevante ahora porque combina tres tendencias activas: modelos MoE con bucle (looped transformer), cuantizacion NVFP4 para GPUs Blackwell y decodificacion especulativa integrada.

La licencia es Apache 2.0, pero el uso practico esta condicionado a NInfer-all: las builds estandar de NInfer rechazan el fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE (24 capas almacenadas ejecutadas como 48 visitas; capas nucleares 6-17 repetidas tres veces) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token |
| Longitud de contexto | Hasta 65.536 tokens (flag `--max-context 65536` en `ninfer-serve`) |
| Tipos de cuantizacion | Mixta: NVFP4 (expertos enrutados capas 0-19), Q8_0 (atencion, head, tabla de tokens, expertos capas 20-23), Q8_G32 (proyecciones DFlash2), IQ4_NL (drafter DSpark), FP32 (router, convoluciones, controladores de bucle, normas), BF16 (proyeccion de patches, tablas Markov, codebooks) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (fichero unico de 18.995.885.056 bytes / 17,7 GiB; SHA-256 `2e819068b80b78f242bd00c6f58aab2adc717dfd1100cead3e13ad9548209f86`) |
| Tamano del repo | 19,0 GB |
| Pipeline | image-text-to-text |
| Libreria | ninfer (requiere NInfer-all, fork de iamwavecut) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con mecanismo de bucle: almacena 24 capas pero las ejecuta como 48 visitas, repitiendo tres veces las capas nucleares 6-17. Incluye controladores de bucle explicitos (en FP32) que gestionan la iteracion. La torre de vision proviene de `mmproj-Inkling-2-Mini-Q8_0.gguf` de ggml-org (346 MB) y la proyeccion de patches esta en BF16. El artefacto integra dos drafters de decodificacion especulativa: el DSpark propio del modelo (373 MB, cuantizado en IQ4_NL con cuantizacion ponderada por entrada y tablas Markov en BF16) y el DFlash2 de incoai (`Inkling-2-Mini-DFlash2`, con proyecciones Q8_G32 y convoluciones y codebooks en BF16).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La variante "heretic" es una version decensored (sin censura) del modelo original, obtenida mediante tecnicas de "abliteration" o similar, aunque el autor no detalla el metodo en la informacion disponible. El LoRA Prime de nokeep se fusiona sobre Tess-4.5-26B-A3B para producir la variante Prime.

## Capacidades

- Generacion de texto y razonamiento (tag `reasoning`; el modelo emplea etiquetas think segun la model card).
- Codigo y matematicas: no hay confirmacion explicita en la informacion disponible, pero el modelo base esta orientado a razonamiento.
- Vision: pipeline image-text-to-text con torre de vision integrada (Q8_0, 346 MB).
- Tool calling / function calling: soportado segun el tag `tool-calling`.
- Agentes y razonamiento multi-paso: implicito en el tag `reasoning` y en la arquitectura de bucle.
- Decodificacion especulativa: dos drafters integrados (DSpark y DFlash2) para acelerar la generacion.
- Multilingue: solo ingles (`en`).
- Modo "uncensored": variante decensored sin filtros de contenido del modelo base.
- Entrada multimodal: imagenes y texto.

## Casos de uso

- Asistente multimodal en ingles para analisis de imagenes y documentos: la torre de vision integrada permite procesar imagenes junto con texto en una ventana de hasta 65.536 tokens, adecuada para tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre capturas y diagramas.
- Agentes con tool calling en pipelines automatizados: el soporte de function calling y el razonamiento multi-paso permiten construir agentes que consulten APIs o ejecuten herramientas en cadenas de varios pasos.
- Generacion de codigo asistida con contexto largo: los 65.536 tokens de contexto permiten incluir ficheros completos o varios modulos en la peticion, y la decodificacion especulativa reduce la latencia en generaciones largas.
- Razonamiento y resolucion de problemas en entornos de investigacion: el modelo base esta orientado a razonamiento y la variante "heretic" elimina restricciones de contenido, util para analisis de temas sensibles sin filtros.
- Prototipado rapido en GPUs Blackwell: la cuantizacion NVFP4 en los expertos enrutados reduce el consumo de memoria y aprovecha los tensor cores de las nuevas generaciones, util para experimentar con modelos MoE de 26B en una sola GPU.
- Servicio de inferencia local en ingles con NInfer-all: el despliegue via `ninfer-serve` con Docker (`ghcr.io/iamwavecut/ninfer-all`) permite levantar un endpoint HTTP en Linux o Windows con GPU NVIDIA.
- Evaluacion de tecnicas de decodificacion especulativa: al incluir dos drafters integrados, sirve como banco de pruebas para medir el impacto en throughput de DSpark y DFlash2 sobre un MoE con bucle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye una imagen (`assets/speed-memory.png`) con datos de velocidad de decodificacion y memoria de GPU para los pesos, pero no se proporcionan cifras numericas en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 17,7 GiB; con contexto de 65.536 tokens y la torre de vision, se necesita margen adicional para la cache KV. No se proporcionan cifras exactas de VRAM total.
- GPU recomendadas: NVIDIA con soporte para NVFP4 (Blackwell, como B200 o RTX 50 series) para aprovechar la cuantizacion de los expertos; el autor menciona compatibilidad con Tesla V100 usando la imagen Docker `cuda12.9`.
- Cabe en GPU consumer: no confirmado en la informacion disponible; el tamano de 17,7 GiB de pesos sugiere que requiere GPUs con al menos 24 GB de VRAM, como RTX 4090 o RTX 5090, aunque no se especifica.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer-all), release `2026-12-05.6` o posterior. Las builds estandar de NInfer rechazan el fichero. Docker disponible en `ghcr.io/iamwavecut/ninfer-all` con tags `cuda13.4` y `cuda12.9`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras numericas; la model card remite a la imagen `speed-memory.png`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-v3 (este) | 26,4B totales / 3,4B activos | 65.536 | Apache 2.0 | Solo NInfer-all | Cuantizacion NVFP4 mixta, vision y dos drafters integrados |
| Duckets/Tess-4.5-26B-A3B-Prime | 26,4B / 3,4B | no disponible | no disponible | Hugging Face | Modelo base sin decensurar ni cuantizar |
| WaveCut/Tess-4.5-26B-A3B-Prime-heretic | 26,4B / 3,4B | no disponible | Apache 2.0 | Hugging Face | Version decensored sin cuantizacion NVFP4 |
| WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-all | 26,4B / 3,4B | no disponible | Apache 2.0 | NInfer-all | Variante NVFP4 previa; difiere en matrices de atencion y bancos de expertos |

No se dispone de datos de benchmarks para establecer comparativas de rendimiento con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues confirmadas.
- Variante "heretic" / "uncensored": el modelo ha sido decensurado y puede generar contenido que otros modelos rechazan; no es apto para despliegues de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede producir informacion incorrecta.
- Restriccion de despliegue: el fichero solo funciona en NInfer-all; las builds estandar de NInfer lo rechazan. Esto limita la portabilidad y la integracion con ecosistemas como vLLM o llama.cpp.
- Licencia Apache 2.0, pero el uso comercial practico esta condicionado a la disponibilidad de NInfer-all, un fork mantenido por un solo autor que solicita patrocinio para costear las GPU.
- El autor advierte que el proyecto depende de financiacion personal para alquiler de GPU; el mantenimiento a largo plazo no esta garantizado.
- La cuantizacion NVFP4 en los expertos enrutados puede degradar la calidad respecto al modelo en precision completa; no se proporcionan evaluaciones comparativas.
- Contexto maximo de 65.536 tokens configurable, pero no se detalla el rendimiento en el limite de la ventana.
- No se dispone de informacion sobre sesgos conocidos del modelo base ni sobre el metodo exacto de decensurado aplicado.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-v3
- Modelo base heretic: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic
- Modelo base original: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Prime
- Variante NVFP4 previa: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-all
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Release minima: https://github.com/iamwavecut/ninfer-all/tree/2026-12-05.6
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor: https://selit.ski/#contact
