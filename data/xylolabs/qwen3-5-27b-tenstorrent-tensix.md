# Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix

## Resumen

Qwen3.5-27B-Tenstorrent-Tensix es una cuantización del modelo Qwen/Qwen3.5-27B preparada por Xylolabs para ejecutarse sobre aceleradores NPU Tenstorrent Tensix (Wormhole y Blackhole). El problema que resuelve es la falta de pesos adaptados al formato de tiles empaquetados que consumen las unidades Tensix, de modo que los desarrolladores puedan desplegar un modelo multimodal de 27.000 millones de parámetros en hardware no-GPU con un consumo energético contenido.

La cuantización emplea block floating point de 4 bits (`bfloat4_b`) en las capas DeltaNet, de atención y MLP, manteniendo el resto en `bf16`/`float32`. El repositorio ocupa 20,6 GB en formato empaquetado y declara una divergencia media de KL de 0,0254 respecto a BF16. El modelo base es multimodal (pipeline `image-text-to-text`), con soporte declarado de inglés y coreano, y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que permite ejecutar un modelo de razonamiento y visión de 27B en placas Tenstorrent con hasta 2.158 tok/s de prefill en 4 chips y 51 tok/s de decodificación, con un consumo de 234 W en ese mismo escenario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal híbrido con capas DeltaNet, atención y MLP (según la model card); detalles completos no disponibles |
| Parametros totales | 27B (según el nombre del modelo base Qwen/Qwen3.5-27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point de 4 bits (`bfloat4_b`) en DeltaNet, atención y MLP; `bf16`/`float32` en el resto |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados en `bfp4-packed/`; safetensors; desempaquetado a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-27B, un transformer multimodal de 27.000 millones de parámetros que, según la información disponible, incorpora capas DeltaNet junto con capas de atención y MLP. La cuantización de Xylolabs aplica `bfloat4_b` (block floating point de 4 bits) a las capas DeltaNet, de atención y MLP, dejando el resto de tensores en `bf16` o `float32`. Los pesos se empaquetan como tiles Tensix para su consumo directo por las NPU Wormhole y Blackhole a través de `tt-metal`/`ttnn`.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card no detalla innovaciones de entrenamiento; sí documenta el proceso de calibración de la cuantización (divergencia KL media de 0,0254 frente a BF16) y la verificación de coincidencia greedy-32 con `transformers` en 1 y 2 chips (32/32, PCC por capa >= 0,999988).

## Capacidades

- Generación de texto y razonamiento en inglés y coreano.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`); la model card indica que las ejecuciones con `--image` funcionan en Blackhole con `tensix-runner` v0.4.0 o superior.
- Ejecución sobre NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y kernels `tensix-kernels`.
- Decodificación trazada (traced decode) con MTP desactivado en los benchmarks publicados.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, matemáticas o modo de razonamiento extendido.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: desplegar un modelo de 27B con entrada de imagen y texto sobre placas Blackhole p300c usando `tensix-runner`, aprovechando el bajo consumo (82,9 W en 1 chip, 234,4 W en 4 chips).
- Servicio de chat en inglés o coreano con requisitos energéticos estrictos: la combinación de cuantización BFP4 y NPU permite sostener decodificación a 21-51 tok/s según el número de chips con una huella de 20,6 GB empaquetados.
- Evaluación de cuantizaciones de bajo bit: investigadores que comparan `bfloat4_b` frente a BF16 pueden reproducir la divergencia KL (0,0254) y la coincidencia greedy-32 documentada.
- Prototipado de pipelines de visión-lenguaje en entornos edge o de borde de rack: el soporte `--image` en Blackhole permite procesar consultas sobre imágenes sin GPU.
- Integración en flujos de agentes de código: la model card incluye un prompt listo para que un agente de programación descargue y ejecute el modelo con `tensix-runner`.
- Benchmarking de rendimiento de NPU: las métricas de prefill (hasta 2.158 tok/s) y decodificación (hasta 51,38 tok/s) sirven para dimensionar despliegues de 1, 2 o 4 chips.
- Investigación sobre formatos de tiles Tensix: el repositorio expone las herramientas `tensix-bfp-gptq` y `tensix-kernels` para desempaquetar a BF16 y recompilar kernels.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decodificación trazada sin MTP:

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.010,02 | 21,28 | 20,72 | 21,90 | 82,9 | 3,784 |
| 2 | 1.472,38 | 30,60 | 30,05 | 33,08 | 142,2 | 4,299 |
| 4 | 2.158,00 | 51,32 | 50,77 | 51,38 | 234,4 | 4,563 |

Calidad de la cuantización:

| Formato | Tamaño empaquetado (GB) | KL media frente a BF16 |
|---|---:|---:|
| Xylolabs BFP4 (`bfp4-packed/`) | 20,616 | 0,0254 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole. Los benchmarks publicados usan Blackhole p300c con límite de placa de 180 W.
- VRAM: no aplica (no es GPU); el repositorio empaquetado ocupa 20,6 GB y puede desempaquetarse a BF16 con `tensix-bfp-gptq`.
- GPU recomendadas: no disponible; el modelo está empaquetado para Tensix y no se documenta ejecución en GPU.
- Consumer GPU: no disponible; no se indica compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: `tensix-runner` (v0.4.0 o superior para imagen+texto) con `tensix-kernels` (rama v0.4.0) sobre TT-NN 0.83.0. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1.010 a 2.158 tok/s y decodificación de 21,28 a 51,38 tok/s según 1, 2 o 4 chips; energía de 3,784 a 4,563 J/tok.
- Nota: la primera ejecución compila los kernels y tarda más.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-Tenstorrent-Tensix (este) | 27B | No disponible | BFP4 empaquetado para Tensix | Apache 2.0 | Hugging Face (16 descargas) |
| Qwen/Qwen3.5-27B (base) | 27B | No disponible | Pesos originales para GPU/CPU | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3.5-27B | 27B | No disponible | No disponible | Apache 2.0 | No disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos frente a otras cuantizaciones ni frente al modelo base en GPU.

## Limitaciones y advertencias

- Solo se declaran inglés y coreano; el rendimiento en castellano no está verificado.
- La cuantización BFP4 introduce una divergencia media de KL de 0,0254 frente a BF16; no se documenta el impacto en tareas de razonamiento o visión.
- El modelo está empaquetado específicamente para NPU Tenstorrent Tensix; no es directamente ejecutable en GPU sin desempaquetar y reconvertir.
- Los benchmarks publicados corresponden a batch 1 y decodificación trazada sin MTP; el rendimiento con lotes mayores o MTP no está documentado.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni restricciones adicionales de licencia más allá de Apache 2.0 (con modificaciones anotadas en `NOTICE`).
- La longitud de contexto no está disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- El número de descargas (16) y likes (0) indica una adopción muy limitada; no hay evidencia comunitaria de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.5-27b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
