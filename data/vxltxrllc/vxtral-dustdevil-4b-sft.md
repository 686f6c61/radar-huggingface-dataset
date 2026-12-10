# vxltxrllc/vxtral-dustdevil-4b-sft

## Resumen

vxtral-dustdevil-4b-sft es un modelo de la familia Vxtral publicado por el usuario vxltxrllc en Hugging Face. Se trata de un ajuste fino supervisado (SFT) construido sobre una cadena de modelos que parte de mistralai/Voxtral-Mini-3B-2507 y pasa por un checkpoint intermedio propio (vxltxrllc/vxtral-mini-3b-text-loopus-cpt). El modelo declara un pipeline de reconocimiento automatico del habla (ASR) y capacidades de audio-LLM, con atencion a tareas de function calling sobre audio. Su interes radica en combinar la base multimodal de audio de Voxtral con una arquitectura experimental de profundidad recurrente ("recurrent-depth") y un modo de razonamiento etiquetado como "loopus".

El checkpoint contiene 4.677.466.113 parametros en formato safetensors, lo que lo situa en la franja de los 4B pese a derivar de una base de 3B, probablemente por la incorporacion de modulos recurrentes o cabezas adicionales. El repositorio ocupa 9,4 GB y el acceso es restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo. La licencia declarada es Apache 2.0 y los idiomas soportados segun los tags son ingles, ruso, aleman, espanol, frances, japones, tailandes y chino.

La relevancia de este modelo es limitada pero concreta: se publica como un experimento de investigacion sobre audio-LLM con razonamiento recurrente y function calling, no como un modelo de produccion. No tiene descargas ni likes en el momento de redactar esta ficha, y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de audio con profundidad recurrente (recurrent-depth), derivado de Voxtral-Mini-3B-2507 |
| Parametros totales | 4.677.466.113 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se listan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en, ru, de, es, fr, ja, th, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Voxtral-Mini-3B-2507, un modelo de audio de Mistral que combina un encoder de audio con un decoder de lenguaje. Sobre esa base se aplico un preentrenamiento continuado en texto (checkpoint vxtral-mini-3b-text-loopus-cpt) y despues un ajuste fino supervisado que da lugar a este checkpoint. La innovacion declarada es la "recurrent-depth": el modelo reutiliza capas o modulos en profundidad de forma iterativa, un patron habitual en propuestas recientes para aumentar capacidad de razonamiento sin escalar el numero de parametros. El tag "loopus" sugiere un modo de razonamiento iterativo o en bucle, aunque la model card no detalla su funcionamiento.

Los datos de entrenamiento declarados incluyen dos datasets propios: vxltxrllc/fleurs-multilingual-voxtral-features, derivado de FLEURS y orientado a caracteristicas de audio multilingues, y vxltxrllc/audio-function-calling-v1, centrado en llamadas a funciones a partir de audio. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El pipeline declarado es automatic-speech-recognition, aunque los tags incluyen tambien feature-extraction y audio-llm, lo que sugiere un uso mixto entre extraccion de representaciones, transcripcion y generacion condicionada por audio.

## Capacidades

- Reconocimiento automatico del habla (ASR) en los ocho idiomas declarados: en, ru, de, es, fr, ja, th, zh.
- Procesamiento de audio como entrada multimodal, heredado de Voxtral-Mini-3B-2507.
- Function calling sobre audio: el dataset audio-function-calling-v1 indica entrenamiento para invocar herramientas a partir de instrucciones habladas.
- Extraccion de caracteristicas (feature-extraction) para representaciones de audio y texto.
- Razonamiento iterativo mediante el mecanismo "loopus" y profundidad recurrente, segun los tags del repositorio.
- Generacion de texto condicionada por audio (audio-LLM), aunque no se detalla el alcance exacto.
- Capacidades multilingues limitadas a los ocho idiomas listados; no se declara soporte de vision ni de otros idiomas.
- No se declara soporte explicito de agentes multi-paso, thinking mode con etiquetas think, ni tool calling en texto puro mas alla del entrenamiento de function calling sobre audio.

## Casos de uso

