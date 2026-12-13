# Scrya/cohere-transcribe-2.0-singlish-v1-audio-cpp-q8_0

## Resumen

Scrya/cohere-transcribe-2.0-singlish-v1-audio-cpp-q8_0 es una cuantizacion GGUF en formato q8_0 del modelo de reconocimiento automatico del habla (ASR) Scrya/cohere-transcribe-2.0-singlish-v1, un ajuste fino de Cohere Transcribe 2.0 (2B parametros) sobre 1.482 horas de ingles de Singapur (Singlish) procedentes de seis partes del National Speech Corpus (NSC) de IMDA. El ajuste esta orientado especificamente al habla en salas de reuniones, con datos y configuracion de entrenamiento seleccionados para ese escenario.

Este repositorio concreto no contiene los pesos en formato transformers, sino un unico fichero GGUF q8_0 de 2,37 GB que incluye las cabeceras de marcas de tiempo por palabra, pensado para ejecutarse con audio.cpp 0.9.8 (familia `cohere_asr2`), un runtime en C++ para modelos de audio construido sobre ggml. Su relevancia practica esta en que permite ejecutar el modelo en infraestructura C++ nativa con aceleracion CUDA sin depender de Python ni de transformers, manteniendo practicamente el mismo rendimiento que el modelo original.

