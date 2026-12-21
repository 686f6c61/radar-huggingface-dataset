# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4 es una exportación cuantizada del modelo base nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole/Wormhole). El modelo emplea una arquitectura híbrida Mamba-2 + atención y sigue un diseño Mixture-of-Experts (MoE) con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B del identificador.

La aportación principal de esta variante es el uso de block floating point (BFP) optimizado para el formato nativo de Tensix: los expertos enrutados y compartidos y las proyecciones de entrada de Mamba-2 se almacenan en `bfloat4_b`, mientras que la atención y la salida de Mamba-2 usan `bfloat8_b`, y el resto de parámetros permanecen en `bf16`/`fp32`. El repositorio ocupa 19,0 GB en el directorio `bfp4-packed/`.

Es relevante porque demuestra la viabilidad de ejecutar un MoE de 30B en hardware no-GPU con cuantización de 4 bits por bloques y una degradación medida de KL media de 0,0543 sobre 8.188 posiciones de texto en inglés y coreano, con benchmarks en Blackhole p300c que alcanzan 132,84 tok/s en decodificación con un solo chip a 61,8 W.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Mamba-2 + atención, con capas MoE (Mixture-of-Experts) |
| Parametros totales | 30.000 millones (según nomenclatura del identificador; recuento no verificado en la información disponible) |
| Parametros activos | Aproximadamente 3.000 millones (según nomenclatura A3B; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (expertos enrutados/compartidos y entrada de Mamba-2), `bfloat8_b` (atención y salida de Mamba-2), `bf16`/`fp32` (resto) |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | Safetensors empaquetados en `bfp4-packed/` (19,006 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que combina capas Mamba-2 (modelo de espacio de estados) con capas de atención, y emplea un diseño MoE con expertos enrutados y expertos compartidos. La variante publicada por Xylolabs no reentrena el modelo: aplica una cuantización de punto flotante por bloques (block floating point) adaptada al formato numérico nativo de los núcleos Tensix de Tenstorrent, con precisión mixta según el tipo de capa.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones de decodificación especulativa o atención lineal más allá del propio uso de Mamba-2. La verificación de fidelidad reportada por el autor indica una PCC por capa de 0,999989 y una paridad greedy de 31/32 respecto al modelo BF16 de referencia.

## Capacidades

- Generación de texto en seis idiomas (inglés, español, francés, alemán, japonés e italiano).
- Razonamiento y procesamiento de lenguaje natural de propósito general, heredado del modelo base Nemotron-3 Nano.
- Ejecución sobre hardware Tenstorrent Tensix mediante el runtime `tensix-runner` y la pila `tt-metal`/`ttnn`.
- Inferencia en precisión mixta BFP4/BFP8 con degradación de calidad medida (KL media 0,0543).
- Soporte de decodificación greedy y trazado de kernels (`--kernels`) en el runner.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo está empaquetado específicamente para Blackhole y Wormhole, permitiendo ejecutar un MoE de 30B en TT-QuietBox 2 sin GPU, con 132,84 tok/s en un chip a 61,8 W.
- Inferencia de bajo consumo energético: con 0,459 J/tok en un solo chip, es adecuado para entornos con restricciones térmicas o de potencia donde el rendimiento por vatio es crítico.
- Servicio multilingüe en seis idiomas: cubre inglés, español, francés, alemán, japonés e italiano, útil para asistentes o generación de contenido en mercados europeos y japoneses.
- Evaluación de cuantización BFP4: sirve como referencia para investigadores que estudian la degradación de calidad de block floating point en modelos MoE híbridos Mamba-2.
- Prototipado en entornos de borde con Tenstorrent: el formato `bfp4-packed/` de 19 GB permite cargar el modelo en configuraciones de memoria limitada de la plataforma Tensix.
- Investigación en arquitecturas híbridas SSM-atención: al ser una exportación fiel del Nemotron-3 Nano, permite reproducir experimentos sobre Mamba-2 con cuantización agresiva.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`):

| Configuración | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 365 | 132,84 | 130,04 | 61,8 | 0,459 |
| bfp4-packed | 2 (TP2) | no disponible | 185,60 | 182,76 | 111,1 | 0,599 |
| bfp4-packed | 4 (TP4) | no disponible | 127,17 | 127,11 | 177,8 | 1,398 |

Calidad de cuantización:

| Métrica | Valor |
|---|---|
| KL media (8.188 posiciones, WikiText-2 + Wikipedia coreana) | 0,0543 |
| PCC por capa | 0,999989 |
| Paridad greedy vs. BF16 | 31/32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el directorio `bfp4-packed/` ocupa 19,006 GB empaquetado; se requiere memoria suficiente para cargar los pesos más los buffers de inferencia (no cuantificados en la información disponible).
- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c, Wormhole), ejecutados vía `tensix-runner` sobre `tt-metal`/`ttnn`.
- Configuraciones probadas: 1 chip (61,8 W), 2 chips con tensor parallelism TP2 (111,1 W) y 4 chips con TP4 (177,8 W).
- No está pensado para GPU consumer (RTX 4090, etc.) ni para CUDA; el formato BFP es específico de Tensix.
- Despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) y guía en modelzoo.xylolabs.com. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Throughput: 365 tok/s en prefill (pp512) y 132,84 tok/s en decodificación (tg128) con un chip; 185,60 tok/s con TP2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4 (este) | 30B totales / ~3B activos | no disponible | NVIDIA Nemotron Open Model License | Tenstorrent Tensix | Hugging Face (58 descargas) |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / ~3B activos | no disponible | NVIDIA Nemotron Open Model License | GPU (BF16) | Hugging Face |
| Otras variantes cuantizadas del mismo base | 30B totales / ~3B activos | no disponible | NVIDIA Nemotron Open Model License | GPU (GGUF/AWQ/GPTQ) | no disponible en la información |

La comparativa se limita al modelo base BF16 y a variantes cuantizadas del mismo, ya que no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una degradación medible (KL media 0,0543) y una paridad greedy de 31/32 frente al BF16; puede afectar a tareas sensibles a precisión numérica.
- El modelo está empaquetado exclusivamente para Tenstorrent Tensix; no es ejecutable directamente en GPU NVIDIA/AMD ni en CPU con las herramientas habituales (vLLM, llama.cpp, Ollama).
- La licencia NVIDIA Nemotron Open Model License no es Apache 2.0 ni MIT; es necesario revisar sus términos antes de uso comercial. Los scripts auxiliares sí están bajo Apache 2.0.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- No se dispone de información sobre sesgos, riesgo de alucinación, longitud de contexto efectiva ni limitaciones idiomáticas específicas más allá de los seis idiomas declarados.
- El recuento de parámetros (30B totales / ~3B activos) procede de la nomenclatura del identificador y no ha sido verificado en la información disponible.
- El número de descargas (58) y likes (0) indica una adopción muy limitada, con menor soporte comunitario y validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Runner: https://github.com/XylolabsInc/tensix-runner
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-tenstorrent-tensix/
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas de benchmarks: BENCHMARKS.md (en el repositorio de Hugging Face)
