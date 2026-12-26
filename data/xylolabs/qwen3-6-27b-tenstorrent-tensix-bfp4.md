# Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.6-27B-Tenstorrent-Tensix-BFP4 es una conversión cuantizada en bloque de punto flotante (block floating point, BFP) de Qwen/Qwen3.6-27B, empaquetada por Xylolabs para su ejecución en aceleradores Tensix de Tenstorrent (Wormhole y Blackhole). El modelo original es un modelo multimodal de 27 000 millones de parámetros con torre de visión y pipeline image-text-to-text; esta versión sustituye los pesos de atención, DeltaNet y MLP por formatos `bfloat4_b` o `bfloat8_b` propios de Tensix, manteniendo el resto en `bf16`.

La relevancia de esta ficha radica en que permite desplegar un modelo de 27B en NPUs de Tenstorrent con un empaquetado específico (`bfp4-packed/` y `bfp8-packed/`) y kernels de `tt-metal`/`ttnn`, sin pasar por GPU NVIDIA. La cuantización BFP4 ocupa 20,606 GB (frente a 32,770 GB de BFP8), con una divergencia media de KL de 0,03097 medida sobre 16 240 posiciones de WikiText-2 y Wikipedia en coreano; la variante BFP8 reduce esa KL a 0,00081.

El proyecto se publica bajo licencia Apache 2.0, igual que el modelo base, y no está afiliado a Tenstorrent Inc. Es una opción orientada a quien despliega sobre hardware Blackhole/Wormhole mediante `tensix-runner`, no a inferencia estándar en CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; pesos cuantizados en Tenstorrent Tensix (transformer con bloques DeltaNet y MLP según la model card) |
| Parametros totales | 27 000 millones (derivado del nombre Qwen3.6-27B; no verificable) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en atención, DeltaNet y MLP; resto `bf16`) y BFP8 (`bfloat8_b` en atención, DeltaNet y MLP; resto `bf16`) |
| Idiomas soportados | No disponible (la evaluación KL usa WikiText-2 en inglés y Wikipedia en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (`bfp4-packed/`, `bfp8-packed/`); descompactables a `bfp4-bf16` mediante `tensix-bfp-gptq` |

Notas adicionales: tamaño del repo 46,5 GB; pipeline `image-text-to-text`; biblioteca `transformers`; 20 descargas y 0 likes en el momento de la ficha.

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.6-27B, un modelo multimodal image-text-to-text con bloques de atención, DeltaNet y MLP. Sobre él, Xylolabs aplica una cuantización de punto flotante en bloque con precisión de 4 y 8 bits (`bfloat4_b`, `bfloat8_b`) apoyada en GPTQ y en kernels Tensix, manteniendo las capas restantes en `bf16`. El empaquetado `bfp4-packed/` ocupa 20,606 GB y el `bfp8-packed/` 32,770 GB.

La cuantización se evalúa en divergencia de Kullback-Leibler sobre 16 240 posiciones de WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat: KL media de 0,03097 para BFP4 y 0,00081 para BFP8. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO del modelo base en la información proporcionada; todas esas preguntas corresponden al autor original (Qwen), no a esta conversión.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline image-text-to-text).
- Procesamiento de imagen y texto combinados: la model card indica ejecución `--image` en Blackhole con `tensix-runner` v0.2.0 o superior.
- Encodificación/decodificación con bloques DeltaNet, presentes en Qwen3.6-27B según la descripción del proyecto.
- Inferencia sobre NPUs Tenstorrent Blackhole p300c y TT-QuietBox 2, con paralelismo tensorial TP2 y TP4.
- Soporte de cuantización selectiva BFP4/BFP8 con descompactado a BF16 mediante `tensix-bfp-gptq`.
- Compatibilidad con `transformers` como librería declarada, si bien la decodificación de referencia documentada es `tensix-runner`.

No se mencionan capacidades explícitas de tool calling, function calling, modo agente ni razonamiento multi-paso en la información disponible; deben consultarse en la documentación del modelo base Qwen3.6-27B.

## Casos de uso

- Despliegue en placas TT-QuietBox 2 con Blackhole: el paquete `bfp4-packed/` ocupa 20,606 GB y permite cargar el modelo en 1, 2 o 4 chips con TP2/TP4, con rendimiento de decodificación de 21,10 tok/s a 1 chip y 49,29 tok/s a 4 chips en batch 1.
- Evaluación de calidad de cuantización en entornos de investigación: el proyecto publica una KL media sobre 16 240 posiciones (WikiText-2 y Wikipedia coreana) que permite comparar BFP4 con BFP8 y con el modelo en `bf16` antes de pasar a producción.
- Prototipado multimodal en NPUs: el pipeline image-text-to-text y la opción `--image` de `tensix-runner` v0.2.0 permiten hacer pruebas de visión-lenguaje sin GPU NVIDIA.
- Investigación en eficiencia energética: la model card aporta J/token (3,561 J/tok con BFP4 y 1 chip; 6,116 J/tok con BFP8 y TP2) y potencia media (78–275,6 W), útiles para comparar coste por token frente a soluciones CUDA.
- Integración con agentes de código: el propio autor recomienda usar un agente para lanzar `tensix-runner run` sobre el paquete descargado, lo que sirve como patrón de despliegue reproducible en entornos de investigación.
- Evaluación de la familia Qwen3.6 en hardware no NVIDIA: permite comprobar la paridad de salida (greedy-32) frente a `transformers`, con coincidencia exacta 32/32 en BFP4 TP4 y BFP8 TP2/TP4 y `layer PCC >= 0,999976`.
- Estudio de cuantización en bloque frente a INT4/FP8: la disponibilidad simultánea de `bfp4-packed/` y `bfp8-packed/` con tamaños y KL documentados facilita comparaciones controladas.

