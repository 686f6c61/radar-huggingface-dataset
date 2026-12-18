# strangelab/Fluid-Speech-Pro-audio.cpp-GGUF-Q5_K

## Resumen

Fluid-Speech-Pro-audio.cpp-GGUF-Q5_K es una cuantizacion en formato GGUF (Q5_K) del modelo de reconocimiento automatico del habla Fluid Speech Pro, desarrollado originalmente por FluidVoice-Labs y empaquetado por strangelab para su uso con la libreria audio.cpp. El modelo resuelve el problema de la transcripcion verbatim offline multilingue en equipos Apple Silicon, ofreciendo un archivo de 557 MB que reduce un 39,3 % el tamano de descarga respecto al Q8_0 estandar (918 MB) con una precision practicamente identica.

La relevancia actual de esta ficha radica en que demuestra que la cuantizacion Q5_K de un modelo ASR multilingue de 25 idiomas mantiene la tasa de error de palabra (WER) dentro del margen de ruido estadistico del Q8_0, lo que permite desplegar dictado y transcripcion local en Mac sin depender de la nube. El modelo base pertenece a la familia Parakeet/Fluid Speech, orientada a reconocimiento verbatim con marcas de tiempo.

El repo ocupa 0,6 GB e incluye configuracion y tokenizador. Se distribuye bajo licencia CC-BY-4.0 y esta pensado para inferencia local en Apple Silicon mediante Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR de la familia Parakeet/Fluid Speech, segun tags) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_K (este repo); Q8_0 y Q4_K experimentales disponibles en otros repos |
| Idiomas soportados | 25: en, bg, hr, cs, da, nl, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (audio.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base FluidVoice-Labs/fluid-speech-pro. Los tags indican que pertenece a la familia Parakeet (arquitectura de reconocimiento del habla de NVIDIA) y que se ejecuta mediante la libreria audio.cpp. El modelo es de tipo automatic-speech-recognition con enfoque verbatim, es decir, transcribe literalmente lo dicho sin normalizacion ni correccion de estilo.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Esta ficha es una cuantizacion Q5_K del modelo base: el proceso de cuantizacion reduce los pesos a 5 bits con bloques K, logrando un archivo de 556.868.128 bytes frente a los 918.042.928 bytes del Q8_0, una reduccion del 39,342 %. El repo incluye configuracion y tokenizador; los tamanos indicados excluyen un archivo audio.cpp de 46 MB comun a ambas variantes.

## Capacidades

- Reconocimiento automatico del habla (ASR) offline en 25 idiomas europeos.
- Transcripcion verbatim: reproduce literalmente el contenido hablado.
- Deteccion automatica de idioma (segun la evaluacion en FLEURS Maltese).
- Soporte de marcas de tiempo mediante alineacion opcional con WhisperX (version 3.8.6 citada en la model card) o con un alineador compacto para neerlandes.
- Ejecucion local en Apple Silicon con Metal (evaluado en Apple M4).
- No se mencionan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es un modelo exclusivamente ASR.

## Casos de uso

- Dictado local en macOS: el modelo transcribe voz a texto en tiempo real o por lotes sin conexion, usando un unico archivo de 557 MB y Metal en Apple Silicon, lo que lo hace adecuado para herramientas de dictado integradas en el sistema.
- Transcripcion de reuniones y actas parlamentarias: la evaluacion sobre VoxPopuli (subconjuntos de prueba en DE/EN/ES/FR) demuestra su uso en audio formal con WER del 8,15 % en 80 clips, apropiado para actas y subtitulado de sesiones.
- Subtitulado y transcripcion de contenido audiovisual multilingue: con 25 idiomas soportados y deteccion automatica de idioma, puede procesar material en varios idiomas europeos sin cambiar de modelo.
- Alineacion forzada para subtitulos con marcas de tiempo: combinado con WhisperX o con el alineador compacto neerlandes, alcanza 766 de 1.311 palabras dentro de 80 ms en ambos extremos en el test IFA neerlandes, util para sincronizacion de subtitulos.
- Aplicaciones de accesibilidad: transcripcion offline para personas con discapacidad auditiva en entornos sin conectividad, donde la reduccion de tamano (557 MB) facilita la distribucion en aplicaciones de escritorio.
- Procesamiento de audio en servidores sin GPU: al ser un GGUF ejecutable con audio.cpp, puede desplegarse en equipos modestos para transcripcion por lotes de archivos de audio.
- Evaluacion y benchmarking de ASR en idiomas de bajos recursos: el modelo sirve como referencia para maltes, estonio, lituano o esloveno, con WER de 18,41 % en maltes (FLEURS validation) frente al 20,86 % de Parakeet TDT 0.6B v3 Q8_0.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Dataset / prueba | Metrica | Q5_K | Q8_0 | Otro |
|---|---|---|---|---|
| VoxPopuli, 80 clips DE/EN/ES/FR (M4 Metal) | WER (%) | 8,1494 | 8,2343 | no disponible |
| VoxPopuli, 80 clips | Errores de palabra | 96 / 1.178 | 97 / 1.178 | Q4_K: 97 / 1.178 |
| VoxPopuli, 80 clips | Transcripciones normalizadas identicas vs Q8_0 | 78 / 80 | — | — |
| VoxPopuli, 80 clips | Salidas vacias | 1 | no disponible | — |
| VoxPopuli, 30 clips adicionales ET/LT/SL | WER (%) | 27,8689 | 27,8689 | Q4_K: 29,23 |
| VoxPopuli, 30 clips adicionales | Errores de palabra | 204 / 732 | 204 / 732 | Q4_K: 214 / 732 |
| VoxPopuli, 30 clips adicionales | Transcripciones identicas vs Q8_0 | 15 / 30 | — | — |
| Test IFA neerlandes, 96 clips cortos, 8 hablantes | Palabras dentro de 80 ms en ambos extremos (de 1.311) | 372 (solo Q5_K) / 766 (con alineador compacto) | 770 (con alineador original) | — |
| Test IFA neerlandes | Palabras desplazadas fuera de 80 ms por alineacion | 40 | no disponible | — |
| Test IFA neerlandes | Tamano combinado modelo + alineador (MB) | 1.187,88 | 2.180,14 | — |
| FLEURS maltes validation, 404 clips, 9.185 palabras | WER (%) | 18,41045 | 18,56287 | Parakeet TDT 0.6B v3 Q8_0: 20,8601 |
| FLEURS maltes validation | CER sin espacios (%) | 5,52413 | 5,60776 | Parakeet TDT 0.6B v3 Q8_0: 7,19238 |
| FLEURS maltes validation | Errores de palabra (conteo) | 1.691 | 1.705 | Parakeet TDT 0.6B v3 Q8_0: 1.916 |
| Tamano del archivo | Bytes | 556.868.128 | 918.042.928 | Reduccion: 39,342 % |

## Requisitos de hardware

- VRAM estimada: el archivo Q5_K ocupa 557 MB; en Apple Silicon se ejecuta con memoria unificada, por lo que el consumo es de aproximadamente 0,6 GB mas el overhead de audio.cpp (46 MB de archivo comun).
- GPU recomendadas: Apple Silicon (evaluado en Apple M4 con Metal); no se han publicado pruebas en GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no hay datos de ejecucion en consumer GPU NVIDIA.
- Opciones de despliegue: audio.cpp (libreria principal), con alineacion opcional mediante WhisperX 3.8.6 o alineador compacto neerlandes. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no se han publicado cifras de latencia o throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Formato / tamano | Idiomas | WER maltes (FLEURS) | Licencia |
|---|---|---|---|---|
| Fluid Speech Pro Q5_K (este) | GGUF, 557 MB | 25 | 18,41 % | CC-BY-4.0 |
| Fluid Speech Pro Q8_0 | GGUF, 918 MB | 25 | 18,56 % | CC-BY-4.0 |
| Fluid Speech Pro Q4_K | GGUF, 490 MB | 25 | no disponible | CC-BY-4.0 |
| Parakeet TDT 0.6B v3 Q8_0 | GGUF | no disponible | 20,86 % | no disponible |

El Q5_K iguala o mejora ligeramente al Q8_0 en WER en las pruebas publicadas (8,15 % frente a 8,23 % en VoxPopuli; 18,41 % frente a 18,56 % en maltes) con un 39,3 % menos de descarga. Frente a Parakeet TDT 0.6B v3 Q8_0, el Q5_K obtiene un WER 2,45 puntos menor en maltes. No hay datos de comparacion con Whisper u otros modelos ASR en la informacion disponible.

## Limitaciones y advertencias

- Los benchmarks publicados proceden del autor y estan marcados como no verificados; las muestras son pequenas (80 y 30 clips en VoxPopuli, 96 en IFA, 404 en FLEURS maltes).
- El WER en el conjunto de confirmacion (30 clips ET/LT/SL) es del 27,87 %, notablemente alto; el modelo rinde peor en eston, lituano y esloveno que en DE/EN/ES/FR.
- En el conjunto de confirmacion, el Q5_K produjo 5 clips con mas errores que el Q8_0 y solo 15 transcripciones identicas de 30; la model card recomienda mantener Q8_0 si se necesita reproducir su redaccion exacta.
- Se produjo 1 salida vacia en los 80 clips del panel con Q5_K.
- El modelo es exclusivamente ASR: no genera texto, no razona y no soporta tool calling ni agentes.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni comportamiento fuera de los 25 idiomas listados.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; no se indican restricciones adicionales.
- La evaluacion se realizo unicamente en Apple M4 con Metal; el rendimiento en otras plataformas no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Fluid-Speech-Pro-audio.cpp-GGUF-Q5_K
- Modelo base: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro
- Q8_0 estandar: https://huggingface.co/Etherll/Fluid-Speech-Pro-GGUF
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
