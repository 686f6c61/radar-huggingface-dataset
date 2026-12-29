# organik-aile/large-moe-16gb-mac

## Resumen

`organik-aile/large-moe-16gb-mac` no es un modelo entrenado desde cero, sino un repositorio de método y artefactos que documenta cómo ejecutar modelos MoE de gran tamaño (177B y 397B parámetros) de forma sin pérdida en un MacBook Air con 16 GB de RAM unificada. El autor, `organik-aile`, publica un parche en C++ sobre Inco AI Splash 1.9.2 que reduce el margen del working set de Metal de 1 GiB a 512 MiB, activa desalojo puntuado de expertos y prefetch especulativo, con el objetivo de aumentar la tasa de aciertos de expertos residentes en memoria frente a los que se leen en frío desde el SSD.

El modelo base declarado es `Qwen/Qwen3.8-Flash-Next` (177B parámetros) y también se referencia `ornith-ai/Ornith-1.5-397B`. La decodificación está limitada por el ancho de banda del SSD: `tok/s ≈ ancho de banda ÷ bytes leídos por token`. Con cuantizaciones agresivas (`Q2_0` a 2,40 bpw para el 177B; `IQ1_S` de 82 GB para el 397B) se alcanzan medianas de ~21,6 tok/s y ~4,6 tok/s respectivamente.

