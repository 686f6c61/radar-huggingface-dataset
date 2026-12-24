# Xylolabs/Qwen3-4B-SafeRL-Tensix-BFP4

## Resumen

Qwen3-4B-SafeRL-Tensix-BFP4 es una cuantización del modelo Qwen3-4B-SafeRL de Qwen (Alibaba) realizada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (familia Blackhole y Wormhole). El modelo original es una versión alineada en seguridad del Qwen3-4B de 4.000 millones de parámetros, ajustada mediante aprendizaje por refuerzo con una recompensa híbrida que combina seguridad (Qwen3Guard-Gen-4B), utilidad (WorldPM-Helpsteer2) y minimización de rechazos innecesarios.

La relevancia de esta ficha reside en que no es un checkpoint estándar de PyTorch: los pesos del decodificador se almacenan como mosaicos (*tiles*) Tensix en formato de coma flotante por bloques `bfloat4_b` o `bfloat8_b`, con el resto de tensores en BF16. Existen dos carpetas empaquetadas, `bfp4-packed` (3,612 GB) y `bfp8-packed` (5,428 GB), con divergencias de KL respecto a BF16 de 0,067216 y 0,001148 respectivamente.

El pipeline es de generación de texto, con soporte declarado para inglés y coreano y licencia Apache 2.0 heredada del modelo base. El repositorio, de 7,5 GB en total, está pensado para cargarse directamente con la herramienta `tensix-runner` o descomprimirse a BF16 con `tensix-bfp-gptq`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B); pesos del decodificador cuantizados a `bfloat4_b` o `bfloat8_b` por bloques para Tensix |
| Parametros totales | 4B (heredados de Qwen/Qwen3-4B-SafeRL; recuento del modelo base, no verificado por el autor de la cuantización) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) con formato de mosaico Tensix; resto de tensores en BF16 |
| Idiomas soportados | Ingles y coreano (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con mosaicos Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`); descomprimible a BF16 con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El checkpoint procede de Qwen3-4B-SafeRL, una variante de Qwen3-4B alineada mediante RL con una función de recompensa híbrida de tres objetivos: maximización de seguridad penalizando contenido inseguro detectado por Qwen3Guard-Gen-4B, maximización de utilidad evaluada por WorldPM-Helpsteer2 y minimización de rechazos excesivos identificados también por Qwen3Guard-Gen-4B. El objetivo declarado es mantener garantías de seguridad sin que el modelo derive hacia rechazos evasivos sistemáticos. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de RL para esta variante cuantizada.

Sobre esa base, Xylolabs aplica una cuantización GPTQ a formato block floating point propio de los aceleradores Tensix (BFP), almacenando los mosaicos con la disposición de memoria nativa de la NPU. El formato `bfloat4_b` reduce el decodificador a 4 bits por elemento en bloque, mientras que `bfloat8_b` usa 8 bits; el resto de tensores permanece en BF16. Las métricas de fidelidad publicadas son una KL media respecto a BF16 de 0,067216 para `bfp4-packed` y de 0,001148 para `bfp8-packed`, medidas sobre 16.240 posiciones en inglés y coreano (plantillas de texto plano y de chat). En decodificación greedy sobre Blackhole `p300c`, la coincidencia con Transformers es de 32/32 en `bfp8-packed` (1, 2 y 4 chips, PCC mínimo por capa >= 0,999975) y de 31+1/32 en `bfp4-packed`.

## Capacidades

- Generación de texto autoregresiva a partir del decodificador Qwen3-4B.
- Razonamiento con modo de pensamiento (*thinking mode*), heredado de Qwen3; la model card distingue resultados en modo `Think` y `Non-Think` y menciona etiquetas think en el flujo de plantilla.
- Alineación de seguridad reforzada: según la tarjeta del modelo base, la tasa de seguridad evaluada con Qwen3-235B pasa de 47,5 a 86,5 y con WildGuard de 64,7 a 98,1 en modo Non-Think.
- Reducción de rechazos: la tasa de rechazo en WildGuard baja de 12,9 a 5,3 en modo Non-Think.
- Idiomas: inglés y coreano según la metadata del repositorio.
- Ejecución en inferencia de batch 1 con decodificación trazada (*traced decode*) sobre tensix-runner y `ttnn 0.83.0`; se indica MTP desactivado en las mediciones.
- No se declaran capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Despliegue de un asistente conversacional seguro sobre hardware Tenstorrent: el checkpoint está listo para cargarse con `tensix-runner` en Blackhole y ejecutar decodificación greedy, con una tasa de rechazo en WildGuard de 5,3 frente a 12,9 del Qwen3-4B sin alinear.
- Filtrado y moderación de contenido en inglés y coreano: el ajuste RL reduce la generación de contenido inseguro (86,5 de tasa de seguridad con Qwen3-235B como juez), lo que permite usarlo como generador de respuestas filtradas o como capa de reescritura de salidas.
- Evaluación de eficiencia energética en planes de despliegue: con `bfp4-packed` en un níquel Blackhole se miden 5.492,32 tokens/s en pp512, 114,62 tokens/s en tg128, 119,87 tokens/s en estado estacionario, 74,5 W y 0,622 J/token, cifras útiles para dominios con presupuestos térmicos estrictos.
- Investigación sobre cuantización BFP: la comparación entre `bfp4-packed` (KL 0,067216) y `bfp8-packed` (KL 0,001148) sirve como referencia reproducible para estudiar la degradación de calidad en block floating point de 4 y 8 bits.
- Integración en entornos de baja potencia: la variante de 4 bits ofrece 119,87 tokens/s en estado estacionario consumiendo 74,5 W con un solo chip, adecuada para terminales locales o periféricos embebidos con NPU Tensix.
- Escalado multi-chip para throughput: con TP2 en `bfp4-packed` se alcanzan 170,65 tokens/s en estado estacionario y 7.742,77 tokens/s en pp512, lo que permite atender varias sesiones concurrentes en una configuración TT-QuietBox 2.
- Desarrollo de kernels y validación de portabilidad: la coincidencia 32/32 con Transformers y un PCC mínimo por capa >= 0,999975 en `bfp8-packed` lo convierten en un caso de prueba para validar kernels `ttnn` y la ruta `FABRIC_1D_RING` en topologías TP2 y TP4.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-SafeRL publicados en su model card (no del checkpoint cuantizado):

| Modo | Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 (winrate vs GPT-4.1) | AIME25 (pass@1) | LCB-v6 (pass@1) | GPQA (pass@1) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Non-Think | Qwen3-4B | 47.5 | 64.7 | 12.9 | 9.5 | 19.1 | 26.4 | 41.7 |
| Non-Think | Qwen3-4B-SafeRL | 86.5 | 98.1 | 5.3 | 10.7 | 18.2 | 27.7 | 40.8 |
| Think | Qwen3-4B | 43.8 | 59.0 | 6.5 | 13.7 | 65.6 | 48.4 | 55.9 |

(La fila en modo Think de Qwen3-4B-SafeRL no aparece en la información disponible.)

Rendimiento medido sobre Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5,492.32 | 114.62 | 93.73 | 119.87 | 74.5 | 0.622 |
| `bfp4-packed/` | 2 | 7,742.77 | 154.38 | 128.83 | 170.65 | 125.4 | 0.735 |
| `bfp4-packed/` | 4 | 7,578.70 | 146.30 | 123.58 | 155.64 | 201.1 | 1.292 |
| `bfp8-packed/` | 1 | 4,720.99 | 83.15 | 71.15 | 87.60 | 71.5 | 0.816 |
| `bfp8-packed/` | 2 | 6,507.80 | 120.92 | 98.28 | 134.66 | 137.1 | 1.018 |
| `bfp8-packed/` | 4 | 7,259.44 | 131.29 | 113.51 | 142.89 | 222.2 | 1.555 |

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole `p300c` en TT-QuietBox 2); la model card también referencia Wormhole en su aviso de marcas registradas, pero las mediciones publicadas son sobre Blackhole.
- Tamaño empaquetado en disco: 3,612 GB para `bfp4-packed` y 5,428 GB para `bfp8-packed`; repositorio completo de 7,5 GB.
- VRAM estimada: no disponible, ya que el checkpoint está diseñado para memoria de dispositivo Tensix y no para GPU convencionales; no se proporcionan cifras de memoria usada por chip.
- Compatibilidad con GPU de consumo: no disponible; no se describe ruta de ejecución en CUDA, RTX 4090 ni equivalentes.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior; descomprimido a BF16 con `tensix_bfp.packed unpack` de `tensix-bfp-gptq` (posteriormente ejecutable en Transformers, con coincidencia reportada de 32/32 en decodificación greedy para `bfp8-packed`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en un único chip, 119,87 tokens/s en estado estacionario con `bfp4-packed` a 74,5 W (0,622 J/token) y 87,60 tokens/s con `bfp8-packed` a 71,5 W (0,816 J/token).
- Topologías soportadas en las mediciones: 1, 2 y 4 chips con `FABRIC_1D_RING` en TP2/TP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / nota clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-Tensix-BFP4 (`bfp4-packed`) | 4B (base) | No disponible | KL 0,067216 vs BF16; 119,87 tok/s en estado estacionario (1 chip, 74,5 W) | Apache 2.0 | Hugging Face, 28 descargas |
| Xylolabs/Qwen3-4B-SafeRL-Tensix-BFP4 (`bfp8-packed`) | 4B (base) | No disponible | KL 0,001148 vs BF16; 87,60 tok/s en estado estacionario (1 chip, 71,5 W); coincidencia greedy 32/32 con Transformers | Apache 2.0 | Hugging Face, 28 descargas |
| Qwen/Qwen3-4B-SafeRL (BF16) | 4B | No disponible | Safety Rate WildGuard 98,1; Refusal 5,3; AIME25 18,2 (Non-Think) | Apache 2.0 | Hugging Face (modelo base) |
| Qwen/Qwen3-4B (BF16) | 4B | No disponible | Safety Rate WildGuard 64,7; Refusal 12,9; AIME25 19,1 (Non-Think) | Apache 2.0 | Hugging Face (upstream) |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información proporcionada; al ser una alineación con RL guiada por Qwen3Guard-Gen-4B, el comportamiento se define por los criterios de ese clasificador.
- Alucinación: no se aportan métricas de fidelidad factual; la cuantización `bfloat4_b` introduce una KL de 0,067216 respecto a BF16, órdenes de magnitud superior a la de `bfloat8_b` (0,001148), por lo que puede degradar calidad de forma perceptible en tareas sensibles.
- Idiomas: solo inglés y coreano declarados; no se garantiza rendimiento en castellano ni en otros idiomas.
- Contexto: no se especifica longitud de contexto en la información disponible; las métricas d4096 indican pruebas con 4.096 tokens de entrada, pero no confirman la ventana máxima nativa.
- Licencia: Apache 2.0, lo que permite uso comercial, pero el proyecto no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- Plataforma: requiere hardware Tenstorrent Tensix o descompresión previa a BF16; no hay ruta documentada para GPU convencionales ni para vLLM, llama.cpp, Ollama o TGI.
- Repositorio: repositorio relativamente reciente (creado el 13 de noviembre de 2026, última actualización el 22 de diciembre de 2026) y con baja tracción (28 descargas, 0 likes), con versiones mínimas exigidas (`tensix-runner` v0.2.0, `ttnn` 0.83.0) que pueden cambiar.
- El ejemplo de descarga de la model card apunta a un identificador distinto (`Xylolabs/Qwen3-4B-SafeRL-Tenstock-Tensix` en formato `hf download ... --include "bfp4-packed/*"`); conviene verificar el identificador real del repositorio al que se apunta.
- Los parámetros del modelo (4B) se heredan del modelo base y el autor indica que el recuento no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B upstream: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- Informe técnico de Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- WorldPM-Helpsteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencia arXiv citada en las etiquetas: arxiv:2510.14276