- Transcripcion multilingue de reuniones: el modelo puede procesar audio en espanol, ingles, aleman o frances y generar transcripciones, aprovechando su herencia de Voxtral y el dataset FLEURS multilingue. Adecuado para equipos con comunicacion en varios idiomas.
- Asistentes de voz con function calling: gracias al entrenamiento con audio-function-calling-v1, puede mapear una peticion hablada ("reserva una sala para manana") a una llamada de funcion estructurada, integrable en asistentes de domotica o agendas.
- Subtitulado y post-procesado de contenido audiovisual: el pipeline ASR permite generar subtitulos en los idiomas soportados; el modo de razonamiento podria usarse para corregir o estructurar el texto resultante.
- Extraccion de caracteristicas de audio para pipelines de ML: el tag feature-extraction sugiere su uso como extractor de embeddings de audio para clasificacion, clustering o busqueda por similitud.
- Prototipos de investigacion en audio-LLM: util para experimentar con profundidad recurrente y razonamiento iterativo aplicado a audio, comparando con la base Voxtral-Mini-3B-2507.
- Atencion al cliente por voz en varios idiomas: combinando ASR y function calling, puede gestionar peticiones habladas y derivar acciones a sistemas backend, siempre con validacion humana por tratarse de un checkpoint experimental.
- Investigacion en eficiencia de parametros: el enfoque recurrent-depth permite estudiar si reutilizar capas mejora el razonamiento sin aumentar el numero de parametros, un caso de uso academico claro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 9,4 GB solo para pesos (4,68B parametros x 2 bytes), mas overhead de activaciones y del encoder de audio; en la practica se recomienda al menos 16 GB.
- En cuantizacion de 8 bits: unos 4,7 GB de pesos, con un minimo practico de 8-10 GB de VRAM.
- En cuantizacion de 4 bits: unos 2,4 GB de pesos, aunque no se publican pesos GGUF oficiales y habria que generarlos.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin restricciones; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en fp16 para una sola instancia.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y potencialmente en RTX 4080 (16 GB) con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada, con custom_code, por lo que requiere trust_remote_code=True); vLLM, TGI, llama.cpp u Ollama no estan confirmados y dependerian de la compatibilidad del codigo personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| vxtral-dustdevil-4b-sft | 4,68B | no disponible | Apache 2.0 | Gated en HF | SFT experimental con recurrent-depth y function calling sobre audio |
| mistralai/Voxtral-Mini-3B-2507 | ~3B | no disponible en esta ficha | Apache 2.0 | Publico en HF | Modelo base de audio de Mistral; sin el modo loopus ni el SFT especifico |
| Whisper large-v3 (OpenAI) | ~1,55B | no disponible | MIT (pesos) | Publico | Solo ASR, sin function calling ni razonamiento multimodal |
| Qwen2-Audio | ~7B | no disponible | Apache 2.0 (segun variante) | Publico | Audio-LLM mas grande, orientado a comprension y dialogo de audio |

La comparativa es orientativa: no se dispone de benchmarks del modelo evaluado, por lo que la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo experimental sin benchmarks publicados: no hay evidencia cuantitativa de calidad en ASR ni en function calling.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que complica la automatizacion de descargas y el uso en CI/CD.
- Requiere trust_remote_code=True por el tag custom_code; conviene auditar el codigo antes de ejecutarlo en produccion.
- Riesgo de alucinacion en la generacion de texto y en la interpretacion de audio, especialmente en idiomas con menos datos como tailandes o japones.
- Cobertura limitada a ocho idiomas; no se declara soporte de otros.
- No se especifica la longitud de contexto, lo que impide planificar cargas de audio largas con garantias.
- Sin datos sobre sesgos; al derivar de Voxtral y de FLEURS, puede heredar sesgos de esos corpus.
- Sin informacion sobre RLHF/DPO ni sobre filtrado de datos, lo que aumenta el riesgo de respuestas no alineadas.
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo sin validacion publica no se recomienda en produccion sin evaluacion propia.
- Cero descargas y cero likes: no hay comunidad que haya validado el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/vxltxrllc/vxtral-dustdevil-4b-sft
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-3B-2507
- Checkpoint intermedio: https://huggingface.co/vxltxrllc/vxtral-mini-3b-text-loopus-cpt (referenciado como base_model en los tags)
- Dataset de caracteristicas de audio: https://huggingface.co/datasets/vxltxrllc/fleurs-multilingual-voxtral-features
- Dataset de function calling sobre audio: https://huggingface.co/datasets/vxltxrllc/audio-function-calling-v1
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
