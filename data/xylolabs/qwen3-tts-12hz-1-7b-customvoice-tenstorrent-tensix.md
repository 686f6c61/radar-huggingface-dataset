# Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-Tenstorrent-Tensix

## Resumen

Esta ficha cubre una cuantización de terceros del modelo TTS Qwen3-TTS-12Hz-1.7B-CustomVoice, publicada por Xylolabs y optimizada para las unidades de proceso neuronal (NPU) Tensix de Tenstorrent mediante los formatos block-floating-point (BFP). El modelo base, desarrollado por Qwen, es un sistema text-to-speech de 1.7B parámetros con una tasa de 12 Hz orientado a síntesis de voz con voces personalizables. Xylolabs redistribuye los pesos originales empaquetados en mosaicos (tiles) nativos de TT-NN para su ejecución en hardware Tenstorrent Blackhole, con dos variantes de precisión: bfp4-packed y bfp8-packed.

La relevancia de esta publicación radica en que permite ejecutar un modelo TTS de 1.7B en una única NPU Tenstorrent Blackhole p300c, con un tiempo real factor (RTF) de 0.421 en modo traced para la variante bfp4, lo que supone capacidad de síntesis más rápida que tiempo real con un consumo de 45.9 W. El repositorio pesa 3.6 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su integración en entornos de producción y prototipado sobre hardware no NVIDIA.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS base Qwen3-TTS-12Hz, cuantizado en formatos BFP para Tensix) |
| Parametros totales | 1.7B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (Talker attention/MLP), bfloat8_b (code predictor y speech decoder), bf16 (heads, text proj, rest) en bfp4-packed; bfloat8_b en bfp8-packed |
| Idiomas soportados | no disponible explícitamente; la variante `--language` acepta auto y nombres de idioma, con calibración GPTQ en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tiles empaquetados (safetensors/TT-NN, `tensix_pack.json`, `quant4.json`) |

## Arquitectura y entrenamiento

Los pesos provienen del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice y han sido cuantizados por Xylolabs para el formato block-floating-point de Tenstorrent. La arquitectura del modelo base (tipo transformer, según la nomenclatura Qwen3) no se detalla en la información proporcionada; lo que sí se especifica es el reparto de precisión por componente: en la variante bfp4-packed, las capas de atención y MLP del Talker usan bfloat4_b, mientras que el code predictor y el speech decoder usan bfloat8_b, y las cabezas (heads), proyección de texto y resto de parámetros permanecen en bf16. La variante bfp8-packed aplica bfloat8_b a atención y MLP de Talker, code predictor y speech decoder, manteniendo bf16 en cabezas, proyección de texto y resto.

La calibración GPTQ de la variante bfp4-packed se realizó con texto en inglés. El proceso de empaquetado genera mosaicos Tensix nativos mediante `tensix_pack.json` y `quant4.json`, y la carga se realiza con `tensix-runner` (v0.2.0 o superior) o desempaquetando con `tensix-bfp-gptq`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO sobre el modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en un modelo de 1.7B parámetros.
- Modo de voz personalizada con selección de hablante incorporado (`--speaker NAME`).
- Selección de idioma configurable (`--language NAME`), con valor por defecto `auto`.
- Ejecución nativa sobre NPU Tenstorrent Tensix (Blackhole p300c) mediante `tensix-runner`.
- Dos perfiles de precisión (bfp4-packed y bfp8-packed) que permiten intercambiar tamaño y fidelidad.
- Modo traced con `--kernels` que produce resultados greedy bit-exact frente a eager en equivalentes desempaquetados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada (ASR) ni thinking mode en la información disponible.

## Casos de uso

- Síntesis de voz en producción sobre infraestructura Tenstorrent: el modelo, en su variante bfp4-packed con modo traced, alcanza un RTF de 0.421 sobre una sola Blackhole p300c, lo que permite generar audio más rápido que tiempo real con coste energético bajo (45.9 W).
- Sistemas de lectura de contenidos en inglés: la calibración GPTQ está hecha con texto en inglés, por lo que es el escenario más fiable para generación de narraciones, artículos o documentación hablada.
- Prototipado de voces personalizadas: el parámetro `--speaker` permite seleccionar hablantes incorporados sin reentrenar, útil para pruebas de UX en asistentes de voz.
- Despliegue en entornos con restricción energética: el consumo de 38–46 W sobre NPU facilita la integración en dispositivos embebidos o racks de bajo presupuesto térmico.
- Integración en pipelines de generación de audio por lotes: el comando `tensix-runner speak` y la salida directa a WAV facilitan la automatización en scripts de procesamiento de texto a voz.
- Evaluación de cuantización BFP en TTS: investigadores pueden comparar la fidelidad de bfp4-packed frente a bfp8-packed, y ambos frente a los pesos originales del modelo base, usando el modo de verificación bit-exact de tensix-runner.

