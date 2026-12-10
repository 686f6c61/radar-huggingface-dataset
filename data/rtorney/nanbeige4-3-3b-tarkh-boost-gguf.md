# RTorney/Nanbeige4.3-3B-Tarkh-Boost-GGUF

## Resumen

Nanbeige4.3-3B-Tarkh-Boost-GGUF es una cuantización optimizada para dispositivos móviles y edge del modelo base Nanbeige/Nanbeige4.3-3B, publicada por el desarrollador independiente RTorney bajo el paraguas del proyecto Tarkh. El modelo base emplea una arquitectura de transformer con capas repetidas (looped transformer) de 44 capas y 4.169.800.704 parámetros totales, y esta versión GGUF lo redistribuye en un formato denso `Q4_0` con anclas `Q6_K` en las capas de bucle y la cabeza de salida, sin poda (0% pruned), ocupando 2,46 GiB.

La propuesta del autor es ofrecer un modelo de 3B que quepa y funcione con velocidad usable en hardware de consumo y de placa única: teléfonos Android de gama alta (Samsung Galaxy S24 Ultra) y Raspberry Pi 5, con inferencia 100% offline en CPU. El paquete incluye un drafter de difusión por bloques DFlash2 preempaquetado (`TileQ4_0_4r`) para decodificación especulativa, y está pensado para cargarse con el motor propietario `quanta_core` del proyecto Tarkh.

Es relevante ahora porque demuestra un pipeline de cuantización con verificación de paridad `0-ULP` (22/22 con diferencia absoluta máxima 0.000000) y mejoras medidas en benchmarks sobre los pesos cuantizados reales, además de un salto notable en tool-calling estricto (de 45% a 100% en el conjunto Tool-Call-20) respecto al base en BF16. La licencia Apache 2.0 y el soporte multilingüe en inglés, francés y chino lo hacen utilizable comercialmente, aunque el ecosistema de ejecución está atado a las herramientas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas repetidas (looped transformer), 44 capas |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | 4096 tokens (valor de `-c` en el ejemplo de arranque del autor) |
| Tipos de cuantizacion | `Q4_0` denso con anclas `Q6_K` en capas de bucle y cabeza; drafter DFlash2 `TileQ4_0_4r`; comparado con `Q4_K_M` |
| Idiomas soportados | en, fr, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (más un paquete `.pack` propietario para el drafter DFlash2) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer de 44 capas con mecanismo de capas repetidas (looped transformer), una variante en la que un subconjunto de capas se reutiliza varias veces para aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. Esta versión Tarkh-Boost mantiene la arquitectura intacta (0% pruned) y aplica una cuantización selectiva: pesos densos en `Q4_0` y anclas de mayor precisión `Q6_K` en las capas que se repiten y en la cabeza de salida, con el objetivo de preservar la calidad en los puntos más sensibles del grafo.

El autor indica que los pesos fueron sometidos a un proceso de "STaR-RFT boost" (self-taught reasoning con fine-tuning por refuerzo) antes de la cuantización, y que la cuantización usa una Hessian Loop-Aware GSQ. No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable es el drafter de difusión por bloques DFlash2, que actúa como modelo especulativo con tamaño de bloque B=8 y `spec-k` adaptativo entre 5 y 7, permitiendo decodificación especulativa con carga en 0,01 s en Raspberry Pi 5 y 0,02 s en S24 Ultra.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento matemático de nivel escolar y de competición (evaluado en GSM8K-100 y MATH-500-60).
- Generación de código Python (evaluado en HumanEval-164 y MBPP-100).
- Tool calling / function calling con esquema JSON estricto (100% en Tool-Call-20 según el autor).
- Capacidades multilingües en inglés, francés y chino.
- Inferencia 100% offline en CPU, orientada a edge (Android, Raspberry Pi 5, Linux).
- Decodificación especulativa mediante drafter DFlash2 preempaquetado.
- No se menciona soporte de visión, audio ni modo thinking explícito en la información disponible (la evaluación se hizo en modo no-think).

## Casos de uso

- Asistente conversacional offline en Android: el modelo se carga con la app Tarkh v1.3.0 y el motor `quanta_core`, permitiendo conversaciones multi-turno sin conexión en un Galaxy S24 Ultra a unas 19 tok/s en cargas JSON y 12 tok/s en prosa difícil, adecuado para asistentes personales en movilidad.
- Automatización de tool calling en agentes edge: con un 100% de acierto en JSON estricto según el autor, sirve para pipelines de agentes que necesitan emitir llamadas a funciones con esquema fijo en dispositivos sin red, como domótica local o asistentes de voz embebidos.
- Generación de código en entornos con recursos limitados: HumanEval-164 al 81,1% y MBPP-100 al 72,0% sobre los pesos cuantizados reales lo hacen viable para autocompletado o generación de scripts en estaciones de trabajo sin GPU, integrable en editores o scripts de CLI.
- Procesamiento de lenguaje natural en Raspberry Pi 5: a 6,61 tok/s en código y 13,68 t/s de prefill, permite desplegar un asistente local en proyectos de robótica o IoT que requieran privacidad total y funcionamiento sin internet.
- Resolución de problemas matemáticos educativos: GSM8K-100 al 94,0% sobre el GGUF cuantizado lo hace adecuado para tutores automáticos de matemáticas de nivel escolar en aplicaciones móviles.
- Servidor local de inferencia para pruebas y demos: el binario `quanta_core --server` expone un endpoint compatible con la API de OpenAI en localhost, útil para prototipar aplicaciones que luego se migrarán a infraestructura mayor.
- Traducción y generación multilingüe limitada entre inglés, francés y chino en contextos de bajo recurso computacional.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre los bytes GGUF reales del repositorio, en modo no-think y greedy:

