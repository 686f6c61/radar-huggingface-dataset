# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix

## Resumen
Esta ficha describe la exportación comunitaria de NVIDIA Nemotron-3-Nano-30B-A3B al formato de punto flotante por bloques de Tenstorrent Tensix, publicada por Xylolabs. El modelo base es un MoE de 30B parámetros totales y 3B activos desarrollado por NVIDIA; el fork aporta pesos empaquetados en `bfp4-packed/` (bfloat4_b/bfloat8_b) compatibles con el stack tt-metal/ttnn para aceleradores Tensix.

La aportación principal de esta versión es ejecutar un modelo de 30B con instrucciones en hardware Tenstorrent Blackhole de baja potencia: un chip procesa 365 tokens/s en prefill y 132,84 tokens/s en generación con 61,8 W, lo que equivale a 0,459 J/token. La precisión de capa alcanza PCC 0,999989 y 31 de 32 coincidencias voraces frente al modelo BF16, con KL media de 0,0524.

Es relevante para desarrolladores que evalúan alternativas a GPU en inferencia de modelos MoE, y para quienes necesitan un modelo multilingüe (en, es, fr, de, ja, it) desplegable en tarjetas TT-QuietBox. No es un modelo entrenado desde cero, sino una cuantización y reempaquetado del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-2 híbrida con capas de atención, MoE con expertos enrutados y compartidos (según precisión por componente descrita) |
| Parametros totales | 30B (denominación del modelo) |
| Parametros activos | 3B (denominación del modelo, MoE A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` en entrada Mamba-2, expertos enrutados y compartidos up/down; `bfloat8_b` en atención y salida Mamba-2; resto en `bf16`/`fp32` (repositorio de 19,006 GB empaquetado) |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | NVIDIA Nemotron Open Model License (helper scripts bajo Apache 2.0) |
| Formato de pesos | safetensors, punto flotante por bloques para Tensix (carpeta `bfp4-packed/`) |

## Arquitectura y entrenamiento
El modelo base es un transformer híbrido MoE con estado espacio-temporal (Mamba-2), atención y capas de expertos; la exportación distribuye la cuantización de forma heterogénea según el componente: `bfloat4_b` para las capas Mamba-2 de entrada y los expertos enrutados/compartidos up/down, `bfloat8_b` para atención y salida Mamba-2, y `bf16`/`fp32` para el resto. Esta granularidad mixta busca preservar la precisión numérica en las partes sensibles mientras reduce el peso total.

Los detalles de entrenamiento del base (tokens, composición del dataset, RLHF/DPO) no están incluidos en la información disponible. La innovación destacada de esta versión es el reempaquetado para Tensix en bloque flotante, integrable con tt-metal/ttnn y tt-forge, con 31/32 paridades voraces y PCC de 0,999989 frente a BF16 en capas.

## Capacidades
- Generación de texto en seis idiomas (inglés, español, francés, alemán, japonés e italiano).
- Razonamiento y escritura técnica, al heredar la arquitectura y la instrucción del base NVIDIA Nemotron-3-Nano.
- Soporte de conversación multi-turno si el prompt y el runtime lo gestionan (no se documenta ventana de contexto).
- Ejecución de inferencia en hardware Tenstorrent (Blackhole p300c) mediante tt-metal/ttnn, con opción de paralelismo de tensor TP2/TP4.
- Inferencia de bajo consumo: 61,8 W medidos en un chip, 111,1 W en dos y 177,8 W en cuatro.
- Capacidades específicas del base (tool calling, modos de razonamiento, visión, audio) no están confirmadas en la información disponible.

## Casos de uso
- Inferencia en servidor Tenstorrent: desplegar Nemotron-3-Nano-30B-A3B en una TT-QuietBox 2 con un chip ofrece 132,84 tokens/s y 61,8 W, útil para servicios de chat donde la eficiencia energética por token (0,459 J/token) es el criterio principal.
- Evaluación de pipelines MoE cuantizados: usar la carpeta `bfp4-packed/` para comparar calidad KL (0,0524) frente a BF16 y medir el impacto de `bfloat4_b`/`bfloat8_b` en tareas de dominio.
- Asistente multilingüe interno: atender consultas en los seis idiomas soportados sin cambiar de modelo, con el beneficio de un único artefacto de 19 GB.
- Generación de código y documentación: integrar el modelo en agentes que redactan código y explicaciones técnicas, siempre que el runtime y el modelo base soporten tool calling (no confirmado aquí).
- Prototipado offline/edge con Tensix: al ser un export de bajo consumo, puede usarse en entornos con límite térmico o eléctrico como TT-QuietBox 2 de 180 W TDP.
- Reproducción de benchmarks: emplear la combinación `--kernels` trazadas y `ttnn 0.83.0` para validar el rendimiento (365 tok/s prefill, 132,84 tg128) en nuevos chips.
- Base para cuantizaciones posteriores: servir como punto de partida para experimentos de reempaquetado a otros formatos de bloque flotante de la familia Tensix.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Precisión de capa (PCC) frente a BF16 | 0,999989 |
| Paridad voraz | 31/32 |
| KL media (8.188 posiciones, WikiText-2 y Wikipedia coreana) | 0,0524 |
| pp512, 1 chip | 365 tokens/s |
| tg128 d0, 1 chip | 132,84 tokens/s |
| tg128 d4096, 1 chip | 130,04 tokens/s |
| Potencia, 1 chip | 61,8 W (0,459 J/token) |
| tg128 d0, TP2 | 185,60 tokens/s, 111,1 W (0,599 J/token) |
| tg128 d0, TP4 | 127,17 tokens/s, 177,8 W (1,398 J/token) |
| Power / batch | Batch 1, decodificación simple, Blackhole p300c, 180 W TDP |

Nota: la KL previa de 0,0543 comparaba contra una referencia BF16 con mínimo de paso Mamba de 0,001 que el modelo oficial no usa; la cifra actual (0,0524) es la vigente.

## Requisitos de hardware
- Acelerador: Tenstorrent Blackhole p300c (TT-QuietBox 2), stack `ttnn 0.83.0` y kernels trazados.
- Consumo medido: 61,8 W en 1 chip; 111,1 W en 2 chips (TP2); 177,8 W en 4 chips (TP4).
- Espacio en disco: 19,006 GB empaquetados en `bfp4-packed/`.
- VRAM equivalente: no aplica en formato Tensix; el modelo usa tensores en bloque flotante dentro del sistema de memoria de los chips.
- GPU de consumo: no es un export de GPU; no se ha validado en tensor cores ni CUDAs estándar en la información disponible.
- Opciones de despliegue: `tensix-runner` (XylolabsInc/tensix-runner) y Model Zoo de Xylolabs; compatible con tt-metal/ttnn y tt-forge.
- Latencia y throughput: 365 tokens/s prefill, 132,84 tokens/s en tg128 d0; el TP2 mejora el throughput a costa de subir J/token a 0,599.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix | 30B totales / 3B activos | no disponible | NVIDIA Nemotron Open Model License | Hugging Face (19,006 GB) y tensix-runner | Export comunitario a Tensix, bfp4/bfloat8 |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | NVIDIA Nemotron Open Model License | Hugging Face (modelo base) | Referencia BF16; PCC 0,999989 frente a este export |
| NVIDIA Nemotron Open Model License (cualquier derivado en GPU) | 30B / 3B | no disponible | NVIDIA Nemotron Open Model License | no disponible en esta ficha | no disponible |

## Limitaciones y advertencias
- El export es comunitario y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Solo se ha validado en Blackhole p300c con `ttnn 0.83.0`; no hay garantías de funcionamiento en Wormhole, GPUs u otros backends.
- La cuantización a `bfloat4_b`/`bfloat8_b` introduce pérdida de precisión mensurable: KL 0,0524 y 1 de 32 tokens de discrepancia voraz; puede degradar tareas sensibles a la precisión numérica.
- Los benchmarks reportados usan batch 1 y decodificación simple; no hay datos de cargas concurrentes ni de contextos muy largos.
- No se documenta la longitud de contexto del base ni su soporte exacto de tool calling o agentes; deben comprobarse contra la model card del modelo base.
- El uso comercial está sujeto a la NVIDIA Nemotron Open Model License; los scripts auxiliares van bajo Apache 2.0.
- El contenido multilingüe está cubierto para seis idiomas; no hay evidencia de rendimiento fuera de ese conjunto.
- La medición antigua de KL (0,0543) procedía de una referencia BF16 con un paso mínimo Mamba distinto al oficial; no debe citarse como vigente.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Runner: https://github.com/XylolabsInc/tensix-runner
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-tenstorrent-tensix/
- Repositorio de scripts de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