La comparacion publicada por el autor sobre los 85.545 clips de test del NSC (91,3 horas) muestra un WER normalizado del 8,33% frente al 8,27% del modelo original en fp32, una diferencia de +0,07 puntos porcentuales con intervalo de confianza del 95% de [-0,00, +0,17]. El fichero genera exactamente el mismo texto que el original en 84.939 de los 85.545 clips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Cohere Transcribe 2.0, 2B parametros; runtime audio.cpp sobre ggml) |
| Parametros totales | 2B (heredados del modelo base Cohere Transcribe 2.0) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limite de decodificacion de 512 tokens en audio.cpp 0.9.8) |
| Tipos de cuantizacion | q8_0 (este repositorio); existe variante bf16 en repositorio separado |
| Idiomas soportados | en (ingles; entrenado y evaluado solo con prompt en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (q8_0, con cabeceras de marcas de tiempo por palabra) |

## Arquitectura y entrenamiento

El modelo subyacente es Cohere Transcribe 2.0, un modelo ASR de 2B parametros de Cohere, ajustado por Scrya sobre 1.482 horas de ingles de Singapur provenientes de seis partes del National Speech Corpus (NSC) de IMDA. La seleccion de datos y los hiperparametros de entrenamiento se orientaron explicitamente al habla en salas de reuniones. La model card no detalla la arquitectura interna del transformer ni la composicion exacta del dataset mas alla de las horas y la fuente.

Este repositorio es una cuantizacion q8_0 del ajuste fino, no un reentrenamiento: conserva los pesos en formato GGUF con las cabeceras de marcas de tiempo por palabra necesarias para la salida con timestamps. El proceso de cuantizacion introduce una degradacion minima: la comparacion sobre el conjunto de test completo del NSC muestra un WER normalizado de 8,33% frente a 8,27% del original en fp32 (diferencia de +0,07 puntos, intervalo [-0,00, +0,17]). La unica discrepancia relevante aparece en 3 de los 25.630 clips de la Parte 3 SDM, donde el modelo repite una palabra hasta alcanzar el limite de 512 tokens de audio.cpp; el modelo original detenia la decodificacion en esos mismos clips gracias a su limite de repeticiones, que audio.cpp 0.9.8 no implementa. Sin esos 3 clips, ambos modelos obtienen el mismo WER en todas las partes (8,26% en las Partes 3 a 6).

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles de Singapur (Singlish) orientado a salas de reuniones.
- Generacion de texto con puntuacion y mayusculas correctas.
- Conservacion de muletillas ("uh", "um") y particulas propias del Singlish ("lah", "lor").
- Escritura de numeros como palabras ("twenty five" en lugar de "25").
- Salida con marcas de tiempo por palabra (cabeceras incluidas en el GGUF).
- Transcripcion por fichero WAV mediante CLI y servidor (`audiocpp_cli`, `audiocpp_server`).
- Ejecucion con backend CUDA en audio.cpp 0.9.8.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No soporta vision ni audio como entrada mas alla del audio a transcribir; no hay modo thinking.

## Casos de uso

- Transcripcion de reuniones corporativas en Singapur: el modelo se entreno especificamente con habla de salas de reuniones del NSC, por lo que maneja acentos, particulas y muletillas locales mejor que un ASR generico; se usaria con `audiocpp_cli` sobre las grabaciones de cada reunion.
- Generacion de actas y subtitulos con marcas de tiempo: al incluir las cabeceras de timestamps por palabra, permite alinear subtitulos y buscar segmentos concretos dentro de una transcripcion.
- Despliegue en produccion sobre C++ nativo: al ser un GGUF para audio.cpp, se integra en pipelines C++ existentes sin dependencias de Python ni de transformers, reduciendo la superficie de despliegue.
- Procesamiento por lotes de archivos de audio: el binario `audiocpp_server` permite servir el modelo y encolar transcripciones; con unos 50x tiempo real en una RTX 5090, 91,3 horas de audio se procesarian en aproximadamente dos horas de computo.
- Analisis de calidad de conversaciones y cumplimiento: la transcripcion literal con muletillas y puntuacion permite auditar llamadas o reuniones conservando el texto tal como se pronuncio.
- Prototipado en estaciones de trabajo con GPU consumer: el fichero de 2,37 GB cabe en GPUs de consumo y permite validar el modelo antes de pasar a la variante bf16 o al formato transformers.
- Investigacion en ASR multilingue y code-switching: sirve como referencia cuantizada de un ajuste fino sobre un corpus regional (NSC) para comparar con otros ASR sobre los mismos clips de test.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los 85.545 clips de test del NSC (91,3 horas). WER normalizado: minusculas, sin puntuacion y con reglas ortograficas del NSC. WER formateado: texto tal cual, contando mayusculas y puntuacion. La diferencia en puntos porcentuales es positiva si hay mas errores que el modelo original.

| Modelo | WER normalizado (Partes 3-6) | WER formateado (Partes 3-6) | Diferencia normalizada | Velocidad en RTX 5090 |
|---|---:|---:|---|---:|
| Original (fp32, transformers) | 8,27% | 14,25% | | no disponible |
| Este fichero q8_0 (audio.cpp) | 8,33% | 14,32% | +0,07 [-0,00, +0,17] | ~50x tiempo real |

Desglose por parte del NSC (WER normalizado):

| Parte | Original | Este fichero |
|---|---:|---:|
| Parte 2 | 3,83% | 3,83% |
| Parte 3 SDM | 8,80% | 9,02% |
| Parte 3 Same Room | 8,93% | 8,93% |
| Parte 4 | 11,74% | 11,74% |
| Parte 5 | 5,91% | 5,91% |
| Parte 6.3 | 5,83% | 5,83% |

Comparacion con otros modelos sobre los mismos clips (WER normalizado, Partes 3-6):

| Modelo | WER normalizado |
|---|---:|
| Este modelo (cohere-transcribe-2.0-singlish-v1) | 8,27% |
| Scrya/parakeet-tdt-0.6b-singlish-v2 | 8,96% |
| MERaLiON-3-3B-ASR | 9,81% |
| Modelo base (Cohere Transcribe 2.0) | 16,41% |

La velocidad de ~50x tiempo real corresponde a 42 clips de test (3 minutos de audio), procesados uno a uno, excluyendo el tiempo de carga del modelo. La variante bf16 es aproximadamente 1,8 veces mas grande y coincide con el original en mas clips (85.271 frente a 84.939), pero no obtiene mejor WER.

## Requisitos de hardware

- VRAM estimada: el fichero q8_0 ocupa 2,37 GB en disco; en inferencia cabe holgadamente en GPUs con 4-6 GB de VRAM, aunque el autor no publica una cifra exacta de consumo.
- GPU recomendadas: RTX 5090 (medicion publicada, ~50x tiempo real). No hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, dado el tamano del fichero (2,37 GB); cualquier GPU con al menos ~4 GB de VRAM y soporte CUDA deberia poder cargarlo.
- Opciones de despliegue: audio.cpp 0.9.8 (familia `cohere_asr2`), con `audiocpp_cli` y `audiocpp_server`. Paquetes CUDA listos para Windows; en Linux hay que compilar desde fuente con CUDA. No compatible con vLLM, llama.cpp, Ollama ni TGI (es un modelo de audio, no de texto).
- Latencia y throughput: ~50x tiempo real en una RTX 5090 con decodificacion greedy, un clip a la vez, sin contar la carga del modelo.
- Nota de despliegue: los binarios deben ejecutarse desde la carpeta de audio.cpp porque leen la descripcion del modelo en `model_specs/`. Es obligatorio pasar `--language en`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER normalizado (NSC, Partes 3-6) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo (cohere-transcribe-2.0-singlish-v1, q8_0) | 2B | no disponible | 8,33% (q8_0) / 8,27% (original) | apache-2.0 | GGUF en HF, audio.cpp |
| Scrya/parakeet-tdt-0.6b-singlish-v2 | 0,6B | no disponible | 8,96% | no disponible | HF |
| MERaLiON-3-3B-ASR | 3B | no disponible | 9,81% | no disponible | HF |
| Cohere Transcribe 2.0 (base) | 2B | no disponible | 16,41% | no disponible | HF (CohereLabs) |

El ajuste fino sobre Singlish reduce el WER del modelo base a practicamente la mitad (16,41% a 8,27%) y supera tanto a Parakeet-Singlish-v2 (0,6B) como a MERaLiON-3-3B-ASR con un tamano intermedio de 2B.

## Limitaciones y advertencias

- Solo soporta ingles: se entreno y evaluo unicamente con prompt en ingles; es obligatorio pasar `--language en` y no se ha validado en otros idiomas.
- Especifico de Singlish y de habla en salas de reuniones: el rendimiento fuera de ese dominio (otros acentos, otros registros) no esta documentado.
- Riesgo de repeticiones: en 3 de los 25.630 clips de la Parte 3 SDM el modelo repite una palabra ("no, no, no") hasta el limite de 512 tokens de audio.cpp 0.9.8, que no implementa el limite de repeticiones del original. Esto anade unas 480 palabras extra y explica toda la diferencia de WER en esa parte. La model card indica que las limitaciones describen como bajar ese limite, pero el detalle no esta incluido en la informacion disponible.
- Diferencias de formato: escribe numeros como palabras y conserva muletillas y particulas; los pipelines posteriores deben normalizar el texto si necesitan cifras o texto limpio.
- Dependencia de audio.cpp: requiere la version 0.9.8 y la familia `cohere_asr2`; en Linux hay que compilar desde fuente, y los paquetes CUDA listos solo existen para Windows.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Cohere Transcribe 2.0 y del corpus NSC subyacente antes de un despliegue en produccion.
- Sin datos publicados de sesgos, alucinacion en ASR ni comportamiento con audio de baja calidad; no hay informacion disponible al respecto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Scrya/cohere-transcribe-2.0-singlish-v1-audio-cpp-q8_0
- Modelo base del ajuste fino: https://huggingface.co/Scrya/cohere-transcribe-2.0-singlish-v1
- Variante bf16 para audio.cpp: https://huggingface.co/Scrya/cohere-transcribe-2.0-singlish-v1-audio-cpp-bf16
- Modelo original de Cohere: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Runtime audio.cpp: https://github.com/0xShug0/audio.cpp
- Guia de compilacion en Linux de audio.cpp v0.9.8: https://github.com/0xShug0/audio.cpp/blob/v0.9.8/docs/build/linux.md
- Modelo comparable Parakeet-Singlish-v2: https://huggingface.co/Scrya/parakeet-tdt-0.6b-singlish-v2
