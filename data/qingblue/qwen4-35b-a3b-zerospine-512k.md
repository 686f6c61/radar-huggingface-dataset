# qingblue/Qwen4-35B-A3B-ZeroSpine-512K

## Resumen

Qwen4-35B-A3B-ZeroSpine-512K es una distribución GGUF del modelo Qwen4-35B-A3B (arquitectura MoE de 35 mil millones de parámetros totales con 3 mil millones activos, según la nomenclatura del autor) publicada por el colectivo QingBlue. El modelo base procede de la familia Qwen4 de Alibaba, y esta versión aplica una cirugía de tensores sobre los pesos cuantizados para ampliar la ventana de contexto efectiva hasta 512K tokens ejecutándose íntegramente en una única GPU de 24 GB de VRAM.

La propuesta central es de ingeniería de despliegue más que de entrenamiento: el autor mantiene los 256 expertos enrutados en IQ3_S (3,50 bpw) sin modificar y eleva 74 matrices de la "espina dorsal" residente a Q8_0, además de inyectar un adaptador de rango 96 directamente en los pesos para mejorar el rendimiento en código y en el seguimiento de instrucciones. El paquete incluye 38,86 GB de pesos completos, una CLI de un solo comando (`qb_zerospine.py`) y un precargador en C para mitigar la amplificación de lectura en NVMe.

Es relevante porque demuestra una vía para servir contextos de 512K en hardware de consumo con un MoE de 35B, algo que normalmente requiere múltiples aceleradores o APIs en la nube. La licencia Apache-2.0 y el formato GGUF lo hacen directamente desplegable con llama.cpp y Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 256 expertos enrutados; base Qwen4-35B-A3B |
| Parámetros totales | 35B (según nomenclatura del modelo) |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | 512K (524.288 tokens) en 24 GB; 256K (262.144) en modo residente rápido |
| Tipos de cuantización | IQ3_S (expertos enrutados, 3,50 bpw) + Q8_0 (espina dorsal residente, 74 matrices); GGUF ngram-Q8_0 para la tabla PLE |
| Idiomas soportados | Chino (zh) e inglés (en) declarados; el autor reporta pruebas de no contaminación en 18 idiomas extranjeros |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (split en 2 shards: `-00001-of-00002.gguf` de 17,10 GB + `ngram-Q8_0.gguf` de 21,76 GB) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura MoE de Qwen4-35B-A3B: 256 expertos enrutados con 3B parámetros activos por token. Sobre esa base, QingBlue aplica tres intervenciones de sistema. La primera es una "cirugía de tensores" que deja intactos los 256 expertos en IQ3_S y promociona a Q8_0 las 74 matrices residentes por debajo de 8 bits (un incremento de solo 462,75 MiB), horneando in-situ un adaptador de rango r=96 sobre 250 tensores residentes en memoria de host O(1), sin necesidad de cargar LoRA en tiempo de ejecución.

La segunda es una proyección de la cabeza de salida sobre el complemento ortogonal del subespacio principal de código: extrae una matriz de activaciones de código/AST/SQL/matemáticas de forma [1606, 2048], bloquea 186 filas de vocabulario de control sintáctico y proyecta las direcciones de "des-contaminación" lingüística y de eliminación de muletillas al complemento ortogonal (I − V₉₆ V₉₆ᵀ) de los primeros 96 componentes singulares. La tercera es un precargador en C de 180 líneas que aplica `POSIX_FADV_RANDOM` y `MADV_RANDOM` sobre la tabla PLE mapeada y `MADV_HUGEPAGE` sobre pools anónimos mayores de 64 MiB, reduciendo la lectura física de NVMe de 24.678,72 MiB a 1.234,30 MiB.

No se documenta en la información disponible el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO; las intervenciones descritas son de post-procesado de pesos, no de entrenamiento desde cero.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredadas del modelo base Qwen4-35B-A3B.
- Generación y comprensión de código en múltiples lenguajes, con refuerzo específico vía la proyección de subespacio de código (el autor reporta 90,00% de aprobados a la primera en 120 pruebas de ingeniería).
- Razonamiento matemático y consultas SQL, incluyendo SQL bitemporal (15/15 en las pruebas del autor).
- Tool calling y function calling, con estabilidad reforzada por la espina dorsal en Q8_0.
- Modo agente multi-paso y uso como backend de asistentes de programación (Aider, Claude Code, SDK de OpenAI vía endpoint compatible).
- Capacidad multilingüe limitada a chino e inglés según la model card; el autor reporta pruebas de no contaminación cruzada en 18 idiomas extranjeros, pero no se declaran como soportados.
- Contexto largo efectivo de hasta 512K tokens en una sola GPU de 24 GB.
- Endpoint compatible con la API de OpenAI y registro directo en Ollama.

