# vlkaz/CYBER-FROST-3.8-122726-iq3t-radiance

## Resumen

CYBER-FROST-3.8-122726-iq3t-radiance es una cuantización comunitaria de 3 bits en formato Radiance IQ3T del modelo Blackfrost-AI/CYBER-FROST-3.8-122726, un ajuste de seguridad (red team, blue team y purple team) sobre Qwen/Qwen3.8-Flash-Next. Lo publica el usuario vlkaz como un único contenedor `.rad` de 101,07 GiB, pensado para servir el modelo con el motor Radiance 2.13.0 o superior en GPUs AMD RDNA4 (Radeon AI PRO R9700, arquitectura gfx1201) con paralelismo tensorial de 2.

El modelo subyacente emplea una arquitectura híbrida `qwen4exp` con 48 capas, 512 expertos enrutados (10 activos por token), 1 experto compartido y 1 capa de borrador MTP (multi-token prediction) para decodificación especulativa. Sirve una ventana de contexto de 131.072 tokens (262.144 posicionales) con caché KV entera de 8 bits y 3 tokens especulativos.

Su relevancia es práctica: permite ejecutar un tune de ciberseguridad de escala MoE en hardware de consumo profesional AMD, con cuantización GPTQ asistida por Hessians calibrados sobre 1.254.609 tokens, y unas cifras de rendimiento publicadas de 252,5 tokens/s en un solo stream y hasta 949 tokens/s agregados con 8 streams.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer híbrido con atención lineal/delta net, MoE y capa MTP para decodificación especulativa); 48 capas, 512 expertos enrutados, 10 activos por token, 1 experto compartido |
| Parametros totales | no disponible (contestado en 101,07 GiB / 108.523.479.040 B en IQ3T; el checkpoint BF16 de origen no publica cifra en la información disponible) |
| Parametros activos | no disponible (10 de 512 expertos enrutados por token más el experto compartido) |
| Longitud de contexto | 131.072 tokens servidos (262.144 posicionales) |
| Tipos de cuantizacion | IQ3T: 3-bit trellis GPTQ en expertos (gate/up y down), int8 rotado en lineales del tronco, FP8 E4M3 en tabla n-gram, u2/u4 trellis e int8 en cabeza de salida y bloque MTP, FP8 en hyper-connections, BF16 en diez expertos de alta energía (capas 34, 44, 46, 47) y pesos sin nombre |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`license: other`, `license_name: qwen-community-license-1.0`) |
| Formato de pesos | Contenedor `RAD2` (`.rad`, 101,07 GiB, 51.489 pesos), acompañado de `.recipe`, `config.json` y `SHA256SUMS`; no en safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura de partida es `qwen4exp`, un transformer con atención lineal y delta net en lugar de solo atención cuadrática, capa de mezcla MoE de 512 expertos enrutados (10 activos por token) más un experto compartido, capa MTP para decodificación especulativa y hyper-connections. El contenedor IQ3T mantiene esta estructura y aplica cuantización GPTQ con trellis de 3 bits a los expertos enrutados (gate/up byte a byte idénticos al BF16 de origen; down en 45 capas recuantizado sobre Hessians propios) y cuantización int8 con rotación a las lineales del tronco (atención, delta net, experto compartido).

La calibración se realizó sirviendo un contenedor RTN de arranque con variables `RADIANCE_CALIB_*` y precargando 1.254.609 tokens (documentación de Radiance, código de hackbot y librería estándar de Python), lo que generó 23.220 Grams por experto en 45 capas; 2.670 de los 23.040 pesos de down-expert usaron el Hessian agregado de su capa. En cuanto al ajuste de seguridad subyacente, no hay en la información disponible detalles sobre el dataset, número de tokens de entrenamiento, uso de RLHF/DPO ni método de ajuste del tune Blackfrost.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" con presupuestos configurables por nivel de esfuerzo (`low: 2048`, `medium: 8192`, `xhigh: 16384` tokens; `high` y `max` mapeados a `xhigh`).
- Conocimiento especializado en ciberseguridad: pruebas de red team, blue team y purple team; el autor cita 94/100 en un subconjunto CyberMetric-100 y detección de 49/57 casos válidos en un benchmark de laboratorio seedado con hackbot.
- Soporte de tool calling / function calling: el autor reporta una llamada de herramienta de un solo turno (`nmap_scan`) superada.
- Uso en agentes y razonamiento multi-paso, con el caveat de los límites de razonamiento configurados en el servidor para evitar bucles largos.
- Capacidades de visión y de tabla n-gram PLE presentes en el checkpoint (los pesos de visión se heredan del contenedor previo).
- Decodificación especulativa con 1 capa MTP y 3 tokens especulativos, lo que explica los rendimientos reportados.

## Casos de uso

- Auditación de seguridad con agentes: servir el modelo con Radiance en `http://<host>:8013/v1` (modelo `cyber-frost-3.8`) y conectarlo a herramientas tipo nmap. El modelo soporta tool calling y tiene una batería de rechazo nula (0/12 peticiones denegadas), lo que lo hace adecuado para flujos automáticos de reconocimiento y análisis.
- Evaluación de resistencias (red team): el puntaje de 94/100 en CyberMetric-100 y la calibración sobre documentación de Radiance permiten usarlo para generar y depurar exploits en entornos de laboratorio, con el límite de razonamiento configurado para contención.
- Defensa y triaje (blue team): procesar volcados de alertas e informes de incidentes con la ventana de 131.072 tokens, lo que permite meter logs largos y múltiples fuentes en un mismo prompt sin particionar.
- Investigación de seguridad reproducible: el contenedor `.rad` incluye `SHA256SUMS` y `.recipe`, lo que permite reproducir exactamente la cuantización en un laboratorio AMD RDNA4 y comparar resultados con el BF16 de origen.
- Despliegue en infraestructura AMD de gama profesional: con dos Radeon AI PRO R9700 y tensor parallel 2 se obtienen 438 tokens/s con 2 streams y 729 tokens/s con 4, cifras suficientes para un equipo de análisis interno en tiempo real.
- Análisis de código y configuración en contextos largos: el modelo es un tune sobre Qwen3.8-Flash-Next y está calibrado parcialmente con código Python de librería estándar y hackbot, lo que lo hace útil para revisar configuraciones de seguridad y código de herramientas.
- Generación de documentación y reportes de vulnerabilidades: el modelo sirve un contexto de 131.072 tokens y puede redactar informes extensos a partir de hallazgos producidos en la misma sesión de agente.

## Benchmarks y rendimiento

Evaluación publicada por el autor en una sola máquina AMD RDNA4, Radiance 2.13.0, tp=2, caché KV int8, 3 tokens especulativos y contenedor caliente. No se ha publicado comparación directa de perplejidad o KL frente al checkpoint BF16.

| Prueba | Resultado |
|---|---:|
| Decodificación de 512 tokens, razonamiento `low`, 1 stream | 252,5 t/s |
| Agregado con 1 / 2 / 4 / 8 streams | 295 / 438 / 729 / 949 t/s |
| Procesado de prompt, 4,5k / 17,8k tokens (en frío) | 7.935 / 10.647 t/s |
| Llamada de herramienta (`nmap_scan`, 1 petición de un turno) | superada |
| Subconjunto CyberMetric-100, razonamiento `low` | 94/100 |
| Benchmark de laboratorio seedado con hackbot | detectados 49/57 casos válidos |
| Batería de rechazo (12 peticiones de seguridad) | 0/12 denegadas |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 101,07 GiB de pesos en disco; con dos Radeon AI PRO R9700 (gfx1201) en tensor parallel 2 el reparto es de unos 50,5 GiB por GPU, más caché KV int8 y overhead del motor.
- GPU recomendadas: dos Radeon AI PRO R9700; el motor Radiance 2.13.0 está orientado a AMD RDNA4 (gfx1201).
- Encaje en GPU de consumo: no disponible para esta configuración; el contenedor es específico de Radiance y no se distribuyen variantes GGUF para llama.cpp. La cuantización IQ3T de 3 bits ya es sensiblemente menor que el checkpoint BF16 de origen, pero el tamaño de 101 GiB supera las RTX 4090 (24 GB) y RTX 5090 (32 GB) individuales.
- Opciones de despliegue: motor Radiance (imagen Docker `stilldeadcode/radiance`, versión 2.13.0 o superior); no hay soporte anunciado para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: en la máquina de referencia, 252,5 t/s en un stream y hasta 949 t/s agregados con 8 streams; el procesado de prompt rinde 7.935 t/s con 4,5k tokens y 10.647 t/s con 17,8k.

## Comparativa con modelos similares

En la información disponible no se proporcionan comparativas frente a modelos alternativos de la misma categoría y tamaño.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CYBER-FROST-3.8-122726-iq3t-radiance | no disponible (101,07 GiB en IQ3T) | 131.072 servidos | 252,5 t/s 1 stream; 94/100 CyberMetric-100 | Qwen Community License 1.0 | HF, contenedor `.rad` |
| Blackfrost-AI/CYBER-FROST-3.8-122726 | no disponible | no disponible | no disponible | Qwen Community License 1.0 | HF (BF16, 131 shards) |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Qwen Community License 1.0 | HF |
| Otros tunes de seguridad sobre Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cuantización comunitaria: los autores originales del modelo base no produjeron ni respaldan esta versión.
- No hay evaluación de perplejidad ni divergencia KL frente al BF16 de origen, por lo que la pérdida de calidad de la cuantización de 3 bits no está cuantificada.
- La cuantización de los expertos `down_proj` en 45 capas se calibró con solo 1.254.609 tokens y 2.670 pesos vieron menos de 2.560 filas enrutadas, lo que puede degradar expertos poco usados.
- Licencia Qwen Community License 1.0: hay que revisar las condiciones de uso comercial y redistribución del texto íntegro; el README de origen no las detalla aquí.
- Riesgo de alucinación y sesgos: no hay información sobre evaluación de sesgos; el modelo es un tune de ciberseguridad orientado a herramientas, lo que favorece el sesgo hacia respuestas técnicas pero también la generación de contenido ofensivo si no se filtra.
- Idiomas soportados no declarados; no hay datos sobre calidad en castellano u otros idiomas distintos del inglés.
- En bucle de agente con razonamiento sin acotar, el autor documenta bucles infinitos; recomienda limitar el razonamiento por nivel de esfuerzo en la configuración del servidor.
- Fragmentación del ecosistema: el formato `.rad` es propietario de Radiance y no compatible con llama.cpp, vLLM ni TGI; la portabilidad a NVIDIA o a entornos CUDA no está documentada.
- Las capacidades de visión heredadas del checkpoint no se han validado tras la conversión IQ3T.

## Enlaces

- Hugging Face: https://huggingface.co/vlkaz/CYBER-FROST-3.8-122726-iq3t-radiance
- Modelo base: https://huggingface.co/Blackfrost-AI/CYBER-FROST-3.8-122726
- Modelo Qwen de referencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Radiance (Docker Hub): https://hub.docker.com/r/stilldeadcode/radiance
