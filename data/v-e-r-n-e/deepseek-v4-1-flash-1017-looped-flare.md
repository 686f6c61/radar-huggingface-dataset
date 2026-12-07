# v-e-r-n-e/DeepSeek-V4.1-Flash-1017-Looped-FLARE

## Resumen

DeepSeek-V4.1-Flash-1017-Looped-FLARE es una exportación precompilada y lista para servir del modelo base DeepSeek-V4.1-Flash-1017 (un MoE de 552B parámetros según la model card), adaptada con los loop adapters de profundidad recurrente de Jason Titus. La publica el usuario v-e-r-n-e como un "core" nativo para el runtime NVIDIA Flare, compilado específicamente para el target de hardware `gb202-tp4` (cuatro RTX PRO 6000 Blackwell). No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue con pesos fusionados y grafos CUDA estáticos.

El artefacto incluye 197 grafos CUDA estáticos para SM120, expertos MXFP4 compartidos por puntero y decodificación especulativa MTP (DSpark K=7). Ofrece dos ramas: `main` con profundidad T=3 orientada a código y algoritmos, y `r5a300-t2` con profundidad T=2 orientada a uso general y tool calling.

Es relevante porque demuestra un patrón de empaquetado de inferencia de gran escala (565 GB de repo) hardware-locked, con requisitos estrictos de VRAM y RAM, y porque publica cifras de throughput y benchmarks específicos del stack Flare frente a vLLM. No obstante, el número de parámetros reportado en safetensors (24.086.553) es incoherente con el tamaño del repo y con la descripción del modelo base, lo que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con profundidad recurrente (looped); runtime NVIDIA Flare con grafos CUDA estáticos SM120 |
| Parametros totales | 552B según la model card del modelo base; safetensors reporta 24.086.553 (dato incoherente, ver limitaciones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona 15.5M KV tokens como límite de caché global, no como ventana por petición) |
| Tipos de cuantizacion | MXFP4 para expertos (según model card); tag `8-bit` en Hugging Face |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (core compilado para Flare, ~477 GB de descarga) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 552B parámetros (DeepSeek-V4.1-Flash-1017) al que se le aplican loop adapters de profundidad recurrente: en lugar de apilar capas nuevas, se reutilizan bloques con un número configurable de iteraciones (T=2 o T=3) y un coeficiente de bucle LoopCD (`ω=0.3` en `main`, `ω=0.0` en `r5a300-t2`). Los adapters proceden de Jason Titus (`sliderforthewin/Looped-DeepSeek-V4.1-Flash`) y los identificadores de checkpoint son `v41-000060` y `R5-A@300`.

El artefacto publicado no entrena el modelo, sino que lo empaqueta para inferencia: 197 grafos CUDA estáticos para SM120, expertos MXFP4 compartidos por puntero (solo +4 MiB de pesos extra para T=3), caché KV sin crecimiento global (15.5M tokens) y decodificación especulativa MTP stock con K=7 y retención de profundidad-1 del 95.2%. La compilación se hace "sin forks de Rust de Flare", según la model card, sobre el contenedor oficial `ghcr.io/local-inference-lab/flare`.

## Capacidades

- Generación de texto y razonamiento general (rama `r5a300-t2`, con 100% en AIME según la model card).
- Generación de código y algoritmos (rama `main`, orientada a coding pesado).
- Tool calling / function calling (BFCL 88% en `main` con 92% en funciones; 98.0% en `r5a300-t2`).
- Razonamiento multi-step y agentes (la rama `r5a300-t2` se describe como "generalist & tools").
- Decodificación especulativa MTP con verificación adaptativa (`--mtp-draft-tokens 7`, `--mtp-adaptive-verification`).
- Capacidades multilingües: no disponible.
- Visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en producción: la rama `main` reporta 87.9% en LiveCodeBench `all33` y 84.6% en `R13`, lo que la hace adecuada para asistentes de programación y revisión de parches en pipelines internos.
- Razonamiento algorítmico y matemático: la rama `r5a300-t2` alcanza 100% en AIME según la model card, útil para resolución de problemas y verificación formal en entornos de investigación.
- Agentes con tool calling: con BFCL 98.0% en `r5a300-t2`, encaja en orquestadores que encadenan APIs y funciones externas.
- Servicio de alto throughput: las cifras C8 de 743.3 tok/s (`main`) y 870.4 tok/s (`r5a300-t2`) sobre 4× RTX PRO 6000 permiten atender concurrencia media-alta en un solo nodo.
- Evaluación comparativa de runtimes: sirve como referencia reproducible para medir Flare frente a vLLM (169.0 C1 / 359.2 C8 en stock vLLM T=1) en el mismo hardware.
- Investigación sobre profundidad recurrente: permite experimentar con T=2 frente a T=3 y con LoopCD sin reentrenar, comparando macro de 4 tareas (91.7% vs 96.8%).
- Despliegue on-premise con hardware fijo: al estar hardware-locked a `gb202-tp4`, es apto para clústeres con cuatro RTX PRO 6000 Blackwell y NVMe Gen5.

