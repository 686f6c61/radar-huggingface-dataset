# sakurasui/cohere-transcribe-2.0-nano-sherpa-onnx-int8

## Resumen

Cohere Transcribe 2.0 Nano (int8) en formato sherpa-onnx es una conversión del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano` de Cohere Labs, un modelo de transcripción de 450 millones de parámetros que cubre 14 idiomas. Este repositorio concreto, publicado por el usuario `sakurasui`, es un espejo sin modificaciones del export de `Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int8`, empaquetado en el formato de dos grafos (`encoder.onnx` + `decoder.onnx` + `tokens.txt`) que consume el reconocedor `cohere_transcribe` de sherpa-onnx.

El modelo resuelve el problema de la transcripción de voz multilingüe en entornos de inferencia ligeros: al estar cuantizado a int8 y exportado a ONNX, ocupa unos 520 MB y puede ejecutarse en CPU sin GPU dedicada, con factores de tiempo real (RTF) del orden de 0,06 a 0,11 en un procesador de escritorio. Esto lo hace adecuado para aplicaciones de dictado, subtitulado o transcripción local en dispositivos con recursos limitados.

La relevancia de esta ficha radica en que documenta no solo las capacidades del modelo base, sino también las limitaciones específicas del runtime sherpa-onnx 1.13.x, que afectan de forma notable a varios idiomas (chino, japonés, griego, polaco y árabe) y que conviene conocer antes de desplegarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con atención cruzada por capas (exportada a dos grafos ONNX) |
| Parámetros totales | 450 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio limitado a ~35 s por llamada, tamaño de chunk del modelo) |
| Tipos de cuantización | int8 (pesos no recuantizados respecto al export original; existe también una build int4 de 35 MB menos) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`encoder.onnx` + `decoder.onnx`, con ficheros `.onnx.data` asociados) y `tokens.txt` (vocabulario de 16384 entradas) |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder orientado a reconocimiento automático del habla. La exportación a sherpa-onnx separa la red en dos grafos: `encoder.onnx` recibe la entrada mel `[1,128,T]` y produce los tensores de atención cruzada `cross_k` / `cross_v` con forma `[4,1,S,1024]` (las cuatro capas de atención cruzada apiladas); `decoder.onnx` envuelve el decodificador con caché en la interfaz de sherpa (`tokens, self_k, self_v, cross_k, cross_v, offset`) y mantiene una caché de auto-atención estática de 384 posiciones.

Una particularidad técnica destacable es la gestión del prompt: el modelo Cohere 2.0 original usa un prompt de 6 tokens (`▁ <|startofcontext|> <|startoftranscript|> <|pnc|> <|verbatim|>|<|clean|> <|lang|>`), pero sherpa-onnx envía el prompt antiguo de 9 tokens. En la fase de prefill, el grafo ignora los tokens enviados, conserva únicamente el idioma y el flag de normalización inversa de texto (`use_itn=true` selecciona `<|clean|>`, `false` selecciona `<|verbatim|>`) y reconstruye el prompt de 2.0. El parámetro `use_punct` no tiene efecto porque el modelo siempre puntúa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Transcripción de voz a texto en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Puntuación automática integrada (el modelo siempre genera puntuación, independientemente del flag `use_punct`).
- Normalización inversa de texto (ITN) configurable mediante `use_itn`, que alterna entre los modos `<|clean|>` y `<|verbatim|>`.
- Funcionamiento en CPU sin GPU, con latencia de tiempo real baja (RTF entre 0,06 y 0,11 según idioma).
- Soporte de audio de hasta aproximadamente 35 segundos por llamada, correspondiente al tamaño de chunk del propio modelo.
- No dispone de detección automática de idioma: el idioma debe especificarse obligatoriamente en cada llamada.
- No genera marcas de tiempo (timestamps).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo puramente de ASR.

## Casos de uso

- Dictado local en aplicaciones de escritorio: el modelo, con 520 MB en int8 y RTF de 0,07 en inglés, permite transcribir voz en tiempo real en un portátil sin GPU, integrándose mediante la API `OfflineRecognizer.from_cohere_transcribe` de sherpa-onnx.
- Subtitulado de vídeo multilingüe: al cubrir 14 idiomas y aceptar audio de hasta 35 s por llamada, se puede segmentar el audio con VAD y transcribir cada fragmento especificando el idioma, generando subtítulos puntuados automáticamente.
- Transcripción de reuniones y notas de voz: para audios de duración moderada, el modelo ofrece una alternativa local y sin coste de API, con la salvedad de dividir previamente el audio en fragmentos de menos de 35 s.
- Aplicaciones móviles o embebidas: el tamaño reducido del export int8 (unos 520 MB, frente a los 2,9 GB del export de 2B) y la ejecución en CPU lo hacen viable en dispositivos con recursos limitados, siempre que se acepte la limitación de idioma obligatorio.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: con sherpa-onnx 1.13.8 y ONNX Runtime 1.28.2, se pueden transcribir grandes volúmenes de audio en CPU con un throughput razonable (RTF inferior a 0,12 en la mayoría de idiomas).
- Integración en pipelines de accesibilidad: transcripción de voz a texto para personas con discapacidad auditiva en entornos donde no se desea enviar audio a servicios en la nube, gracias a la licencia Apache 2.0 y a la ejecución totalmente local.
- Prototipado rápido de asistentes de voz: la API de sherpa-onnx permite crear un stream, aceptar waveform y decodificar en pocas líneas de Python, lo que facilita la experimentación con reconocimiento de voz en varios idiomas.

## Benchmarks y rendimiento

Los datos disponibles provienen del benchmark de escenarios del proyecto ImeAudio, medido con sherpa-onnx 1.13.8 en CPU con 4 hilos. La métrica es 100 × (1 − tasa de error), es decir, mayor es mejor. Los corpus son FLEURS test, más Common Voice para inglés, francés, alemán, italiano, español, portugués y coreano (neerlandés y vietnamita solo con FLEURS). Largo = frases de más de 3,5 s; corto = entre 0,8 y 3,5 s; ruidoso = las mismas frases con ruido a SNR 20 dB y 10 dB. Se excluyen frases con dígitos.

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

Comparado con la build int4 del mismo modelo en el mismo benchmark, la int8 obtiene mejores resultados en 7 de 9 idiomas y 0,1 menos en francés y español (global de 93,4 frente a 93,2 en promedio sobre los 7 idiomas con corpus de frases cortas). La build int4 solo es 35 MB más pequeña.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo CPU; el modelo está pensado para ejecución en CPU. En GPU, el tamaño del export int8 es de unos 520 MB, por lo que cabría en cualquier GPU con al menos 1-2 GB de memoria libre, aunque no se proporcionan datos de rendimiento en GPU.
- GPU recomendadas: no disponibles en la información proporcionada; el benchmark se realizó en CPU de escritorio.
- Cabe en GPU de consumo: sí, por tamaño (520 MB), aunque no se documenta el rendimiento en GPU.
- Opciones de despliegue: sherpa-onnx 1.13.8 con ONNX Runtime 1.28.2 (soporta grafos con opset 23). Los ficheros `encoder.onnx.data` y `decoder.onnx.data` deben permanecer junto a sus `.onnx` correspondientes.
- Latencia y throughput: RTF de 0,06 a 0,11 en CPU de escritorio con 4 hilos (medido en un equipo no completamente inactivo), lo que implica que el modelo procesa audio entre 9 y 16 veces más rápido que el tiempo real en esos idiomas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano int8 (este) | 450 M | ~35 s por llamada | 14 | Apache 2.0 | ONNX (sherpa-onnx) | ~520 MB, RTF 0,06-0,11 en CPU |
| Cohere Transcribe 2.0 Nano int4 (Sporer) | 450 M | ~35 s por llamada | 14 | Apache 2.0 | ONNX (sherpa-onnx) | ~485 MB, ligeramente inferior en 7 de 9 idiomas |
| Cohere Transcribe 2.0 (2B) int8 sherpa | 2 B | no disponible | no disponible | Apache 2.0 | ONNX (sherpa-onnx) | ~2,9 GB, mayor tamaño |

No se dispone de datos de benchmarks de otros modelos ASR comparables en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Chino, japonés, griego, polaco y árabe no están recomendados con sherpa-onnx 1.13.x. Las causas son: la normalización inversa de texto por token vacía los tokens de byte-fallback (chino y japonés), y el límite de decodificación de 6 tokens por segundo trunca idiomas que necesitan más (griego, polaco y árabe). Los datos medidos con la build int4 muestran tasas de error del 20,4 % en chino (frente a 8,8 % con ONNX Runtime puro), 6,9 % en japonés (frente a 4,5 %), 12,2 % en griego (frente a 7,9 %), 10,8 % en polaco (frente a 6,3 %) y 13,8 % en árabe (frente a 8,5 %). La build int8 usa el mismo tokenizador y runtime, por lo que se aplican las mismas causas, aunque no se re-midió.
- El coreano también pierde tokens de byte-fallback de forma más leve: pueden desaparecer algunas sílabas de palabras poco frecuentes.
- El audio está limitado a unos 35 s por llamada; audios más largos pierden contenido. Es necesario dividirlos previamente, por ejemplo con VAD.
- El idioma es obligatorio en cada llamada; no hay detección automática de idioma.
- No se generan marcas de tiempo.
- La cuantización puede alterar los resultados respecto al checkpoint original. FLEURS es habla leída limpia y el modelo base puede haberla visto durante el entrenamiento, por lo que el dictado real podría obtener peores resultados.
- El parámetro `use_punct` no tiene efecto: el modelo siempre puntúa.
- Riesgo de alucinación: no documentado en la información proporcionada, pero inherente a los modelos generativos de ASR en condiciones de audio degradado.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base original y del export del que deriva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sakurasui/cohere-transcribe-2.0-nano-sherpa-onnx-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Export original espejo: https://huggingface.co/Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int8
- Export int8 ONNX de origen: https://huggingface.co/investguy/cohere-transcribe-2.0-nano-int8-onnx
- Build int4 comparable: https://huggingface.co/Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int4