| Benchmark | Base BF16 | Tarkh-Boost Mobile-GSQ-Q4_0 | Delta |
|---|---:|---:|---:|
| GSM8K-100 | 91,0% | 94,0% | +3,0 pts |
| MATH-500-60 | 61,7% | 55,0% | -6,7 pts |
| HumanEval-164 | 83,5% | 81,1% | -2,4 pts |
| MBPP-100 | 72,0% | 72,0% | 0,0 pts |
| Tool-Call-20 | 45,0% | 100,0% | +55,0 pts |
| Macro media 5 benchmarks | 70,64% | 80,42% | +9,78 pts |

Rendimiento en dispositivo (medido por el autor con `quanta_core v4.1`, paridad `0-ULP` 22/22):

| Carga | S24 Ultra (Q4_K_M stock) | S24 Ultra (Tarkh-Boost) | Raspberry Pi 5 (Q4_K_M stock) | Raspberry Pi 5 (Tarkh-Boost) |
|---|---:|---:|---:|---:|
| JSON (EMA k=7) | 15,39 tok/s | 19,88 pico / 19,53 warm | 5,83 tok/s | 6,47 tok/s |
| Código (EMA k=5) | 14,49 warm | 19,26 tok/s | 5,26 tok/s | 6,61 tok/s |
| Prosa difícil (EMA k=7) | 8,14 warm | 12,14 tok/s | 3,79 tok/s | 4,45 tok/s |
| Prefill | 23,91 t/s | 37,58 t/s | 9,2 t/s | 13,68 t/s |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,46 GiB de pesos más overhead de contexto KV (`--kv-k8v4`, `-c 4096`); en la práctica requiere un dispositivo con al menos 3-4 GB de memoria libre.
- GPU: no se documenta uso de GPU en la información proporcionada; el motor `quanta_core` está orientado a CPU ARM (ARMv9 con `i8mm` en Snapdragon 8 Gen 3, ARMv8.2 con `DOTPROD` en Cortex-A76).
- Cabe en hardware de consumo: sí, en Samsung Galaxy S24 Ultra (6 hilos) y Raspberry Pi 5 (4 hilos). No se documenta soporte para RTX 4090, A100 o H100.
- Opciones de despliegue: motor propietario `quanta_core` (CLI y servidor compatible con endpoints OpenAI) y app Android Tarkh v1.3.0. No se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 19,88 tok/s pico en S24 Ultra (JSON) y 6,61 tok/s en Raspberry Pi 5 (código); prefill de 37,58 t/s y 13,68 t/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Tarkh-Boost (este) | 4,17B | 4096 | 100% en Tool-Call-20 (autor) | Apache 2.0 | GGUF en HF, motor Tarkh |
| Nanbeige4.3-3B base (BF16) | 4,17B | no disponible | 45% en Tool-Call-20 (autor) | Apache 2.0 (según base) | safetensors en HF |
| Cuantización `Q4_K_M` del mismo base | 4,17B | no disponible | no disponible | Apache 2.0 | GGUF estándar |

No se dispone en la información proporcionada de datos de benchmarks de terceros (Qwen, Llama, Phi del mismo tamaño) medidos sobre este mismo conjunto, por lo que la comparativa se limita al modelo base y a la cuantización estándar del mismo.

## Limitaciones y advertencias

- El ecosistema de ejecución está atado al motor propietario `quanta_core` y al drafter DFlash2 en formato `.pack`; no se documenta compatibilidad con llama.cpp, Ollama u otros runners GGUF estándar, lo que limita la portabilidad.
- La evaluación se realizó en modo no-think y greedy; el comportamiento con sampling, modo thinking o contextos más largos no está documentado.
- El modelo base solo soporta inglés, francés y chino; no se declara soporte de español.
- Riesgo de alucinación inherente a un modelo de 3B, especialmente en matemáticas de competición (MATH-500-60 baja 6,7 puntos respecto al base) y en dominios fuera de los evaluados.
- Los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente; el conjunto Tool-Call-20 tiene solo 20 ejemplos, por lo que el 100% tiene alta varianza.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Nanbeige4.3-3B y de los pesos derivados antes de producción.
- No se detallan sesgos conocidos ni composición del dataset de entrenamiento en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/Nanbeige4.3-3B-Tarkh-Boost-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GitHub del proyecto Tarkh: https://github.com/RubenTorney/tarkh
- Releases (APK Tarkh v1.3.0): https://github.com/RubenTorney/tarkh/releases
- Documentación Raspberry Pi: https://github.com/RubenTorney/tarkh/blob/main/docs/RASPBERRY-PI.md
- Sitio del autor: https://rubentorney.com
- Modelo hermano Qwen4-35B-A3B-Tarkh-Mobile-GGUF: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF
- Modelo hermano Tarkh-Agent-Mobile-GGUF: https://huggingface.co/RTorney/Tarkh-Agent-Mobile-GGUF
- Modelo hermano MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF
- Modelo hermano Inkling-2-Mini-Tarkh-Mobile: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile
