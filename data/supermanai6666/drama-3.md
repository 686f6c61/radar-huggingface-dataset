# supermanai6666/drama-3

## Resumen
Drama 3 es un modelo de síntesis de voz (text-to-speech) de nueva generación desarrollado por Fish Audio, orientado a escenas con múltiples personajes y contenido de formato largo. El modelo combina un backbone de texto con arquitectura MoE de 35.899.643.008 parámetros totales (3.000 millones activos por token) y atención híbrida (full + linear), junto a un decodificador de audio Codebook-MTP de 10 codebooks decodificados de forma causal sobre toda la secuencia.

Resuelve el problema de generar diálogos con varios hablantes de forma coherente, soportando clonación de voz, edición de audio por continuación y control mediante etiquetas de hablante (`<|speaker:0|>` hasta `<|speaker:15|>`) para hasta 16 personajes en un mismo texto. Además, acepta instrucciones en lenguaje natural y etiquetas puntuales incrustadas en el texto (por ejemplo, `[sighs]`, `[laughs]`) para modelar emoción y eventos no verbales en la posición exacta en que deben sonar.

Es relevante ahora porque introduce el despliegue en producción desde el primer día en SGLang-Omni y vLLM-Omni, con streaming por fragmentos, troceado automático de textos largos y métricas publicadas de rendimiento en GPU H200 (TTFA p50 inferior a 90 ms a concurrencia 1). El repositorio ocupa 41,5 GB y los pesos se distribuyen en safetensors, con expertos MoE en FP8 y el resto en bf16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con backbone de texto y atención híbrida (full + linear); decodificador de audio Codebook-MTP de 10 codebooks causales |
| Parámetros totales | 35.899.643.008 |
| Parámetros activos | 3.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 en expertos MoE; bf16 en el resto de pesos (otras cuantizaciones: no disponible) |
| Idiomas soportados | 84 idiomas, entre ellos zh, en, ja, ko, es, pt, ar, ru, fr, de, sv, it, tr, no, nl, cy, eu, ca, da, gl, ta, hu, fi, pl, et, hi, la, ur, th, vi, jw, bn, yo, sl, cs, sw, nn, he, ms, uk, id, kk, bg, lv, my, tl, sk, ne, fa, af, el, bo, hr, ro, sn, mi, yi, am, be, km, is, az, sd, br, sq, ps, mn, ht, ml, sr, sa, te, ka, bs, pa, lt, kn, si, hy, mr, as, gu, fo |
| Licencia | fish-audio-community-license (categoría "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo se apoya en un backbone de texto con arquitectura Mixture-of-Experts: 35.899.643.008 parámetros totales de los que solo 3.000 millones se activan por token, lo que reduce el coste computacional por paso de decodificación. La atención es híbrida, combinando capas de atención completa con capas de atención lineal, un esquema habitual para mantener calidad en secuencias largas con menor coste. Los expertos MoE se almacenan en FP8 y el resto de los pesos en bf16.

La parte de audio la resuelve un decodificador Codebook-MTP que decodifica 10 codebooks de forma causal sobre toda la secuencia, lo que permite generar audio en streaming token a token y editar tomas anteriores reinyectando los tokens VQ previos como contexto (el mecanismo que la model card denomina "editing as continuation"). El control de personajes se realiza mediante etiquetas de hablante `<|speaker:0|>` a `<|speaker:15|>`, y el control de emoción mediante etiquetas puntuales insertadas en el texto. Los textos largos se trocean automáticamente y se pueden emitir en streaming por fragmentos.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades
- Generación de voz multi-hablante con hasta 16 personajes diferenciados en un mismo texto mediante etiquetas de hablante.
- Clonación de voz a partir de un clip de referencia con su transcripción.
- Generación de voz emocional con etiquetas puntuales de eventos no verbales (`[sighs]`, `[laughs]`) colocadas en la posición exacta del texto.
- Edición de audio por continuación: se reenvían los tokens VQ de tomas anteriores para modificar palabras conservando el contexto acústico, y admite encadenar varias ediciones.
- Control en lenguaje natural, según la descripción del autor.
- Streaming por fragmentos y troceado automático de textos largos.
- Soporte multilingüe en 84 idiomas, incluido castellano.
- Integración con SGLang-Omni y vLLM-Omni mediante API tipo `/v1/tts`.
- No se documentan en la información disponible capacidades de visión, audio de entrada fuera de la referencia de clonación, tool calling ni razonamiento agéntico.

## Casos de uso
- Audiolibros y ficción narrada: el modelo permite asignar hasta 16 voces distintas dentro de un mismo texto con etiquetas de hablante, lo que encaja con diálogos de novela donde cada personaje necesita una voz estable a lo largo de capítulos largos.
- Doblaje y localización de contenido: con 84 idiomas soportados y clonación de voz desde un clip de referencia, se puede generar una pista en castellano manteniendo el timbre del actor original o, alternativamente, crear voces nuevas por personaje.
- Producción de pódcast y radio: el streaming con TTFA p50 de 88,9 ms a concurrencia 1 permite emitir respuestas de voz casi en tiempo real en formatos interactivos o cápsulas pregrabadas con múltiples locutores.
- Asistentes de voz y agentes conversacionales: la combinación de clonación de voz, control de emoción y una API compatible con `/v1/tts` en vLLM-Omni facilita integrar síntesis de voz expresiva en pipelines de atención al cliente.
- Edición de locuciones sin regrabar: la edición por continuación permite cambiar una palabra o una cifra (por ejemplo, "Wednesday" por "Thursday", o "noon" por "five") reinyectando las tomas previas, evitando volver a grabar la frase completa.
- Videojuegos y NPC con diálogo extenso: el soporte de etiquetas de hablante y de eventos emocionales permite generar líneas de varios personajes y reacciones no verbales (`[sighs]`, `[laughs]`) desde un único texto guionizado.
- Accesibilidad y lectura de contenidos largos: el troceado automático y el streaming por fragmentos hacen viable convertir artículos o documentos extensos en audio sin cortes manuales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí publica métricas de rendimiento en servicio sobre una NVIDIA H200 con peticiones en streaming y prompts de Seed-TTS en inglés, con clonación desde una referencia pre-codificada (`temperature` 1.0, `top_p` 0.9, `top_k` 30, `max_new_tokens` 500):

| Concurrencia | Throughput (frames/s) | TTFA p50 | TTFA p95 | RTF (media) |
|---:|---:|---:|---:|---:|
| 1 | 166,7 | 88,9 ms | 90,8 ms | 0,131 |
| 2 | 287,0 | 96,2 ms | 130,1 ms | 0,152 |
| 4 | 467,6 | 108,2 ms | 156,4 ms | 0,186 |
| 8 | 678,1 | 153,2 ms | 210,9 ms | 0,256 |
| 16 | 927,6 | 210,1 ms | 287,2 ms | 0,373 |
| 32 | 1.244,7 | 304,6 ms | 396,1 ms | 0,551 |
| 64 | 1.687,3 | 450,9 ms | 1.020,1 ms | 0,801 |

Cada celda es la media de cuatro ejecuciones. El TTFA es el tiempo hasta el primer audio y el RTF es el tiempo desde el envío de la petición hasta el último fragmento de audio dividido por la duración del audio devuelto.

## Requisitos de hardware
- El repositorio ocupa 41,5 GB y los pesos están en FP8 (expertos MoE) y bf16 (resto), por lo que la inferencia exige memoria suficiente para alojar el conjunto completo de parámetros más la caché KV; no se dispone de estimaciones oficiales de VRAM en la información proporcionada.
- Las métricas publicadas se midieron en NVIDIA H200; no se aportan datos para A100, H100, RTX 4090 ni GPUs de consumo.
- No se indica si el modelo cabe en GPU de consumo; con 35.899.643.008 parámetros totales y formato nativo FP8/bf16, el despliegue en una única GPU de consumo no está documentado.
- Opciones de despliegue: SGLang-Omni (`sgl-omni serve --model-path fishaudio/drama-3 --port 8000`) y vLLM-Omni (`vllm serve fishaudio/drama-3 --omni --port 8091`).
- Rendimiento en una H200: 166,7 frames/s y TTFA p50 de 88,9 ms a concurrencia 1; 1.687,3 frames/s y TTFA p50 de 450,9 ms a concurrencia 64, con RTF media de 0,801.
- No se documenta soporte para llama.cpp, Ollama, TGI ni similares en la información disponible.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la información proporcionada (ni parámetros, ni ventanas de contexto, ni resultados de benchmarks de alternativas de síntesis de voz multi-hablante), por lo que la comparativa no está disponible.

## Limitaciones y advertencias
- La licencia es la fish-audio-community-license, una licencia comunitaria de la categoría "other"; deben revisarse sus términos antes de cualquier uso comercial.
- El repositorio aparece publicado bajo la cuenta `supermanai6666`, no bajo la organización oficial `fishaudio`, mientras que los comandos de la model card apuntan a `fishaudio/drama-3`; conviene verificar la procedencia de los pesos antes de desplegarlos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin historial de validación por parte de la comunidad.
- El riesgo de alucinación en el contenido de audio (prosodia o pronunciación incorrecta en textos fuera de dominio) no está cuantificado en la documentación.
- Los benchmarks de rendimiento publicados corresponden únicamente a prompts en inglés de Seed-TTS y a una H200; no hay mediciones de calidad ni de latencia para el resto de los 84 idiomas, incluido el castellano.
- La longitud de contexto no está documentada, lo que impide estimar el límite real para escenas muy largas antes del troceado automático.
- No se documentan sesgos conocidos ni mecanismos de mitigación.
- No se documenta soporte de cuantizaciones alternativas (GGUF, int8, int4), lo que limita el despliegue en hardware sin FP8 nativo.
- La procedencia y composición de los datos de entrenamiento no se detallan, por lo que no puede evaluarse el consentimiento de las voces utilizadas en la clonación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/supermanai6666/drama-3
- Licencia (archivo LICENSE en el repositorio): https://huggingface.co/supermanai6666/drama-3/blob/main/LICENSE
- Paper referenciado (tag arxiv:2610.18010): no disponible como URL directa en la información proporcionada
- SGLang-Omni: https://sgl-project.github.io/sglang-omni/
- Drama 3 Cookbook (SGLang-Omni): https://sgl-project.github.io/sglang-omni/cookbook/fishaudio_drama3.html
- Repositorio SGLang-Omni: https://github.com/sgl-project/sglang-omni
- Repositorio vLLM-Omni: https://github.com/vllm-project/vllm-omni
- Drama 3 vLLM-Omni Recipe: https://recipes.vllm.ai/fishaudio/drama-3
- Clip de referencia de ejemplo: https://huggingface.co/datasets/zhaochenyang20/seed-tts-eval-mini/resolve/main/en/prompt-wavs/common_voice_en_10119832.wav