## Benchmarks y rendimiento

Datos publicados en la model card (hardware: 4× RTX PRO 6000 Blackwell):

| Metrica | `main` (T=3) | `r5a300-t2` (T=2) | Stock vLLM T=1 | Stock Flare T=1 |
|---|---|---|---|---|
| LiveCodeBench `all33` | 87.9% | 78.8% | 75.8% | 75.8% |
| LiveCodeBench `R13` | 84.6% | 69.2% | no disponible | no disponible |
| Macro 4 tareas | 91.7% | 96.8% | no disponible | 94.2% |
| BFCL | 88% (92% fn) | 98.0% | no disponible | no disponible |
| C1 (tok/s) | 324.3 | 314.1 | 169.0 | 444.6 |
| C8 (tok/s) | 743.3 | 870.4 | 359.2 | 1,036.9 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM: 4× NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GB cada una), configuración `gb202-tp4` obligatoria.
- RAM de host: ≥320 GB (recomendado 384 GB; 188.8 GiB de tablas Engram residentes en RAM y 98 GiB de caché de prefijos).
- Disco: ~480 GB en NVMe (arranque en ~100 s sobre Gen5 NVMe).
- No cabe en GPUs de consumo (RTX 4090, 5090, etc.) ni en configuraciones de 1-2 GPUs.
- Despliegue: contenedor oficial `ghcr.io/local-inference-lab/flare` (probado en `f705086b`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en este artefacto.
- Throughput: 324.3 tok/s C1 y 743.3 tok/s C8 en `main`; 314.1 / 870.4 en `r5a300-t2`.
- Para otros recuentos de GPUs Blackwell (p. ej. 8× PRO 6000) hay que recompilar desde el repositorio `ds41flash1017-looped`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Looped-FLARE (`main`) | 552B (MoE, según model card) | no disponible | MIT | Hugging Face, hardware-locked | T=3, orientado a código, LCB 87.9% |
| DeepSeek-V4.1-Flash-1017-Looped-FLARE (`r5a300-t2`) | 552B (MoE, según model card) | no disponible | MIT | Hugging Face, hardware-locked | T=2, orientado a tools, BFCL 98.0% |
| DeepSeek-V4.1-Flash-1017 (base) | 552B (MoE, según model card) | no disponible | MIT | Hugging Face | Sin loop adapters; referencia T=1 |
| DeepSeek-V4.1-Flash-1017-Looped (adapters de Jason Titus) | 552B (MoE, según model card) | no disponible | no disponible | Hugging Face (`sliderforthewin/...`) | Solo adapters, requiere runtime propio |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Incoherencia de parámetros: safetensors reporta 24.086.553 parámetros frente a los 552B descritos en la model card y un repo de 565 GB; hay que verificar antes de cualquier uso en producción.
- Hardware-locked: solo funciona en la configuración `gb202-tp4` (4× RTX PRO 6000 Blackwell); no es portable a otras GPUs sin recompilar.
- Requisitos de host muy altos (≥320 GB RAM, ~480 GB NVMe Gen5), lo que limita su despliegue a infraestructura dedicada.
- Repo de 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni evidencia de reproducibilidad independiente.
- La model card incluye una clave de firma pública y flags `--dangerously-approve-key` / `--dangerously-accept-publisher`; conviene revisar el modelo de confianza antes de aceptarlos.
- Idiomas soportados no documentados; riesgo de comportamiento degradado fuera de los idiomas del modelo base.
- Riesgo de alucinación no cuantificado en la información disponible.
- Licencia MIT declarada, pero conviene verificar la cadena de licencias del modelo base y de los adapters de terceros.
- Las cifras de benchmarks provienen del propio autor y no de una evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/v-e-r-n-e/DeepSeek-V4.1-Flash-1017-Looped-FLARE
- Write-up y logs: https://verne.sh/looped-deepseek-v41-flare/
- Receta y benchmarks: https://github.com/v-e-r-n-e/ds41flash1017-looped
- Loop adapters de Jason Titus: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Blog de Jason Titus: https://blog.tiltastech.com/projects/looped-deepseek-v41-recurrent-depth/
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Runtime NVIDIA Flare: https://ghcr.io/local-inference-lab/flare
