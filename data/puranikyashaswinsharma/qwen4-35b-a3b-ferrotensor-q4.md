# puranikyashaswinsharma/qwen4-35b-a3b-ferrotensor-q4

## Resumen
`qwen4-35b-a3b-ferrotensor-q4` es una cuantización a 4 bits del modelo Qwen4-35B-A3B, un transformer MoE (mixture of experts) desarrollado por Qwen, publicada por el usuario `puranikyashaswinsharma` en formato propietario de Ferrotensor (GGUF con extension `.ft.gguf`). El modelo base tiene 35.000 millones de parámetros totales, con 3.000 millones activos por token, y cada capa dispone de 256 expertos de los que se activan 8 por token.

El objetivo de esta publicación es permitir ejecutar un modelo de 35B en equipos con solo 8 GB de memoria RAM o VRAM, mediante un esquema de streaming de expertos desde SSD gestionado por Ferrotensor. El repositorio ocupa 32,3 GB, repartidos en un único archivo de pesos.

Es relevante porque demuestra una estrategia de despliegue para modelos MoE de gran tamaño en hardware de consumo: en un Apple M2 MacBook Air con 8 GB se miden entre 12 y 26 tokens por segundo en modo rápido, y entre 3 y 7 tokens por segundo en modo exacto. La cuantización y el streaming sacrifican calidad en tool calling, pero mantienen el nivel del modelo original en matemáticas, código y conocimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), 256 expertos por capa, 8 activos por token |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (formato de pesos Ferrotensor, extension `.ft.gguf`) |
| Idiomas soportados | inglés (`en` en metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF propietario de Ferrotensor (`.ft.gguf`), 32,3 GB en un archivo |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Libreria | ferrotensor |
| Descargas / likes | 154 descargas, 0 likes |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B sigue una arquitectura MoE con 256 expertos por capa y 8 expertos activados por token, lo que da un ratio de activación de 8/256. Con 35B parámetros totales y 3B activos, el coste de cómputo por token se sitúa en el orden del submilardo de parámetros denso, mientras que la capacidad de representación corresponde a un 35B.

La cuantización a 4 bits reduce los pesos a un único archivo de 32,3 GB en formato Ferrotensor. El motor Ferrotensor aplica dos mecanismos: streaming de expertos desde SSD (mantiene un número configurable de expertos por capa en memoria, `--expert-slots`, y lee el resto del disco cuando se necesitan) y, en modo rápido, prediction de tokens (decodificación especulativa) junto con selección parcial de expertos (lee solo los más relevantes y omite el resto). No se dispone de datos sobre el dataset de entrenamiento, el número de tokens vistos, la composición de los datos ni si el modelo base pasó por RLHF o DPO; esa información no está incluida en la documentación proporcionada.

## Capacidades
- Generación de texto en inglés, con foco en razonamiento, matemáticas, código y conocimiento general (nivel equivalente al modelo original, según el autor).
- Modo exacto y modo rápido: el modo rápido omite parte de los expertos y especula tokens; el modo exacto espera a todos los expertos para cada token.
- Tool calling / function calling: soportado, aunque con calidad claramente inferior al original.
- Razonamiento multietapa y uso en agentes: no documentado explícitamente en la model card más allá de la mención al tool calling.
- Idiomas: solo se declara inglés.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles en la documentación.
- Servidor compatible con la API de OpenAI chat completions en `http://127.0.0.1:8790/v1` (una petición a la vez, en modo exacto, sin autenticación).

## Casos de uso
- Asistentes locales en portátiles con 8 GB de memoria: ejecutar un MoE de 35B con 3B activos a 12-26 tokens por segundo en un M2 MacBook Air permite tener un chat privado sin conexión a internet, leyendo expertos del SSD.
- Desarrollo asistido de código en máquinas sin GPU dedicada: el autor reporta que la calidad en código mantiene el nivel del original, por lo que sirve para autocompletado, explicación de fragmentos y generación de funciones en local.
- Investigación y evaluación de cuantización: el modelo es un caso de estudio de cuantización 4 bits con streaming de expertos, útil para medir la pérdida de calidad respecto al modelo base (el autor reporta 91% de coincidencia de token en modo rápido frente a exacto; 98% en matemáticas y 95% en código).
- Integración en scripts y pipelines mediante API local: el servidor `ferrotensor serve` expone chat completions compatible con OpenAI, lo que permite sustituir clientes que ya usan esa API en entornos de desarrollo.
- Prototipado de aplicaciones de agente con presupuestos reducidos de memoria: admitir tool calling, aunque degradado, permite construir prototipos y validar flujos antes de migrar a hardware mayor.
- Educación y divulgación sobre modelos MoE: con 256 expertos y activación 8/256, el modelo permite explicar en la práctica el funcionamiento de routing y activación parcial de expertos.
- Análisis de texto y matemáticas fuera de línea: el modo exacto con temperatura 0,7, top-p 0,8 y top-k 20 y hasta 512 tokens de salida ofrece respuestas consistentes para problemas matemáticos y preguntas de conocimiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible. Los únicos datos cuantitativos provienen de las mediciones del autor:

| Metrica | Valor |
|---|---|
| Velocidad M2 MacBook Air 8 GB, modo rapido | 12-26 tokens/s |
| Velocidad M2 MacBook Air 8 GB, modo exacto | 3-7 tokens/s (con `--expert-slots 8`) |
| Velocidad M2 con 32 slots de expertos | 3,1-6,6 tokens/s, unos 4,6 GB de memoria |
| Velocidad NVIDIA L4 (Linux), modo exacto | 1,2-9,4 tokens/s |
| Memoria en M2, modo rapido | ~4,9 GB |
| Memoria en M2, modo exacto | 2,9-3,6 GB |
| Memoria en NVIDIA L4, modo exacto | 2,5-2,7 GB |
| Coincidencia de token modo rapido vs exacto (1.850 tokens) | 91% global; 98% matematicas; 95% codigo; 85% explicaciones |
| Latencia primera respuesta M2, modo rapido | 2-6 segundos |

## Requisitos de hardware
- Memoria: 8 GB como requisito del autor. En M2 MacBook Air, el modo rápido ocupa unos 4,9 GB y el modo exacto entre 2,9 y 3,6 GB. En NVIDIA L4, el modo exacto ocupa 2,5-2,7 GB de VRAM.
- Disco: 35 GB libres en SSD rápido (el archivo de pesos ocupa 32,3 GB).
- Sistemas soportados: macOS con Apple Silicon (Metal), Linux y Windows x86_64 con GPU y driver Vulkan. Requiere `shader f16` y verificación previa con `./ferrotensor info --check`.
- GPU recomendadas: NVIDIA L4 es la única tarjeta con mediciones publicadas. Tarjetas de escritorio y portátil no han sido medidas. En GPU con 6 GB de VRAM o menos se recomienda añadir `--expert-slots 8`, aunque ese ajuste no se ha medido en modo rápido.
- Opciones de despliegue: CLI `ferrotensor chat`, servidor `ferrotensor serve` (API compatible con OpenAI en localhost:8790) y cliente de chat interactivo con comandos `/reset` y `/exit`. No es compatible con vLLM, llama.cpp, Ollama ni TGI según el autor: "el archivo está hecho para Ferrotensor y no se ha probado en otros programas".
- Instalación: binarios oficiales para `aarch64-apple-darwin`, `x86_64-unknown-linux-gnu` (glibc 2.28+) y `x86_64-pc-windows-msvc`; compilación con `cargo install ferrotensor-cli --version 0.7.6` con Rust 1.88+.
- Latencia y throughput: ver tabla de benchmarks. El rendimiento cae a 4-7 tokens/s en M2 cuando hay otras aplicaciones consumiendo memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B | 3B | no disponible | BF16/FP16 (original) | Apache-2.0 | Hugging Face |
| `qwen4-35b-a3b-ferrotensor-q4` | 35B | 3B | no disponible | 4 bits, GGUF Ferrotensor | Apache-2.0 | Hugging Face (este repo) |
| Alternativas de otros 35B MoE con cuantizacion 4 bits | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa frente a otras alternativas de la misma categoría no está disponible en la información proporcionada. El único punto de comparación concreto es con el modelo original: misma arquitectura y parámetros, misma licencia Apache-2.0, y cuantización 4 bits con pérdida de calidad reportada en tool calling.

## Limitaciones y advertencias
- La cuantización a 4 bits degrada la calidad frente al modelo original, especialmente en tool calling ("claramente peor" en palabras del autor).
- El modo rápido produce respuestas distintas del modo exacto: en 1.850 tokens, coincidió en el 91% de las elecciones de token, con mínimos del 85% en explicaciones; no debe usarse cuando la exactitud es crítica.
- Solo se declara soporte para inglés.
- El archivo está diseñado exclusivamente para Ferrotensor; no se ha probado con llama.cpp, vLLM, Ollama, TGI ni otros motores, por lo que el formato `.ft.gguf` no es portable sin ese motor.
- El servidor local carece de autenticación: la documentación advierte de que debe dejarse en `127.0.0.1` para que solo accedan programas locales.
- Requiere 35 GB de SSD y 8 GB de memoria mínimos; en equipos con otras tareas activas el rendimiento cae a 4-7 tokens/s en el caso medido.
- El modo rápido solo se ha medido en M2 MacBook Air; el modo con `--expert-slots 8` en GPU con 6 GB o menos no se ha medido en modo rápido, y la versión 0.7.5 cayó a 1,3 tokens/s con 32 slots bajo presión de memoria.
- Riesgo de alucinación: no se documenta ninguna mitigación específica en la model card.
- Sesgos: no se documentan; el modelo solo se ha publicado con datos en inglés y no hay información sobre la composición del dataset de entrenamiento del modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/puranikyashaswinsharma/qwen4-35b-a3b-ferrotensor-q4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Ferrotensor: https://github.com/puranikyashaswin/ferrotensor
- Guía de Qwen4 en Ferrotensor: https://github.com/puranikyashaswin/ferrotensor/blob/develop/docs/qwen4.md
- Release v0.7.6: https://github.com/puranikyashaswin/ferrotensor/releases/tag/v0.7.6
