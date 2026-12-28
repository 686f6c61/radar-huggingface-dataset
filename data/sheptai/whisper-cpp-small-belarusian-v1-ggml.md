# sheptai/whisper-cpp-small-belarusian-v1-GGML

## Resumen

`sheptai/whisper-cpp-small-belarusian-v1-GGML` es la conversion al formato GGML del checkpoint `sheptai/whisper-small-belarusian-v1`, un ajuste fino de `openai/whisper-small` para reconocimiento automatico del habla (ASR) en bielorruso (`be`). Lo publica el usuario `sheptai` en Hugging Face y esta pensado para su uso directo con `whisper.cpp`, la implementacion en C/C++ de Whisper que permite inferencia en CPU y en hardware modesto.

El modelo resuelve un problema concreto: Whisper original apenas cubre el bielorruso (el `whisper-small` sin ajustar obtiene un WER del 75,41 % en el subconjunto de test de FLEURS citado por el autor), y las alternativas afinadas de tamano `small` disponibles presentan errores considerablemente mayores. Este checkpoint reduce el WER al 16,17 % y el CER al 4,39 % en ese mismo conjunto, manteniendose por delante del `whisper-large-v3` sin ajustar (42,91 % de WER) con una fraccion de los parametros.

La relevancia practica esta en el formato: el repositorio contiene unicamente `ggml-model.bin` (466 MB, precision f16), con vocabulario, filtros mel, hiperparametros y pesos embebidos en el propio fichero, de modo que no requiere los ficheros del tokenizer de Transformers ni un entorno Python para ejecutarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (Whisper small), convertido a GGML |
| Parametros totales | Aproximadamente 244 millones (heredados de `openai/whisper-small`; no se detalla en la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 1500 fotogramas de espectrograma mel, equivalente a 30 segundos de audio por ventana (estandar de Whisper; no se explicita en la model card) |
| Tipos de cuantizacion | f16 (unico fichero publicado: `ggml-model.bin`, 466 MB) |
| Idiomas soportados | Bielorruso (`be`) |
| Licencia | MIT (los pesos siguen la licencia MIT de `openai/whisper-small`; las licencias de los datasets subyacentes siguen aplicando) |
| Formato de pesos | GGML (`ggml-model.bin`, f16) para `whisper.cpp` |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder con atencion completa disenado para transcripcion de audio de 16 kHz muestreado a 30 segundos por ventana. Sobre ese checkpoint se aplico un ajuste fino mediante un adaptador LoRA para bielorruso; segun la model card, el adaptador se fusiono en los pesos base antes de convertir el modelo a GGML con `convert-h5-to-ggml.py`. El resultado es un unico fichero `.bin` que embebe pesos, vocabulario, filtros mel e hiperparametros, por lo que `whisper.cpp` no necesita cargar tokenizer aparte.

Los datos de entrenamiento declarados son dos corpus publicos etiquetados en bielorruso: Mozilla Common Voice Corpus 27.0 (bielorruso, licencia CC0) y Google FLEURS (`be_by`, licencia CC BY 4.0). No se indica en la informacion disponible el numero de horas, el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO; tampoco se detallan la configuracion del LoRA (rango, modulos objetivo, hiperparametros de entrenamiento). La evaluacion se realizo sobre un subconjunto de 300 enunciados del split de test de FLEURS en bielorruso.

## Capacidades

- Transcripcion de voz a texto en bielorruso (`be`) a partir de audio WAV de 16 kHz mono.
- Reconocimiento automatico del habla completo, sin necesidad de entorno Python, gracias al formato GGML y a la libreria `whisper.cpp`.
- Ejecucion en CPU y en entornos sin GPU, al estar compilada en C/C++ con soporte GGML.
- Control del idioma de salida mediante el parametro `-l be` de `whisper-cli`.
- Integracion en pipelines de audio mediante `ffmpeg` para la conversion previa a 16 kHz mono PCM s16le.
- No se documentan capacidades de traduccion, diarizacion de hablantes, tool calling, agentes, vision ni audio en streaming en la informacion proporcionada.

## Casos de uso

- Transcripcion de archivos de audio bielorrusos sin GPU: el modelo se ejecuta con `whisper-cli -m ggml-model.bin -l be -f audio.wav` en una CPU convencional, lo que permite procesar grabaciones en servidores sin aceleracion grafica.
- Sobretitulado y subtitulado de video en bielorruso: convertir la pista de audio con `ffmpeg` a WAV de 16 kHz mono y generar el texto con el modelo, gracias a su baja huella de memoria (466 MB en disco).
- Archivado y busqueda de entrevistas o grabaciones historicas en bielorruso: transcripcion por lotes en un pipeline local que alimenta un indice de texto para busqueda posterior.
- Aplicaciones de escritorio o moviles con `whisper.cpp` embebido: el binario GGML se integra en aplicaciones nativas sin arrastrar una pila de Python ni dependencias de Transformers.
- Prototipado rapido de ASR en bielorruso por parte de investigadores: el modelo ofrece un WER de 16,17 % en el subconjunto de FLEURS citado, suficiente para construir conjuntos de datos etiquetados preliminares o comparar variantes.
- Evaluacion de calidad en produccion para idiomas minoritarios: al ser el pendant GGML del checkpoint Transformers, permite medir en un entorno reproducible de bajo coste el impacto de futuras mejoras antes de desplegar en GPU.
- Transcripcion offline en entornos con restricciones de red o privacidad: la inferencia se realiza localmente sobre el fichero `.bin` sin enviar audio a servicios externos.

## Benchmarks y rendimiento

Resultados publicados en la model card (CER y WER en porcentaje, valores mas bajos mejores, sobre un subconjunto de 300 enunciados del split de test de FLEURS en bielorruso). Las cifras corresponden al checkpoint Transformers de origen, no a la conversion GGML:

| Modelo | CER | WER |
|---|---:|---:|
| BuzzASR/belarusian (large-v3) | 2,27 | 8,84 |
| openai/whisper-large-v3 | 9,67 | 42,91 |
| openai/whisper-small | 21,69 | 75,41 |
| ales/whisper-small-belarusian | 13,86 | 22,99 |
| dziaineka/whisper-small-belarusian (run 4) | 23,63 | 31,17 |
| dziaineka/whisper-small-belarusian (run 5) | 17,53 | 25,82 |
| **sheptai/whisper-small-belarusian-v1** | **4,39** | **16,17** |

Entre los checkpoints Whisper small de la comparacion, esta version tiene el CER y el WER mas bajos. Queda por detras del `large-v3` afinado (2,27 CER / 8,84 WER) y por delante del `large-v3` sin ajustar (9,67 CER / 42,91 WER). No se han publicado resultados de benchmarks del fichero GGML convertido, por lo que la fidelidad numerica de la conversion no esta verificada en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card. Un Whisper small en f16 ocupa aproximadamente 466 MB de pesos, por lo que cabe en cualquier GPU consumer reciente incluso con ventanas de audio de 30 segundos.
- GPU recomendadas: al ser una conversion GGML para `whisper.cpp`, no se recomienda ninguna en particular; cualquier GPU NVIDIA, AMD o Apple Silicon compatible con GGML puede acelerar la inferencia.
- Cabe en GPU consumer: si, en cualquier tarjeta con al menos 1 GB de memoria libre; tambien funciona en CPU sin GPU.
- Opciones de despliegue: `whisper.cpp` (compilacion con `cmake` y uso de `whisper-cli`), y en general cualquier runtime compatible con GGML para Whisper. No se documentan ficheros para vLLM, Ollama ni TGI en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. No se han publicado mediciones de velocidad para esta conversion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER (FLEURS be, subconjunto 300) | Licencia | Formato |
|---|---:|---|---:|---|---|
| sheptai/whisper-cpp-small-belarusian-v1-GGML | ~244 M | 30 s por ventana (estandar Whisper) | 16,17 | MIT | GGML f16 |
| ales/whisper-small-belarusian | ~244 M | 30 s por ventana | 22,99 | No disponible | Transformers |
| dziaineka/whisper-small-belarusian (run 5) | ~244 M | 30 s por ventana | 25,82 | No disponible | Transformers |
| BuzzASR/belarusian (large-v3) | ~1550 M (estandar Whisper large-v3) | 30 s por ventana | 8,84 | No disponible | Transformers |
| openai/whisper-large-v3 (sin ajustar) | ~1550 M | 30 s por ventana | 42,91 | MIT | Transformers |

La principal ventaja de este modelo frente a los checkpoints Transformers es el formato GGML: menor dependencia de software y ejecucion sin GPU, a cambio de perder flexibilidad para reajustes sobre el checkpoint de origen.

## Limitaciones y advertencias

- El modelo esta afinado exclusivamente para bielorruso (`be`). Forzar otro idioma no producira resultados fiables.
- Es un Whisper small: pese a la mejora frente al base, su WER (16,17 %) sigue siendo casi el doble del de un large-v3 afinado (8,84 %). Para produccion de alta calidad en bielorruso conviene evaluar alternativas de mayor tamano.
- Riesgo de alucinacion tipico de Whisper en silencios, musiquillas y transcripciones muy ruidosas; no se documentan mitigaciones especificas.
- El repositorio solo incluye pesos f16 en GGML. No se publican versiones cuantizadas (q5_0, q8_0, etc.), lo que limita el ahorro de memoria y disco en CPU.
- No se han publicado resultados de los benchmarks ejecutados directamente sobre el fichero GGML; las cifras de la model card corresponden al checkpoint Transformers de origen.
- La model card no detalla sesgos, composicion de los corpus (el bielorruso tiene variantes ortograficas y dialectales relevantes) ni la licencia de los checkpoints comparados.
- Licencia MIT para los pesos, pero los datasets subyacentes imponen sus propias condiciones: Common Voice 27.0 (CC0) y FLEURS (`be_by`, CC BY 4.0). En uso comercial conviene revisar las obligaciones de atribucion de FLEURS.
- La model card no incluye informacion sobre latencia, throughput ni consumo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sheptai/whisper-cpp-small-belarusian-v1-GGML
- Checkpoint Transformers base: https://huggingface.co/sheptai/whisper-small-belarusian-v1
- Checkpoint Whisper small original: https://huggingface.co/openai/whisper-small
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Repositorio `whisper.cpp`: https://github.com/ggml-org/whisper.cpp
- BuzzASR/belarusian (comparativa): https://huggingface.co/BuzzASR/belarusian
- ales/whisper-small-belarusian (comparativa): https://huggingface.co/ales/whisper-small-belarusian
- dziaineka/whisper-small-belarusian (comparativa): https://huggingface.co/dziaineka/whisper-small-belarusian
- Licencia de `openai/whisper`: https://github.com/openai/whisper/blob/main/LICENSE
