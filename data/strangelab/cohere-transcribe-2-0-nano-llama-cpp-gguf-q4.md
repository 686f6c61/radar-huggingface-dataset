# strangelab/Cohere-Transcribe-2.0-Nano-llama.cpp-GGUF-Q4

## Resumen

Cohere-Transcribe-2.0-Nano-llama.cpp-GGUF-Q4 es una cuantización en formato GGUF del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 Nano, publicado por el usuario strangelab y pensada para su uso con llama-server de llama.cpp. El modelo base, CohereLabs/cohere-transcribe-2.0-nano, está desarrollado por Cohere Labs y resuelve la transcripción de voz a texto en local, sin depender de APIs externas, con un peso total de descarga de aproximadamente 259 MB (decodificador Q4_K_M y codificador de audio Q4_K).

La relevancia de esta versión radica en su reducido tamaño: permite ejecutar transcripción multilingüe (14 idiomas) en portátiles con Apple Silicon y en equipos de consumo, con una latencia mediana de 215 ms por petición en un Apple M4. El repositorio incluye dos ficheros GGUF (decodificador y proyector multimodal) que deben cargarse conjuntamente, y está orientado a instalaciones offline donde el espacio en disco es un factor crítico.

La ficha se centra en la variante Q4_K, que sacrifica una fracción mínima de precisión (4,26 % de WER frente a 4,06 % de la variante Q8_0 en FLEURS) a cambio de ahorrar 179 MB respecto al par oficial Q4_K_M + Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de transcripción de voz a texto con decodificador y codificador de audio (proyector multimodal), empaquetado para llama.cpp |
| Parametros totales | 83.901.440 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (valor recomendado en el comando de ejemplo de llama-server) |
| Tipos de cuantizacion | Q4_K (decodificador Q4_K_M y proyector Q4_K) y Q8_0 como referencia en las pruebas del autor |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: decodificador y mmproj) |

## Arquitectura y entrenamiento

El modelo base CohereLabs/cohere-transcribe-2.0-nano es un sistema de reconocimiento automático del habla que combina un codificador de audio con un decodificador de texto, ambos empaquetados en esta versión como dos ficheros GGUF independientes: el decodificador (cuantizado Q4_K_M) y el proyector multimodal (mmproj, cuantizado Q4_K). El tamaño conjunto de ambos ficheros es de 258.938.592 bytes (aproximadamente 259 MB en MB decimales), frente a los 437.836.384 bytes del par Q8_0.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la model card proporcionada. El autor indica que esta cuantización mantiene el decodificador Q4_K_M oficial de ggml-org y convierte el proyector de audio desde BF16. Las pruebas se realizaron con llama.cpp b13368 y llama-server, con un único slot y el idioma especificado por petición para grabaciones cortas.

## Capacidades

