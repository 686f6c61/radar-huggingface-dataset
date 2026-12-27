# Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8

## Resumen

Granite-4.2-8b-Tenstorrent-Tensix-BFP8 es una conversión cuantizada del modelo ibm-granite/granite-4.2-8b de IBM, publicada por Xylolabs y optimizada para aceleradores Tenstorrent Tensix (arquitecturas Blackhole y Wormhole). El paquete redistribuye los pesos del modelo base en formatos de coma flotante por bloques (`bfloat8_b` y `bfloat4_b`), empaquetados en dos directorios (`bfp8-packed` y `bfp4-packed`) listos para su ejecución con `tensix-runner`.

El propósito del artefacto no es mejorar el modelo base, sino habilitar su despliegue en hardware NPU de Tenstorrent con pérdidas de calidad acotadas y cuantificadas: el paquete BFP8 documenta una divergencia KL media de 0,00487 sobre 16.216 posiciones de texto en inglés y coreano, y el BFP4 de 0,13995. El modelo conserva la licencia Apache 2.0 del original y el soporte multilingüe en 12 idiomas.

Resulta relevante porque permite ejecutar un LM de 8.000 millones de parámetros sobre una tarjeta Blackhole (`p300c`) con un consumo medido de 67-70 W y más de 4.000 tok/s en prefill (pp512), lo que abre la puerta a inferencia de bajo coste energético fuera de la pila CUDA habitual. Es, en la práctica, una demostración de que el ecosistema de modelos abiertos puede portarse a NPU alternativos con herramientas de cuantificación específicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base: ibm-granite/granite-4.2-8b; formato de cuantización block floating point sobre Tensix) |
| Parametros totales | No disponible en la información proporcionada (el nombre comercial indica 8b; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4); capas de atención y MLP cuantizadas, resto en BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, empaquetados en `bfp8-packed/` (10,119 GB) y `bfp4-packed/` (6,135 GB); unpack a BF16 con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

No se proporcionan detalles de la arquitectura interna del modelo base (número de capas, dimensión de atención, tipo de transformer) en la información disponible; la model card se centra exclusivamente en el proceso de cuantización y en las métricas de rendimiento en hardware Tenstorrent. La cuantización afecta a las capas de atención y MLP mediante formatos `bfloat8_b` o `bfloat4_b`, manteniendo el resto de la red en BF16; el paquete resultante se ejecuta con `tensix-runner` v0.2.0 o superior sobre NPUs Tensix.

El autor publica métricas de fidelidad de la cuantización mediante divergencia KL media frente al modelo base en 16.216 posiciones (WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat). La cuantizada BFP8 obtiene KL 0,00487 y BFP4 0,13995, lo que indica que BFP8 es prácticamente indistinguible del BF16 de referencia y que BFP4 introduce una degradación medible pero todavía moderada.

## Capacidades

- Generación de texto autoregresiva en 12 idiomas (inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés, chino).
- Emparejamiento estricto (greedy parity 30+2/32 en BFP8 y 32/32 en BFP4) con el modelo base en la configuración de referencia.
- Ejecución multimotor sobre chips Tenstorrent: validado en 1, 2 y 4 chips con tensor parallelismo (TP4 usando `FABRIC_1D_RING`).
- Decodificación con `MTP off` y traza plana en los benchmarks publicados; no se documenta el uso de speculative decoding en este paquete.
- Soporte de plantilla de chat: las métricas de KL se reportan con y sin chat template aplicado.
- Tool calling / function calling y capacidades de agente: no documentadas específicamente en esta ficha; dependen del modelo base ibm-granite/granite-4.2-8b.

## Casos de uso

- Inferencia de bajo consumo energético en centros de datos con NPU Tenstorrent: con BFP8 y 1 chip Blackhole `p300c` se miden 69,7 W a 27,92 tok/s sostenidos, útil cuando el coste energético por token es el criterio principal y no la latencia pura.
- Servicio multilingüe de chat en producción europea: el modelo cubre español, alemán, francés, italiano y neerlandés, lo que permite una única instancia por idioma o incluso una compartida con plantilla de chat.
- Evaluación y prototipado sobre Blackhole TT-QuietBox 2: el paquete incluye comandos de descarga y run (`tensix-runner run ... --chips 4`) que permiten validar un LM de ~8B en cuatro chips sin reescribir el pipeline.
- Procesamiento por lotes de resúmenes y clasificación textual: la atención sobre 4.096 tokens en prefill rinde 5.357 tok/s en 4 chips (BFP8), suficiente para tareas de lote sin requisitos de latencia estricta.
- Investigación de cuantización block floating point: los datos de KL publicados (0,00487 en BFP8 frente a 0,13995 en BFP4) sirven de referencia reproducible para estudiar el compromiso calidad/memoria en formatos `bfloat8_b`.
- Desarrollo de pipelines alternativos a CUDA: el proyecto `tensix-runner` y las instrucciones de unpack a BF16 permiten integrar el modelo en herramientas propias de despliegue sobre Tensix.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole `p300c`, batch 1, decode trazado sin MTP, `ttnn 0.83.0`:

