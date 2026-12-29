# tsubaki39/TonePrism

## Resumen

TonePrism es un modelo de conversion de voz a visemas (speech-to-viseme) en streaming, desarrollado por el usuario tsubaki39, disenado para generar animacion labial sincronizada en tiempo real sobre avatares Live2D y VRM. A diferencia de los sistemas de lip-sync tradicionales que operan por lotes o requieren forzar el alineamiento de fonemas, TonePrism procesa audio a 16 kHz en pequenos bloques y emite 100 poses por segundo con solo 10 ms de lookahead, lo que lo hace adecuado para pipelines interactivos como TTS en vivo o entrada de microfono.

El modelo tiene 1,53 millones de parametros (arquitectura TCN causal dilatada de 10 bloques y 224 canales) y se distribuye como un unico fichero GGUF de 1,57 MiB cuantizado en Q8_0. Cubre mandarin, japones e ingles, y su huella de memoria tan reducida permite ejecutarlo en CPU o incluso en WebAssembly, lo que resulta relevante para aplicaciones web, VTubers y entornos sin GPU.

Su relevancia actual radica en que resuelve el problema del lip-sync en tiempo real con coste computacional minimo y sin dependencias de modelos de reconocimiento de voz pesados. La model card reporta evaluaciones detalladas por idioma y dataset, con resultados de F1 macro de vocales entre 0,63 y 0,90 segun el corpus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCN causal dilatada, 10 bloques, 224 canales |
| Parametros totales | 1.528.808 (~1,53 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Campo receptivo de ~950 ms; streaming por bloques, lookahead de 10 ms |
| Tipos de cuantizacion | Q8_0 para matrices, F32 para vectores (unico fichero GGUF) |
| Idiomas soportados | Chino mandarin (zh), japones (ja), ingles (en) |
| Licencia | MIT o Apache 2.0, a eleccion del usuario |
| Formato de pesos | GGUF (`toneprism.gguf`, 1,57 MiB) |

## Arquitectura y entrenamiento

TonePrism es una red neuronal convolucional temporal (TCN) completamente causal, formada por 10 bloques de convolucion dilatada con 224 canales y dilataciones `1, 2, 4, 1, 8, 16, 4, 8, 2, 1`, que le otorgan un campo receptivo de aproximadamente 950 ms. La entrada es audio mono a 16 kHz convertido a 64 bandas log-mel (ventana Hann de 25 ms, hop de 10 ms, FFT de 512 puntos, rango 50-7.600 Hz, normalizacion por area y normalizacion por fotograma segun `(x + 7 - 0.5 * max(x)) * 0.25`). La salida es a 100 Hz: cinco logits de vocal (`A/I/U/E/O`) con softmax, y tres salidas sigmoides para `closure`, `speech` y `drive`.

El entrenamiento combina datasets de habla en los tres idiomas (THCHS-30, AISHELL-3, CSEMOTIONS y Common Voice 17 para mandarin; Common Voice 17 y AItuber Persona Voices para japones; LibriSpeech, Common Voice 1, VCTK y LAION Character Voices para ingles) junto con audio no vocal de MUSAN y FSD50K. Las etiquetas se obtuvieron alineando forzadamente fonemas y mapeandolos a las cinco vocales, consonantes bilabiales (`/m, b, p/`) y semivocales inglesas (`/w, y, r/`), con envolventes de energia para `speech` y `drive`. Los objetivos se desplazan hacia delante (+50 ms para `drive`, +20 ms para vocales, +10 ms para `closure`) para compensar el retardo causal, y se aplico un esquema de aumento con reverberacion, limitacion de banda, perturbaciones de respiracion, velocidad, sostenimiento de vocales, deformacion de formantes, escalones de ganancia y tilt espectral. La funcion de perdida emplea AdamW con EMA, entropia cruzada reponderada por clase para vocales, BCE ponderada con factor 2,5 para `closure` y regularizacion de suavidad temporal.

## Capacidades

- Conversion de voz a visema en streaming con salida a 100 Hz: cinco vocales (`A/I/U/E/O`), cierre bilabial, deteccion de habla y envelope de "drive".
- Latencia muy baja: primer fotograma de visema tras 20 ms de audio, con solo 10 ms de lookahead.
- Operacion sobre flujos continuos de audio de 16 kHz, compatible con entradas de microfono y salidas de motores TTS.
- Deteccion de cierres bilabiales y reapertura de boca, util para animar consonantes oclusivas (/m/, /b/, /p/).
- Soporte multilingue para mandarin, japones e ingles con un unico modelo.
- Salida conjunta de metricas de actividad vocal (`speech`) y envolvente de intensidad (`drive`) que pueden usarse para animar expresiones adicionales.
- Robusta frente a audio no vocal (ruido, tecleo, respiracion) segun las metricas de falsos positivos de la model card.
- Compatible con runtime CPU/WASM de referencia: pyoko.
- Formato GGUF autocontenido, adecuado para inferencia embebida.

## Casos de uso

- Avatares VTuber con Live2D o VRM en tiempo real: conectar la salida del microfono del usuario a TonePrism y mapear las cinco vocales, `closure` y `speech` a blendshapes o parametros de Live2D/VRM para conseguir sincronizacion labial natural con 10 ms de lookahead, algo critico para evitar desfases perceptibles en retransmisiones en vivo.
- Integracion con motores TTS en streaming: alimentar el audio sintetico de un TTS (mandarin, japones o ingles) al modelo para animar un personaje virtual en asistencia conversacional, agentes de voz o asistentes personales, aprovechando que la inferencia en CPU no compite por la GPU con el propio TTS.
- Aplicaciones web basadas en WASM: compilar pyoko a WebAssembly y usar `toneprism.gguf` (1,57 MiB) para hacer lip-sync en el navegador sin servidor, por ejemplo en demos interactivas, tutoriales con avatares o chatbots web.
- Generacion de contenido doblado o traducido: aplicar el modelo sobre el audio doblado de videos para regenerar la animacion labial de personajes animados en produccion de video o localization.
- Videojuegos y entornos embebidos: sistemas de dialogo con NPCs animados o quioscos interactivos donde el presupuesto de CPU es limitado y no se puede asumir un modelo de ASR o un alineador fonetico completo.
- Herramientas de accesibilidad: visualizacion labial en tiempo real para personas con discapacidad auditiva en entornos donde se quiera resaltar el habla de un interlocutor sobre un avatar o un visor de subtitulado animado.
- Investigacion en sincronizacion labial y phoneme-to-viseme: servir como baseline compacto y reproducible para comparar metodos de visema o para hacer post-procesado en pipelines de grabacion de voz.

## Benchmarks y rendimiento

Evaluaciones de habla reportadas en la model card (ejecutadas con `toneprism.gguf` en Q8_0, pyoko 0.6, chunks de 128 muestras):

| Idioma | Dataset | Clips | Vowel Macro F1 | Closure F1 | Visible al inicio | Cierre y reapertura |
|---|---|---:|---:|---:|---:|---:|
| ZH | THCHS-30 | 160 | 0,891 | 0,655 | 99,4 % | 92,2 % |
| ZH | AISHELL-3 | 450 | 0,901 | 0,641 | 100,0 % | 97,2 % |
| ZH | CSEMOTIONS | 450 | 0,824 | 0,591 | 100,0 % | 95,8 % |
| ZH | Common Voice 17 | 450 | 0,788 | 0,495 | 98,7 % | 86,6 % |
| ZH | FLEURS | 200 | 0,805 | 0,620 | 99,0 % | 92,5 % |
| JA | Common Voice 17 | 450 | 0,835 | 0,493 | 96,7 % | 84,9 % |
| JA | AItuber Persona Voices | 800 | 0,883 | 0,573 | 98,8 % | 95,0 % |
| JA | FLEURS | 200 | 0,786 | 0,526 | 96,0 % | 85,2 % |
| EN | LibriSpeech | 450 | 0,672 | 0,599 | 99,3 % | 90,7 % |
| EN | Common Voice 1 | 500 | 0,651 | 0,552 | 97,6 % | 85,2 % |
| EN | VCTK | 450 | 0,711 | 0,658 | 98,4 % | 90,5 % |
| EN | Character Voices | 250 | 0,777 | 0,640 | 98,8 % | 94,3 % |
| EN | FLEURS | 200 | 0,632 | 0,557 | 98,5 % | 91,1 % |

Evaluaciones de audio no vocal (MUSAN y FSD50K):

| Categoria | Clips | Minutos | Fotogramas con movimiento | Rachas >= 80 ms |
|---|---:|---:|---:|---:|
| Ruido MUSAN | 84 | 28,0 | 0,15 % | 11 |
| Tecleo, oficina y ventilacion | 56 | 11,4 | 0,16 % | 4 |
| Respiracion, tos y estornudos | 33 | 2,7 | 4,27 % | 32 |
| Gatos y perros | 40 | 6,5 | 2,83 % | 48 |

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula. El fichero GGUF pesa 1,57 MiB y el modelo usa 1,53 M de parametros en Q8_0, por lo que cabe en cualquier CPU moderna, en memoria L2/L3 de un portatil y en un navegador via WASM.
- GPU: no requiere GPU dedicada. Si se quiere acelerar, cualquier GPU integrada, RTX 3060 o superior y, en general, cualquier GPU con soporte de inferencia GGUF puede ejecutarlo sobradamente. No se ha publicado una tabla de throughput por GPU.
- Cabe en GPU de consumo (RTX 4090, RTX 3060, GTX 1650, iGPU) y en CPU ARM/x86; tambien en entornos WASM.
- Opciones de despliegue: runtime de referencia pyoko (CPU/WASM) del autor; el formato GGUF es compatible con el ecosistema llama.cpp, lo que permite servir el modelo desde cualquier runtime GGUF.
- Latencia y throughput: la model card reporta 10 ms de lookahead y salida a 100 Hz con chunks de 128 muestras; no se publican valores numericos de throughput en tokens/segundo ni de latencia total extremo a extremo en un hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / latencia | Idiomas | Licencia | Notas |
|---|---:|---|---|---|---|
| TonePrism | 1,53 M | ~950 ms de campo receptivo, 10 ms lookahead | zh, ja, en | MIT o Apache 2.0 | Speech-to-viseme en streaming, GGUF, CPU/WASM |
| Modelos de phonetic-to-viseme tipo Oculus/Oculus Lipsync | No disponible | No disponible | Mayoritariamente ingles | No disponible | No se dispone de datos publicados comparables en esta ficha |
| Alineadores forzados + mapeo de fonemas (p. ej. wav2vec2-based) | 90 M - 300 M o superior | No en streaming por defecto | Multilingue segun ASR | Variable | Alternativa mas pesada, no disenada para streaming en tiempo real |

No se han publicado comparaciones directas con otros modelos speech-to-viseme en la informacion disponible.

## Limitaciones y advertencias

- El conjunto de salidas es discreto: solo cinco vocales, cierre bilabial, `speech` y `drive`. No modela todas las consonantes ni la forma exacta de la boca, por lo que el realismo articulatorio es limitado.
- El F1 de `closure` es moderado (0,49-0,66 segun el dataset), lo que indica que la deteccion de cierres bilabiales puede fallar en habla rapida o corpus ruidosos.
- El rendimiento en ingles es notablemente inferior al de mandarin y japones (F1 macro de vocales ~0,63-0,78 frente a ~0,79-0,90 en zh), por lo que para produccion en ingles conviene revisar el resultado antes de usarlo.
- El modelo puede activar movimiento sobre audio no vocal: en la model card se observa 4,27 % de fotogramas con movimiento en respiracion, tos y estornudos, y 2,83 % en gatos y perros. Conviene filtrar con la salida `speech` en produccion.
- La latencia de 10 ms y el campo receptivo de 950 ms implican que los cambios de fonema muy rapidos o solapados pueden quedar suavizados.
- El modelo no es un sistema de reconocimiento de habla ni produce transcripcion: solo genera visemas.
- No se han publicado valores de sesgo demografico ni evaluaciones separadas por sexo, edad o acento, por lo que el comportamiento en hablantes no representados en los corpus de entrenamiento es incierto.
- Licencia dual MIT o Apache 2.0: es permisiva para uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (por ejemplo, Common Voice, LibriSpeech, VCTK o LAION Character Voices) si el uso comercial del modelo resultante es sensible a ese tipo de restricciones.
- El repo pesa 0,0 GB en el momento de la consulta y figura con 0 descargas, lo que indica que es un lanzamiento muy reciente; no se ha revisado la politica de cambios o mantenimiento del autor.

## Enlaces

- Hugging Face: https://huggingface.co/tsubaki39/TonePrism
- Runtime de referencia pyoko: https://github.com/tsubaki39/pyoko
- Datasets citados en la model card (en Hugging Face): changelinglab/thchs30-segment, AISHELL/AISHELL-3, ATH-MaaS/CSEMOTIONS, masuidrive/cv-corpus-17.0-zh-CN-client_id-grouped, masuidrive/cv-corpus-17.0-ja-client_id-grouped, kizuna-intelligence/AItuber-Persona-Voices-JA, openslr/librispeech_asr, masuidrive/cv-corpus-1.0-en-client_id-grouped, saeedzou/vctk-16khz, laion/character-voices, bilguun/musan-noise
- No se han encontrado papers, demos adicionales ni otros repositorios en la informacion proporcionada.