- Transcripción de voz a texto (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Funcionamiento offline local mediante llama-server, sin llamadas a servicios externos.
- Endpoint compatible con la API de transcripciones de OpenAI (`/v1/audio/transcriptions`) con parámetros `language`, `response_format` y `temperature`.
- Procesamiento de grabaciones cortas con idioma conocido declarado en la petición.
- Salida en formato JSON (y presumiblemente otros formatos soportados por llama-server, no detallados en la información proporcionada).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción local de notas de voz en portátil: con 259 MB de descarga y 215 ms de latencia mediana en Apple M4, el modelo permite transcribir grabaciones cortas en el propio equipo sin conexión, útil para periodistas o estudiantes que trabajan con material sensible.
- Subtitulado de clips cortos en múltiples idiomas: el soporte de 14 idiomas y la API compatible con OpenAI permiten integrar el modelo en un pipeline que recibe un WAV y devuelve JSON con el texto, declarando el idioma por petición.
- Automatización de formularios por voz en aplicaciones de escritorio: al ejecutarse con llama-server en localhost, puede actuar como microservicio interno que recibe audio desde una app nativa y devuelve la transcripción sin salir de la máquina.
- Prototipado de asistentes conversacionales en investigación: el endpoint `/v1/audio/transcriptions` facilita sustituir APIs comerciales por una alternativa local en fases de desarrollo con presupuesto limitado.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de WER para Q4_K y Q8_0 sobre FLEURS y HCRC Map Task, lo que permite reproducir el compromiso tamaño/precisión antes de adoptar una variante en producción.
- Transcripción en entornos con restricciones de disco o ancho de banda: en imágenes de contenedor o dispositivos embebidos donde 438 MB resultan excesivos, la variante Q4_K reduce la huella a 259 MB con una penalización de 0,20 puntos porcentuales de WER en lectura.
- Procesamiento por lotes de grabaciones cortas en servidores modestos: con un solo slot y contexto de 2048 tokens, el modelo puede atender colas secuenciales de clips de pocos segundos con latencias de unos 200 ms por petición.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre llama-server b13368:

| Conjunto | Metrica | Q4_K | Q8_0 |
|---|---|---|---|
| FLEURS test (en, es, pl, de; 60 clips/idioma; 240 clips; 5.613 palabras) | Ediciones de palabra | 239 | 228 |
| FLEURS test | WER (%) | 4,26 | 4,06 |
| FLEURS test | Tiempo mediano en caliente, Apple M4 (ms) | 215,21 | 211,22 |
| FLEURS test | Bytes decodificador + proyector | 258.938.592 | 437.836.384 |
| HCRC Map Task (24 extractos mono de 12 diálogos en inglés; 1.753 palabras) | Ediciones de palabra | 397 | 395 |
| HCRC Map Task | WER (%) | 22,65 | 22,53 |

Desglose por idioma en FLEURS (ediciones de palabra Q4_K / Q8_0):

| Idioma | Palabras | Q4_K | Q8_0 |
|---|---:|---:|---:|
| Inglés | 1.369 | 58 | 56 |
| Español | 1.635 | 46 | 46 |
| Polaco | 1.238 | 67 | 60 |
| Alemán | 1.371 | 68 | 66 |

El autor señala que, sobre 240 grabaciones, la variante Q4_K mejoró 5 transcripciones y empeoró 15 en ediciones de palabra; 220 quedaron iguales. Siete de las 11 ediciones extra se concentraron en polaco. La diferencia de WER fue de +0,20 puntos porcentuales en lectura y +0,11 en diálogo, con intervalos bootstrap del 95 % de −0,02 a +0,43 y de −0,40 a +0,62 puntos respectivamente.

## Requisitos de hardware

- VRAM/almacenamiento: aproximadamente 259 MB para el par Q4_K (decodificador + proyector); 438 MB para el par Q8_0.
- GPU recomendadas: no se especifican; el autor probó en Apple M4 (Apple Silicon). Por tamaño, cabe en cualquier GPU de consumo con más de 1 GB de memoria libre.
- GPU de consumo: sí, cabe en RTX 3060, RTX 4060, RTX 4090 y cualquier iGPU con suficiente memoria compartida; también en Apple Silicon (M1 en adelante).
- Opciones de despliegue: llama-server (llama.cpp b13368 o build compatible), con soporte de `-hf` para descarga directa o carga offline con `--offline -m ... --mmproj ...`. No se documentan otras opciones (vLLM, TGI, Ollama) en la información proporcionada.
- Latencia y throughput: 215,21 ms de mediana en caliente por petición en Apple M4 con Q4_K (240 lecturas tras un warmup); 211,22 ms con Q8_0. El autor indica que no observó ganancia de velocidad con Q4_K frente a Q8_0.
- Configuración recomendada: `-np 1` (un slot), `-c 2048` (contexto), `-t 5` (hilos) y `--no-ui`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS (en/es/pl/de) | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-Nano Q4_K (este repo) | 83,9 M | 2048 | 4,26 % | Apache-2.0 | GGUF (259 MB) |
| Cohere-Transcribe-2.0-Nano Q8_0 (par oficial ggml-org) | 83,9 M | 2048 | 4,06 % | Apache-2.0 | GGUF (438 MB) |
| Cohere-Transcribe-2.0 (2B) | no disponible | no disponible | no disponible | no disponible | GGUF (repo hermano de strangelab) |

No se dispone de datos comparativos con otros modelos ASR (Whisper, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks del autor no están verificados (`verified: false` en el model-index) y cubren solo clips cortos con idioma conocido; no se evaluaron streaming, ficheros largos, timestamps ni los 10 idiomas restantes.
- En diálogo conversacional con solapamiento de hablantes (HCRC Map Task) el WER sube al 22,65 %, por lo que las transcripciones deben revisarse antes de usarse en producción.
- La variante Q4_K empeora ligeramente la precisión frente a Q8_0 (+0,20 puntos en lectura, +0,11 en diálogo), con mayor impacto en polaco.
- El autor no observó mejora de velocidad con Q4_K en Apple M4; la ventaja es únicamente de tamaño en disco.
- Se requiere declarar el idioma en cada petición para grabaciones cortas; el comportamiento sin `language` no está documentado.
- El modelo necesita dos ficheros GGUF del mismo paquete Nano; mezclar con el modelo 2B (que usa otro codificador) no es compatible.
- Aplicaciones que esperan un único fichero audio.cpp necesitan su propio formato.
- No se documentan sesgos, riesgos de alucinación específicos ni restricciones adicionales de la licencia Apache-2.0 más allá de las estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-Nano-llama.cpp-GGUF-Q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Par oficial Q4_K_M + Q8_0 (ggml-org): https://huggingface.co/ggml-org/cohere-transcribe-2.0-nano-GGUF/tree/5f9f904d20e6f5184dbf8458400d4782dc272b58
- Repo hermano 2B: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-llama.cpp-GGUF-Q4
- Release llama.cpp b13368: https://github.com/ggml-org/llama.cpp/releases/tag/b13368
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs/tree/70bb2e84b976b7e960aa89f1c648e09c59f894dd
- HCRC Map Task: https://groups.inf.ed.ac.uk/maptask/
- Fichero de benchmarks del autor: ./benchmark.json (relativo al repositorio)
- Audio de ejemplo (jfk.wav): https://raw.githubusercontent.com/ggml-org/whisper.cpp/927cfce34f31707e17f2bff35c349632fb9e2c3a/samples/jfk.wav
