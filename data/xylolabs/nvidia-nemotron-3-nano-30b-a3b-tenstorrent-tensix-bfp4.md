# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4 es una exportación cuantizada del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole). El modelo base es un transformer híbrido MoE de NVIDIA con 30B parámetros totales y 3B activos por token, orientado a generación de texto y razonamiento en inglés, español, francés, alemán, japonés e italiano.

La aportación de esta variante es el formato de pesos en block-floating-point (BFP4/BFP8): los módulos Mamba-2 de entrada, los expertos enrutados y compartidos (up/down) se almacenan en `bfloat4_b`, mientras que la atención y la salida de Mamba-2 usan `bfloat8_b`, y el resto permanece en `bf16`/`fp32`. El repositorio empaquetado ocupa 19,006 GB y reporta una divergencia KL media de 0,0524 frente al modelo BF16 de referencia sobre 8.188 posiciones de texto plano en inglés y coreano.

Es relevante porque demuestra la viabilidad de inferir un MoE de 30B en hardware Tenstorrent con un consumo medido de 61,8 W y 132,84 tok/s en decodificación (batch 1, un chip Blackhole p300c), lo que abre una alternativa de bajo consumo frente a GPU convencionales para despliegues de texto en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Mamba-2 y atención, MoE (modelo base NVIDIA Nemotron-3-Nano-30B-A3B) |
| Parametros totales | 30B (según nomenclatura del modelo base; recuento no verificado en esta ficha) |
| Parametros activos | 3B (MoE, nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4/BFP8 block-floating-point: `bfloat4_b` en Mamba-2 in, expertos enrutados y compartidos up/down; `bfloat8_b` en atención y Mamba-2 out; resto en `bf16`/`fp32` |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license (cambios documentados en NOTICE; scripts auxiliares bajo Apache 2.0) |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/`, formato específico para Tenstorrent Tensix (`tt-metal`, `ttnn`, `tt-forge`) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que combina capas Mamba-2 (state space model) con mecanismos de atención y una mezcla de expertos (MoE) de 30B parámetros totales con 3B activos. La variante de Xylolabs no reentrena el modelo: aplica una cuantización block-floating-point selectiva por módulo, manteniendo en `bfloat8_b` las partes más sensibles (atención y salida de Mamba-2) y en `bfloat4_b` las proyecciones de entrada de Mamba-2 y los expertos enrutados y compartidos. El resto de tensores permanece en `bf16`/`fp32`.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La model card reporta una divergencia KL media de 0,0524 medida sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano), con una nota de changelog del 22 de diciembre de 2026 indicando que las puntuaciones KL se recalcularon porque las anteriores usaban una referencia BF16 con un paso temporal de Mamba incorrecto. En hardware Blackhole p300c se reporta una PCC por capa de 0,999989 y una paridad greedy de 31/32.

## Capacidades

- Generación de texto en seis idiomas (inglés, español, francés, alemán, japonés e italiano).
- Razonamiento y matemáticas: capacidades heredadas del modelo base Nemotron-3-Nano, si bien no se detallan en la información disponible.
- Generación de código: no confirmada explícitamente en la model card; depende del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: confirmadas para los seis idiomas listados.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Ejecución nativa en aceleradores Tenstorrent Tensix mediante `tt-metal`, `ttnn` y `tt-forge`.

## Casos de uso

- Inferencia de bajo consumo en edge y servidores Tenstorrent: el modelo se ejecuta en un chip Blackhole p300c con 61,8 W y 132,84 tok/s en decodificación (batch 1), lo que permite desplegar un MoE de 30B en entornos con restricciones energéticas.
- Servicio de generación de texto multilingüe en producción: cubre inglés, español, francés, alemán, japonés e italiano, adecuado para atención al cliente o resúmenes en organizaciones europeas.
- Chat multi-turno en aplicaciones de asistencia: el formato MoE con 3B parámetros activos reduce el coste por token frente a un modelo denso de 30B, manteniendo calidad de un modelo grande.
- Evaluación de cuantización BFP4/BFP8 en pipelines de investigación: el repositorio incluye métricas KL y paridad greedy frente al BF16 de referencia, útil para validar técnicas de cuantización block-floating-point.
- Despliegue en clústeres Tenstorrent con tensor parallelism: la model card reporta rendimiento con TP2 (185,60 tok/s, 111,1 W) y TP4 (127,17 tok/s, 177,8 W), lo que permite escalar throughput según el número de chips disponibles.
- Integración en agentes de código mediante `tensix-runner`: el flujo de arranque rápido está pensado para que un agente de programación ejecute el modelo con un único prompt y los kernels `tensix-kernels` v0.4.0.
- Prototipado de asistentes técnicos en dominios regulados: al ser una licencia abierta de NVIDIA con cambios documentados en NOTICE, facilita auditoría de modificaciones en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`):

