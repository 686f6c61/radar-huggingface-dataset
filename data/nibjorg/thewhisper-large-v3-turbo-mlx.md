# Nibjorg/thewhisper-large-v3-turbo-mlx

## Resumen

TheWhisper large-v3 turbo para MLX es una conversion de formato del modelo TheWhisper large-v3 turbo de TheStage AI, una version reentrenada de Whisper large-v3 turbo de OpenAI, adaptada para cargarse con mlx-whisper en Apple Silicon en precision float16. El modelo original esta orientado al reconocimiento automatico del habla (ASR) con arquitectura encoder-decoder transformer propia de la familia Whisper y una ventana de audio estandar de 30 segundos por segmento.

La relevancia de este repositorio es practica: permite ejecutar un modelo ASR de calidad en Macs con memoria unificada limitada (el autor reporta pruebas en un Apple M2 de 8 GB), sin depender de CUDA. El modelo se creo para Hesper, una aplicacion open source de notas de reunion que ejecuta todo el pipeline de forma local. En pruebas sobre 10 reuniones AMI (5,4 h), el autor reporta un WER del 22,1 % frente al 27,2 % de mlx-community/whisper-large-v3-turbo.

No se ha reentrenado nada: el repositorio solo cambia el formato de los tensores (nombres y disposicion segun mlx-whisper) y la precision (float32 a float16). El repo ocupa 1,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3 turbo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | float16 (conversion desde float32; no se documentan otras) |
| Idiomas soportados | 40 idiomas: en, ar, bg, bn, cs, da, de, el, es, et, fa, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, ms, mt, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tl, tr, uk, vi, zh |
| Licencia | CC BY 4.0 |
| Formato de pesos | MLX (formato esperado por mlx-whisper), float16 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper de OpenAI: un encoder que procesa espectrogramas Mel y un decoder autorregresivo que genera tokens de texto, con cabezas de alineacion para timestamps por palabra. Esta es la variante large-v3 turbo, con el encoder reducido respecto a large-v3. La conversion a MLX conserva los nombres y la disposicion de tensores que espera mlx-whisper, reutilizando el mismo mapeo que el convertidor propio de mlx-whisper, y cambia la precision de float32 a float16.

No hubo reentrenamiento durante la conversion. El modelo base (TheStageAI/thewhisper-large-v3-turbo) es a su vez una version reentrenada de Whisper large-v3 turbo de OpenAI; los detalles de datos de entrenamiento, numero de tokens y tecnicas de ajuste del modelo base no estan disponibles en la informacion proporcionada. La conversion se realizo desde la revision `6990767a4b1c15bd7d3a77ba6953236bc8acdb1d` con MLX 0.32.4 y mlx-whisper 0.4.3. Los timestamps por palabra usan las cabezas de alineacion del propio checkpoint definidas en su `generation_config.json`.

## Capacidades

- Reconocimiento automatico del habla en 40 idiomas, incluidos espanol, ingles, frances, aleman, chino, japones y arabe.
- Timestamps por palabra mediante las cabezas de alineacion del checkpoint (`word_timestamps=True` en mlx-whisper).
- Transcripcion de audio con ventanas de 30 segundos gestionadas internamente por mlx-whisper.
- Ejecucion local en Apple Silicon mediante MLX, sin GPU NVIDIA.
- Integracion con el pipeline de `mlx_whisper.transcribe` pasando el repo de Hugging Face como `path_or_hf_repo`.
- No se documentan capacidades de traduccion, diarizacion de hablantes, vision ni tool calling en la informacion proporcionada.

## Casos de uso

- Notas de reunion locales en Mac: el modelo se creo para Hesper, una app de notas de reunion que transcribe audio en el propio ordenador; en 10 reuniones AMI el autor reporta un WER del 22,1 %, adecuado para actas con revision humana.
- Transcripcion de reuniones en ingles con timestamps por palabra: las cabezas de alineacion permiten anotar quien dijo que y cuando, util para indices de busqueda sobre actas.
- Subtitulado y transcripcion de contenido en 40 idiomas: el soporte multilingue cubre casos como entrevistas en espanol, frances o aleman sin cambiar de modelo.
- Prototipado de pipelines ASR en portatiles Apple Silicon: con memoria unificada de 8 GB (M2 probado por el autor) se puede transcribir sin servicios en la nube, lo que simplifica el desarrollo offline.
- Aplicaciones de privacidad estricta: al ejecutarse localmente con mlx-whisper, el audio no sale del dispositivo, adecuado para entornos sanitarios o legales.
- Benchmarks y evaluacion comparativa de ASR: el repositorio incluye resultados reproducibles con las herramientas `eval/asr_bench` de Hesper sobre reuniones AMI y reuniones sinteticas, util para comparar variantes de Whisper en MLX.

## Benchmarks y rendimiento

Datos reportados por el autor con el pipeline de Hesper (silencio eliminado, vocabulary prompt, filtros de alucinacion), en un Apple M2 de 8 GB, frente a mlx-community/whisper-large-v3-turbo:

| Test | Whisper large-v3 turbo | Este modelo |
|---|---|---|
| 10 reuniones AMI, 5,4 h, WER | 27,2 % | 22,1 % |
| 8 de ellas en la parte de desarrollo de AMI | 23,6 % | 20,0 % |
| 14 reuniones sinteticas en 6 idiomas, WER | 3,3 % | 3,8 % |
| Nombres bien escritos (de 93), sinteticas | 80 | 77 |
| Tiempo, AMI (minutos por hora de audio) | 9,5 | 10,4 |
| Tiempo, sinteticas (veces mas rapido que tiempo real) | x7,3 | x7,8 |

Las reuniones AMI evaluadas son ES2011a/c, IS1008b/d, TS3004a/c, IB4001, IB4004 (parte de desarrollo) y EN2006a, EN2009b (parte de entrenamiento: el modelo puede haber aprendido de ellas), puntuadas con el normalizador de ingles de Whisper. El autor senala que la mejora se concentra en reuniones reales, no en voces sinteticas limpias. No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM/memoria unificada: el repo pesa 1,6 GB en float16, por lo que la inferencia cabe en Macs con 8 GB de memoria unificada; el autor valido el modelo en un Apple M2 de 8 GB.
- GPU: orientado a Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no es compatible con CUDA en su formato actual.
- Consumer GPU: no aplica para NVIDIA; en Mac, cabe en cualquier equipo Apple Silicon con 8 GB o mas.
- Despliegue: `mlx-whisper` (`mlx_whisper.transcribe`), con MLX 0.32.4 y mlx-whisper 0.4.3 como versiones de referencia de la conversion; no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Rendimiento reportado: 10,4 minutos por hora de audio en AMI (x5,8 en tiempo real aproximado) y x7,8 en reuniones sinteticas en un M2.

## Comparativa con modelos similares

| Modelo | Formato | Precision | Licencia | Notas |
|---|---|---|---|---|
| Nibjorg/thewhisper-large-v3-turbo-mlx (este) | MLX | float16 | CC BY 4.0 | WER 22,1 % en 10 reuniones AMI; 1,6 GB |
| mlx-community/whisper-large-v3-turbo | MLX | no disponible | no disponible en la informacion | WER 27,2 % en el mismo test; baseline del autor |
| TheStageAI/thewhisper-large-v3-turbo | Hugging Face (formato original) | float32 | CC BY 4.0 | Modelo base; requiere conversion para mlx-whisper |
| OpenAI Whisper large-v3 turbo | PyTorch | float32 | MIT | Modelo original de OpenAI; no es formato MLX |

## Limitaciones y advertencias

- No es un modelo nuevo: solo cambia el formato y la precision del modelo base; cualquier limitacion del base se hereda.
- En reuniones sinteticas limpias el modelo es ligeramente peor que el baseline de mlx-community (WER 3,8 % frente a 3,3 %; 77 nombres correctos frente a 80), aunque en reuniones reales AMI mejora.
- Dos de las reuniones AMI evaluadas pertenecen a la parte de entrenamiento del modelo, por lo que las cifras pueden estar optimistas en esos casos.
- Al ser un modelo ASR, puede alucinar texto en segmentos de silencio o ruido; el autor aplica filtros de alucinacion en su pipeline, recomendables en produccion.
- La licencia CC BY 4.0 exige atribucion a TheStage AI (TheWhisper) y a OpenAI Whisper (MIT); permite uso comercial con atribucion.
- Ejecucion limitada a Apple Silicon via MLX; no hay formato GGUF ni soporte CUDA en este repositorio.
- El modelo se ha validado con un pipeline concreto (eliminacion de silencio, vocabulary prompt, filtros); los WER reportados dependen de ese preprocesado y pueden variar con otro.
- No hay datos disponibles sobre sesgos por idioma ni sobre rendimiento fuera de los idiomas evaluados (ingles y 6 idiomas sinteticos).

## Enlaces

- Hugging Face: https://huggingface.co/Nibjorg/thewhisper-large-v3-turbo-mlx
- Modelo base: https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- Baseline comparado: https://huggingface.co/mlx-community/whisper-large-v3-turbo
- mlx-whisper (mlx-examples): https://github.com/ml-explore/mlx-examples/tree/main/whisper
- Hesper (app y herramientas de evaluacion): https://github.com/Gbally/Hesper
- Script de evaluacion ASR: https://github.com/Gbally/Hesper/tree/main/eval/asr_bench
- Script de conversion: https://github.com/Gbally/Hesper/blob/main/eval/asr_bench/convert_whisper_hf.py
- OpenAI Whisper: https://github.com/openai/whisper
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
