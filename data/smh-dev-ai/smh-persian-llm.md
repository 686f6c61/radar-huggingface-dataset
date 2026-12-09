# SMH-DEV-AI/SMH-Persian-LLM

## Resumen

SMH-Persian-LLM es un paquete multimodal en persa (farsi) publicado por SMH-DEV-AI, el perfil de Hugging Face del ingeniero de software Seyed Mehdi Hosseini. No se trata de un unico modelo entrenado desde cero, sino de una orquestacion de cuatro componentes: un LLM conversacional basado en Qwen2.5-1.5B-Instruct afinado con QLoRA sobre instrucciones en persa, un ASR Whisper-small ajustado a habla persa y exportado a CTranslate2 int8, un TTS Piper en persa con normalizacion de texto y conversion de numeros a palabras, y un modulo vision-language SmolVLM-500M-Instruct afinado para generar descripciones de imagen en persa.

El objetivo declarado es ofrecer un asistente integral en persa con un peso total de aproximadamente 2 GB, empaquetado para ejecutarse con llama.cpp y distribuido con una CLI (`smh-persian`) y una interfaz web Gradio. La propuesta resulta relevante para desarrolladores que necesitan un stack de IA en persa de bajo coste computacional, ejecutable en hardware modesto, aunque en el momento de redactar esta ficha el autor indica que los pesos GGUF se publicaran tras finalizar el entrenamiento en la nube (QLoRA sobre GPU T4), por lo que la model card precede a la disponibilidad efectiva de los artefactos.

