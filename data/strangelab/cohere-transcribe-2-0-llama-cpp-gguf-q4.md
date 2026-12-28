# strangelab/Cohere-Transcribe-2.0-llama.cpp-GGUF-Q4

## Resumen

Cohere-Transcribe-2.0-llama.cpp-GGUF-Q4 es una cuantización en formato GGUF (Q4_K) del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario strangelab para su uso con `llama-server` de llama.cpp. El modelo original está desarrollado por CohereLabs y esta variante empaqueta el decodificador y el proyector de audio en un único artefacto pensado para inferencia local, incluida Apple Silicon.

El paquete incluye tres variantes en el repositorio (etiquetadas 2B Q4_K, 2B Q8_0 y Nano Q8_0), de modo que el usuario puede escoger entre un compromiso de tamaño y precisión o una versión mínima. Los metadatos del Hub indican 151.024.640 parámetros de pesos completos para el modelo base y un tamaño de repositorio de 1,2 GB. Soporta 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh) con licencia Apache 2.0.

Es relevante porque permite desplegar transcripción multilingüe de alta calidad en hardware modesto sin depender de servicios en la nube: el autor reporta un WER del 2,46 % en el subconjunto FLEURS (160 clips) con la variante 2B Q4_K y tiempos medianos de petición de ~496 ms en un Apple M4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador tipo transformer con proyector de audio (speech-to-text); detalles internos no disponibles |
| Parametros totales | 151.024.640 (pesos completos del modelo base segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K y Q8_0, en formato GGUF |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp / llama-server) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0 en la información proporcionada, salvo que se trata de un modelo de reconocimiento automático del habla con pipeline `automatic-speech-recognition` y que la variante GGUF empaqueta un decodificador y un proyector de audio. El repositorio cuantizado incluye tres configuraciones distintas: 2B Q4_K (1.213.466.336 bytes de decodificador y proyector), 2B Q8_0 (2.199.752.288 bytes) y Nano Q8_0 (437.836.384 bytes).

Tampoco se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La cuantización se realizó para su uso con `llama-server` (versiones b13368 y b13494 citadas en las evaluaciones) y está orientada a inferencia local, incluida Apple Silicon.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) multilingüe en 14 idiomas, con soporte de entrada de audio en WAV y MP3.
- Transcripción de clips cortos y de grabaciones más largas divididas en segmentos (evaluado en llamadas de earnings de 341 clips).
- Compatibilidad con `llama-server` de llama.cpp mediante una API de servidor local (endpoints compatibles).
- Integración verificada con clientes de escritorio: el autor reporta pruebas con el cliente web Whispering 7.11.0 y con whisper.el en Emacs 31.1.
- Ejecución en Apple Silicon (evaluaciones realizadas en Apple M4) y, por extensión, en otros entornos donde corra llama.cpp.
- Capacidad conversacional marcada en los tags del Hub (`conversational`).
- No se documentan capacidades de visión, tool calling ni modo de razonamiento.

## Casos de uso

- Subtitulado y transcripción local en escritorio: con las variantes Q4_K y Q8_0 en GGUF y `llama-server`, se puede transcribir audio directamente en un Mac Apple Silicon sin subir datos a servicios externos, manteniendo latencias medianas en torno a 200-500 ms por petición (medidas en Apple M4).
- Transcripción de reuniones y llamadas en varios idiomas: el soporte de 14 idiomas (incluido español) permite procesar llamadas de negocio o reuniones multilingües con un único modelo, como demuestra la evaluación sobre Earnings22 Cleaned AA con 341 clips.
- Integración en editores y herramientas de desarrollo: el autor ha validado whisper.el en Emacs 31.1 para insertar transcripciones en documentos, lo que habilita dictado por voz en entornos de programación o de redacción técnica.
- Procesamiento de audio en servidores con recursos limitados: la variante Nano Q8_0 (437 MB) permite desplegar transcripción en VPS o contenedores con poca memoria y buen rendimiento relativo (WER del 4,07 % en FLEURS frente al 2,46 % del 2B Q4_K).
- Preprocesado de corpus de audio para entrenamiento o análisis: al poder ejecutarse localmente y sobre lotes, sirve para generar transcripciones automáticas de conjuntos de grabaciones (por ejemplo, corpus de entrevistas o podcasts) antes de su etiquetado posterior.
- Aplicaciones de accesibilidad: dictado y transcripción en tiempo casi real (mediana de 195,86 ms con Nano Q8_0 en peticiones en caliente sobre M4) para herramientas de asistencia a personas con discapacidad auditiva o motriz.
- Transcripción de contenido en redes sociales y medios: entrada en MP3 validada (40/40 peticiones devolviendo texto en LibriSpeech test-clean) para procesar podcasts o vídeos sin necesidad de conversión previa a WAV.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en la model-index de la model card (no verificados):

