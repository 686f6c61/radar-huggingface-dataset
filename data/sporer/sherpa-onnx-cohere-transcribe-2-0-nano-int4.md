# Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int4

## Resumen

`sherpa-onnx-cohere-transcribe-2.0-nano-int4` es una exportación ONNX del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano` (450M parámetros, 14 idiomas), empaquetada en el formato de dos grafos (`encoder.onnx` + `decoder.onnx` + `tokens.txt`) que carga el reconocedor `cohere_transcribe` de sherpa-onnx. Lo publica el usuario Sporer como derivado de la conversión ONNX de `melser`, que a su vez republica el trabajo original de `whisperian`. El objetivo es ofrecer una alternativa ligera (unos 480 MB) frente a los aproximadamente 2,9 GB del export int8 de 2B, pensada para despliegue en CPU.

La relevancia práctica está en el tamaño y el coste de inferencia: los pesos MatMul ya cuantizados a 4 bits se reutilizan sin recuantizar, y solo se ha reorganizado el grafo para encajar con la interfaz de sherpa-onnx. Con un factor de tiempo real de aproximadamente 0,06 en una CPU de escritorio con 4 hilos, permite transcripción local multilingüe sin GPU.

No obstante, esta variante concreta arrastra limitaciones de la versión 1.13.x del runtime sherpa-onnx (normalización de texto que vacía tokens de byte-fallback en chino y japonés, y un tope de decodificación de 6 tokens por segundo que trunca griego, polaco y árabe). El propio autor recomienda otros runtimes para esos idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (modelo base Cohere Transcribe 2.0 Nano) exportado a ONNX en dos grafos |
| Parametros totales | 450M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Audio de hasta aproximadamente 35 s por llamada; caché de auto-atención estática de 384 posiciones; cross-attention con 4 cabezas y dimensión 1024 |
| Tipos de cuantizacion | Pesos MatMul a 4 bits (`com.microsoft::MatMulNBits`); requiere ONNX Runtime con ese operador |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx` + `encoder.onnx.data`, `decoder.onnx` + `decoder.onnx.data`, `tokens.txt`) |
| Tamano del repositorio | 0,9 GB |
| Entrada de audio | Mel `[1, 128, T]` |
| Salidas del encoder | `cross_k` / `cross_v` `[4, 1, S, 1024]` |
| Vocabulario | 16.384 entradas |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer encoder-decoder para reconocimiento del habla desarrollado por Cohere Labs (referencia técnica: Mack et al., 2026, "cohere-transcribe-2.0: robust speech recognition with timestamps"). La exportación aquí publicada fusiona el encoder original con el inicializador de la caché de cross-attention en un único grafo, y envuelve el decoder con caché en la interfaz de sherpa-onnx (`tokens, self_k, self_v, cross_k, cross_v, offset`).

Un detalle técnico relevante: el prompt de Cohere 2.0 tiene 6 tokens (`▁ <|startofcontext|> <|startoftranscript|> <|pnc|> <|verbatim|>|<|clean|> <|lang|>`), mientras que sherpa-onnx envía el prompt antiguo de 9 tokens. En el prefill, el grafo ignora los tokens enviados, conserva solo el idioma y el flag de ITN (`use_itn=true` selecciona `<|clean|>`, `false` selecciona `<|verbatim|>`) y reconstruye el prompt de 2.0. El parámetro `use_punct` no tiene efecto porque el modelo siempre puntúa. No se ha modificado ningún peso: la cuantización a 4 bits es la ya existente en el export original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Transcripción de voz a texto multilingüe en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Puntuación automática integrada en la salida (el modelo siempre puntúa; `use_punct` no tiene efecto).
- Control de normalización inversa de texto mediante el flag ITN (`use_itn`), que selecciona el modo `<|clean|>` o `<|verbatim|>`.
- Selección explícita de idioma en tiempo de inferencia; no hay detección automática de idioma.
- Inferencia en CPU con ONNX Runtime (probado con sherpa-onnx 1.13.8, que incluye ORT 1.28.2).
- No soporta timestamps ni tool calling ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Transcripción local en CPU sin GPU: el factor de tiempo real de aproximadamente 0,06 con 4 hilos permite transcribir una hora de audio en unos pocos minutos en un escritorio convencional, útil para equipos sin acceso a aceleradores.
- Subtitulado y actas de reuniones en inglés, español, francés, italiano o portugués: la ventana de aproximadamente 35 s por llamada encaja con segmentación por VAD, y las tasas de error medidas en FLEURS (2,34 % en español, 1,67 % en italiano, 3,69 % en inglés) son adecuadas para borradores revisables.
- Dictado multilingüe en aplicaciones de escritorio: el tamaño de 480 MB y la licencia Apache 2.0 permiten empaquetar el modelo dentro de una aplicación de notas o productividad sin dependencias de servidor.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de grabaciones de centros de llamadas o archivos de podcast para alimentar un motor de búsqueda o un pipeline de análisis.
- Preprocesado para pipelines de NLP: conversión de audio a texto en sistemas de análisis de sentimiento, resumen o clasificación, donde el ASR es solo la primera etapa.
- Prototipado e investigación en ASR multilingüe: la licencia permisiva y el formato ONNX facilitan experimentos reproducibles y comparaciones con otros reconocedores sobre FLEURS.
- Despliegue en dispositivos de borde o entornos con recursos limitados: la cuantización a 4 bits y el formato ONNX permiten ejecución en CPU sin aceleración dedicada.

## Benchmarks y rendimiento

Resultados medidos por el autor con sherpa-onnx 1.13.8, CPU, 4 hilos, sobre FLEURS test (primeras 120 emisiones por idioma, excluidas las referencias con dígitos árabes; texto en minúsculas y sin puntuación antes de puntuar):

| Idioma | Métrica | Tasa de error % | Emisiones |
|---|---|---|---|
| Inglés | WER | 3,69 | 100 |
| Alemán | WER | 4,01 | 95 |
| Francés | WER | 6,07 | 94 |
| Español | WER | 2,34 | 95 |
| Italiano | WER | 1,67 | 92 |
| Portugués | WER | 3,28 | 88 |
| Neerlandés | WER | 6,81 | 98 |
| Coreano | CER | 4,20 | 93 |
| Vietnamita | WER | 5,85 | 101 |

Idiomas con degradación conocida en sherpa-onnx 1.13.8 frente a ONNX Runtime puro:

| Idioma | Error % en sherpa 1.13.8 | Error % en ONNX Runtime puro | Causa |
|---|---|---|---|
| Chino (CER) | 20,4 | 8,8 | La normalización inversa de texto por token vacía tokens de byte-fallback; corregido en 2.0.x (CER 9,1) |
| Japonés (CER) | 6,9 | 4,5 | Misma causa (4,2 en 2.0.3) |
| Griego (WER) | 12,2 | 7,9 | Tope de decodificación de 6 tokens por segundo |
| Polaco (WER) | 10,8 | 6,3 | Mismo tope |
| Árabe (WER) | 13,8 | 8,5 | Mismo tope |

Velocidad: factor de tiempo real de aproximadamente 0,06 en una CPU de escritorio inactiva con 4 hilos; subió a aproximadamente 0,3 con la máquina cargada.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el modelo ocupa unos 480 MB en disco y una huella de memoria similar en RAM durante la ejecución.
- GPU recomendadas: no se especifican; el export está pensado para CPU con ONNX Runtime. No hay datos de rendimiento en GPU en la información disponible.
- Cabe en cualquier equipo de consumo: el tamaño de 480 MB y el RF de 0,06 con 4 hilos lo hacen viable en portátiles y equipos de escritorio convencionales.
- Opciones de despliegue: sherpa-onnx (probado con 1.13.8, que incluye ONNX Runtime 1.28.2), o ONNX Runtime puro (con el operador `com.microsoft::MatMulNBits`). Los archivos `.onnx.data` deben permanecer junto a sus `.onnx` correspondientes.
- Latencia y throughput: RF de aproximadamente 0,06 con 4 hilos en CPU inactiva; aproximadamente 0,3 con la máquina cargada. No hay datos de latencia por emisión ni de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sherpa-onnx Cohere Transcribe 2.0 Nano int4 (este) | 450M | 14 | ~35 s por llamada | Apache 2.0 | Hugging Face, ONNX |
| Cohere Transcribe 2.0 Nano (original) | 450M | 14 | ~35 s por llamada (según model card del base) | Apache 2.0 | Hugging Face |
| Export sherpa int8 de 2B (mencionado en la model card) | 2B | no disponible | no disponible | no disponible | sherpa-onnx, ~2,9 GB |

La model card no incluye comparaciones de precisión con otros reconocedores ASR (Whisper, etc.); no hay datos disponibles para una comparativa cuantitativa más amplia.

## Limitaciones y advertencias

- Audio limitado a aproximadamente 35 s por llamada (tamaño de chunk del modelo); el audio más largo pierde contenido de forma silenciosa. Es necesario segmentar previamente, por ejemplo con VAD.
- El idioma es obligatorio en la llamada; no hay detección automática de idioma ni timestamps.
- En sherpa-onnx 1.13.8, el chino y el japonés se degradan por la normalización inversa de texto por token, y el griego, el polaco y el árabe se truncan por el tope de 6 tokens por segundo. El autor recomienda otros runtimes para esos idiomas.
- La cuantización a 4 bits puede alterar los resultados respecto al checkpoint original.
- Los resultados de FLEURS corresponden a habla leída y limpia, y el modelo base podría haberla visto durante el entrenamiento; el dictado real, los clips cortos y el ruido darán peores cifras.
- Riesgo de alucinación y de errores en nombres propios, cifras y términos técnicos, habitual en modelos ASR; no se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0, que permite uso comercial, pero el repositorio es un trabajo derivado e independiente, no afiliado ni respaldado por Cohere; conviene conservar los avisos de atribución.
- Requiere ONNX Runtime con el operador `com.microsoft::MatMulNBits`; versiones sin ese operador no cargarán el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversión ONNX republicada: https://huggingface.co/melser/cohere-transcribe-2.0-nano-onnx
- Conversión ONNX original: https://huggingface.co/whisperian
- Script de exportación: `export_sherpa.py` (incluido en el repositorio)
- Referencia técnica del modelo base: Mack, J.; Ranjan, E.; Cassini, S.; Venkitesh, B.; Joshi, D.; Richemond, P.; Locatelli, A. "cohere-transcribe-2.0: robust speech recognition with timestamps", Cohere, 2026.