| Folder | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.176,00 | 31,80 | 29,20 | 30,27 | 67,1 | 2,220 |
| `bfp8-packed/` | 1 | 4.348,24 | 28,00 | 26,38 | 27,92 | 69,7 | 2,497 |
| `bfp8-packed/` | 2 | 5.411,88 | 30,92 | 28,82 | 30,63 | 101,4 | 3,309 |
| `bfp8-packed/` | 4 | 5.357,07 | 34,31 | 31,75 | 34,09 | 180,9 | 5,307 |

Calidad de cuantización (KL media sobre 16.216 posiciones, WikiText-2 test y Wikipedia en coreano):

| Folder | Formatos | Tamaño empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP en `bfloat4_b`; resto BF16 | 6,135 | 0,13995 |
| `bfp8-packed/` | Atención y MLP en `bfloat8_b`; resto BF16 | 10,119 | 0,00487 |

Paridad greedy: 30+2/32 en BFP8 (4 chips, `min layer PCC 0.999865`) y 32/32 en BFP4 (1 chip). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El tamaño del repositorio completo es de 14,6 GB (ambos paquetes); `bfp8-packed/` ocupa 10,119 GB empaquetados y `bfp4-packed/` 6,135 GB.
- Hardware validado: chips Tenstorrent Blackhole `p300c` (TT-QuietBox 2) en configuraciones de 1, 2 y 4 chips; la compatibilidad con Wormhole se menciona en las marcas registradas pero no aparece en los benchmarks.
- No requiere GPU CUDA: el artefacto está pensado para NPU Tensix con `tensix-runner` v0.2.0+.
- Opción de unpack a BF16 (`python -m tensix_bfp.packed unpack`) para ejecutar el modelo en otras plataformas con la pila de Transformers.
- Potencia medida en Blackhole: 69,7 W (BFP8, 1 chip a 180 W TDP con 30+2/32 de paridad greedy) y 67,1 W (BFP4, 1 chip a 125 W TDP, 32/32 de paridad).
- Latencia y throughput estimados: ver tabla de benchmarks; el rendimiento sostenido varía de 27,92 tok/s (1 chip BFP8) a 34,09 tok/s (4 chips BFP8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ibm-granite/granite-4.2-8b | 8b (según nombre) | No disponible | Apache 2.0 | Hugging Face | Modelo base en BF16; cuantizado aquí |
| Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8 (`bfp8-packed`) | 8b | No disponible | Apache 2.0 | Hugging Face | BFP8 + BF16 residuales, KL 0,00487 |
| Xylolabs/granite-4.2-8b-Tenstorrent-Tensix (variante `bfp4-packed`) | 8b | No disponible | Apache 2.0 | Hugging Face | BFP4 + BF16 residuales, 6,135 GB, KL 0,13995 |

Comparativa con alternativas de cuantización estándar (GGUF Q8_0, GPTQ 8-bit): no disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está empaquetado para NPU Tensix; fuera de `tensix-runner` solo se puede ejecutar tras hacer unpack a BF16, lo que anula las ventajas de tamaño y coste.
- La cuantización BFP4 introduce una degradación no trivial (KL 0,13995 frente a 0,00487 en BFP8); para tareas sensibles a la calidad conviene preferir `bfp8-packed/`.
- No se documentan sesgos conocidos del modelo base ni recomendaciones de uso responsable en esta model card.
- Licencia Apache 2.0: el uso comercial es posible, pero Xylolabs añade un NOTICE con los cambios y exige conservar las marcas de Tenstorrent Inc. correctamente citadas; el proyecto no está afiliado a Tenstorrent.
- No se han publicado datos de benchmarks de calidad del modelo base en la información disponible, solo métricas de paridad y KL frente al original.
- Las condiciones de despliegue (versión exacta de `ttnn`, fuente fechada de `tensix-runner`, TDP) son específicas; los números de rendimiento pueden variar con otras versiones.
- Solo se ha validado en Blackhole `p300c`; el soporte en Wormhole no está confirmado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/granite-4.2-8b-tenstorrent-tensix/
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficha de benchmark del autor: BENCHMARKS.md en el repositorio (enlace no disponible directamente; incluido como archivo en la model card)
