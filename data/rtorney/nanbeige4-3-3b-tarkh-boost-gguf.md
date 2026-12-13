# RTorney/Nanbeige4.3-3B-Tarkh-Boost-GGUF

## Resumen

Nanbeige4.3-3B-Tarkh-Boost-GGUF es una cuantizacion optimizada para edge y movil del modelo base Nanbeige/Nanbeige4.3-3B, publicada por el desarrollador Ruben Torney (usuario RTorney) bajo el paraguas del proyecto Tarkh. El modelo base es un transformer con arquitectura de bucle ("looped transformer") de 44 capas y aproximadamente 4.170 millones de parametros totales, desarrollado originalmente por Nanbeige. Esta version concreta aplica una cuantizacion GSQ-Q4_0 combinada con un drafter de difusion por bloques (DFlash2) y un ajuste STaR-RFT para mejorar el rendimiento en tareas de tool calling y matematicas de primaria.

El problema que resuelve es la ejecucion de un LLM de casi 4B parametros de forma totalmente offline en hardware de consumo muy limitado: telefonos Android de gama alta y una Raspberry Pi 5. El autor reporta 19,9 tok/s en un Galaxy S24 Ultra y 6,61 tok/s en una Raspberry Pi 5, con el modelo completo ocupando 2,46 GiB en disco. La relevancia actual esta en la creciente demanda de asistentes locales con capacidad de tool calling fiable, sin dependencia de la nube.

La propuesta de valor principal es el salto medido en tool calling estricto (de 45% a 100% en el benchmark Tool-Call-20 del autor) manteniendo el resto de capacidades, con una licencia Apache 2.0 que permite uso comercial sin restricciones. El modelo soporta ingles, frances y chino, y se distribuye exclusivamente en formato GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle ("looped transformer"), 44 capas |
| Parametros totales | 4.169.800.704 (aprox. 4,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion de ejemplo del autor con `-c 4096`) |
| Tipos de cuantizacion | GSQ-Q4_0 (pesos densos) + Q6_K (anclas de bucle y cabeza); tambien existe Q4_K_M como referencia de comparacion |
| Idiomas soportados | Ingles (en), frances (fr), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mas un fichero `.pack` de drafter DFlash2) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con capas en bucle, en la que un bloque de capas se reutiliza iterativamente (44 capas en total segun la model card) en lugar de apilar capas independientes. Esta variante Tarkh-Boost anade un ajuste STaR-RFT (Self-Taught Reasoner con rejection fine-tuning) orientado especificamente a mejorar el tool calling y el razonamiento matematico basico. La cuantizacion se realiza con un esquema propietario denominado "Loop-Aware Hessian GSQ-Q4_0", que preserva las anclas de bucle y la cabeza de salida en Q6_K para mantener la paridad numerica.

La innovacion tecnica mas destacable es el uso de un drafter de difusion por bloques DFlash2 (`TileQ4_0_4r`, `B=8`) empaquetado aparte (469 MiB) que actua como modelo especulativo para decodificacion especulativa adaptativa (EMA, con `spec-k` entre 5 y 7). El autor reporta paridad exacta de 0 ULP (22/22 comparaciones con `max_abs_diff = 0.000000`) frente a la inferencia por lotes, lo que indica que la decodificacion especulativa no introduce desviaciones numericas. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional en ingles, frances y chino.
- Razonamiento matematico de nivel escolar (GSM8K) y matematicas de competicion (MATH).
- Generacion de codigo en Python (HumanEval, MBPP).
- Tool calling / function calling con salida JSON estricta: el autor reporta 100% de exito en su benchmark Tool-Call-20.
- Razonamiento multi-paso orientado a agentes (mejorado via STaR-RFT).
- Decodificacion especulativa mediante drafter DFlash2 para acelerar la inferencia en CPU.
- Ejecucion 100% offline en dispositivos moviles y Raspberry Pi 5.
- No se menciona soporte de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Asistente de tool calling en movil: integrado en la app Tarkh o via `quanta_core`, el modelo puede emitir llamadas a funciones con esquema JSON estricto de forma fiable (100% en el benchmark del autor), lo que lo hace adecuado para asistentes que invocan APIs locales (calendario, clima, domotica) sin conexion.
- Automatizacion en Raspberry Pi 5: con 6,61 tok/s en generacion de codigo y 13,68 t/s de prefill, sirve para tareas de automatizacion domestica o industrial que requieran un LLM local de bajo consumo y sin GPU.
- Generacion de codigo en entornos sin red: util para editores o scripts en dispositivos aislados, con 81,1% en HumanEval-164 y 72% en MBPP-100 sobre los pesos cuantizados.
- Resolucion de problemas matematicos educativos: 94% en GSM8K-100 lo hace viable para tutores de matematicas de primaria offline en tablets o moviles.
- Agente conversacional multi-turno en edge: con contexto de 4096 tokens y soporte de tool calling, puede gestionar dialogos con memoria intermedia en asistentes de voz o chatbots embebidos.
- Prototipado de pipelines de agentes en hardware barato: permite validar flujos de razonamiento multi-paso y function calling antes de desplegar en modelos mayores, gracias a su licencia Apache 2.0 y su reducido footprint (2,46 GiB).
- Despliegue en flotas de dispositivos Android: la app Tarkh (APK de 19,7 MB) y el formato GGUF permiten distribuir el modelo a traves de un Models Hub y cargarlo con deteccion automatica del drafter.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre los pesos GGUF cuantizados reales, sin modo think y con decodificacion greedy:

