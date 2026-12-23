# Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4

## Resumen

`Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4` es una cuantización de los pesos de `ibm-granite/granite-4.2-30b` (IBM Granite 4.2, 30 000 millones de parámetros) preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo: es un checkpoint derivado del modelo base de IBM, con las matrices de atención y MLP cuantizadas en formato de bloque `bfloat4_b` (BFP4, block floating point de 4 bits) y el resto de parámetros en BF16.

El objetivo es doble: reducir el espacio de pesos a 17,658 GB empaquetados y adaptar el layout al formato que consumen los NPUs Tensix a través de la pila `tt-metal`/`ttnn` y del runtime `tensix-runner`. La cuantización se ha validado con una divergencia media de KL de 0,09391 frente a BF16 sobre 16 216 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en modo plano y con plantilla de chat.

Su relevancia es práctica: permite servir un modelo de 30B en hardware que no es GPU (Blackhole `p300c`, TT-QuietBox 2) con un throughput medido de 10,17 tok/s sostenidos en un chip y 14,09 tok/s en cuatro chips, con 65,2 W y 183,7 W de consumo respectivamente. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base IBM Granite 4.2); pesos cuantizados para NPU Tenstorrent Tensix |
| Parametros totales | 30B (según el nombre del modelo base; recuento de parámetros del repo sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`, block floating point de 4 bits) en atención y MLP; resto en BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (`bfp4-packed/`), 17,658 GB; desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es `ibm-granite/granite-4.2-30b`, un transformer denso de 30B parámetros de la familia Granite de IBM. Esta ficha no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; esos datos corresponden a la model card de IBM y no están disponibles en la información proporcionada.

La contribución técnica de esta versión es la cuantización BFP4 orientada a Tensix. Las capas de atención y MLP se almacenan en `bfloat4_b` (bloques con exponente compartido y mantisa de 4 bits) y el resto de tensores permanece en BF16. El pipeline de cuantización y empaquetado se publica en `XylolabsInc/tensix-bfp-gptq` (`pack_tensix.py`, `verify_grid.py`), con utilidades para desempaquetar a BF16 (`python -m tensix_bfp.packed unpack`). La ejecución se realiza con `tensix-runner` (v0.2.0 o posterior) sobre `tt-metal`/`ttnn` 0.83.0, con soporte de tensor parallelism TP2 y TP4 (TP4 usa `FABRIC_1D_RING`) y decodificación trazada en modo eager. La cuantización se evaluó con una métrica de divergencia KL media de 0,09391 frente a BF16 sobre 16 216 posiciones de inglés y coreano.

## Capacidades

- Generación de texto en 12 idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Razonamiento y conversación multi-turno mediante plantilla de chat (la evaluación KL incluye modo chat-templated).
- Capacidades heredadas del modelo base Granite 4.2 de 30B: generación de código, matemáticas y tareas de instrucción general (no se detallan en la información proporcionada).
- Ejecución sobre NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner` y `oTensix` (este último sirve el modelo como `granite4.2:30b`).
- Soporte de tensor parallelism (TP2, TP4) para escalar en varias chips Blackhole.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en NPUs Tenstorrent en lugar de GPU: desplegar un modelo de 30B en Blackhole `p300c` (TT-QuietBox 2) con 10,17 tok/s sostenidos en un chip y 65,2 W, útil en entornos con restricciones de potencia o sin acceso a GPUs NVIDIA.
- Escalado horizontal con tensor parallelism: usar TP2 o TP4 en `tensix-runner` para pasar de 10,17 a 13,31 y 14,09 tok/s sostenidos respectivamente, con un coste energético de 7,772 y 13,030 J/tok.
- Asistentes multilingües: el modelo cubre 12 idiomas, incluidos español, alemán, francés, japonés, árabe, checo, italiano, coreano, neerlandés y chino, lo que permite atender usuarios en varios idiomas con un único checkpoint.
- Evaluación de cuantización BFP4: servir como referencia reproducible para medir el impacto de la cuantización de 4 bits en un modelo de 30B, con la métrica KL publicada (0,09391) y el script `verify_grid.py`.
- Investigación en hardware alternativo: comparar throughput y eficiencia energética (J/tok) de Tensix frente a GPU en cargas de decodificación con contexto largo (tg128 con d=4096: 9,80 tok/s en un chip, 13,44 tok/s en cuatro).
- Integración en pipelines de generación de texto: al exponerse vía `oTensix` como `granite4.2:30b`, puede conectarse a servicios compatibles con la API de generación de texto para tareas de resumen, redacción o extracción de información.
- Prototipado de despliegues de bajo consumo: el perfil de 65,2 W por chip en decodificación lo hace apto para entornos edge o de laboratorio donde el presupuesto térmico es limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de inferencia en hardware Tenstorrent Blackhole `p300c` (batch 1, decodificación trazada plana, MTP desactivado, `ttnn` 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.338,00 | 10,20 | 9,80 | 10,17 | 65,2 | 6,410 |
| `bfp4-packed/` | 2 | 1.905,20 | 13,38 | 12,73 | 13,31 | 103,4 | 7,772 |
| `bfp4-packed/` | 4 | 1.924,94 | 14,16 | 13,44 | 14,09 | 183,7 | 13,030 |

Condiciones de medida: TP2/TP4 sobre `tensix-runner` (fuente de 2026-12-19) a 180 W TDP, paridad eager-traced 32/32; en un chip, valores idénticos al pre-pack sobre fuente de 2026-12-12 a 125 W TDP (31+1/32). Divergencia media KL frente a BF16: 0,09391 sobre 16 216 posiciones.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para NPUs Tenstorrent Tensix (Wormhole y Blackhole), no para GPU.
- Tamaño en disco: 17,7 GB de repositorio; carpeta `bfp4-packed/` de 17,658 GB empaquetada.
- GPU recomendadas: no disponible (no es un checkpoint para GPU; el formato `bfloat4_b` empaquetado requiere `tensix-runner`). Puede desempaquetarse a BF16 con `python -m tensix_bfp.packed unpack`, pero no se detallan requisitos de VRAM para esa ruta.
- Hardware objetivo: Blackhole `p300c` (TT-QuietBox 2) con 1, 2 o 4 chips; también Wormhole según la model card.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o posterior) y `oTensix` (sirve el modelo como `granite4.2:30b`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,17 tok/s sostenidos en 1 chip (65,2 W), 13,31 tok/s en 2 chips (103,4 W) y 14,09 tok/s en 4 chips (183,7 W); prefill pp512 de 1.338 a 1.925 tok/s según el número de chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4` | 30B | no disponible | BFP4 empaquetado para Tensix (Wormhole, Blackhole) | Apache 2.0 | Hugging Face (36 descargas, 0 likes) |
| `ibm-granite/granite-4.2-30b` | 30B | no disponible | BF16 (modelo base) | Apache 2.0 | Hugging Face (modelo oficial de IBM) |
| Otras cuantizaciones de Granite 4.2 30B (GGUF/AWQ/GPTQ) | 30B | no disponible | GGUF, cuantizaciones estándar para GPU/CPU | Apache 2.0 (heredada) | no disponible en la información proporcionada |

La comparación directa con alternativas de la misma categoría (mismo tamaño o misma tarea) no está disponible en la información proporcionada. La diferencia clave frente al modelo base es el formato: BFP4 empaquetado para Tensix, con una divergencia KL media de 0,09391 frente a BF16.

## Limitaciones y advertencias

- Es un proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El checkpoint solo es ejecutable con la pila de Xylolabs (`tensix-runner` v0.2.0+, `tt-metal`/`ttnn` 0.83.0); no es un checkpoint estándar de `transformers` para GPU, pese a figurar con la librería `transformers` en los metadatos.
- La cuantización BFP4 introduce una divergencia media de KL de 0,09391 frente a BF16; no se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) que cuantifiquen el impacto en tareas concretas.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 30B procede del nombre del modelo base.
- No se dispone de datos sobre longitud de contexto, sesgos conocidos, riesgo de alucinación ni comportamiento en los 12 idiomas declarados.
- La licencia Apache 2.0 permite uso comercial, pero los cambios respecto al modelo base se documentan en `NOTICE`; conviene revisarlo antes de redistribuir.
- El rendimiento medido (10-14 tok/s en decodificación) es bajo para cargas interactivas de producción; el throughput de prefill (1.338-1.925 tok/s) es el punto fuerte.
- Las métricas se han medido con batch 1, decodificación trazada plana y MTP desactivado; no hay datos para batch mayor ni para decodificación especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/granite-4.2-30b-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Pipeline de cuantización `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Servidor `oTensix`: https://github.com/XylolabsInc/oTensix
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo
