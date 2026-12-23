# OpenVoiceOS-Model-Exports/utmos-onnx

## Resumen

`OpenVoiceOS-Model-Exports/utmos-onnx` es un repositorio de exportaciones ONNX de dos sistemas de prediccion de MOS (Mean Opinion Score) sin referencia para voz sintetizada: `utmos22_strong` (el sistema ganador del VoiceMOS Challenge 2022, exportado desde `tarepan/SpeechMOS`) y las cinco folds de `UTMOSv2` (`fusion_stage3`, semilla 42, exportadas desde `sarulab-speech/UTMOSv2`). Lo mantiene la organizacion OpenVoiceOS-Model-Exports y lo publica para su uso desde la libreria `speechonnxmetrics`.

El problema que resuelve es la evaluacion automatica de calidad de audio generado por TTS sin necesitar grabaciones de referencia: dado un audio a 16 kHz mono en float32, devuelve un escalar MOS en el rango 1-5. Esto permite puntuar lotes de sintesis, detectar regresiones en pipelines de TTS y filtrar muestras de baja calidad en produccion.

Es relevante porque elimina la dependencia de PyTorch/fairseq en el momento de la inferencia: los grafos ONNX (opset 17) se ejecutan con ONNX Runtime, lo que facilita el despliegue en entornos ligeros. La fidelidad de la exportacion esta verificada frente al modelo original con desviaciones maximas de 6,20e-06 MOS para `utmos22_strong` y 4,8e-06 MOS para `UTMOSv2`. El repositorio ocupa 4,5 GB en total. No es un modelo generativo: no produce texto ni audio, solo puntuaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `utmos22_strong`: encoder auto-supervisado tipo wav2vec 2.0 con cabecera de regresion (segun la cadena upstream SpeechMOS/UTMOS22). `UTMOSv2`: encoder `wav2vec2-base` mas cuatro backbones `tf_efficientnetv2_s.in21k_ft_in1k` sobre espectrogramas mel (arquitectura de fusion, `fusion_stage3`) |
| Parametros totales | no disponible (el repositorio solo indica tamanos de fichero: 411 MB para `utmos22_strong.onnx` y 816 MB por fold de `UTMOSv2`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio). `utmos22_strong` exportado a 4,0 s con eje temporal dinamico, verificado en 1, 3, 5 y 10 s. `UTMOSv2` usa entradas fijas: `wave` de `[1, 48000]` (3 s) y `specs` de `[1, 8, 512, 512]` |
| Tipos de cuantizacion | no disponible; los grafos se distribuyen en fp32 (opset 17) |
| Idiomas soportados | no disponibles (el modelo evalua calidad acustica, no lenguaje; la puntuacion no depende de un idioma concreto) |
| Licencia | MIT. Los grafos de `UTMOSv2` incluyen pesos de `wav2vec2-base` y `tf_efficientnetv2_s.in21k_ft_in1k` bajo Apache-2.0 |
| Formato de pesos | ONNX (opset 17). Ficheros: `utmos22_strong.onnx` (411 MB) y `utmosv2_fold0.onnx` a `utmosv2_fold4.onnx` (816 MB cada uno), con SHA-256 publicado en la model card |

## Arquitectura y entrenamiento

`utmos22_strong` es la exportacion ONNX del sistema UTokyo-SaruLab para el VoiceMOS Challenge 2022 (Saeki et al., Interspeech 2022), obtenido desde `tarepan/SpeechMOS` y derivado de `sarulab-speech/UTMOS22`. El grafo tiene una unica entrada `wave` de forma `['batch', 'time']` en float32 a 16 kHz mono en rango `[-1, 1]`, sin remuestreo interno, y una unica salida `mos` de forma `['batch']` ya reescalada dentro del grafo. La exportacion sustituye la rama `fairseq_alt.pad_to_multiple`, que depende de `float.is_integer()` sobre un tamano de tensor trazado; el padding resultaba inerte (los frames rellenados se enmascaran en la atencion y se recortan despues), por lo que se toma la ruta sin padding. La fidelidad se verifico en 21 casos (12 clips reales con MOS entre 1,26 y 4,50, un barrido de duraciones y cinco entradas con numero impar de muestras) con una desviacion absoluta maxima de 6,20e-06 MOS.

`UTMOSv2` corresponde a las cinco folds de `sarulab-speech/UTMOSv2` (`fusion_stage3`, semilla 42), un modelo distinto y con puntuaciones no comparables con `utmos22_strong`. Combina un encoder `wav2vec2-base` con cuatro backbones `tf_efficientnetv2_s.in21k_ft_in1k` aplicados a espectrogramas mel, segun el sistema T05 del VoiceMOS Challenge 2024 (Baba, Nakata, Saito y Saruwatari, IEEE SLT 2024). Las entradas se construyen con codigo numpy fuera del grafo: `wave` (`[1, 48000]`, recorte aleatorio de 3 s con media cero y varianza unitaria), `specs` (`[1, 8, 512, 512]`, dos recortes aleatorios de 1,4 s por cada longitud de ventana 4096, 2048, 1024 y 512, espectrograma mel Slaney de 512 bandas en dB por debajo del pico con suelo de -80 dB, mezclado con peso Beta(0.4, 0.4) y redimensionado antialias de 512x701 a 512x512) y `domain` (`[1, 10]`, one-hot sobre bvcc, sarulab, blizzard2008, blizzard2009, blizzard2010-EH1, -EH2, -ES1, -ES3, blizzard2011 y somos; por defecto sarulab). La fidelidad frente a upstream en el commit `cc2700d` es de 4,8e-06 MOS como maximo por fold. No se detallan en la informacion disponible los datos exactos de entrenamiento (numero de tokens o horas de audio, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Prediccion de MOS sin referencia sobre voz sintetizada, devolviendo un escalar en escala 1-5.
- Evaluacion de calidad de audio TTS a 16 kHz mono; el llamante debe remuestrear antes de la inferencia.
- Procesamiento de duraciones variables en `utmos22_strong` (eje temporal dinamico, verificado de 1 a 10 s).
- Puntuacion con cinco folds independientes en `UTMOSv2`, lo que permite promediar para reducir varianza (aunque los recortes aleatorios hacen que la puntuacion varie con la semilla).
- Seleccion de dominio en `UTMOSv2` mediante la entrada one-hot `domain`.
- Ejecucion sin PyTorch ni fairseq en inferencia, mediante ONNX Runtime.
- No soporta generacion de texto, codigo, vision, audio, tool calling ni agentes: es un modelo de regresion puro.

## Casos de uso

- Evaluacion automatica de lotes de TTS: puntuar cada clip generado por un sintetizador y obtener una distribucion de MOS para comparar versiones de modelo o de configuracion de voces, sin necesidad de juicios humanos por muestra.
- Control de regresiones en CI/CD: incluir la inferencia ONNX en un pipeline que sintetice un conjunto fijo de frases y falle si la mediana de MOS cae por debajo de un umbral, aprovechando el bajo coste de ejecucion sin PyTorch.
- Filtrado de muestras de baja calidad en generacion masiva: descartar clips con MOS por debajo de un corte antes de publicarlos o enviarlos a un corpus de entrenamiento, usando una sola inferencia por clip.
- Monitorizacion en produccion de servicios de voz: ejecutar `utmos22_strong` sobre una fraccion muestreada de las respuestas sintetizadas para detectar degradaciones de calidad tras cambios de texto a voz o de infraestructura.
- Ajuste de hiperparametros de sintesis: comparar velocidades, tonos o modelos de voces midiendo el impacto de cada configuracion en el MOS, con el eje temporal dinamico de `utmos22_strong` para clips de distintas duraciones.
- Investigacion en evaluacion de voz: reproducir los resultados del VoiceMOS Challenge usando los grafos exportados y promediar las cinco folds de `UTMOSv2` como recomienda el articulo, dado que `predict` de upstream solo usa la fold 0.
- Integracion en herramientas de escritorio o embebidas de OpenVoiceOS: desplegar un evaluador de calidad en entornos donde no se puede instalar la pila de PyTorch/fairseq, usando ONNX Runtime como unica dependencia de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de la exportacion frente a los modelos originales: desviacion absoluta maxima de 6,20e-06 MOS (4,65e-06 en entradas con numero impar de frames) para `utmos22_strong` en 21 casos, y 4,8e-06 MOS por fold para `UTMOSv2` frente a upstream en el commit `cc2700d`, ademas de 3,1e-06 frente al grafo de torch en entradas aleatorias y 2,4e-07 por el cambio de pooling adaptativo a media y maximo sobre el mismo eje.

## Requisitos de hardware

- VRAM para `utmos22_strong`: el grafo pesa 411 MB en fp32, por lo que cabe en cualquier GPU con al menos 1-2 GB libres, incluidas GPUs de portatil.
- VRAM para `UTMOSv2`: 816 MB por fold en fp32; ejecutar una fold requiere aproximadamente 1-2 GB de VRAM, y promediar las cinco folds secuencialmente no multiplica el pico de memoria si se cargan una a una.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA y al menos 2 GB de VRAM es suficiente (por ejemplo, GTX 1650, RTX 3050, RTX 4090); tambien funciona en CPU con ONNX Runtime, con latencias mayores.
- Cabe holgadamente en GPU de consumo; el cuello de botella practico es el coste de remuestrear el audio a 16 kHz y, en `UTMOSv2`, el preprocesado numpy de espectrogramas mel.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) es la via directa; tambien es compatible con servidores que acepten grafos ONNX, aunque la model card solo menciona `speechonnxmetrics` como consumidor. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Nota importante: `utmos22_strong` no tiene mascara de atencion en el grafo, por lo que el batching con padding a cero produce puntuaciones incorrectas; hay que puntuar un clip por llamada. El batch mayor que 1 no esta verificado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `utmos22_strong` (este repo, ONNX) | no disponible (fichero de 411 MB) | `wave` dinamico, 16 kHz mono | MOS reescalado | MIT | Hugging Face, ONNX opset 17 |
| `UTMOSv2` fold 0-4 (este repo, ONNX) | no disponible (816 MB por fold) | `wave` 3 s, `specs` mel y `domain` | MOS 1-5 | MIT (pesos Apache-2.0 de wav2vec2-base y efficientnetv2) | Hugging Face, ONNX opset 17 |
| `tarepan/SpeechMOS` (upstream) | no disponible | audio 16 kHz | MOS | MIT | GitHub / `torch.hub` |
| `sarulab-speech/UTMOSv2` (upstream) | no disponible | audio 16 kHz | MOS 1-5 | MIT | Hugging Face / GitHub |

Los dos modelos de este repositorio no son comparables entre si en sus puntuaciones segun la propia model card: son sistemas distintos y sus MOS no se pueden contrastar directamente. El repositorio añade respecto a upstream la eliminacion de PyTorch/fairseq en inferencia y la verificacion cuantitativa de fidelidad de la exportacion. No se dispone de datos de rendimiento comparativo con otras familias alternativas (por ejemplo, DNSMOS o NISQA) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo ni un estimador de inteligibilidad o de fidelidad a un texto de referencia: solo predice MOS de naturalidad sin referencia.
- `utmos22_strong` no remuestrea: si se le pasa audio a 22,05 kHz o 44,1 kHz sin convertir a 16 kHz mono, las puntuaciones no son validas.
- `utmos22_strong` no soporta batching con padding: el grafo carece de mascara de atencion y los lotes con relleno a cero dan resultados erroneos; el batch mayor que 1 no esta verificado.
- En `utmos22_strong` la exportacion elimina la rama de padding de `fairseq_alt.pad_to_multiple`; la fidelidad se verifico hasta 6,20e-06 MOS, pero no se han probado duraciones fuera del rango 1-10 s.
- En `UTMOSv2` los recortes de audio y espectrograma son aleatorios, por lo que la puntuacion varia con la semilla; para una estimacion estable hay que promediar varias pasadas, y el articulo recomienda las cinco folds, mientras que el `predict` de upstream solo usa la fold 0.
- Las puntuaciones de `utmos22_strong` y de `UTMOSv2` no son comparables entre si; no mezclar los dos sistemas en una misma serie de mediciones.
- En `UTMOSv2` la entrada `domain` es un one-hot sobre diez dominios concretos (bvcc, sarulab, blizzard2008-2011, somos, entre otros); usar el dominio por defecto `sarulab` para audios que no encajen puede sesgar la prediccion.
- La evaluacion se ha realizado sobre voz sintetizada de los corpus del VoiceMOS Challenge; el rendimiento en voces, idiomas o condiciones acusticas fuera de esa distribucion no esta documentado. Los idiomas soportados figuran como no disponibles.
- Licencia MIT permitida para uso comercial; los grafos de `UTMOSv2` incorporan pesos Apache-2.0, cuyos terminos deben respetarse tambien.
- El repositorio acumula 4,5 GB, dominados por cinco folds de 816 MB; para despliegues con espacio limitado conviene descargar solo los ficheros necesarios y verificar los SHA-256 publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/utmos-onnx
- SpeechMOS (exportacion original de `utmos22_strong`): https://github.com/tarepan/SpeechMOS
- UTMOS22 (upstream): https://github.com/sarulab-speech/UTMOS22
- UTMOSv2 (upstream en Hugging Face): https://huggingface.co/sarulab-speech/UTMOSv2
- `speechonnxmetrics` (consumidor de los grafos): https://github.com/TigreGotico/speechonnxmetrics
- `wav2vec2-base` (encoder de UTMOSv2): https://huggingface.co/facebook/wav2vec2-base
- `tf_efficientnetv2_s.in21k_ft_in1k` (backbones de UTMOSv2): https://huggingface.co/timm/tf_efficientnetv2_s.in21k_ft_in1k
- Articulo UTMOS (Saeki et al., Interspeech 2022): no disponible (sin URL en la informacion proporcionada)
- Articulo T05 para VoiceMOS Challenge 2024 (Baba, Nakata, Saito y Saruwatari, IEEE SLT 2024): no disponible (sin URL en la informacion proporcionada)