## Benchmarks y rendimiento

Rendimiento de inferencia publicado por el autor sobre Tenstorrent Blackhole (TT-QuietBox 2), p300c con límite de 180 W, batch 1, decodificación trazada sin MTP:

| Variante | Chips | pp512 | tg128 | d4096 | Steady | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.005,91 | 21,10 | 20,71 | 21,91 | 78,0 | 3,561 |
| `bfp4-packed/` (TP2) | 2 | 1.166,74 | 31,32 | 30,68 | 33,15 | 143,0 | 4,314 |
| `bfp4-packed/` (TP4) | 4 | 2.155,57 | 49,29 | 48,28 | 52,60 | 264,0 | 5,019 |
| `bfp8-packed/` (TP2) | 2 | 1.351,39 | 23,15 | 22,85 | 24,02 | 146,9 | 6,116 |
| `bfp8-packed/` (TP4) | 4 | 2.017,48 | 38,44 | 38,00 | 40,36 | 275,6 | 6,829 |

Métricas de calidad de la cuantización (KL media sobre 16 240 posiciones, WikiText-2 test y Wikipedia en coreano, plain y chat-templated):

| Variante | Tamaño (GB, empaquetado) | KL media |
|---|---:|---:|
| Xylolabs BFP4 (`bfp4-packed/`) | 20,606 | 0,03097 |
| Xylolabs BFP8 (`bfp8-packed/`) | 32,770 | 0,00081 |

Notas: `greedy-32` coincide con `transformers` (`31+1/32` en 1 chip BFP4 y en BFP4 TP2; `32/32` exacto en BFP4 TP4 y en BFP8 TP2/TP4, con `layer PCC >= 0,999976`). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM no aplica: el modelo está empaquetado para NPUs Tenstorrent Tensix (Wormhole y Blackhole), no para GPU.
- Espacio en disco: 46,5 GB de repositorio completo; el paquete BFP4 ocupa 20,606 GB y el BFP8 32,770 GB.
- Hardware objetivo: Blackhole p300c, TT-QuietBox 2 con 1, 2 o 4 chips (TP1/TP2/TP4) y, según la model card, Wormhole.
- Limitación de potencia: Blackhole p300c con límite de placa de 180 W; consumo medido de 78 W (1 chip, BFP4) a 275,6 W (4 chips, BFP8).
- Software: `tensix-runner` (fuente del 15 al 19 de diciembre de 2026), `tensix-kernels` (14 al 17 de diciembre de 2026), TT-NN 0.83.0; para imagen, `tensix-runner` v0.2.0 o superior.
- Despliegue: descarga con `hf download` restringiendo al subdirectorio `bfp4-packed/*`; ejecución con `tensix-runner run`; descompactado a BF16 con `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack ...`).
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Rendimiento esperado: 21,10 tok/s (128 tokens generados) en BFP4 con 1 chip; hasta 49,29 tok/s con TP4 en BFP4. No se dispone de latencias en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-27B-Tenstorrent-Tensix-BFP4 (esta ficha) | 27B (nombre) | no disponible | 21,10 tok/s (tg128, 1 chip); KL 0,03097 | Apache 2.0 | Tenstorrent Blackhole/Wormhole | Hugging Face, 20 descargas |
| Qwen3.6-27B-Tenstorrent-Tensix-BFP8 (misma autora) | 27B (nombre) | no disponible | 23,15 tok/s (TP2); KL 0,00081 | Apache 2.0 | Tenstorrent Blackhole | Hugging Face (mismo repositorio) |
| Qwen/Qwen3.6-27B (base) | 27B (nombre) | no disponible | no disponible | Apache 2.0 | GPU/CPU convencional | Hugging Face |
| Qwen3.6-27B-Tenstorrent-Tensix (repo referenciado en la model card) | 27B (nombre) | no disponible | no disponible | Apache 2.0 | Tenstorrent | Hugging Face |

Observación: la comparativa se limita a variantes del mismo modelo base y a la versión BFP8, ya que la información disponible no incluye otros modelos de la misma categoría ejecutables en Tensix.

## Limitaciones y advertencias

- La cuantización BFP4 introduce divergencia: KL media 0,03097 frente a 0,00081 de BFP8; en greedy-32, BFP4 TP1 y TP2 no logran coincidencia exacta (31+1/32) frente a 32/32 exacto de BFP4 TP4 y BFP8.
- El rendimiento está documentado únicamente con batch 1 y decodificación trazada sin MTP; no hay datos de throughput con batch grande ni de contexto largo.
- El repositorio tiene 20 descargas y 0 likes, lo que indica muy poca validación comunitaria; el proyecto es independiente y no está respaldado por Tenstorrent Inc.
- Licencia Apache 2.0 con modificaciones registradas en `NOTICE`; la redistribución debe mantener avisos y dicha nota.
- No hay información sobre sesgos, tasas de alucinación ni cobertura idiomática verificada; el alcance de la evaluación KL se reduce a WikiText-2 y Wikipedia en coreano.
- Se desconoce la longitud de contexto máxima y el número de parámetros activos; el nombre «27B» no ha sido verificado por el autor de la ficha.
- Requiere kernels y versiones específicas de `tensix-runner`/`tensix-kernels` y TT-NN 0.83.0; la compatibilidad con versiones anteriores no está confirmada.
- Las imágenes (`--image`) exigen `tensix-runner` v0.2.0 o posterior; las versiones previas pueden no soportarlas.
- Terminología: Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.; este proyecto no está afiliado a dicha empresa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de referencia citado por el autor: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.6-27b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Cuantización y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks: BENCHMARKS.md dentro del repositorio de Hugging Face (no se proporciona URL directa)
- Licencia del proyecto: LICENSE en el repositorio (no se proporciona URL directa)
