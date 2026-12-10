# Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int8

## Resumen

Esta ficha describe el repositorio `Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int8`, una exportación al formato de dos grafos que consume el reconocedor `cohere_transcribe` de sherpa-onnx. No se trata de un modelo entrenado desde cero, sino de un derivado del checkpoint original `CohereLabs/cohere-transcribe-2.0-nano` (450 millones de parámetros, 14 idiomas), que a su vez fue exportado a ONNX en int8 por `investguy`. El autor de este repositorio no recuantiza los pesos: solo adapta la interfaz de los grafos (`encoder.onnx` + `decoder.onnx` + `tokens.txt`) para que encajen en la API de sherpa-onnx.

El modelo resuelve el problema de desplegar un sistema de reconocimiento automático del habla (ASR) multilingüe en CPU, sin GPU y con un peso reducido de aproximadamente 520 MB, frente a los cerca de 2,9 GB de la exportación sherpa del modelo de 2B en int8. La arquitectura subyacente es un transformer encoder-decoder con atención cruzada por capa, caché de auto-atención estática de 384 posiciones y un vocabulario de 16384 entradas.

Es relevante ahora porque permite integrar transcripción multilingüe en aplicaciones ligeras (edge, escritorio, servidores modestos) mediante un runtime maduro como sherpa-onnx, con un factor de tiempo real (RTF) medido de entre 0,06 y 0,11 en CPU de escritorio con 4 hilos. La ficha recoge las limitaciones conocidas del runtime 1.13.x, que afectan especialmente a chino, japonés, griego, polaco y árabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con atención cruzada por capa y caché de auto-atención estática (384 posiciones) |
| Parametros totales | 450 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Audio de hasta ~35 s por llamada (tamaño de chunk del modelo); sin ventana de texto explícita |
| Tipos de cuantizacion | int8 (exportación ONNX); existe una variante int4 del mismo autor |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx` + `encoder.onnx.data`, `decoder.onnx` + `decoder.onnx.data`, `tokens.txt`) |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder orientado a ASR. El encoder recibe una entrada mel de forma `[1,128,T]` y produce los tensores de atención cruzada `cross_k` / `cross_v` de forma `[4,1,S,1024]`, apilados por capa. El decoder encapsula el decodificador con caché en la interfaz de sherpa-onnx (`tokens, self_k, self_v, cross_k, cross_v, offset`). La caché de auto-atención es estática, de 384 posiciones.

El prompt de Cohere 2.0 consta de 6 tokens (`▁ <|startofcontext|> <|startoftranscript|> <|pnc|> <|verbatim|>|<|clean|> <|lang|>`), pero sherpa-onnx envía el prompt antiguo de 9 tokens. En la fase de prefill, el grafo ignora los tokens enviados, conserva únicamente el idioma y el flag de normalización inversa de texto (`use_itn=true` selecciona `<|clean|>`, `false` selecciona `<|verbatim|>`) y reconstruye el prompt de 2.0. El flag `use_punct` no tiene efecto porque el modelo puntúa siempre. El vocabulario de `tokens.txt` (16384 entradas) se verificó idéntico al del tokenizador original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Puntuación automática integrada (el modelo siempre puntúa; `use_punct` no altera el comportamiento).
- Normalización inversa de texto configurable mediante `use_itn` (selecciona `<|clean|>` o `<|verbatim|>`).
- Ejecución en CPU con ONNX Runtime, sin necesidad de GPU.
- Integración con el reconocedor `OfflineRecognizer.from_cohere_transcribe` de sherpa-onnx.
- No soporta detección automática de idioma: el idioma debe indicarse de forma obligatoria.
- No genera marcas de tiempo.
- No dispone de tool calling, function calling ni capacidades de agente; es un modelo puramente ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en inglés, francés, alemán, italiano, español y portugués: el modelo alcanza puntuaciones globales de 92,1 a 95,9 en el benchmark del proyecto ImeAudio y un RTF de 0,06 a 0,11 en CPU, lo que permite procesar audio en tiempo casi real sin GPU.
- Subtitulado y dictado en aplicaciones de escritorio: al pesar unos 520 MB y ejecutarse con sherpa-onnx, puede empaquetarse en aplicaciones locales para Windows, macOS o Linux, segmentando el audio en fragmentos de menos de 35 s.
- Atención al cliente con transcripción de llamadas: útil para generar transcripciones de conversaciones en varios idiomas europeos, con la advertencia de que el audio debe dividirse previamente (por ejemplo, con VAD) para no superar el límite de 35 s por llamada.
- Indexación y búsqueda de archivos de audio: la transcripción permite alimentar motores de búsqueda textual sobre grabaciones; el RTF bajo facilita el procesamiento por lotes en servidores sin acelerador.
- Accesibilidad: generación de subtítulos para vídeos y contenido multimedia en 14 idiomas, con puntuación automática que mejora la legibilidad.
- Procesamiento en el borde (edge computing): al no requerir GPU y caber en memoria modesta, es adecuado para dispositivos con recursos limitados que necesiten transcripción local y privada.
- Prototipado rápido de pipelines ASR: la API de sherpa-onnx y el formato de dos grafos simplifican la integración en scripts de Python con `soundfile` y `sherpa_onnx`.

## Benchmarks y rendimiento

El autor publica un benchmark de escenario del proyecto ImeAudio: 100 × (1 − tasa de error), con corpus ponderados por igual (FLEURS test y Common Voice para inglés, francés, alemán, italiano, español, portugués y coreano; solo FLEURS para neerlandés y vietnamita). Largo = frases de más de 3,5 s; corto = de 0,8 a 3,5 s; ruidoso = las mismas frases con ruido a SNR de 20 dB y 10 dB. Se excluyen frases con dígitos. El RTF se midió en una CPU de escritorio no completamente inactiva, con sherpa-onnx 1.13.8 y 4 hilos.

| Idioma | Métrica | Global | Largo | Corto | Ruidoso | RTF |
|---|---|---:|---:|---:|---:|---:|
| Inglés | WER | 93,6 | 94,8 | 93,4 | 92,5 | 0,07 |
| Francés | WER | 93,3 | 94,5 | 94,2 | 91,1 | 0,06 |
| Alemán | WER | 93,6 | 95,9 | 93,8 | 91,0 | 0,11 |
| Italiano | WER | 95,9 | 97,4 | 96,0 | 94,3 | 0,11 |
| Español | WER | 92,1 | 95,9 | 88,8 | 91,5 | 0,09 |
| Portugués | WER | 94,6 | 97,7 | 91,5 | 94,6 | 0,10 |
| Coreano | CER | 90,7 | 94,0 | 87,6 | 90,6 | 0,10 |
| Neerlandés | WER | n/a | 92,3 | n/a | 90,9 | 0,10 |
| Vietnamita | WER | n/a | 93,6 | n/a | 93,4 | 0,09 |

Comparado con la variante int4 del mismo modelo en el mismo benchmark, la int8 obtiene mejores resultados en 7 de 9 idiomas y 0,1 menos en francés y español (media global de 93,4 frente a 93,2 en los 7 idiomas con corpus de frases cortas). Las diferencias son pequeñas y la int4 solo pesa 35 MB menos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el despliegue previsto; el modelo está pensado para CPU con ONNX Runtime. En GPU, el peso de los grafos ronda los 520 MB, más el estado de ejecución.
- GPU recomendadas: no disponibles en la información proporcionada; el autor solo documenta ejecución en CPU.
- Cabe en GPU de consumo: no se han publicado requisitos de GPU; el tamaño de 520 MB sugiere que cabría en cualquier GPU con suficiente memoria, pero no hay datos medidos.
- Opciones de despliegue: sherpa-onnx (versión probada 1.13.8 con ONNX Runtime 1.28.2, que soporta grafos de opset 23); también es posible usar ONNX Runtime directamente, como indica el autor al comparar resultados.
- Latencia y throughput: RTF medido de 0,06 a 0,11 en CPU de escritorio con 4 hilos, según el idioma. Los archivos `encoder.onnx.data` y `decoder.onnx.data` deben permanecer junto a sus `.onnx` correspondientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int8 (este) | 450 M | 14 | ONNX int8 para sherpa-onnx | Apache 2.0 | ~520 MB; RTF 0,06-0,11 en CPU |
| Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int4 | 450 M | 14 | ONNX int4 para sherpa-onnx | Apache 2.0 | ~485 MB; ligeramente inferior en 7 de 9 idiomas |
| Exportación sherpa del modelo de 2B en int8 | 2 B | no disponible | ONNX int8 para sherpa-onnx | no disponible | ~2,9 GB según el autor |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 450 M | 14 | PyTorch | Apache 2.0 | Checkpoint base sin cuantizar |

No se dispone de datos de benchmarks comparativos con otros modelos ASR de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El runtime sherpa-onnx 1.13.x no recomienda chino, japonés, griego, polaco ni árabe. Las causas son: la normalización inversa de texto por token vacía los tokens de byte-fallback (chino y japonés), y el límite de decodificación de 6 tokens por segundo trunca idiomas que necesitan más (griego, polaco y árabe). En el caso del coreano, la pérdida de byte-fallback es más leve pero existe.
- El audio está limitado a unos 35 s por llamada; el audio más largo pierde contenido y debe dividirse previamente, por ejemplo con VAD.
- El idioma es obligatorio y no hay detección automática ni marcas de tiempo.
- La cuantización puede alterar los resultados respecto al checkpoint original; FLEURS es habla leída limpia y el modelo base podría haberla visto durante el entrenamiento, por lo que el dictado real obtendrá peores resultados.
- El flag `use_punct` no tiene efecto; el modelo puntúa siempre.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible.
- Licencia Apache 2.0, que permite uso comercial; al ser una obra derivada, debe conservarse el aviso de `NOTICE.md`.
- La integración depende de la versión del runtime: los resultados de chino y japonés mejoran en sherpa-onnx 2.0.x según el autor, pero no se han re-medido para la variante int8.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Exportación ONNX int8 de origen: https://huggingface.co/investguy/cohere-transcribe-2.0-nano-int8-onnx
- Variante int4 del mismo autor: https://huggingface.co/Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int4
- Script de exportación: `export_sherpa.py` (incluido en el repositorio)
- Licencia: `LICENSE` (incluido en el repositorio)
- Aviso de atribución: `NOTICE.md` (incluido en el repositorio)