Es relevante ahora porque demuestra empíricamente que modelos de cientos de miles de millones de parámetros pueden servir inferencia coherente en hardware de consumo con 16 GB, a costa de latencia variable según la carga y de cuantizaciones de 1-2 bits en los expertos. El repositorio tiene 2,9 GB y no redistribuye los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer; decodificación especulativa con draft DFlash2 |
| Parametros totales | 177B (Qwen3.8-Flash-Next) y 397B (Ornith-1.5-397B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8160 tokens (`--max-context 8160` en la configuración de lanzamiento del 177B) |
| Tipos de cuantizacion | `Q2_0` GGUF a 2,40 bpw (177B); `IQ1_S` GGUF de 82 GB (397B); estado en `bf16` |
| Idiomas soportados | en |
| Licencia | MIT (repositorio); el parche `splash-1.9.2.patch` es Apache-2.0; el draft de 397B es MIT |
| Formato de pesos | GGUF (pesos base, no redistribuidos) + safetensors en el repo; draft DFlash2 |

## Arquitectura y entrenamiento

Este repositorio no contiene entrenamiento propio ni fine-tuning: es un método de despliegue sobre modelos base ajenos. El componente técnico es la integración de Inco AI Splash, un runtime que gestiona la memoria de Metal y transmite expertos en frío desde el SSD con un formato de staging y eviction. El parche en C++ ajusta `minimumWorkingSetMarginBytes` de 1 GiB a 512 MiB, añade desalojo basado en puntuación de uso (en lugar de ARC por defecto), prefetch especulativo de los expertos probables de la siguiente capa (`SPLASH_GUESSES=8` frente a 1 por defecto) y reduce el arena de lectura (`SPLASH_PLACES=128` frente a 320).

La decodificación especulativa usa un draft DFlash2. Para el 397B, el draft se construyó a partir de `ornith-ai/Ornith-1.5-397B-DFlash` con `convert-draft.py`, manteniendo los pesos reales de atención y MLP y poniendo las capas conv a identidad y el selector a cero. La verificación de sin pérdida se hizo con `--verify-rows all` frente a Splash stock (k=0), obteniendo salidas idénticas carácter a carácter en el 177B; el parche solo altera presupuesto de memoria, prefetch y desalojo, nunca la numerística.

## Capacidades

- Generación de texto en inglés con decodificación restringida por cuantización de 2 bits en expertos.
- Razonamiento y lógica: carga de trabajo de lógica a ~22 tok/s en el 177B.
- Código: ~30 tok/s en el 177B con la cuantización `Q2_0`.
- Matemáticas: ~21 tok/s en el 177B.
- Generación de JSON y tool calling: ~20 tok/s; admite llamadas a herramientas mediante el formato de chat compatible con OpenAI.
- Servidor OpenAI-compatible en `/v1/chat/completions` en `http://127.0.0.1:8791`.
- Decodificación especulativa con draft DFlash2 para reducir lecturas de expertos.
- Gestión de memoria por capas con eviction puntuada y prefetch de expertos.
- Ejecución sin pérdida verificada frente a Splash stock en el 177B.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Servir un MoE de 177B en un portátil con 16 GB para experimentación local: el repositorio permite ejecutar el modelo con Splash y el parche aplicado, con mediana de 21,6 tok/s en cargas de código, lógica y matemáticas.
- Prototipado de agentes con tool calling en local: el endpoint OpenAI-compatible expone `chat/completions` a ~20 tok/s para flujos de JSON y llamadas a funciones, suficiente para pruebas de integración sin depender de la nube.
- Evaluación de cuantizaciones 2-bit en MoE: comparar el comportamiento de `Q2_0` (2,40 bpw) frente a otras cuantizaciones midiendo tasa de expertos residentes y latencia en el mismo hardware.
- Benchmarking de streaming desde SSD: el modelo sirve como banco de pruebas para medir el efecto del prefetch (`SPLASH_GUESSES`) y del desalojo puntuado sobre la tasa de aciertos, con el límite físico `tok/s ≈ ancho de banda ÷ bytes/token`.
- Investigación sobre decodificación especulativa con drafts convertidos: la carpeta `draft-397b/` y `convert-draft.py` permiten reproducir el cableado de un draft DFlash2 degradado a draft plano para el 397B.
- Desarrollo de parches de runtime: el repositorio aporta el diff `splash-1.9.2.patch` aplicable sobre Splash para estudiar el presupuesto de memoria de Metal en Apple Silicon de 16 GB.
- Prueba de concepto de servir un 397B cuantizado en `IQ1_S` (82 GB) en 16 GB a ~4,6 tok/s, para validar que la arquitectura responde con coherencia aunque la velocidad quede muy por debajo de 20 tok/s.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica medidas de velocidad en tok/s obtenidas en un MacBook Air Mac17,4 con Apple M5 de 10 núcleos, 16 GB de RAM unificada y SSD interno (~5-6 GB/s secuencial durante decode).

Qwen3.8-Flash-Next 177B con cuantización `Q2_0` (ISTA-DASLab):

| Carga de trabajo | tok/s |
|---|---|
| código | ~30 |
| lógica | ~22 |
| matemáticas | ~21 |
| JSON / tool call | ~20 |
| prosa (texto libre) | ~15-17 |
| prompt de instrucciones largo | ~15 |
| mediana | 21,6 (Splash stock: 20,8) |

Ornith-1.5-397B con `IQ1_S` (82 GB):

| Métrica | Valor |
|---|---|
| Velocidad | ~4,6 tok/s |
| Expertos residentes | ~3 % |
| Lectura por token | ~1 GB |
| Límite de cómputo (sin espera de disco) | ~14 tok/s |

## Requisitos de hardware

- VRAM/RAM: caso de referencia con 16 GB de memoria unificada en un MacBook Air Mac17,4 (Apple M5, 10 núcleos: 4 de rendimiento y 6 de eficiencia), con `iogpu.wired_limit_mb = 11469`.
- GPU recomendadas: Apple Silicon con Metal; no se documentan GPU NVIDIA ni AMD en este repositorio.
- Almacenamiento: SSD interno con ~5-6 GB/s secuencial durante decode; la decodificación está limitada por el ancho de banda del SSD.
- Configuración de memoria: `--expert-memory 5980M`, `--ple-memory 64M`, `--gpu-share 85`, `--max-context 8160`, `--state-format bf16`, `--weights auto`.
- Variables de entorno: `SPLASH_GUESSES=8`, `SPLASH_SCORED=1`, `SPLASH_PLACES=128`.
- Despliegue: Inco AI Splash 1.9.2 (`brew install incoai/tap/splash`) con el parche en C++ aplicado y reconstruido (reutilizando el `.metallib` de Metal); servidor con API compatible OpenAI en el puerto 8791.
- Latencia y throughput estimados: mediana de 21,6 tok/s en el 177B y ~4,6 tok/s en el 397B; las cifras bajan cuando el Mac aplica throttling térmico.
- `--verify-rows` debe dejarse en `auto`; forzar `all` empeora el rendimiento en este hardware.
- El 397B requiere el draft en `draft-397b/` generado con `convert-draft.py`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en este hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (177B) | 177B (MoE) | 8160 tokens en la configuración documentada | ~21,6 tok/s mediana con `Q2_0` a 2,40 bpw | no disponible en la información | pesos en ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF |
| Ornith-1.5-397B | 397B (MoE) | no disponible | ~4,6 tok/s con `IQ1_S` de 82 GB | no disponible en la información | pesos en bartowski/Ornith-1.5-397B-GGUF |
| Splash stock 1.9.2 sin parche | — (runtime) | igual | ~20,8 tok/s mediana en el 177B | Apache-2.0 | incoai/splash |

No se han identificado otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización `Q2_0` deja los expertos en ~2 bits, lo que puede producir deslices puntuales a nivel de token (por ejemplo, un nombre de herramienta ligeramente incorrecto); es una propiedad de la cuantización, no del setup.
- El rendimiento depende de la carga: prosa y prompts largos caen a ~15 tok/s porque dispersan las activaciones entre muchos expertos y elevan las lecturas en frío.
- El 397B está limitado por cómputo a ~14 tok/s incluso sin espera de disco; los 20 tok/s son inalcanzables en este equipo.
- Las cifras caen con throttling térmico; son medidas representativas con temperatura 0 y respuestas de 400 tokens.
- El contexto máximo usado es de 8160 tokens; no se documentan ventanas mayores.
- Soporte de idiomas: únicamente inglés (`language: en`).
- El repositorio no redistribuye los pesos base; hay que descargarlos de sus repositorios respectivos y respetar sus licencias (no disponibles en esta información).
- El parche está acoplado a Splash 1.9.2 y a macOS 27.2.1 (26B131); cambios de versión pueden romper la aplicación del diff.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K); solo métricas de velocidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el ecosistema de terceros es mínimo.

## Enlaces

- Hugging Face: https://huggingface.co/organik-aile/large-moe-16gb-mac
- Inco AI Splash (runtime): https://github.com/incoai/splash
- Pesos 177B (Q2_0): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Pesos 397B (IQ1_S): https://huggingface.co/bartowski/Ornith-1.5-397B-GGUF
- Draft de referencia del 397B: https://huggingface.co/ornith-ai/Ornith-1.5-397B-DFlash
