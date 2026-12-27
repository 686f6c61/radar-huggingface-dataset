# sakasegawa/ZONOS3-Small-GGUF

## Resumen
ZONOS3-Small-GGUF es la cuantización a formato GGUF del modelo Zyphra/ZONOS3-Small, un modelo multimodal de voz (reconocimiento automático del habla y síntesis de voz) desarrollado por Zyphra y empaquetado por el usuario sakasegawa para el runtime speech.cpp. El paquete publica dos ficheros independientes: uno de ASR (transcripción) y otro de TTS (síntesis a 44,1 kHz), ambos con backbone MoE cuantizado a Q4_0 y redes de audio específicas de su tarea. La arquitectura es de tipo Mixture-of-Experts con 61.486.770.336 parámetros totales según los metadatos del Hub, y cubre 128 idiomas. Su relevancia reside en que permite ejecutar localmente, incluso sobre CPU, un modelo de voz multilingüe de gran tamaño con licencia Apache 2.0, lo que facilita prototipos y despliegues sin dependencias de API propietarias. El formato es específico de speech.cpp, no de llama.cpp, LM Studio u Ollama. Los ficheros suman 78,16 GB en total (37,04 GB para ASR y 41,11 GB para TTS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con backbone cuantizado Q4_0 y redes de audio por tarea; formato GGUF/ggml específico de speech.cpp |
| Parametros totales | 61.486.770.336 (metadatos del Hub); parámetros activos no disponibles |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (única cuantización publicada en este repo: ficheros ASR-Q4_0 y TTS-Q4_0) |
| Idiomas soportados | 128 idiomas (tags de la model card: af, am, ar, ..., es, en, fr, de, zh, ja, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ggml) para speech.cpp 0.20.2 o superior; GPU Metal/Vulkan requiere speech.cpp 0.20.3+ |
| Tamano de ficheros | ASR-Q4_0: 37,04 GB; TTS-Q4_0: 41,11 GB; total 78,16 GB |
| Modelo base | Zyphra/ZONOS3-Small |
| Pipeline | text-to-speech (también soporta automatic-speech-recognition con el fichero ASR) |
| Descargas / likes | 292 descargas, 1 like |

## Arquitectura y entrenamiento
ZONOS3-Small es un modelo MoE con 61,49 mil millones de parámetros totales según los metadatos del Hub. La model card de este paquete no detalla la arquitectura interna más allá de que el backbone está cuantizado a Q4_0 y de que el modelo incluye redes de audio específicas para ASR y TTS. El pipeline puede ejecutar tanto la tarea de reconocimiento (transcribir voz) como la de síntesis (generar habla a 44,1 kHz). El soporte de ejecución se realiza exclusivamente a través de speech.cpp (versión 0.20.2 o superior), herramienta que integra el backbone GGUF junto con el codificador de voz y el decodificador de audio; el propio paquete avisa de que el layout no es compatible con otros lectores GGUF como llama.cpp, LM Studio u Ollama.

En cuanto a validación técnica, la model card indica que el tokenizador y los 4.440 códigos muestreados coinciden con la implementación oficial con las mismas semillas aleatorias. La decodificación de 11 tramas con el decodificador de audio en float32 alcanzó una SNR de 108,9 dB en CPU y 61,2 dB en Metal. No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre el uso de RLHF o DPO en el material proporcionado.

## Capacidades
- Reconocimiento automático del habla (ASR): transcripción en uno o varios pasos mediante el fichero `ZONOS3-Small-ASR-Q4_0.gguf`, con soporte de `--chunk-size-ms` (por ejemplo 2000 ms) para procesar audio por fragmentos.
- Síntesis de voz (TTS): generación de audio a 44,1 kHz mediante el fichero `ZONOS3-Small-TTS-Q4_0.gguf`.
- Clonación de voz opcional: se puede usar `--voice none` para voz sin referencia, o cargar un WAVE de 1 a 240 segundos aportado por el usuario; un archivo de voz guardado puede contener hasta 16 hablantes y 240 segundos en total.
- Control por instrucciones: parámetro `--instructions` para ajustar características de la voz (por ejemplo "A soft, low voice.").
- Multilingüismo amplio: 128 idiomas declarados en los tags y en la model card, incluyendo castellano, euskera, catalán, gallego, inglés, francés, alemán, japonés, chino, árabe, hindi y un largo etcétera.
- Ejecución heterogénea CPU/GPU: en modo `--device gpu` se puede delegar porciones de expertos a CPU (`--experts-on-cpu=false` exige todos los expertos en GPU); el soporte GPU con Metal o Vulkan requiere speech.cpp 0.20.3 o superior.
- Servidor HTTP: speech.cpp incluye servidor con API HTTP (documentación en el repositorio).
- No disponible: soporte de tool calling, agentes, visión o audio bidireccional no se describe en la información proporcionada.

## Casos de uso
- Transplantación de voz accesible: usando el fichero ASR-Q4_0 en CPU, se puede transcribir audio de pacientes o usuarios con restricciones de viabilidad en dispositivos donde no hay GPU, con la limitación de posprocesado por chunks de 2 s era reconocer la naturaleza tapping por fragmentos.
- Narración y doblaje multilingüe: con el fichero TTS-Q4_0 y un archivo de voz dado por el usuario (WAVE de hasta 240 s), se generan locuciones a 44,1 kHz en cualquiera de los 128 idiomas soportados, útil para versionado de contenidos en múltiples mercados.
- Generación de audiolibros y notas de prensa: el parámetro `--instructions` permite fijar el tono de la voz (por ejemplo, voz suave y grave) para largos bloques de texto, generando cada petición hasta unos 17 segundos de habla que se pueden encadenar.
- Asistentes locales con privacidad total: integración mediante el servidor HTTP de speech.cpp para transcripción y respuesta hablada en entornos sin conexión o con datos regulados, aprovechando la licencia Apache 2.0.
- Automatización de transcripciones en producción: el modo ASR por fragmentos de 2 s facilita pipelines de transcripción en tiempo casi real sobre audio largo, con capacidad de repetir peticiones aprovechando la caché de pesos.
- Prototipado de interfaces de voz para idiomas de bajos recursos: la cobertura de 128 idiomas permite generar voces de prueba o transcribir grabaciones de idiomas no europeos sin entrenar un modelo nuevo desde cero.
- Evaluaciones de calidad de audio y ajuste de voces: la comparación de opciones `--voice none` frente a voces grabadas permite medir deriva o fidelidad de la voz en entornos de investigación.

## Benchmarks y rendimiento
| Prueba | Resultado | Notas |
|---|---|---|
| JSUT BASIC5000_0001–0010 (japonés, un hablante) | 3,61% CER (7 ediciones de carácter en 194 de referencia) | Reconocedor Q4_0, una pasada por grabación en CPU, normalización de speech-bench, sin puntuación |
| Comparación de códigos muestreados | Coincidencia con la implementación oficial (4.440 códigos) | Tokenizador incluido |
| Decodificación de audio (11 tramas, float32) | SNR 108,9 dB en CPU / 61,2 dB en Metal | Por etapa |
| Reconocimiento JSUT BASIC5000_0001 (primera petición) | 47,814 s para 3,19 s de audio → RTFx 0,067 | Apple M5, 32 GiB, 4 hilos, pesos en SSD externo |
| Reconocimiento JSUT BASIC5000_0001 (repetición inmediata) | 1,905 s → RTFx 1,675 | Mismo equipo, con caché de pesos |
| Síntesis de previsión meteorológica japonesa (voz guardada) | 100,478 s para 4,40 s de audio → RTFx 0,044 | Primer audio tras 78,767 s |
| Reconocimiento con Metal y 4 hilos | 36,098 s primera petición / 33,507 s repetición | 11 de 47 capas de expertos en GPU |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, pues el modelo está orientado a tareas de voz.

## Requisitos de hardware
- VRAM/RAM según fichero: el fichero ASR-Q4_0 ocupa 37,04 GB y el TTS-Q4_0 41,11 GB; con ambos se requieren 78,16 GB de almacenamiento.
- Inexistencia de GPU en inferencia básica: el modelo puede ejecutarse íntegramente en CPU; en modo GPU, los expertos de capas que no caben se calculan en CPU, o se puede forzar `--experts-on-cpu=false` para exigir que todos los expertos residan en GPU.
- GPU probadas en la documentación: Apple M5 con 32 GiB de memoria unificada (Metal), cuatro hilos de CPU; NVIDIA A40 de 48 GB con Vulkan (se menciona en el texto pero la descripción completa queda cortada en la model card proporcionada).
- Aceleración GPU: Metal o Vulkan requieren speech.cpp 0.20.3 o superior; el reconocimiento en Metal mantuvo 11 de 47 capas de expertos en GPU con 32 GiB unificados.
- Consumo y latencia observados (Apple M5, 32 GiB, 4 hilos, SSD externo): RTFx de 0,067 en la primera petición de reconocimiento y 1,675 en repetición; 0,044 en síntesis; latencia de primer audio de 78,767 s en una síntesis de 4,40 s.
- No cabe en GPU de consumo habituales (por ejemplo, 24 GB o menos) por el tamaño del fichero Q4_0; no se documentan ejecuciones en RTX 4090.
- Opciones de despliegue: speech.cpp (CLI y servidor HTTP) en versiones 0.20.2 o superiores; vLLM, llama.cpp, Ollama, LM Studio y TGI no son compatibles con este layout GGUF según la model card.
- Rendimiento dependiente de memoria y disco: la primera petición es más lenta que el tiempo real; las repeticiones reutilizan pesos en caché. Con la RAM unificada limitada, la CPU puede ser más rápida que la GPU, especialment en entradas repetidas.

## Comparativa con modelos similares
No se ha encontrado información sobre modelos comparables en el material proporcionado; los metadatos solo identifican al modelo base Zyphra/ZONOS3-Small como referencia directa, sin datos comparativos de terceros. Se puede considerar la siguiente comparación mínima con el modelo original:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZONOS3-Small-GGUF (Q4_0, este repo) | 61,49 B totales | No disponible | CER 3,61% en JSUT; RTFx 0,067–1,675 en M5 | Apache 2.0 | GGUF solo para speech.cpp |
| Zyphra/ZONOS3-Small (original) | No disponible | No disponible | Se menciona cuantización Q8 en la comparación de síntesis | Apache 2.0 | Modelo original |
| Otros modelos de voz | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Compatibilidad de formato: el layout GGUF es específico de speech.cpp 0.20.2+; no funciona en llama.cpp, LM Studio, Ollama ni otros lectores GGUF.
- Licencia Apache 2.0: permite uso comercial, con las obligaciones habituales de la licencia; la clonación de voz exige disponer de permisos sobre la grabación de referencia (la model card lo recalca explícitamente).
- Riesgo de artefactos en síntesis: en una prueba con la respuesta "はい。" y semilla 7, tanto la implementación cuantizada Q4_0 como la oficial Q8 continuaron hablando tras la frase, aunque leyeron correctamente una previsión meteorológica japonesa; conviene validar salidas para textos cortos.
- Duración de cada petición TTS: limitada a unos 17 segundos de habla por petición; textos largos deben trocearse.
- Ventana de voz: las grabaciones de referencia deben estar entre 1 y 240 segundos; cada voz guardada admite hasta 16 hablantes y 240 segundos en total.
- Dependencia de codificador: un archivo de voz solo es válido para modelos que usen el mismo codificador de voz.
- Rendimiento no en tiempo real: en CPU (M5, 32 GiB, SSD externo) la primera petición queda muy por debajo de tiempo real (RTFx 0,067 en ASR; 0,044 en TTS); no se garantiza latencia interactiva sin caché.
- Evaluación limitada: la precisión solo se documenta en 10 grabaciones japonesas del corpus JSUT con un hablante; no hay cifras para el resto de los 128 idiomas.
- Sesgos: no se documenta análisis de sesgos lingüísticos, acento o género en la información disponible.
- Requisito de GPU opcional: Metal/Vulkan exige speech.cpp 0.20.3+; versiones anteriores solo permiten CPU.
- Alucinaciones en ASR: no se describen tasas de inserción o borrado fuera del corpus JSUT; en conversaciones con ruido conviene validar transcripciones.

## Enlaces
- Repositorio Hugging Face del paquete: https://huggingface.co/sakasegawa/ZONOS3-Small-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Small
- Proyecto speech.cpp: https://github.com/nyosegawa/speech.cpp
- Guía de instalación de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Documentación del modelo ZONOS3-Small en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/zonos3-small.md
- Documentación de la CLI: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentación del servidor HTTP: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
