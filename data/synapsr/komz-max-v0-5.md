# Synapsr/komz-max-v0.5

## Resumen

Komz Max v0.5 es un modelo de reconocimiento automatico del habla (ASR) especializado en breton y frances, desarrollado por Synapsr dentro de la familia Komz. Se trata de un fine-tuning del modelo Whisper Large v3 Turbo de OpenAI, convertido al formato CTranslate2 y distribuido para su uso con la libreria faster-whisper. Cubre las cuatro variantes dialectales del breton, incluyendo el gwenedeg (vannetais), una de las mas alejadas del breton estandar y habitualmente peor atendida por los sistemas ASR genericos.

El modelo resuelve un problema concreto: la transcripcion automatica de audio en breton, una lengua minoritaria con escasos recursos y sin cobertura fiable en los sistemas ASR comerciales. Frente a la version anterior (v0.4), la v0.5 reduce el WER de forma sustancial en los conjuntos de evaluacion publicados por el autor, especialmente en el dialecto gwenedeg, donde pasa de 32,77 % a 12,50 % de WER con prompt inicial.

La relevancia actual del modelo radica en su caracter practico: es un reemplazo directo para cualquier pipeline existente de faster-whisper, con pesos en FP16 (1,62 GB) e INT8 (819 MB), licencia MIT y soporte bilingue breton-frances. Su tamano contenido permite desplegarlo en hardware modesto, lo que lo hace util para archivos audiovisuales, radios locales y proyectos de preservacion linguistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large v3 Turbo), convertido a CTranslate2 |
| Parametros totales | no disponible (derivado de Whisper Large v3 Turbo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | FP16 (1,62 GB) e INT8 (819 MB) |
| Idiomas soportados | Breton (br, incluye gwenedeg/vannetais) y frances (fr) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (compatible con faster-whisper) |

## Arquitectura y entrenamiento

El modelo parte de Whisper Large v3 Turbo, una arquitectura transformer encoder-decoder orientada a reconocimiento de voz, y se ha ajustado mediante fine-tuning sobre el checkpoint previo Komz Max v0.4. La distribucion se realiza en formato CTranslate2, lo que permite ejecucion optimizada con faster-whisper tanto en CPU como en GPU.

El autor declara que los conjuntos de entrenamiento se verificaron con cero solapamiento (0/0) de hablantes, episodios, audio y texto respecto a los manifiestos de entrenamiento de Komz, lo que refuerza la validez de las evaluaciones. Los datos de entrenamiento combinan archivos dialectales rurales (BSDB/CRBC) y Lingua Libre, ademas de material radiofonico. No se especifica en la informacion disponible el numero exacto de horas de audio ni si se emplearon tecnicas de RLHF o DPO, algo poco habitual en modelos ASR. Una innovacion destacable es el uso de prompts iniciales (por ejemplo, `initial_prompt="Gwenedeg"`) para condicionar la decodificacion hacia una variante dialectal concreta, con mejoras medibles en WER y CER.

## Capacidades

- Transcripcion de voz a texto en breton (cuatro dialectos, incluido el gwenedeg) y en frances.
- Reconocimiento bilingue breton-frances en el mismo audio, segun el conjunto de prueba French Radio 20 Blind Bilingual.
- Decodificacion con beam search configurable (beam=1 y beam=5 evaluados) y sin timestamps (`without_timestamps=True`).
- Soporte de cuantizacion INT8 con perdida minima de precision respecto a FP16.
- Estabilidad de decodificacion: el autor declara cero bucles de repeticion en los conjuntos de prueba principales.
- Condicionamiento por prompt inicial para orientar la salida hacia una variante dialectal.
- Compatibilidad directa con la API de faster-whisper y CTranslate2.
- No se documentan capacidades de traduccion, diarizacion de hablantes ni salida con marcas de tiempo en la informacion disponible.

## Casos de uso

- Archivado y transcripcion de radio en breton: el modelo puede procesar emisiones de radios locales y generar transcripciones con un WER en torno al 14 % en audio radiofonico limpio, adecuado para indexacion y busqueda posterior.
- Subtitulado de contenido audiovisual en breton: con faster-whisper y los pesos INT8 (819 MB) se puede integrar en pipelines de subtitulado automatizado para plataformas de video o television regional.
- Preservacion linguistica y corpus orales: transcripcion de grabaciones dialectales (incluido gwenedeg) para construir corpus textuales alineados, aprovechando el condicionamiento por prompt dialectal.
- Atencion al ciudadano bilingue: transcripcion de llamadas o mensajes de voz en breton y frances para su derivacion o analisis, con un modelo ligero que cabe en hardware de servidor modesto.
- Investigacion en ASR de lenguas minoritarias: punto de partida o linea base para experimentos de fine-tuning adicional, dado que la licencia MIT permite modificacion y redistribucion.
- Busqueda y analitica de audio en archivos: indexacion de fondos sonoros en breton para recuperacion por texto, usando la transcripcion como capa de busqueda.
- Prototipado en local: con los pesos INT8 y faster-whisper en CPU se pueden montar demos y validaciones sin GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Configuracion principal: FP16, beam=5, `without_timestamps=True`.

| Conjunto de evaluacion | Metrica | FP16 | INT8 |
|---|---|---|---|
| Selaou-Expert-Clean Breton Radio Test (365 s) | WER | 14,09 % | 14,42 % |
| Selaou-Expert-Clean Breton Radio Test (365 s) | CER | 7,58 % | 7,76 % |
| Selaou-Gold v1 Breton Radio Test (410 s) | WER | 14,11 % | 14,42 % |
| Selaou-Gold v1 Breton Radio Test (410 s) | CER | 7,54 % | 7,72 % |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 s), prompt Gwenedeg | WER | 12,50 % | 12,62 % |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 s), prompt Gwenedeg | CER | 4,42 % | 4,50 % |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 s), sin prompt | WER | 13,28 % | no disponible |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 s), sin prompt | CER | 4,64 % | no disponible |
| Public Gold Breton Dev (2.725 s, 91,8 % BSDB/CRBC + 7,7 % Lingua Libre) | WER | 37,40 % | 37,48 % |
| Public Gold Breton Dev (2.725 s) | CER | 20,09 % | 20,23 % |
| Public Gold Breton Dev, corte de 600 s (paridad v4) | WER | 39,15 % | no disponible |
| Mozilla Common Voice 22.0 Breton Test (2.865 s) | WER | 5,55 % | 5,37 % (beam=5); 4,75 % (beam=1) |
| Mozilla Common Voice 22.0 Breton Test (2.865 s) | CER | 1,34 % | no disponible |
| French Radio 20 Blind Bilingual Test (20 s) | WER | 11,28 % | 11,47 % |
| French Radio 20 Blind Bilingual Test (20 s) | CER | 5,32 % | 5,29 % |