| Configuración | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| BFP4 empaquetado | 1 | 365 | 132,84 | 130,04 | 61,8 | 0,459 |
| BFP4 empaquetado (TP2) | 2 | no disponible | 185,60 | 182,76 | 111,1 | 0,599 |
| BFP4 empaquetado (TP4) | 4 | no disponible | 127,17 | 127,11 | 177,8 | 1,398 |

Calidad de cuantización: KL media de 0,0524 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano); PCC por capa de 0,999989 y paridad greedy de 31/32 frente al BF16 de referencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para aceleradores Tenstorrent Tensix, no para GPU con memoria unificada. El repositorio empaquetado ocupa 19,006 GB en disco.
- GPU recomendadas: no disponibles; el formato `bfp4-packed/` es específico de Tenstorrent (`tt-metal`, `ttnn`, `tt-forge`) y no se indica compatibilidad con CUDA.
- Hardware objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP); la model card reporta medidas en configuraciones de 1, 2 y 4 chips con tensor parallelism.
- Cabe en GPU consumer: no disponible; no se documenta soporte para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: `tensix-runner` (v0.4.0 o superior) con `tensix-kernels` v0.4.0; descarga mediante `hf download` del directorio `bfp4-packed/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 132,84 tok/s en tg128 d0 con un chip (61,8 W, 0,459 J/tok); 185,60 tok/s con TP2 (111,1 W); 127,17 tok/s con TP4 (177,8 W). La primera ejecución compila los kernels y tarda más.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4 (este) | 30B totales / 3B activos | no disponible | nvidia-nemotron-open-model-license | Hugging Face, ejecución en Tenstorrent |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 (modelo base) | 30B totales / 3B activos | no disponible | nvidia-nemotron-open-model-license | Hugging Face, formato BF16 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4/BFP8 introduce una divergencia KL media de 0,0524 frente al BF16 de referencia; no es una réplica exacta del modelo base.
- La paridad greedy reportada es de 31/32, lo que implica que en aproximadamente 1 de cada 32 tokens la salida puede diferir del modelo BF16.
- El formato `bfp4-packed/` es específico de Tenstorrent Tensix; no se documenta compatibilidad con GPU NVIDIA, AMD u otros backends, lo que limita su portabilidad.
- La licencia nvidia-nemotron-open-model-license no es Apache 2.0 ni MIT; es necesario revisar sus términos antes de uso comercial. Los cambios respecto al modelo base están documentados en NOTICE y los scripts auxiliares van bajo Apache 2.0.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- No se documentan capacidades de tool calling, agentes, visión ni audio; no deben asumirse en producción sin validación previa.
- El contexto máximo no está disponible en la información proporcionada, por lo que no se puede garantizar el comportamiento en conversaciones largas.
- Riesgo de alucinación y sesgos: no documentados en la model card; deben evaluarse en el caso de uso concreto.
- El recuento de parámetros no está verificado en esta ficha; el tamaño del repositorio (19,0 GB) no debe usarse para inferir el número de parámetros ni los requisitos de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels (v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks: BENCHMARKS.md (incluido en el repositorio de Hugging Face)
- Licencia: LICENSE (incluido en el repositorio de Hugging Face)
- Cambios respecto al modelo base: NOTICE (incluido en el repositorio de Hugging Face)
- Licencia de scripts auxiliares: CODE_LICENSE (Apache 2.0, incluido en el repositorio de Hugging Face)
