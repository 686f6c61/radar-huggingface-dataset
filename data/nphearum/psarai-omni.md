# nphearum/PsarAI-Omni

## Resumen

PsarAI-Omni v0.1 es un modelo de voz a voz (speech-to-speech) construido por el desarrollador independiente nphearum sobre el modelo base google/gemma-4-E2B-it. Su particularidad es que no encadena módulos separados de reconocimiento automático del habla (ASR), traducción y síntesis de voz (TTS): el propio encoder de audio de Gemma escucha la pregunta, el modelo de lenguaje redacta la respuesta y un decodificador de voz convierte los estados ocultos de Gemma directamente en unidades de habla que alimentan un vocoder HiFi-GAN. Está orientado a tres idiomas: jemer (km), inglés (en) y francés (fr).

El modelo se distribuye como un adaptador LoRA (r32 sobre el encoder de audio, r8 sobre la atención del LM) más un decodificador de voz en safetensors, con un tamaño de repositorio de 1,3 GB. Incluye clonación de voz a partir de unos pocos segundos de audio de referencia y una variante GGUF para llama.cpp. Es relevante para quien necesite asistentes de voz de baja latencia en jemer, un idioma con poca cobertura en el ecosistema de modelos abiertos.

La ficha se basa exclusivamente en la model card y los metadatos públicos del repositorio; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma-4-E2B-it (transformer multimodal con encoder de audio) + adaptador LoRA + decodificador de voz a unidades mHuBERT + vocoder HiFi-GAN |
| Parametros totales | no disponible (modelo base Gemma-4-E2B-it; el repositorio contiene adaptadores y decodificador, 1,3 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio principal; existe variante GGUF (PsarAI-Omni-GGUF) para llama.cpp |
| Idiomas soportados | jemer (km), ingles (en), frances (fr) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors (adaptador y decodificador); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El pipeline es enteramente neuronal y sin ASR/TTS intermedios. La pregunta de audio entra por el encoder de audio de Gemma-4-E2B-it, adaptado con LoRA (r32) para habla en jemer, ingles y frances; las proyecciones de audio se entrenan por completo. Gemma genera la respuesta frase a frase con un system prompt de asistente de voz, y para cada frase se combinan los estados ocultos finales con los embeddings de tokens para que el decodificador de voz (entrenado con CTC sobre unidades mHuBERT) produzca unidades, duraciones y tono; un vocoder HiFi-GAN sobre unidades sintetiza audio a 24 kHz. La voz por defecto es "Jarvis", y tambien admite clonacion a partir de una referencia de unos 9 segundos.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Los unicos datos de evaluacion publicados son de reconocimiento y traduccion sobre FLEURS, ademas de metricas de inteligibilidad de la respuesta hablada. La innovacion principal es la generacion de habla directamente desde los estados ocultos del LM, con streaming por frases (la primera frase suena mientras Gemma sigue escribiendo) y latencia mediana de 0,63 s hasta el primer audio en una RTX 3090.

## Capacidades

- Voz a voz completo: recibe audio de pregunta y devuelve audio de respuesta, sin transcripcion intermedia.
- Conversacion de asistente de voz con respuesta hablada frase a frase y streaming.
- Comprension de habla en jemer, ingles y frances.
- Traduccion de habla jemer a ingles (evaluada con chrF sobre FLEURS).
- Clonacion de voz a partir de una referencia corta (unos 9 s), con control de voz mediante el metodo `voice()`.
- Sintesis de texto a voz directa mediante `say()` (por ejemplo, texto mixto jemer/ingles).
- Respuesta multilingue dentro de una misma frase (el ejemplo de la model card mezcla jemer e ingles).
- No se documentan tool calling, function calling, agentes ni modo de razonamiento explicito; no disponible.

## Casos de uso

- Asistente de voz para jemer: el modelo escucha y responde en jemer sin pipeline ASR-TTS, lo que simplifica el despliegue y reduce la latencia; adecuado para interfaces conversacionales donde el jemer es el idioma principal.
- Atencion al cliente por voz en ingles y frances: conversaciones de una o varias frases con respuesta hablada en streaming, util para lineas de soporte o quioscos interactivos.
- Traduccion hablada jemer-ingles: el modelo transcribe y traduce habla jemer (34,9 chrF en FLEURS), aprovechable en herramientas de interpretacion para viajes o servicios publicos.
- Clonacion de voz para accesibilidad: a partir de una referencia de 9 s se puede generar una voz personalizada para lectura de contenido o asistencia a personas con dificultades del habla.
- Locucion automatica multilingue: `say()` permite convertir texto (incluido texto mixto) en audio a 24 kHz para narracion de contenidos o avisos.
- Prototipado de asistentes de voz en local: con unos 10 GB de VRAM en pico (tabla de embeddings por capas en RAM de CPU) y una RTX 3090 se puede ejecutar el pipeline completo para pruebas y demos.
- Despliegue ligero con llama.cpp: la variante GGUF permite servir el modelo con un solo servidor y clonacion de voz en entornos con menos recursos.

## Benchmarks y rendimiento

| Metrica | PsarAI-Omni v0.1 | Gemma base |
|---|---:|---:|
| Transcripcion de habla jemer (FLEURS, CER) | 12,8 % | 30,7 % |
| Traduccion habla jemer a ingles (FLEURS, chrF) | 34,9 | 24,9 |
| Transcripcion ingles (FLEURS, CER) | 4,0 % | no disponible |
| Transcripcion frances (FLEURS, CER) | 5,0 % | no disponible |
| Respuesta hablada vs texto de Gemma, jemer (CER, n=4) | 7,3 % | no disponible |
| Respuesta hablada vs texto de Gemma, ingles (CER, n=10) | 11,7 % | no disponible |
| Respuesta hablada vs texto de Gemma, frances (CER, n=2) | 7,7 % | no disponible |
| Primer audio tras la pregunta (mediana, RTX 3090) | 0,63 s | no disponible |

El decodificador de voz aislado, sobre frases no vistas, obtiene 4,2 % CER en estilo Jarvis y 12,0 % en respuestas estilo Gemma; PsarAI-Speech T2U leyendo el mismo texto obtiene 4,0 % y 10,1 % respectivamente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 10 GB en pico con la tabla de embeddings por capas en RAM de CPU (configuracion por defecto).
- GPU recomendadas: RTX 3090 (latencia medida de 0,63 s hasta el primer audio); no se especifican otras GPU, aunque por el consumo de memoria cabria esperar GPUs de 12-16 GB o superiores.
- Cabe en GPU de consumo: si, con al menos ~10 GB de VRAM y RAM de sistema suficiente para la tabla de embeddings.
- Opciones de despliegue: script `psarai_omni.py` y API Python `Omni`; variante GGUF para llama.cpp (repositorio PsarAI-Omni-GGUF). No se documentan vLLM, Ollama ni TGI.
- Dependencias: torch, transformers con Gemma 4, peft, torchvision, safetensors, numpy, soundfile, soxr; para clonacion de voz, torchaudio, pyworld, librosa, scipy, einops y diffusers.
- Latencia: 0,63 s de mediana hasta el primer audio en RTX 3090; el streaming por frases permite reproducir mientras se genera el resto.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| PsarAI-Omni v0.1 | base Gemma-4-E2B-it (adaptadores, 1,3 GB) | km, en, fr | no disponible | Gemma | Voz a voz directo con clonacion; foco en jemer |
| PsarAI-Speech T2U | no disponible | no disponible | no disponible | no disponible | T2U de referencia citado en la model card; CER 4,0 %/10,1 % en el mismo test |
| google/gemma-4-E2B-it | E2B (no disponible el desglose) | no disponible | no disponible | Gemma | Modelo base multimodal; CER jemer 30,7 %, chrF 24,9 |

No se dispone de datos suficientes para comparar con otros modelos omni de voz a voz de la misma categoria; no disponible.

## Limitaciones y advertencias

- Cobertura limitada a tres idiomas (jemer, ingles, frances); el rendimiento fuera de ellos no esta documentado.
- Las metricas de inteligibilidad de la respuesta hablada se basan en muestras pequenas (n=4 en jemer, n=10 en ingles, n=2 en frances), por lo que son poco robustas estadisticamente.
- Riesgo de alucinacion inherente al LM base; las respuestas habladas pueden contener afirmaciones no verificadas.
- Sesgos del modelo base Gemma-4-E2B-it y de los datos de habla empleados (FLEURS y otros no detallados); no se documenta ninguna mitigacion.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google Gemma; conviene revisarlos antes de produccion.
- La clonacion de voz plantea riesgos de suplantacion y requiere consentimiento explicito de la persona cuya voz se clona.
- No se documentan tool calling, agentes ni modo de razonamiento; no apto para flujos que dependan de esas capacidades.
- Version v0.1: el autor no publica garantias de estabilidad ni roadmap; el repositorio es de un desarrollador independiente con 67 descargas y 0 likes.
- El consumo de memoria depende de mantener la tabla de embeddings en CPU; en configuraciones sin RAM suficiente puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nphearum/PsarAI-Omni
- Variante GGUF: https://huggingface.co/nphearum/PsarAI-Omni-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Ejemplos de audio: https://huggingface.co/nphearum/PsarAI-Omni/tree/main/examples
- Dataset de evaluacion FLEURS (CC-BY-4.0): no disponible enlace directo en la model card