Comparaciones declaradas por el autor: en Public Gold (corte de 600 s), Komz Max v0.5 obtiene 39,15 % de WER frente a 46,03 % de Komz Max v0.4 (-6,88 puntos) y frente a 52,21 % de Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton (unos 13-15 puntos de WER y -9,7 puntos de CER). En Selaou-Vannetais-Eval, la mejora frente a v0.4 es de -20,27 puntos de WER (32,77 % a 12,50 %). El autor advierte de una salvedad en Common Voice 22.0 que no se detalla en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos FP16 ocupan 1,62 GB y los INT8 819 MB; con overhead de runtime de faster-whisper, la inferencia en GPU requiere aproximadamente 2-3 GB en FP16 y 1-2 GB en INT8.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. El modelo es sobredimensionado para GPUs de datacenter, que lo ejecutaran con holgura.
- GPU consumer: si, cabe en practicamente cualquier GPU consumer moderna, incluidas GTX 1650 o superiores, gracias al tamano reducido de los pesos.
- Despliegue: faster-whisper (recomendado, es el runtime nativo del formato), CTranslate2 directamente, y contenedores o servicios que envuelvan faster-whisper. No es compatible de forma nativa con vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato de pesos.
- Latencia y throughput: no se publican cifras concretas en la informacion disponible; el uso de INT8 y beam=1 reduce coste computacional a cambio de pequenas variaciones en WER.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER breton (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz Max v0.5 | no disponible (base Whisper Large v3 Turbo) | 30 s por ventana | 39,15 % en Public Gold 600 s; 14,09 % en radio limpia | MIT | Hugging Face, faster-whisper |
| Komz Max v0.4 | no disponible | 30 s por ventana | 46,03 % en Public Gold 600 s | MIT | Hugging Face |
| Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton | no disponible (Whisper Large v3 Turbo) | 30 s por ventana | 52,21 % en Public Gold 600 s | no disponible en la informacion | Hugging Face |
| Whisper Large v3 Turbo (OpenAI, original) | no disponible | 30 s por ventana | no disponible para breton en la informacion | MIT | Hugging Face, multiples runtimes |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El WER en el conjunto Public Gold completo es alto (37,40 %), lo que refleja la dificultad de los archivos dialectales rurales; el rendimiento en audio radiofonico limpio es mucho mejor (en torno al 14 %).
- El autor menciona una salvedad no detallada sobre Common Voice 22.0 que conviene revisar antes de tomar esos resultados como referencia absoluta.
- Cobertura limitada a breton y frances; no se documenta soporte para otras lenguas.
- Riesgo de alucinacion y bucles de repeticion inherente a los modelos Whisper; el autor declara cero bucles en sus pruebas, pero no se garantiza en audio fuera de dominio.
- El rendimiento depende de la variante dialectal; el gwenedeg se beneficia de un prompt inicial especifico y empeora sin el.
- La licencia MIT permite uso comercial y modificacion, pero no se especifican condiciones adicionales sobre los datos de entrenamiento.
- No se documentan capacidades de diarizacion ni de marcas de tiempo; el uso de `without_timestamps=True` en la configuracion principal sugiere que los timestamps no son el foco del modelo.
- El modelo no es compatible con runtimes genericos de LLM; requiere faster-whisper o CTranslate2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-max-v0.5
- Modelo base: https://huggingface.co/Synapsr/komz-max-v0.4
- Sitio del proyecto Komz: https://komz.synapsr.io
- faster-whisper (repositorio): https://github.com/SYSTRAN/faster-whisper
- Modelo comparado Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton: https://huggingface.co/Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton
