# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4 es una exportación cuantizada en block floating point del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, preparada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (Blackhole p300c). El modelo base es un transformer de tipo mixture-of-experts (MoE) con 30.000 millones de parámetros totales y 3.000 millones activos por token, orientado a generación de texto y razonamiento en seis idiomas (inglés, español, francés, alemán, japonés e italiano).

La relevancia de esta ficha radica en que demuestra una ruta de despliegue de un modelo MoE de 30B en hardware no-GPU (Tenstorrent Blackhole) mediante cuantización block floating point (`bfloat4_b` y `bfloat8_b`) y el runtime `tensix-runner`. El repositorio ocupa 19,0 GB en la carpeta `bfp4-packed/`, con una divergencia KL media de 0,0543 frente al modelo BF16 en 8.188 posiciones de texto en inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capas Mamba-2 y atención (según la model card) |
| Parametros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según el nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (Mamba-2 in, expertos routed y shared up/down), `bfloat8_b` (atención y Mamba-2 out), `bf16`/`fp32` en el resto |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors (carpeta `bfp4-packed/`, 19,006 GB empaquetados) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE híbrido que combina capas Mamba-2 con capas de atención, según la descripción de la model card. Esta exportación no reentrena el modelo: aplica una cuantización block floating point selectiva por componente. Las proyecciones de entrada de Mamba-2 y las proyecciones up/down de los expertos routed y shared se cuantizan a `bfloat4_b`; la atención y la salida de Mamba-2 se cuantizan a `bfloat8_b`; el resto de tensores permanecen en `bf16` o `fp32`.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La cuantización se validó con una divergencia KL media de 0,0543 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano), y se reporta una PCC por capa de 0,999989 y una paridad greedy de 31/32 en Blackhole p300c.

## Capacidades

- Generación de texto en seis idiomas: inglés, español, francés, alemán, japonés e italiano.
- Razonamiento y respuesta a preguntas de propósito general (pipeline `text-generation`).
- Ejecución de un modelo MoE de 30B con solo 3B de parámetros activos por token, lo que reduce el coste computacional por token.
- Cuantización block floating point compatible con el stack de Tenstorrent (`tt-metal`, `ttnn`, `tt-forge`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: el modelo está empaquetado específicamente para Blackhole p300c mediante `tensix-runner`, lo que permite ejecutar un MoE de 30B en hardware no-GPU con un consumo medido de 61,8 W a 1 chip y 132,84 tok/s en `tg128 d0`.
- Despliegue con restricciones energéticas: con 0,459 J/token a 1 chip, es adecuado para entornos donde la eficiencia energética por token es un requisito, como edge computing o centros de datos con límites de potencia.
- Servicio multilingüe de generación de texto: cubre inglés, español, francés, alemán, japonés e italiano, lo que permite atender consultas en seis idiomas con un único checkpoint.
- Escalado por tensor parallelism: el modelo reporta configuraciones TP2 (185,60 tok/s en `tg128 d0`, 111,1 W) y TP4 (127,17 tok/s, 177,8 W), útiles para ajustar throughput y latencia según el número de chips disponibles.
- Evaluación de cuantización block floating point: con una KL media de 0,0543 y PCC de 0,999989, sirve como referencia para estudiar el impacto de `bfloat4_b`/`bfloat8_b` en modelos MoE híbridos Mamba-2 + atención.
- Prototipado de pipelines de texto con `transformers`: el repositorio declara compatibilidad con la librería `transformers`, lo que facilita la integración en flujos de experimentación existentes.
- Investigación en hardware alternativo a GPU: permite comparar el rendimiento de un MoE de 30B en Tensix frente a GPUs convencionales en condiciones de batch 1 y decodificación plana.

## Benchmarks y rendimiento

Mediciones en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación plana, `--kernels` trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` (idéntico a la rejilla pre-packing) | 1 | 365 | 132,84 | 130,04 | 61,8 | 0,459 |
| `bfp4-packed/` (idéntico a la rejilla pre-packing) | 2 (TP2) | no disponible | 185,60 | 182,76 | 111,1 | 0,599 |
| `bfp4-packed/` (idéntico a la rejilla pre-packing) | 4 (TP4) | no disponible | 127,17 | 127,11 | 177,8 | 1,398 |

Métricas de fidelidad de la cuantización:

| Métrica | Valor |
|---|---|
| KL media (8.188 posiciones, WikiText-2 + Wikipedia coreano) | 0,0543 |
| PCC por capa | 0,999989 |
| Paridad greedy | 31/32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el modelo está orientado a aceleradores Tenstorrent Tensix, no a GPU. El repositorio ocupa 19,0 GB en `bfp4-packed/`.
- GPU recomendadas: no disponible; el formato está pensado para Blackhole p300c.
- Compatibilidad con GPU de consumo: no disponible.
- Hardware objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2), con configuraciones de 1, 2 (TP2) y 4 (TP4) chips.
- Opciones de despliegue: `tensix-runner` (runtime del autor), con soporte declarado de `tt-metal`, `ttnn` y `tt-forge`; también se declara la librería `transformers`.
- Latencia y throughput: 132,84 tok/s (`tg128 d0`) con 1 chip a 61,8 W; 185,60 tok/s con 2 chips (TP2) a 111,1 W; 127,17 tok/s con 4 chips (TP4) a 177,8 W. Prefill `pp512` de 365 tok/s con 1 chip.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4 | 30B totales / 3B activos | no disponible | 132,84 tok/s (1 chip Blackhole, tg128 d0) | nvidia-nemotron-open-model-license | Hugging Face (121 descargas) |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | no disponible | nvidia-nemotron-open-model-license | Hugging Face (modelo base) |
| Alternativas de 30B MoE en formato GGUF/AWQ | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoría (MoE de ~30B con ~3B activos) no está disponible en la información proporcionada. El único punto de comparación directo es el modelo base BF16, del que no se reportan cifras de rendimiento en esta ficha.

## Limitaciones y advertencias

- El modelo está empaquetado para Tenstorrent Tensix; no se garantiza su ejecución en GPU convencional sin reconversión.
- La cuantización `bfloat4_b`/`bfloat8_b` introduce una divergencia KL media de 0,0543 frente al BF16; la paridad greedy es de 31/32, no total.
- El recuento de parámetros (30B totales / 3B activos) procede del nombre del modelo y no está verificado.
- La longitud de contexto no está documentada en la información disponible.
- La licencia es `nvidia-nemotron-open-model-license` (no Apache 2.0 ni MIT); es necesario revisar sus términos antes de uso comercial. Los scripts auxiliares sí están bajo Apache 2.0 (`CODE_LICENSE`).
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- No se dispone de datos sobre sesgos, tasas de alucinación ni evaluación en benchmarks estándar.
- Los benchmarks reportados son de batch 1 y decodificación plana en Blackhole p300c; no cubren cargas concurrentes ni contextos largos más allá de `d4096`.
- El repositorio tiene 121 descargas y 0 likes, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Tabla completa de benchmarks: `BENCHMARKS.md` (en el repositorio de Hugging Face)
- Licencia: `LICENSE` (en el repositorio de Hugging Face)
- Cambios: `NOTICE` (en el repositorio de Hugging Face)
- Licencia de scripts auxiliares: `CODE_LICENSE` (en el repositorio de Hugging Face)
