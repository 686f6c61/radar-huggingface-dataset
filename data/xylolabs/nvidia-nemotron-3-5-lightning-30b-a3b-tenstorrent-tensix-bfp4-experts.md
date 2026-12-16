# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4-Experts

## Resumen

Este repositorio contiene una versión cuantizada del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B, un transformer MoE de NVIDIA con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, preparada por Xylolabs para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). La cuantización emplea block floating point: los expertos enrutados se almacenan en `bfloat4_b` (4 bits) y la atención, Mamba-2 y el experto compartido en `bfloat8_b` (8 bits), con el resto de tensores en `bf16`/`fp32`. El resultado es un paquete de 19,554 GB en formato de tiles Tensix empaquetados, con una divergencia KL media de 0,0328 frente al modelo BF16 original sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue en hardware no-GPU (NPUs Tenstorrent) para un modelo MoE de tamaño medio-grande, con métricas de rendimiento y consumo energético publicadas: 91,09 tok/s en decodificación con un chip Blackhole y 110,59 tok/s con dos chips en TP2, con un consumo de 67,4 W y 0,690 J/token en configuración de un solo chip. Está pensado para desarrolladores e investigadores que despliegan inferencia en infraestructura Tenstorrent en lugar de GPU NVIDIA o AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas Mamba-2 (modelo base NVIDIA Nemotron 3.5 Lightning 30B-A3B) |
| Parametros totales | 30B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | ~3B (según el nombre del modelo base; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (expertos enrutados), `bfloat8_b` (atención, Mamba-2, experto compartido), `bf16`/`fp32` (resto) |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 (scripts auxiliares bajo Apache 2.0) |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`), safetensors en el repo; conversión a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con capas híbridas que incluyen Mamba-2, según se desprende de la descripción de la cuantización (atención, Mamba-2 y experto compartido en `bfloat8_b`). El modelo fue entrenado por NVIDIA; esta versión es una cuantización posterior realizada por Xylolabs mediante block floating point con GPTQ, orientada a los NPUs Tensix de Tenstorrent. Los tensores MTP (multi-token prediction) opcionales se excluyen en esta versión (`num_nextn_predict_layers = 0`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable de esta versión es la cuantización selectiva por tipo de tensor: los expertos enrutados, que dominan el cómputo y la memoria, se comprimen a 4 bits, mientras que las capas más sensibles (atención, Mamba-2, experto compartido) se mantienen a 8 bits, logrando una KL media de 0,0328 frente al BF16.

## Capacidades

- Generación de texto en seis idiomas (inglés, español, francés, alemán, italiano y japonés).
- Razonamiento y generación de código (capacidades heredadas del modelo base NVIDIA Nemotron 3.5 Lightning 30B-A3B).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a los seis idiomas listados.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Ejecución en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante `tensix-runner` y `tensix-kernels`.
- Conversión a BF16 para uso en transformers mediante `tensix-bfp-gptq`.

## Casos de uso

- Inferencia en NPUs Tenstorrent: despliegue del modelo en TT-QuietBox 2 (Blackhole) usando `tensix-runner`, aprovechando el bajo consumo (67,4 W en un chip) para entornos con restricciones energéticas.
- Servicio de generación de texto multilingüe: el modelo cubre seis idiomas europeos y japonés, adecuado para aplicaciones de atención al cliente o generación de contenido en esos mercados.
- Evaluación de cuantización block floating point: investigadores que estudian el impacto de `bfloat4_b`/`bfloat8_b` en modelos MoE pueden usar esta versión como referencia con métricas KL publicadas.
- Prototipado en hardware no-GPU: equipos que quieren validar cargas de trabajo de LLM en infraestructura Tenstorrent antes de migrar a producción.
- Investigación en eficiencia energética: las métricas de J/token publicadas (0,690 J/token en 1 chip) permiten comparar el coste energético frente a despliegues en GPU.
- Conversión y reempaquetado de pesos: el pipeline `tensix-bfp-gptq` permite descomprimir a BF16 y reutilizar el modelo en otros entornos (transformers, vLLM si el modelo base lo soporta).
- Benchmarking de kernels Tensix: el repositorio incluye comparativas de prefill y decode que sirven para validar implementaciones de `tensix-kernels`.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de 180 W, batch 1, decodificación trazada sin MTP):

| Configuración | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 854,89 | 91,09 | 89,80 | 97,74 | 67,4 | 0,690 |
| `bfp4-packed/` | 2 (TP2) | 1.022,35 | 110,59 | 110,94 | 116,21 | 113,5 | 0,977 |

Calidad de cuantización: KL media de 0,0328 frente al BF16 sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano. La coincidencia greedy-32 con transformers es de 31+1/32 en 1 chip (PCC por capa >= 0,999985) y 30+2/32 en TP2 (PCC por capa >= 0,999979).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está empaquetado para NPUs Tenstorrent, no para GPU. El tamaño del repo es de 19,6 GB en `bfp4-packed/`.
- Hardware objetivo: Tenstorrent Wormhole y Blackhole (probado en Blackhole p300c, TT-QuietBox 2).
- Configuración mínima probada: 1 chip Blackhole; escalado a 2 chips en tensor paralelo (TP2).
- No cabe en GPU consumer en este formato; para GPU sería necesario convertir a BF16 (mediante `tensix-bfp-gptq`) y usar el modelo base o una cuantización GGUF/AWQ equivalente, no disponible en este repo.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; conversión a BF16 con `tensix-bfp-gptq` para uso en transformers.
- Latencia y throughput: prefill 854,89 tok/s (1 chip) y 1.022,35 tok/s (2 chips); decode 91,09 tok/s (1 chip) y 110,59 tok/s (2 chips) en tg128.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Nemotron 3.5 Lightning 30B-A3B Tensix BFP4 (este) | 30B totales / ~3B activos | no disponible | OpenMDW-1.1 | Tenstorrent Tensix (Wormhole, Blackhole) | Hugging Face, 115 descargas |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / ~3B activos | no disponible | OpenMDW-1.1 | GPU (BF16) | Hugging Face (modelo base) |
| Otras cuantizaciones del mismo modelo base (GGUF, AWQ, etc.) | 30B / ~3B | no disponible | OpenMDW-1.1 | GPU consumer y servidor | no disponible en la información proporcionada |

La comparativa se limita al modelo base y a variantes de cuantización del mismo; no se dispone de datos de benchmarks comparativos frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits en expertos introduce pérdida de calidad (KL media 0,0328); no es equivalente al BF16 para tareas sensibles.
- El formato `bfp4-packed/` solo es ejecutable en NPUs Tenstorrent; no es portable a GPU sin conversión previa a BF16.
- Los tensores MTP están excluidos (`num_nextn_predict_layers = 0`), por lo que no se puede usar decodificación especulativa con MTP en esta versión.
- El recuento de parámetros (30B totales, ~3B activos) proviene del nombre del modelo y no está verificado; no debe inferirse VRAM a partir de él.
- La longitud de contexto no está documentada en la información disponible.
- Los idiomas soportados se limitan a en, es, fr, de, it, ja; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: no evaluado en la información disponible; aplican los riesgos habituales de modelos generativos.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia OpenMDW-1.1: es necesario revisar los términos para uso comercial; los scripts auxiliares están bajo Apache 2.0.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Las métricas de rendimiento se obtuvieron con versiones concretas de software (`tensix-runner` ce67aea, `tensix-kernels` 02d7470, TT-NN 0.83.0); otras versiones pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio de Hugging Face
- Licencia: `LICENSE` (OpenMDW-1.1) y `CODE_LICENSE` (Apache 2.0) en el repositorio de Hugging Face