| Dataset / prueba | Metrica | 2B Q4_K | 2B Q8_0 | Nano Q8_0 |
|---|---|---|---|---|
| FLEURS test (40 clips por idioma en en, es, pl, de; 160 clips, 3658 palabras) | WER (%) | 2,46 | 2,49 | 4,07 |
| FLEURS test | Ediciones de palabras | 90 | 91 | 149 |
| FLEURS test | Bytes de decodificador y proyector | 1.213.466.336 | 2.199.752.288 | 437.836.384 |
| HCRC Map Task (24 extractos, 12 dialogos en ingles; 1753 palabras) | WER (%) | 20,54 | 20,99 | 22,53 |
| HCRC Map Task | Ediciones de palabras | 360 | 368 | 395 |
| Earnings22 Cleaned AA (6 llamadas, 341 clips, 16305 palabras) | WER (%) | 5,88 | 5,92 | 6,55 / 6,70 (Nano Q4_K / Q8_0) |
| Earnings22 Cleaned AA | Coincidencias de nombres (de 99 menciones) | 46 | 46 | 41 |
| LibriSpeech test-clean (40 clips en ingles, 829 palabras; WAV) | Ediciones de palabras | - | 25 ediciones (WAV) | - |
| LibriSpeech test-clean (MP3) | Ediciones de palabras | - | 24 ediciones (MP3) | - |
| LibriSpeech test-clean, cliente web Whispering 7.11.0 | Peticiones con texto devuelto | - | 40/40 (WAV y MP3); 0/40 en modos "Recommended", "Preserve Audio" y "Smallest" | - |
| Latencia en servidor caliente (20 clips FLEURS, Apple M4, llama-server b13368) | Mediana de peticion (ms) | 496,52 | 482,09 | 195,86 |
| whisper.el en Emacs 31.1 (80 archivos LibriSpeech, 40 hablantes, Apple M4) | Inserciones utiles en Emacs | - | - | 80/80 (Nano Q4); mediana de tiempo archivo-a-insercion: 187,5 ms |

No se han publicado resultados comparativos frente a modelos externos en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,21 GB para el decodificador y proyector 2B Q4_K; ~2,20 GB para el 2B Q8_0; ~438 MB para Nano Q8_0 (cifras de bytes declaradas por el autor). Añadir el espacio de trabajo de audio y el contexto de `llama-server`.
- Cabe en GPU de consumo y en Apple Silicon: las evaluaciones del autor se realizaron en un Apple M4 con latencias medianas de 482-497 ms (2B) y 196 ms (Nano Q8_0) en peticiones en caliente. Las variantes Q8_0 y Q4_K son compatibles con GPUs consumer con 4-8 GB de VRAM.
- GPU recomendadas: no se especifican en la información; por tamaño, cualquier GPU con ≥4 GB de VRAM puede ejecutar el 2B Q4_K. Para el 2B Q8_0 se recomiendan ≥6 GB.
- Opciones de despliegue: `llama-server` de llama.cpp (versiones b13368 y b13494 usadas por el autor), clientes compatibles como Whispering 7.11.0 y whisper.el en Emacs. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y rendimiento estimados: mediana de ~496 ms por petición con 2B Q4_K, ~482 ms con 2B Q8_0 y ~196 ms con Nano Q8_0 en Apple M4 con servidor caliente; inserción mediana de 187,5 ms en whisper.el con Nano Q4.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables (mismo tamaño o misma tarea) en la información disponible. La única comparación interna disponible es entre las variantes cuantizadas del propio modelo:

| Variante | Bytes decodificador + proyector | WER FLEURS (%) | WER HCRC (%) | WER Earnings22 (%) | Mediana ms (M4) |
|---|---|---|---|---|---|
| 2B Q4_K | 1.213.466.336 | 2,46 | 20,54 | 5,88 | 496,52 |
| 2B Q8_0 | 2.199.752.288 | 2,49 | 20,99 | 5,92 | 482,09 |
| Nano Q8_0 | 437.836.384 | 4,07 | 22,53 | 6,70 | 195,86 |
| Nano Q4_K | No disponible | No disponible | No disponible | 6,55 | No disponible |

## Limitaciones y advertencias

- Los benchmarks declarados son resultados del autor del repositorio y están marcados como no verificados (`verified: false`); conviene reproducirlos en el propio entorno antes de tomar decisiones de producción.
- El rendimiento empeora notablemente en audio conversacional informal (WER del 20,54 % en HCRC Map Task, frente al 2,46 % en FLEURS), por lo que la precisión en diálogos solapados o con ruido es limitada.
- Las medidas de reconocimiento de nombres propios son bajas: solo 46 coincidencias de 99 menciones en Earnings22 con 2B Q4_K y 41 con Nano, lo que supone un riesgo en dominios con nombres de empresa o personas.
- En el cliente Whispering 7.11.0, las peticiones en modos "Recommended", "Preserve Audio" y "Smallest" no devolvieron texto (0/40), frente a 40/40 con WAV y MP3 directos; hay incompatibilidades de integración documentadas.
- La cuantización Q4_K introduce pérdidas mínimas en FLEURS (2,46 % frente al 2,49 % de Q8_0), pero la variante Nano eleva el WER al 4,07 %; el tamaño reducido tiene un coste de precisión medible.
- No hay información disponible sobre sesgos idiomáticos, riesgo de alucinación o limitaciones de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero las características internas del modelo base y las posibles condiciones adicionales del proyecto original no se detallan en la información proporcionada.
- No se documenta compatibilidad con vLLM, TGI ni Ollama, ni formato de archivo distinto de GGUF; el despliegue en producción queda condicionado a llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-llama.cpp-GGUF-Q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- llama.cpp (proyecto de inferencia): https://github.com/ggml-org/llama.cpp
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset Earnings22 Cleared AA: https://huggingface.co/datasets/ArtificialAnalysis/Earnings22-Cleaned-AA
