# xnsru/whisper-tiny-finetuned-minds14

## Resumen

whisper-tiny-finetuned-minds14 es un ajuste fino del modelo de reconocimiento automatico del habla (ASR) openai/whisper-tiny, desarrollado por el usuario xnsru en el contexto del curso de audio de Hugging Face (unidad 5). El modelo parte de la arquitectura transformer encoder-decoder de Whisper y se ha especializado en transcripcion de utterances en ingles estadounidense pertenecientes al dominio del dataset MINDS-14, un corpus de consultas de banca telefonica.

El problema que aborda es acotar el rendimiento de un modelo ASR generico de muy bajo coste computacional (37,7 millones de parametros) a un dominio concreto y con vocabulario limitado. Su relevancia es practica: demuestra que un modelo tiny puede ajustarse en pocos pasos y desplegarse en entornos con recursos minimos, aunque a costa de un WER elevado (en torno al 30 % en el conjunto de evaluacion declarado).

Se trata de un modelo experimental, con cero descargas y cero likes en el momento de la ficha, orientado a ejercicios academicos y pruebas de concepto mas que a produccion. La licencia Apache 2.0 y el formato safetensors facilitan su reutilizacion y su integracion en pipelines de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny) |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (el repo solo incluye safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper en su variante tiny: un transformer encoder-decoder con 4 capas en cada bloque, atencion multi-cabeza y un total de 37,7 millones de parametros. La entrada es un espectrograma mel logaritmico de audio y la salida es texto tokenizado; el modelo conserva las cabezas y utilidades originales de Whisper (deteccion de idioma, marcas de tiempo, tokens especiales), aunque el ajuste se ha realizado exclusivamente sobre datos en ingles de EE. UU.

El entrenamiento consiste en un ajuste fino supervisado sobre el subconjunto en-US del dataset PolyAI/minds14, dentro del curso de audio de Hugging Face. La model card no detalla hiperparametros, numero de pasos, composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; no hay informacion sobre decodificacion especulativa ni otras innovaciones. La evaluacion se realiza sobre 113 ejemplos (el resto del split de entrenamiento en-US tras los primeros 450), con una perdida de 0,5114.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) de audio en ingles estadounidense.
- Especializacion en el dominio de banca telefonica y consultas de clientes (MINDS-14 en-US).
- Generacion de transcripciones con puntuacion y mayusculas segun el tokenizador de Whisper.
- Soporte de marcas de tiempo y deteccion de idioma heredados de Whisper (no validados especificamente en este ajuste).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue no disponible: el ajuste esta limitado a ingles.
- No dispone de modo thinking, vision ni audio de entrada mas alla del propio ASR.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en banca: el modelo puede convertir grabaciones de consultas telefonicas en texto para su analisis posterior, aprovechando su ajuste sobre el dominio MINDS-14.
- Pruebas de concepto de ASR en dispositivos con recursos limitados: sus 37,7 millones de parametros y su tamano de repo de 0,2 GB permiten ejecutarlo en CPU o GPUs de gama baja para validar pipelines.
- Prototipado educativo: util como ejemplo de ajuste fino de Whisper en cursos y talleres, con un WER de referencia de aproximadamente el 30 %.
- Etiquetado y enriquecimiento de audios de call centers: transcripcion masiva de utterances cortas para construir datasets de entrenamiento o analitica.
- Generacion de subtitulos en ingles para demos y entornos internos donde la precision no es critica.
- Integracion en pipelines de transformers: al usar safetensors y la libreria transformers, puede cargarse con `pipeline("automatic-speech-recognition")` y combinarse con postprocesado.
- Evaluacion comparativa de modelos ASR tiny: sirve como linea base para medir mejoras al escalar a variantes base o small de Whisper.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| MINDS-14 (en-US) | train (113 ejemplos) | WER | 0,3004 |
| MINDS-14 (en-US) | train (113 ejemplos) | WER (ortografico) | 0,3034 |
| MINDS-14 (en-US) | train (113 ejemplos) | Loss | 0,5114 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (37,7 millones de parametros, unos 150 MB de pesos) y en torno a 0,5 GB contando activaciones y buffers de audio.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: transformers con el pipeline de ASR, y potencialmente llama.cpp u Ollama solo si se generan pesos compatibles (no documentados en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER (MINDS-14 en-US) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-finetuned-minds14 | 37,7 M | ventanas de 30 s (Whisper) | 0,3004 (declarado) | apache-2.0 | Hugging Face |
| openai/whisper-tiny | 37,7 M | ventanas de 30 s (Whisper) | no disponible para MINDS-14 en esta ficha | apache-2.0 | Hugging Face |
| openai/whisper-base | 74,4 M | ventanas de 30 s (Whisper) | no disponible | apache-2.0 | Hugging Face |
| openai/whisper-small | 244 M | ventanas de 30 s (Whisper) | no disponible | apache-2.0 | Hugging Face |

No se dispone de resultados comparativos de WER sobre MINDS-14 en-US para los modelos alternativos en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- WER elevado: en torno al 30 % en el conjunto de evaluacion declarado, insuficiente para transcripcion de calidad en produccion.
- Sesgo de dominio: ajustado exclusivamente sobre MINDS-14 en-US (banca telefonica); el rendimiento fuera de ese dominio puede degradarse notablemente.
- Limitacion de idioma: solo ingles estadounidense; no se ha validado su comportamiento en otros idiomas o acentos.
- Riesgo de alucinacion: como todo modelo generativo de ASR, puede producir texto plausible no presente en el audio, especialmente con ruido o silencios.
- Modelo experimental: cero descargas y sin validacion externa; los resultados de benchmark no estan verificados (`verified: false`).
- Contexto de audio limitado a las ventanas de 30 segundos propias de Whisper; audios mas largos requieren troceado y postprocesado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No se documentan cuantizaciones ni formatos alternativos, lo que limita su despliegue en algunos entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xnsru/whisper-tiny-finetuned-minds14
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset MINDS-14: https://huggingface.co/datasets/PolyAI/minds14
- Curso de audio de Hugging Face (unidad 5): https://huggingface.co/learn/audio-course
- Paper de Whisper: https://arxiv.org/abs/2212.04356