La relevancia practica del proyecto depende de esa publicacion pendiente: la ficha tecnica se basa en la informacion declarada por el autor y en las especificaciones de los modelos base, no en pesos verificables ni en resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer decoder-only (Qwen2.5-1.5B-Instruct) + SmolVLM-500M-Instruct (vision-language) + Whisper-small (ASR) + Piper (TTS) |
| Parametros totales | ~1.5B (LLM) + ~0.5B (vision) + ~0.244B (Whisper-small) + Piper (no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (Qwen2.5-1.5B-Instruct soporta hasta 32 768 tokens como base) |
| Tipos de cuantizacion | GGUF Q4_K_M (LLM y vision), CTranslate2 int8 (ASR), ONNX (TTS) |
| Idiomas soportados | Persa (fa) |
| Licencia | Apache-2.0 (modelos base: Qwen2.5 Apache-2.0, Whisper MIT, Piper MIT, SmolVLM Apache-2.0) |
| Formato de pesos | GGUF (LLM y vision), CTranslate2 int8 (ASR), ONNX (TTS) |

## Arquitectura y entrenamiento

El componente conversacional parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.5B parametros, y se afina mediante QLoRA de 4 bits (nf4, doble cuantizacion, compute en bf16/fp16) con r=16, alpha=32, longitud de secuencia 1152, batch 2, acumulacion de gradientes 8, una epoca, learning rate 2e-4 y scheduler coseno. El dataset de instrucciones empleado es SMH-DEV-AI/SMH-Persian-LLM-Dataset, con 15 173 muestras en persa. El autor no detalla la composicion tematica del dataset ni si se aplico RLHF o DPO adicional.

El resto del stack se entrena de forma independiente: Whisper-small en fp16 durante 2 epocas sobre Common Voice 17 persa, Mana-TTS, FLEURS persa y ASR extraido de YouTube, con exportacion posterior a CTranslate2 int8; SmolVLM-500M-Instruct con LoRA (vision congelada), una epoca y resolucion de 512 px, sobre el dataset coco-flickr-fa. El modulo TTS no se entrena, sino que se integra Piper fa_IR (voces amir/ganji_adabi) con una capa de normalizacion de texto y conversion de numeros a palabras. La orquestacion de video combina extraccion de fotogramas con ffmpeg y transcripcion de audio mediante el ASR. No se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en persa con el LLM afinado sobre instrucciones.
- Reconocimiento automatico de habla (ASR) en persa con Whisper-small ajustado y cuantizado a int8.
- Sintesis de voz (TTS) en persa con Piper, incluyendo normalizacion de texto y conversion de numeros a palabras para mejorar la pronunciacion.
- Descripcion de imagenes en persa con SmolVLM-500M afinado sobre coco-flickr-fa.
- Descripcion de video mediante muestreo de fotogramas (parametro `--frames`) y transcripcion de la pista de audio con ffmpeg y el ASR.
- Interfaz de linea de comandos con subcomandos (`ask`, `chat`, `transcribe`, `speak`, `describe`, `serve`).
- Servidor web Gradio local en el puerto 7860.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al persa segun la model card.

## Casos de uso

- Asistente conversacional en persa para atencion al cliente: el LLM de 1.5B puede mantener dialogos multi-turno en persa con un coste de inferencia bajo, adecuado para desplegar en servidores modestos o en local.
- Transcripcion de reuniones y entrevistas en persa: el subcomando `transcribe` convierte audio en texto con Whisper-small int8, con un peso de unos 0.25 GB que permite ejecucion en CPU.
- Accesibilidad y lectura de contenido: el subcomando `speak` genera audio en persa con pronunciacion normalizada, util para convertir articulos o notificaciones en voz.
- Descripcion automatica de imagenes para catalogos o redes sociales en persa: el modulo SmolVLM-500M genera leyendas en persa sobre fotografias, con un coste de unos 0.5 GB en Q4.
- Analisis de video breve: `describe video.mp4 --frames 8` muestrea fotogramas y transcribe el audio, apropiado para resumenes de clips cortos o moderacion de contenido.
- Prototipado de productos de voz en persa: la combinacion ASR + LLM + TTS permite construir un asistente por voz completo sin depender de APIs externas, con un footprint total de ~2 GB.
- Despliegue en entornos con conectividad limitada o requisitos de privacidad: al ejecutarse con llama.cpp y binarios locales, el stack puede operar sin conexion una vez descargados los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K, WER de ASR ni evaluaciones de calidad de TTS o de descripcion de imagenes.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1.0 GB para el LLM en GGUF Q4_K_M, 0.5 GB para el modulo de vision en Q4 con mmproj, 0.25 GB para el ASR en int8 y 0.13 GB para el TTS en ONNX; en total, en torno a 2 GB si se cargan todos los componentes simultaneamente.
- GPU recomendadas: el autor menciona entrenamiento QLoRA sobre GPU T4; para inferencia, cualquier GPU con al menos 4 GB de VRAM es suficiente para el stack completo, y componentes individuales pueden ejecutarse en CPU.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para el LLM y el ASR por separado.
- Opciones de despliegue: llama.cpp (requerido, binarios en `tools/llama.cpp`), CTranslate2 para ASR, ONNX Runtime para TTS y Gradio para la interfaz web. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SMH-Persian-LLM | ~1.5B (LLM) + 0.5B (vision) + 0.244B (ASR) + TTS | no disponible | Persa | Apache-2.0 | Pesos GGUF pendientes de publicacion segun la model card |
| Qwen2.5-1.5B-Instruct | 1.5B | 32 768 tokens | Multilingue (incluye persa) | Apache-2.0 | Publico en Hugging Face |
| SmolVLM-500M-Instruct | ~0.5B | no disponible | Multilingue | Apache-2.0 | Publico en Hugging Face |
| Whisper-small | ~0.244B | no aplica (audio) | Multilingue (incluye persa) | MIT | Publico en Hugging Face |

La comparativa se limita a los modelos base declarados por el autor, ya que no se dispone de evaluaciones del modelo afinado ni de alternativas especificas para persa con las que contrastar rendimiento.

## Limitaciones y advertencias

- El autor reconoce que el modelo de 1.5B tiene limitaciones en conocimiento especializado y razonamiento complejo.
- La calidad de la descripcion de video depende del numero y la calidad de los fotogramas muestreados.
- La precision de la pronunciacion del TTS depende de la normalizacion del texto de entrada (numeros, signos y palabras extranjeras).
- Los pesos GGUF no estaban publicados en el momento de crear la model card; el autor indica que se anadiran tras finalizar el entrenamiento en la nube, por lo que la disponibilidad efectiva no esta garantizada.
- El modelo esta orientado exclusivamente al persa; no se declaran capacidades multilingues.
- No se documentan evaluaciones de sesgo, alucinacion ni robustez; al ser un fine-tune de Qwen2.5-1.5B sobre un dataset de 15 173 muestras, hereda los sesgos del modelo base y del dataset.
- La licencia Apache-2.0 permite uso comercial, pero cada modelo base conserva su propia licencia (Qwen2.5 Apache-2.0, Whisper MIT, Piper MIT, SmolVLM Apache-2.0), que debe respetarse por separado.
- El despliegue requiere binarios de llama.cpp en una ruta concreta (`tools/llama.cpp`) y el paquete se instala con `pip install -e .`, lo que implica clonar el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SMH-DEV-AI/SMH-Persian-LLM
- Dataset de instrucciones: https://huggingface.co/datasets/SMH-DEV-AI/SMH-Persian-LLM-Dataset
- Perfil del autor en Hugging Face: https://huggingface.co/SMH-DEV-AI/
- Repositorio GitHub del autor: https://github.com/SMH-AI-Dev/
- LinkedIn del autor: https://www.linkedin.com/in/SMH-DEV-AI
- Modelo base LLM: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base vision: https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct
- Modelo base ASR: https://huggingface.co/openai/whisper-small
- Contacto del autor: dev.smh.ai@gmail.com