| Benchmark | Base BF16 | Tarkh-Boost Mobile-GSQ-Q4_0 | Delta |
|---|---:|---:|---:|
| GSM8K-100 | 91,0% | 94,0% | +3,0 pts |
| MATH-500-60 | 61,7% | 55,0% | -6,7 pts |
| HumanEval-164 | 83,5% | 81,1% | -2,4 pts |
| MBPP-100 | 72,0% | 72,0% | 0,0 pts |
| Tool-Call-20 | 45,0% | 100,0% | +55,0 pts |
| Media macro (5 benchmarks) | 70,64% | 80,42% | +9,78 pts |

Rendimiento en dispositivo (medido por el autor):

| Plataforma | Carga | Stock Q4_K_M | Tarkh-Boost Q4_0 |
|---|---|---:|---:|
| Galaxy S24 Ultra | JSON (EMA k=7) | 15,39 tok/s | 19,88 tok/s pico / 19,53 tok/s |
| Galaxy S24 Ultra | Codigo (EMA k=5) | 14,49 tok/s | 19,26 tok/s |
| Galaxy S24 Ultra | Prosa dificil | 8,14 tok/s | 12,14 tok/s |
| Galaxy S24 Ultra | Prefill | 23,91 t/s | 37,58 t/s |
| Raspberry Pi 5 | Codigo (EMA k=5) | 5,26 tok/s | 6,61 tok/s |
| Raspberry Pi 5 | JSON (EMA k=7) | 5,83 tok/s | 6,47 tok/s |
| Raspberry Pi 5 | Prosa dificil | 3,79 tok/s | 4,45 tok/s |
| Raspberry Pi 5 | Prefill | 9,2 t/s | 13,68 t/s |

## Requisitos de hardware

- VRAM/RAM: el fichero principal ocupa 2,46 GiB; con el drafter DFlash2 (469 MiB) el total ronda los 3 GiB. Cabe en moviles con 6-8 GB de RAM y en una Raspberry Pi 5 (8 GB recomendado).
- GPU recomendadas: no requiere GPU; el autor lo ha validado en CPU ARM. Para escritorio, cualquier GPU con al menos 4 GB de VRAM puede ejecutarlo via llama.cpp, aunque no se han publicado cifras de GPU.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (GTX 1650, RTX 3050, etc.), aunque las metricas publicadas son de CPU.
- Opciones de despliegue: motor propietario `quanta_core` (CLI y servidor HTTP en `127.0.0.1:8080`), app Tarkh para Android (v1.3.1+); al ser GGUF, es compatible con llama.cpp/Ollama en principio, aunque el drafter DFlash2 y el formato `.pack` son especificos de `quanta_core`.
- Latencia y throughput: 19,88 tok/s pico en Galaxy S24 Ultra (Snapdragon 8 Gen 3, 6 hilos) y 6,61 tok/s en Raspberry Pi 5 (4 hilos Cortex-A76). Prefill de 37,58 t/s y 13,68 t/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Formato |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Tarkh-Boost (este) | 4,17B | 4096 | 100% (benchmark del autor) | Apache 2.0 | GGUF + drafter |
| Nanbeige4.3-3B base | 4,17B | no disponible | 45% (benchmark del autor) | no disponible | safetensors/BF16 |
| Qwen4-35B-A3B-Tarkh-Mobile | 35B (3B activos, MoE) | no disponible | no disponible | no disponible | GGUF |
| MiniCPM5-15B-A2.5B-Tarkh-Mobile | 15B (2,5B activos, MoE) | no disponible | no disponible | no disponible | GGUF |

La comparativa con alternativas de terceros no esta disponible en la informacion proporcionada; los unicos modelos comparables documentados son otras publicaciones del mismo autor dentro de la familia Tarkh Mobile.

## Limitaciones y advertencias

- La mayoria de las metricas de rendimiento y calidad provienen del propio autor y no han sido replicadas de forma independiente; conviene tratarlas con cautela.
- El modelo pierde 6,7 puntos en MATH-500 y 2,4 en HumanEval respecto al base BF16, por lo que la cuantizacion no es neutra en tareas de razonamiento complejo y codigo.
- Solo soporta ingles, frances y chino; no se declara soporte de castellano.
- El contexto de 4096 tokens es limitado para tareas de agentes con historiales largos o documentos extensos.
- Riesgo de alucinacion inherente a un modelo de 4B parametros, especialmente en dominios especializados.
- El drafter DFlash2 y el formato `.pack` son especificos de `quanta_core`; el uso con llama.cpp/Ollama pierde la aceleracion especulativa y puede no ser directamente compatible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Nanbeige4.3-3B debe verificarse por separado para confirmar que su licencia es compatible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- El modelo fue creado en diciembre de 2026 segun los metadatos, lo que puede indicar fechas inconsistentes en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/Nanbeige4.3-3B-Tarkh-Boost-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GitHub del proyecto Tarkh: https://github.com/RubenTorney/tarkh
- Releases (APK Tarkh): https://github.com/RubenTorney/tarkh/releases
- Documentacion Raspberry Pi: https://github.com/RubenTorney/tarkh/blob/main/docs/RASPBERRY-PI.md
- Web del autor: https://rubentorney.com
- Modelo hermano Qwen4-35B-A3B-Tarkh-Mobile: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF
- Modelo hermano Tarkh-Agent-Mobile: https://huggingface.co/RTorney/Tarkh-Agent-Mobile-GGUF
- Modelo hermano MiniCPM5-15B-A2.5B-Tarkh-Mobile: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF
- Modelo hermano Inkling-2-Mini-Tarkh-Mobile: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile
