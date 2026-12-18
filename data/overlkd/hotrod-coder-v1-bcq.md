# overlkd/HOTROD-CODER-v1-BCQ

## Resumen

HOTROD-CODER v1 (BCQ) es una cuantización de aproximadamente 3 bits del modelo Qwen/Qwen4-35B-A3B, desarrollada por OVERLKD Studio, un estudio independiente de videojuegos. El modelo está diseñado para ejecutarse íntegramente en una placa AMD BC-250 (una antigua placa de minería de criptomonedas con 16 GB de memoria GDDR6 compartida), con el objetivo de ofrecer un asistente local de programación sin coste por token ni dependencia de la nube.

El modelo conserva la arquitectura de mezcla de expertos (MoE) del Qwen4-35B-A3B original, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, pero comprimido en 12,0 GiB de pesos residentes mediante el formato BCQ (BC-250 Quantization). La calibración está orientada al código (C++, GDScript, Python, JavaScript) y a las llamadas a herramientas (tool calls), lo que lo hace especialmente adecuado para agentes de programación locales.

Su relevancia radica en demostrar que un modelo MoE de 35B puede ejecutarse a velocidades de decodificación de 94-160 tokens por segundo en hardware de gama baja recuperado, con una licencia Apache 2.0 permisiva y un formato compatible con el motor de inferencia PreonStar y su bifurcación Vulkan HOT ROD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer, cuantizada en formato BCQ |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | Hasta 32K tokens (medido en benchmarks de prefill y decode) |
| Tipos de cuantizacion | BCQ: expertos en GPTQ con rotación Walsh-Hadamard y codebooks vectoriales 2D (`pv2` ≈2,1 bits, `pv25` ≈2,6 bits) o `nf4b` de 4 bits; tronco denso en `q6r`/`q8r`; capa de salida "FlashHead" agrupada |
| Idiomas soportados | Inglés (en), alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ (formato propietario de BC-250 para PreonStar/HOT ROD); 894 tensores, 12,0 GiB residentes |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y ~3B activos por token. La cuantización BCQ desarrollada por Trecto para PreonStar aplica GPTQ con una rotación Walsh-Hadamard a los expertos, almacenándolos en codebooks vectoriales 2D de baja precisión (`pv2` ≈2,1 bits, `pv25` ≈2,6 bits) o en `nf4b` de 4 bits. El tronco denso se mantiene en `q6r`/`q8r` y la capa de salida utiliza una "FlashHead" agrupada.

La innovación de HOTROD-CODER v1 reside en la asignación de bits por experto y por profundidad. Cada uno de los 10.240 expertos recibe su propio códec, seleccionado según su masa de enrutamiento y estadísticas de activación sobre un corpus de calibración de 196.608 tokens, mayoritariamente C++ (Unreal y Godot), GDScript, Python y JavaScript, además de sesiones de agente en el formato de tool-call de Qwen4. Las capas iniciales reciben más bits (3,05 bits por peso en la capa 0 frente a ~2,4 en las capas 30-39). El resultado es una media de 2,68 bits por peso de experto: 9.378 expertos en `pv2`, 7.073 en `pv25` y 4.029 en `nf4b`. La divergencia KL frente al original en BF16 es de 0,017-0,051 en código retenido y 0,168 en general.

## Capacidades

- Generación de texto y razonamiento general, con modo de pensamiento (thinking) activable o desactivable.
- Generación y corrección de código en C++ (Unreal Engine, Godot), GDScript, Python y JavaScript, con calibración específica para estos lenguajes.
- Soporte de tool calling y function calling en el formato de Qwen4, orientado a sesiones de agente.
- Razonamiento multi-paso y uso como agente de programación local (el proyecto incluye un agente de codificación que se comunica con el modelo a través de un router local compatible con OpenAI).
- Capacidades multilingües limitadas a inglés y alemán según la model card.
- Aceleración de copia en el motor HOT ROD: generación de texto que ya aparece literalmente en el contexto a velocidades de hasta 406 t/s.
- Decodificación especulativa mediante MTP (Multi-Token Prediction) en PreonStar, con hasta 160,7 t/s en contexto de 4K-8K.

## Casos de uso

- Asistente de programación local para desarrollo de videojuegos: el modelo puede generar y corregir código C++ de Unreal Engine y GDScript de Godot directamente en la máquina del desarrollador, sin conexión a la nube, gracias a su calibración específica en estos lenguajes y su capacidad de tool calling.
- Agente de codificación autónomo en hardware de gama baja: integrado en el ecosistema HOT ROD (motor Vulkan + router compatible con OpenAI + agente), el modelo puede ejecutar tareas de modificación de archivos y llamadas a herramientas en una placa BC-250 de 233 euros, con decodificación de 94-160 t/s.
- Generación de código en pipelines de CI/CD: su soporte de tool calling y su ventana de contexto de hasta 32K tokens permiten integrarlo en flujos automatizados de revisión y parcheo de código, siempre que el entorno de ejecución disponga de una GPU compatible con Vulkan y el motor PreonStar/HOT ROD.
- Edición de archivos grandes con aceleración de copia: cuando el modelo reescribe un archivo que ya está en el contexto, el motor HOT ROD alcanza hasta 406 t/s, lo que lo hace adecuado para tareas de refactorización masiva o aplicación de parches repetitivos.
- Atención al cliente técnica en inglés y alemán: aunque el modelo está orientado al código, su capacidad conversacional y su ventana de 32K tokens permiten gestionar conversaciones multi-turno en esos dos idiomas, con la advertencia de que el rendimiento en prosa es inferior al de código.
- Prototipado de agentes de razonamiento multi-paso en entornos con recursos limitados: el modo thinking permite activar razonamiento extendido (15 de 16 tareas de código resueltas con thinking frente a 12 de 16 sin él), útil para experimentación en investigación con presupuesto de hardware reducido.
- Despliegue en entornos air-gapped: al ejecutarse íntegramente en local con pesos de 12,0 GiB y sin dependencias de red, es adecuado para organizaciones que requieren confidencialidad total del código fuente.

## Benchmarks y rendimiento

Los benchmarks publicados miden velocidad de inferencia en una única placa BC-250 bajo CachyOS, no calidad de tareas estandarizadas (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de calidad en la información disponible.

Rendimiento con PreonStar upstream (`7ef48fb`), `p36-bench`, modelo en NVMe, 64 tokens de salida por punto:

| Contexto relleno | 2K | 4K | 8K | 16K | 32K |
|---|---:|---:|---:|---:|---:|
| Decode t/s, plano | 94,7 | 94,5 | 93,5 | 93,4 | 85,7 |
| Decode t/s, MTP 5 (especulativo) | 148,6 | 160,7 | 161,8 | 156,0 | 130,4 |
| Prefill t/s | 901 | 1.019 | 1.016 | 1.002 | 977 |

Con el motor HOT ROD (builds internas Release 2 y 3): aproximadamente 140-150 t/s en código nuevo y hasta 406 t/s en aceleración de copia.

Calidad medida en tareas internas de código (BC-250, thinking off, greedy): 12 de 16 tareas resueltas con thinking off y 15 de 16 con thinking on. En una prueba interna de 72 tareas de código, v1 resuelve 56 frente a las 64 de HOTROD-CODER v2.

Divergencia KL frente al original en BF16: 0,017-0,051 en código retenido y 0,168 en general (media sobre todas las posiciones de token). Medido solo en posiciones de respuesta y con solo los expertos cuantizados: 0,0595 para v1 frente a 0,0834 para una cuantización GGUF de 2 bits (GSQ-RCO Q2_K_XL).

## Requisitos de hardware

- VRAM estimada para inferencia: 12,0 GiB de pesos residentes; el proyecto utiliza un reparto de 8 GB de VRAM y 8 GB de RAM del sistema en la BC-250 (reparto por defecto de la BIOS P2.00), con 6 GiB de GTT y el parámetro de kernel `ttm.pages_limit=1572864`. La tabla n-gram de 10,9 GB se lee desde disco NVMe.
- GPU recomendadas: AMD BC-250 con RDNA2 (`gfx1013`) y 40 unidades de cómputo desbloqueadas, Vulkan vía Mesa RADV, reloj fijado a 2.000 MHz en benchmarks (rango de gobernador 1.850-2.000 MHz bajo carga). No se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en la BC-250 (placa recuperada de 233 euros); no se especifican otras GPU de consumo compatibles.
- Opciones de despliegue: motor HOT ROD (MIT, bifurcación Vulkan de PreonStar, tag `v1.0.0-preview`) y PreonStar upstream. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: decodificación de 94,7 t/s (plano) a 160,7 t/s (MTP 5) según contexto; prefill de 901-1.019 t/s; hasta 406 t/s en aceleración de copia con el motor HOT ROD.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| HOTROD-CODER v1 (BCQ) | 35B totales / ~3B activos | 32K | Apache 2.0 | BCQ (12,0 GiB) | Hugging Face, 95 descargas |
| Trecto/Qwen4-35B-A3B-BCQ | 35B totales / ~3B activos | no disponible | no disponible | BCQ (misma estructura de 894 tensores) | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible | BF16 (original) | Hugging Face |
| HOTROD-CODER v2 (BCQ) | 35B totales / ~3B activos | no disponible | Apache 2.0 | BCQ (mismo tamaño y formato) | Hugging Face |

HOTROD-CODER v1 comparte formato y estructura de tensores con Trecto/Qwen4-35B-A3B-BCQ, por lo que ambos cargan en el mismo motor. La diferencia principal es la calibración orientada a código y la asignación de bits por experto y profundidad. Frente a HOTROD-CODER v2, v1 resuelve 56 de 72 tareas internas de código frente a 64 de v2, con el mismo tamaño y formato.

## Limitaciones y advertencias

- La cuantización degrada el rendimiento en prosa: la divergencia KL general es de 0,168 frente a 0,017-0,051 en código, por lo que el modelo es menos fiable en texto general, matemáticas y conocimiento enciclopédico.
- Idiomas limitados a inglés y alemán; no hay soporte declarado para español ni otros idiomas.
- Riesgo de alucinación en código no verificado: los benchmarks internos (12/16 y 15/16 tareas) son pruebas propias del autor, no evaluaciones estandarizadas como HumanEval o SWE-bench.
- La licencia Apache 2.0 permite uso comercial, pero el formato BCQ y el motor HOT ROD/PreonStar son específicos de la BC-250; la portabilidad a otras GPU no está documentada.
- El modelo depende de una tabla n-gram de 10,9 GB leída desde disco NVMe para la aceleración de copia, lo que introduce requisitos de almacenamiento y latencia de E/S.
- La model card fue corregida el 15 de diciembre de 2026; algunas métricas de KL se midieron posteriormente solo en posiciones de respuesta y con solo los expertos cuantizados, lo que puede dificultar comparaciones directas con las cifras iniciales.
- El proyecto se describe como una preview (`v1.0.0-preview`) y la carcasa HOT ROD V5 es una versión de desarrollo sin fotos de construcción final.
- Existe una versión más reciente (HOTROD-CODER v2) con mejor rendimiento en tareas de código (64/72 frente a 56/72), por lo que v1 puede considerarse obsoleto para nuevos despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/overlkd/HOTROD-CODER-v1-BCQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización BCQ de referencia: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Versión v2: https://huggingface.co/overlkd/HOTROD-CODER-v2-BCQ
- Motor HOT ROD: https://github.com/ronnyplayplace-bot/overlkd-hot-rod
- PreonStar: https://github.com/Trecto34/PreonStar
- Carcasa HOT ROD V5: https://www.printables.com/model/1958450-overlkd-250-hot-rod-v5-amd-bc-250-case-for-tower-c
- Editor OVERLKD Studio: https://store.steampowered.com/publisher/overlkd
