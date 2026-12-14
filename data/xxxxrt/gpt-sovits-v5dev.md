# XXXXRT/GPT-SoVITS-v5dev

## Resumen

GPT-SoVITS-v5dev es un paquete de inferencia para síntesis de voz (text-to-speech) con clonación de voz zero-shot, publicado por el usuario XXXXRT y derivado del proyecto GPT-SoVITS de lj1995. El repositorio no contiene un modelo único, sino los pesos V5dev del modelo SoVITS junto con una configuración que fija seis componentes auxiliares (modelo text-to-semantic, BERT chino, HuBERT, G2PW, frontend y vocoder V5) a revisiones concretas del Hub, de modo que el pipeline completo se carga de forma reproducible desde SGLang-Omni.

El sistema sintetiza voz en chino, inglés o mezcla de ambos a partir de una grabación de referencia de 3 a 10 segundos y su transcripción, generando audio a 48 kHz. La variante V5dev deriva el timbre del espectrograma de referencia y, en la ruta NVIDIA FP16 de SGLang-Omni, utiliza 16 pasos de flujo con caché F1 por defecto. Es relevante porque empaqueta un pipeline de clonación de voz completo y versionado con pesos en safetensors, listo para servir con un único comando y con licencia MIT en los pesos SoVITS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline GPT-SoVITS (text-to-semantic + SoVITS flow matching + vocoder V5) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (referencia de audio de 3 a 10 segundos) |
| Tipos de cuantizacion | no disponible (ruta FP16 en SGLang-Omni) |
| Idiomas soportados | chino (zh), inglés (en) y mezcla de ambos |
| Licencia | MIT (pesos SoVITS; cada componente enlazado mantiene su propia licencia) |
| Formato de pesos | safetensors |
| Frecuencia de salida | 48 kHz |
| Tamano del repositorio | 0,8 GB |
| Pipeline | text-to-speech |
| Modelo base | lj1995/GPT-SoVITS |

## Arquitectura y entrenamiento

El pipeline combina varias etapas: un modelo text-to-semantic (XXXXRT/GPT-SoVITS-s1v3) convierte el texto en unidades semánticas; un BERT chino (chinese-roberta-wwm-ext-large) y un HuBERT (chinese-hubert-base) aportan representaciones de texto y de audio de referencia; G2PW y el frontend gestionan el procesamiento lingüístico del chino; y el modelo SoVITS V5dev, con un vocoder V5 compartido, genera la forma de onda a 48 kHz. La variante V5dev extrae el timbre del espectrograma de la grabación de referencia, y la ruta NVIDIA FP16 de SGLang-Omni ejecuta por defecto 16 pasos de flujo con caché F1.

Los pesos proceden de una conversión de los pesos preentrenados de GPT-SoVITS (s2Gv5dev.pth, SHA-256 16c11fc588a9229a479316a11fc0f518087e79773f5271666a90b39d50460407): la conversión pliega la normalización de pesos y elimina parámetros de entrenamiento no usados. No se incluye fine-tuning ni voz de referencia. No se dispone de datos sobre volumen de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en chino, inglés y mezcla de ambos idiomas.
- Clonación de voz zero-shot a partir de una grabación de referencia de 3 a 10 segundos y su transcripción.
- Generación de audio a 48 kHz mediante el vocoder V5.
- Derivación del timbre desde el espectrograma de la referencia (variante V5dev).
- Inferencia acelerada en GPU NVIDIA con FP16, 16 pasos de flujo y caché F1 en SGLang-Omni.
- Servicio HTTP compatible con el endpoint `/v1/audio/speech` de SGLang-Omni.
- Carga reproducible con componentes fijados a commits concretos del Hub.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia.

## Casos de uso