## Casos de uso

- Asistentes de programación en terminal: el modelo se conecta a Aider o Claude Code mediante `OPENAI_API_BASE` apuntando al servidor local en `127.0.0.1:8080/v1`; la ventana de 512K permite cargar repositorios completos y el adaptador de rango 96 mejora la calidad del código generado sin coste de latencia por LoRA.
- Análisis de repositorios de gran tamaño: con 512K tokens de contexto se pueden ingerir decenas de ficheros fuente, tests y documentación en una sola pasada para tareas de refactorización, auditoría o generación de tests, algo inviable con ventanas de 32K-128K.
- Agentes autónomos multi-paso: el soporte de tool calling y la estabilidad de la espina dorsal en Q8_0 permiten cadenas largas de llamadas a funciones con menor degradación del estado; el autor reporta 0,0% de falsos rechazos en instrucciones de frontera (OR-Bench) y 100% de bloqueo de instrucciones destructivas.
- Atención al cliente con historial extenso: conversaciones multi-turno de decenas de miles de tokens manteniendo coherencia gracias al contexto de 512K y al refuerzo de seguimiento de estado a largo plazo.
- Procesamiento de documentación técnica y contractual: ingesta de manuales, contratos o normativa extensa para extracción de cláusulas, resumen y respuesta a preguntas, con SQL bitemporal para consultas sobre datos con dimensiones temporales.
- Despliegue en estaciones de trabajo con una sola RTX 3090/4090: el modo `single_24gb_512k` ocupa 20,08 GiB y ofrece 74,8-88,5 tok/s, lo que permite servir un MoE de 35B con contexto masivo sin infraestructura cloud.
- Entornos aislados y sin red: el paquete incluye pesos completos y CLI de instalación, y las evaluaciones del autor se realizaron en sandbox sin red (`bwrap --unshare-net`), lo que encaja en escenarios de cumplimiento estricto.
- Servicio local compatible con OpenAI SDK: cualquier cliente que hable con la API de OpenAI puede apuntar al servidor local, facilitando la sustitución de APIs comerciales en prototipos.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de las evaluaciones del autor (métrica propia OEC, sandbox sin red, T=0,0). No son verificables de forma independiente.

| Prueba | ZeroSpine-512K | Claude Sonnet 5.5 (referencia) | Qwen4-35B-A3B IQ3_S base |
|---|---|---|---|
| 256K ingeniería offline (Tier-0, N=24) | 82,65 OEC | 78,84 OEC | 52,64 OEC |
| Ocho dominios de ingeniería (Tier-1, N=120) | 84,78 OEC (90,00% a la primera) | 80,12 OEC | 55,20 OEC |
| Throughput de decodificación de código | 100,28 tok/s (media 96,06) | no disponible | 96,40 tok/s |
| Lectura física NVMe de tabla PLE | 1.234,30 MiB | no aplica | 24.678,72 MiB |
| Contaminación de hanzi en 18 idiomas (23.648 caracteres) | 0,0000% | 0,00% | 28,43% |

Rendimiento por hardware (datos del autor):

| Hardware | Modo | Contexto | VRAM | Decodificación |
|---|---|---|---|---|
| 1x 24 GB (RTX 3090/4090/L4) | `single_24gb_512k` | 512K | 20,08 GiB | 74,8-88,5 tok/s |
| 1x 24 GB | `pure_gpu_256k` | 256K | 18,92 GiB | 82,1-100,3 tok/s |
| 2x Tesla V100 16 GB | `dual_16gb_512k` | 512K | 29,45 GiB (total) | 68,4-84,2 tok/s |
| Apple Silicon 32 GB+ | `pure_gpu_256k` | 256K | 19,40 GiB unificada | 45,0-78,0 tok/s |

## Requisitos de hardware

- VRAM para 512K en una sola tarjeta: 20,08 GiB (cabe en RTX 3090, RTX 4090 y L4 de 24 GB).
- VRAM para 256K residente: 18,92 GiB, con mayor throughput (hasta 100,3 tok/s).
- Configuración multi-GPU: 2x Tesla V100 16 GB con 29,45 GiB agregados para 512K y 4 ranuras de concurrencia.
- Apple Silicon: 32 GB o más de memoria unificada para 256K (19,40 GiB).
- No cabe en GPUs de consumo de 16 GB o menos en modo 512K; se requiere al menos 24 GB para la configuración de referencia.
- Despliegue: llama.cpp (servidor integrado), Ollama (vía `qb_zerospine.py ollama`), endpoint compatible con OpenAI; el paquete incluye `run_llama_server_512k.sh` y `Modelfile`.
- Almacenamiento: se recomienda NVMe por el mapeo de la tabla PLE de 21,76 GB; el precargador en C reduce la lectura física a ~1,2 GB por sesión.
- Latencia y throughput: 74,8-88,5 tok/s en 512K y 82,1-100,3 tok/s en 256K sobre 24 GB; 45,0-78,0 tok/s en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ZeroSpine-512K | 35B totales / 3B activos (MoE) | 512K | Apache-2.0 | GGUF en HF y ModelScope | Distribución comunitaria con cirugía de pesos; sin benchmarks independientes |
| Qwen4-35B-A3B (base) | 35B / 3B activos (MoE) | 256K | Apache-2.0 (según familia Qwen) | Pesos originales | Referencia del autor: 52,64 OEC en Tier-0 y 28,43% de contaminación lingüística |
| Claude Sonnet 5.5 | no disponible (cerrado) | no disponible | Propietaria | Solo API en la nube | Usado como referencia externa por el autor; 78,84 OEC en Tier-0 |
| Alternativas GGUF de contexto largo de la familia Qwen | no disponible | no disponible | Apache-2.0 | GGUF | No se dispone de datos comparativos verificables en la información proporcionada |

La comparación con Claude Sonnet 5.5 es la única referencia externa ofrecida por el autor y no es verificable de forma independiente; tómese como indicativa.

## Limitaciones y advertencias

- Los benchmarks provienen exclusivamente del autor, usan una métrica propia (OEC) y un sandbox propio; no hay validación independiente ni resultados en suites estándar como MMLU, HumanEval o GSM8K.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- La fecha de creación declarada (2026-12-14) es futura respecto a la información disponible, lo que introduce incertidumbre sobre la madurez y el soporte del proyecto.
- Idiomas declarados: solo chino e inglés. El castellano no está soportado oficialmente, aunque el autor reporta pruebas de no contaminación en 18 idiomas.
- El modelo base Qwen4-35B-A3B es en sí mismo una referencia de la que no se aportan datos de entrenamiento (tokens, composición, RLHF/DPO), por lo que el riesgo de alucinación y los sesgos heredados no están caracterizados.
- Las intervenciones de cirugía de pesos (promoción a Q8_0, proyección de cabeza de salida) son no estándar y pueden alterar sutilmente el comportamiento respecto al modelo original; no hay auditoría externa de que no introduzcan regresiones.
- El rendimiento de 512K depende del precargador en C y de ajustes de memoria del sistema; sin él, la amplificación de lectura en NVMe es de 20x (24.678,72 MiB por sesión).
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad ni sobre el cumplimiento de las licencias del modelo base; conviene verificar la licencia original de Qwen4-35B-A3B.
- El despliegue en producción requiere validar el endpoint local (por defecto vinculado a 127.0.0.1) y configurar autenticación (`LLAMA_GATE_PIN`) si se expone en red.
- No se documentan límites de concurrencia más allá de las 4 ranuras del modo dual V100.

## Enlaces

- Hugging Face: https://huggingface.co/qingblue/Qwen4-35B-A3B-ZeroSpine-512K
- ModelScope: https://modelscope.cn/models/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K
- GitHub del modelo: https://github.com/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K
- Toolkit GGUF ZeroSpine: https://github.com/qingblue-ai/gguf-zerospine-toolkit
- qb-spatial-pipe: https://github.com/qingblue-ai/qb-spatial-pipe
- Perfil del autor: https://github.com/qingblue-ai
- Sitio web: https://qing.blue
- Vídeo de demostración (Douyin): https://www.douyin.com/video/7718471746860485929
- Vídeo de arquitectura (YouTube, EN): https://youtu.be/HKHZ6yNiJ9I
