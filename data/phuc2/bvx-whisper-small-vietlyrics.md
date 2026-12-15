# Phuc2/bvx-whisper-small-vietlyrics

## Resumen

`Phuc2/bvx-whisper-small-vietlyrics` es una conversion de formatos del modelo de reconocimiento automatico del habla (ASR) `kelvinbksoh/whisper-small-vietnamese-lyrics-transcription`, desarrollado originalmente por Soh, Cheng y Nguyen y especializado en la transcripcion de letras de canciones en vietnamita. El modelo se basa en la arquitectura Whisper Small de OpenAI, con aproximadamente 244 millones de parametros, y hereda su ventana de contexto de audio de 30 segundos y su capacidad multilingue, aunque el ajuste fino se ha orientado al vietnamita y al dominio musical.

La relevancia de esta publicacion no reside en una mejora de pesos, sino en la disponibilidad de artefactos listos para inferencia en dispositivo: pesos exportados a ONNX con cuantizacion dinamica QUInt8 y a GGML en formato Q5_1, pensados para ejecutarse con Transformers.js (en navegador o Node.js) y con whisper.cpp (Windows y Android). Esto permite desplegar transcripcion de letras en vietnamita sin GPU y sin conexion, algo poco habitual en modelos ASR ajustados a un dominio tan especifico. El repositorio ocupa aproximadamente 0,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder con atencion cruzada) |
| Parametros totales | aproximadamente 244 millones (heredados de Whisper Small; no se indica cifra exacta en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana estandar de Whisper; no se indica otra cifra) |
| Tipos de cuantizacion | ONNX QUInt8 (cuantizacion dinamica de MatMul y Gather); GGML Q5_1 |
| Idiomas soportados | vietnamita (etiqueta `vi` en la model card; no se detallan otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`), GGML (`ggml-whisper-small-vietlyrics-q5_1.bin`), tokenizer JSON |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Small, un transformer encoder-decoder disenado para reconocimiento automatico del habla que procesa espectrogramas Mel de 30 segundos y genera tokens de texto de forma autorregresiva, con atencion cruzada entre el encoder de audio y el decoder de texto. El ajuste fino original de `kelvinbksoh/whisper-small-vietnamese-lyrics-transcription` especializa el modelo en transcripcion de letras de canciones en vietnamita, un dominio con caracteristicas acusticas particulares (musica de fondo, voz cantada, reverberacion) que difiere del habla conversacional estandar.

Esta publicacion concreta no realiza ningun reentrenamiento: segun la model card, se exportaron los pesos PyTorch originales (commit `a8dd6a34bc2fe69b1f3658919c4750297cf2b0f5`) a ONNX con salidas de atencion cruzada del decoder y cuantizacion dinamica QUInt8, se genero un `tokenizer.json` rapido para inferencia offline en BVX Studio con Transformers.js, y se convirtieron los mismos pesos a GGML Q5_1 para whisper.cpp en Windows y Android. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens utilizados ni si hubo tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en vietnamita, con especializacion en transcripcion de letras de canciones.
- Generacion de transcripciones con puntuacion y segmentacion temporal (capacidades estandar de Whisper, no confirmadas explicitamente en la model card).
- Inferencia offline en dispositivo mediante Transformers.js (ONNX) y whisper.cpp (GGML).
- Ejecucion en navegador y en plataformas de escritorio y movil (Windows y Android mencionados para whisper.cpp).
- Soporte multilingue teorico heredado de Whisper Small, aunque el ajuste fino y las etiquetas del repositorio se centran en vietnamita.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de catalogo musical en vietnamita: el modelo permite generar letras sincronizadas o texto plano a partir de archivos de audio de canciones, aprovechando su ajuste especifico al dominio musical y su ventana de 30 segundos por segmento.
- Aplicaciones web de karaoke o busqueda de letras: al estar exportado a ONNX con Transformers.js, puede integrarse en el navegador para transcribir fragmentos de audio sin enviar datos a un servidor, reduciendo costes de infraestructura y mejorando la privacidad.
- Herramientas de escritorio y moviles sin conexion: la version GGML Q5_1 permite ejecutar whisper.cpp en Windows y Android, util para aplicaciones de transcripcion en entornos sin conectividad o con requisitos de privacidad estrictos.
- Indexacion y busqueda de contenido audiovisual en vietnamita: transcripcion masiva de podcasts, videos o grabaciones musicales para alimentar motores de busqueda o sistemas de recomendacion basados en texto.
- Accesibilidad para contenido en vietnamita: generacion de subtitulos para videos musicales o actuaciones en directo, con un modelo ligero que cabe en equipos de gama media.
- Prototipado rapido de pipelines ASR: al disponer de artefactos ONNX y GGML ya cuantizados, es adecuado para validar ideas de producto o investigacion en transcripcion de letras antes de invertir en modelos mayores.
- Analisis de repertorio musical: extraccion de texto de grabaciones para estudios de letras, deteccion de tematicas o clasificacion de canciones por contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 244 millones de parametros en cuantizacion Q5_1 o QUInt8, el peso en memoria ronda los 150-250 MB, por lo que puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es mas que suficiente, y el modelo esta pensado para ejecucion en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en dispositivos moviles Android mediante whisper.cpp.
- Opciones de despliegue: Transformers.js (ONNX, navegador y Node.js), whisper.cpp (GGML Q5_1, Windows y Android), y potencialmente otros runtimes compatibles con ONNX o GGML.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phuc2/bvx-whisper-small-vietlyrics | aproximadamente 244 M | 30 s | ASR vietnamita, letras de canciones, ONNX y GGML | Apache 2.0 | Hugging Face (34 descargas) |
| kelvinbksoh/whisper-small-vietnamese-lyrics-transcription | aproximadamente 244 M | 30 s | ASR vietnamita, letras de canciones (modelo base) | Apache 2.0 | Hugging Face |
| openai/whisper-small | aproximadamente 244 M | 30 s | ASR multilingue general | MIT | Hugging Face |
| openai/whisper-medium | aproximadamente 769 M | 30 s | ASR multilingue general, mayor precision | MIT | Hugging Face |

La ventaja diferencial de este modelo frente al Whisper Small original y al modelo base de Kelvin es la disponibilidad de artefactos cuantizados listos para inferencia en dispositivo (ONNX QUInt8 y GGML Q5_1), ademas de su especializacion en letras de canciones en vietnamita. Frente a Whisper Medium, ofrece menor huella de memoria a costa de menor capacidad general.

## Limitaciones y advertencias

- Es una conversion de formatos, no un modelo nuevo: la calidad depende integramente del ajuste fino original de `kelvinbksoh/whisper-small-vietnamese-lyrics-transcription`, cuyos datos de entrenamiento no se detallan.
- El modelo esta especializado en vietnamita y en el dominio de letras de canciones; su rendimiento fuera de ese ambito (habla conversacional, otros idiomas) no esta documentado y puede degradarse.
- La cuantizacion QUInt8 y Q5_1 introduce una perdida de precision respecto a los pesos originales en PyTorch, no cuantificada en la model card.
- Riesgo de alucinacion inherente a los modelos Whisper, especialmente en segmentos con musica, silencios o audio de baja calidad.
- La licencia Apache 2.0 permite uso comercial, pero exige mantener la atribucion y el texto de la licencia, tal como indica la model card.
- El repositorio tiene muy pocas descargas (34) y ningun like, por lo que no hay validacion comunitaria extensa del comportamiento en produccion.
- No se proporcionan datos sobre sesgos, evaluaciones de robustez ni pruebas con acentos o dialectos vietnamitas especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phuc2/bvx-whisper-small-vietlyrics
- Modelo base: https://huggingface.co/kelvinbksoh/whisper-small-vietnamese-lyrics-transcription
- Repositorio Transformers.js: https://github.com/huggingface/transformers.js
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