## Benchmarks y rendimiento

Datos de la model card sobre una única Blackhole p300c mediante `tensix-runner speak` (eager: 4 frases en inglés, hablante Ryan, seed 0; traced dual-stack `--kernels`):

| Variante | Modo | RTF en caliente | Wall / primer audio (s) | Audio (s) | Consumo (W) |
|---|---|---:|---:|---:|---:|
| bfp4 | traced `--kernels` | 0.421 | 2.63 | 6.24 | 45.9 |
| bfp8 | traced `--kernels` | 0.499 | 3.39 | 6.80 | 41.1 |
| bfp4-packed | eager | 1.5348 | 7.94 | 20.72 | 39.5 |
| bfp8-packed | eager | 1.5066 | 8.01 | 21.28 | 38.0 |

No se han publicado resultados de benchmarks estándar (e.g., MMLU, HumanEval, GSM8K) porque el modelo es de text-to-speech y la información disponible no incluye métricas de calidad perceptual (MOS, WER) comparativas con otros modelos.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Blackhole p300c (chip único). No se documenta soporte para GPU NVIDIA, AMD ni CPU en esta publicación.
- Tamaño en disco de los pesos empaquetados: bfp4-packed aproximadamente 1.968 MiB; bfp8-packed aproximadamente 2.640 MiB (total del repo: 3.6 GB).
- No aplica VRAM de GPU; el modelo está empaquetado para memoria Tensix.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o superior) con subcomando `speak`, y herramientas auxiliares `tensix-bfp-gptq` para desempaquetar y verificar. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: en modo traced bfp4, 2.63 s hasta el primer audio y RTF 0.421; en modo eager, RTF en torno a 1.5. El modo traced `--kernels` produce resultados greedy bit-exact frente a eager en equivalentes desempaquetados.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento o especificaciones de modelos TTS alternativos comparables (por ejemplo, otras variantes de Qwen3-TTS, modelos TTS de 1.7B o sistemas TTS cuantizados para otras NPU/GPU). Por tanto, la comparativa cuantitativa queda como no disponible.

| Modelo | Tamaño | Contexto | Rendimiento TTS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice-Tenstorrent-Tensix (bfp4-packed) | 1.7B | no disponible | RTF 0.421 traced sobre Blackhole p300c | Apache 2.0 | Hugging Face / tensix-runner |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (base) | 1.7B | no disponible | no disponible | Apache 2.0 (según esta publicación) | Hugging Face |
| Alternativas de TTS de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Específico de la plataforma: esta publicación solo funciona con hardware Tenstorrent Tensix y la herramienta `tensix-runner` v0.2.0 o superior; no es un checkpoint genérico utilizable en PyTorch, llama.cpp u otros entornos sin convertir.
- Calibración GPTQ en inglés: la cuantización bfp4-packed está calibrada con texto en inglés, por lo que la fidelidad en otros idiomas no está garantizada por la documentación.
- Idiomas no listados explícitamente en la información disponible; la bandera `--language` acepta nombres de idioma, pero no se enumeran los soportados.
- Al ser cuantización de 4 bits en componentes críticos (Talker attention/MLP en bf4), existen riesgos de degradación de calidad respecto al modelo original; el modo traced greedy bit-exact se refiere a repetibilidad numérica frente al equivalente desempaquetado, no a fidelidad frente al modelo base.
- Licencia Apache 2.0 en esta redistribución, pero las condiciones finales del modelo base deben verificarse en Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (cambios documentados en `NOTICE`).
- Proyecto comunitario independiente no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Descargas y likes igual a 0 en el momento de la consulta; la adopción es escasa, por lo que el soporte comunitario puede ser limitado.
- No se documentan mecanismos de evaluación de sesgos ni de mitigación de alucinaciones para el contenido sintetizado (aunque en TTS la alucinación se manifiesta como artefactos de audio o pronunciación errónea).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (revisión referenciada: 0c0e3051f131929182e2c023b9537f8b1c68adfe)
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-tts-12hz-1.7b-customvoice-tenstorrent-tensix/
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramienta de desempaquetado/cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