- Doblaje y localización de contenido: el modelo permite generar pistas de voz en chino o inglés a partir de una muestra corta del hablante original, manteniendo el timbre gracias a la derivación desde el espectrograma de referencia.
- Audiolibros y narración automatizada: con una referencia de 3 a 10 segundos se puede narrar texto largo en 48 kHz, y el soporte de mezcla zh/en cubre lecturas con términos técnicos en inglés.
- Asistentes de voz y atención al cliente: el endpoint `/v1/audio/speech` de SGLang-Omni permite integrar la síntesis en un servicio HTTP que recibe texto y devuelve un WAV, adecuado para respuestas habladas de baja latencia en GPU NVIDIA.
- Accesibilidad y lectura de contenido: conversión de artículos, documentación o mensajes a audio en chino e inglés para usuarios con discapacidad visual.
- Prototipado de personajes y videojuegos: clonación de voces de personajes con muestras cortas y control de timbre por referencia, útil en fases de preproducción.
- Generación de voces para vídeo y redes sociales: producción de locuciones en dos idiomas desde un mismo pipeline reproducible, con pesos fijados por commit para asegurar resultados estables entre despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA obligatoria para la ruta FP16 documentada en SGLang-Omni.
- VRAM estimada: no disponible; el repositorio ocupa 0,8 GB, pero el pipeline carga además seis componentes auxiliares (text-to-semantic, BERT, HuBERT, G2PW, frontend y vocoder) cuyos requisitos no se detallan.
- GPU recomendadas: no disponible; la model card solo indica "NVIDIA GPU" sin modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: SGLang-Omni con soporte de split-checkpoint (PR #5263), instalando el extra `.[gpt-sovits]` y sirviendo con `sgl-omni serve --model-path XXXXRT/GPT-SoVITS-v5dev --port 8000`.
- Latencia y throughput: no disponible; se documenta el uso de 16 pasos de flujo con caché F1 como configuración por defecto.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Frecuencia de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-SoVITS-v5dev (este) | TTS con clonación zero-shot | zh, en | 48 kHz | MIT (pesos SoVITS) | Hugging Face, SGLang-Omni |
| GPT-SoVITS-v2Pro | TTS con clonación zero-shot | no disponible | no disponible | no disponible | Hugging Face (XXXXRT/GPT-SoVITS-v2Pro) |
| GPT-SoVITS-v2ProPlus | TTS con clonación zero-shot | no disponible | no disponible | no disponible | Hugging Face (XXXXRT/GPT-SoVITS-v2ProPlus) |
| GPT-SoVITS-v5turbo | TTS con clonación zero-shot | no disponible | no disponible | no disponible | Hugging Face (XXXXRT/GPT-SoVITS-v5turbo) |

No se dispone de datos de parámetros, contexto ni rendimiento de las variantes alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo se admiten chino e inglés; no se documenta soporte para otros idiomas.
- Requiere una grabación de referencia de 3 a 10 segundos con su transcripción exacta; la calidad del resultado depende de esa muestra.
- La model card exige usar únicamente voces para las que se tenga permiso de síntesis; el uso indebido de voces de terceros es responsabilidad del usuario.
- No se incluye voz de referencia ni fine-tuning: es un paquete de pesos preentrenados para inferencia.
- Cada componente enlazado (BERT, HuBERT, G2PW, frontend, vocoder, text-to-semantic) mantiene su propia licencia y atribución, distinta de la MIT de los pesos SoVITS.
- La ruta documentada depende de una versión de SGLang-Omni que incluya el PR #5263 y de GPU NVIDIA; no se documentan alternativas como llama.cpp u Ollama.
- No hay datos publicados de benchmarks, sesgos, tasas de alucinación ni latencia, por lo que la evaluación en producción requiere pruebas propias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XXXXRT/GPT-SoVITS-v5dev
- Modelo base GPT-SoVITS: https://huggingface.co/lj1995/GPT-SoVITS
- Pesos originales s2Gv5dev.pth: https://huggingface.co/lj1995/GPT-SoVITS/blob/8f8857563c040d542de108a2c18b0425abd6c9c5/gsv-v5-pretrained/s2Gv5dev.pth
- Componente text-to-semantic: https://huggingface.co/XXXXRT/GPT-SoVITS-s1v3
- Componente BERT chino: https://huggingface.co/XXXXRT/GPT-SoVITS-chinese-roberta-wwm-ext-large
- Componente HuBERT: https://huggingface.co/XXXXRT/GPT-SoVITS-chinese-hubert-base
- Componente G2PW: https://huggingface.co/XXXXRT/GPT-SoVITS-G2PW
- Componente frontend: https://huggingface.co/XXXXRT/GPT-SoVITS-frontend
- Vocoder V5: https://huggingface.co/XXXXRT/GPT-SoVITS-v5-vocoder
- SGLang-Omni PR #5263: https://github.com/sgl-project/sglang-omni/pull/5263
- Variante V2 Pro: https://huggingface.co/XXXXRT/GPT-SoVITS-v2Pro
- Variante V2 ProPlus: https://huggingface.co/XXXXRT/GPT-SoVITS-v2ProPlus
- Variante V5turbo: https://huggingface.co/XXXXRT/GPT-SoVITS-v5turbo
