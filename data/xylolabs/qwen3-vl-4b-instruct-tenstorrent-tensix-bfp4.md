# Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4 es una exportación cuantizada del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, empaquetada en formato de tiles para aceleradores Tenstorrent Tensix (Blackhole y Wormhole). La cuantización emplea el formato `bfloat4_b` para las capas MLP y `bfloat8_b` para la atención, manteniendo el resto en `bf16`. El repositorio lo publica Xylolabs, un proyecto comunitario no afiliado a Tenstorrent Inc., y requiere el runtime `tensix-runner` para su ejecución.

El modelo base es un vision-language model de 4.000 millones de parámetros con arquitectura densa, contexto nativo de 256.000 tokens ampliable a 1 millón, y capacidades destacadas de percepción espacial, comprensión de vídeo de larga duración, OCR en 32 idiomas y agente visual sobre interfaces gráficas. Esta versión cuantizada reduce el peso del repositorio a 4,1 GB y permite desplegar el modelo en hardware Tenstorrent con un consumo medido de 75,3 W en una sola chip Blackhole p300c.

Es relevante porque demuestra la viabilidad de ejecutar modelos multimodales de última generación sobre NPUs alternativas a GPU, con una degradación mínima (KL medio de 0,0284 frente a BF16) y tasas de decodificación de hasta 145,88 tokens por segundo en configuraciones de cuatro chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-language) con Interleaved-MRoPE, DeepStack y alineación texto-timestamp |
| Parametros totales | 4B (modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | 256K nativo, ampliable a 1M |
| Tipos de cuantizacion | `bfloat4_b` (MLP), `bfloat8_b` (atención), `bf16` (resto), empaquetado en tiles Tensix |
| Idiomas soportados | en, ko (etiquetados en el repo); el modelo base soporta OCR en 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer denso multimodal que combina un codificador visual ViT con un decoder de lenguaje. Incorpora tres innovaciones arquitectónicas: Interleaved-MRoPE, que asigna frecuencias posicionales sobre tiempo, ancho y altura para mejorar el razonamiento en vídeo de largo horizonte; DeepStack, que fusiona características ViT de múltiples niveles para afinar la alineación imagen-texto; y alineación texto-timestamp, que sustituye a T-RoPE para localizar eventos con precisión temporal. El modelo se distribuye en variantes Instruct y Thinking, siendo esta la Instruct.

Los detalles concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La cuantización de Xylolabs aplica GPTQ con precisión `bfloat4_b` en las capas MLP y `bfloat8_b` en los bloques de atención, manteniendo el resto en `bf16`, con un KL medio de 0,0284 respecto al modelo BF16 original. El proceso de empaquetado y desempaquetado está disponible en el repositorio `tensix-bfp-gptq`.

## Capacidades

- Generación de texto y razonamiento multimodal con fusión texto-visión.
- Comprensión de imágenes y vídeo, incluyendo vídeos de varias horas con indexación a nivel de segundo.
- OCR en 32 idiomas, robusto ante baja iluminación, desenfoque y rotación, con soporte para caracteres raros y jerga técnica.
- Percepción espacial avanzada: posiciones de objetos, puntos de vista, oclusiones, grounding 2D y 3D.
- Agente visual: reconocimiento de elementos en GUIs de PC y móvil, invocación de herramientas y ejecución de tareas.
- Generación de código visual: Draw.io, HTML, CSS y JavaScript a partir de imágenes o vídeos.
- Razonamiento STEM y matemáticas con análisis causal y respuestas basadas en evidencia.
- Reconocimiento visual amplio: celebridades, anime, productos, monumentos, flora y fauna.
- Capacidades multilingües: etiquetado en inglés y coreano en este repo; el modelo base cubre más idiomas vía OCR.
- Soporte de tool calling y flujos multi-paso propios de agentes (según las capacidades del modelo base).

## Casos de uso

- Automatización de atención al cliente con soporte visual: el modelo puede procesar capturas de pantalla o fotos enviadas por el usuario junto con texto, manteniendo conversaciones multi-turno gracias a su contexto de 256K tokens, útil en soporte técnico donde el cliente adjunta evidencias visuales.
- Análisis de documentos escaneados y OCR multilingüe: extracción de texto de facturas, contratos o formularios en 32 idiomas con tolerancia a baja calidad de imagen, adecuado para pipelines de digitalización en back-office.
- Agentes sobre interfaces gráficas: dado que reconoce elementos de GUIs de PC y móvil e invoca herramientas, puede emplearse en automatización de pruebas RPA o asistentes que operan aplicaciones de escritorio.
- Generación de código a partir de mockups: conversión de capturas de interfaces en HTML, CSS, JS o diagramas Draw.io, útil en prototipado rápido y equipos de front-end.
- Comprensión de vídeo de larga duración: indexación y consulta de vídeos de horas con localización temporal precisa, aplicable a vigilancia, análisis de reuniones o revisión de material audiovisual.
- Razonamiento STEM asistido por imagen: resolución de problemas de matemáticas o ciencias a partir de fotografías de enunciados o diagramas, con análisis causal y respuestas justificadas.
- Despliegue en hardware Tenstorrent para inferencia de bajo consumo: con 75,3 W en una chip Blackhole p300c y 98 tokens/s de decodificación, encaja en entornos edge o servidores con restricciones energéticas donde no se quiere depender de GPU.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, relojes de fábrica, batch 1, decodificación trazada simple, MTP desactivado, `ttnn 0.83.0`, `tensix-runner fc5416c`/`2e9d5c7`, `--kernels 02d7470`/`2dae43e`; 32/32 coincidencias greedy). Ruta de texto medida.

| Configuración | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.264,75 | 98,00 | 81,92 | 98,45 | 75,3 | 0,765 |
| `bfp4-packed/` | 2 | 4.980,52 | 109,39 | 95,80 | 123,67 | 118,7 | 0,960 |
| `bfp4-packed/` | 4 | 5.789,30 | 125,93 | 113,82 | 145,88 | 204,7 | 1,403 |

Calidad de cuantización: KL medio de 0,0284 frente a BF16 para `bfp4-packed/`.

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo base Qwen3-VL-4B-Instruct; la model card original incluye gráficas de rendimiento multimodal y de texto puro, pero sin cifras tabuladas en el texto proporcionado.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c, Wormhole). No está pensado para GPU convencional.
- VRAM: no aplica; el modelo se ejecuta sobre memoria y tiles de Tensix. El repositorio ocupa 4,1 GB en disco.
- Configuraciones medidas: 1 chip (75,3 W), 2 chips (118,7 W) y 4 chips (204,7 W) en Blackhole p300c.
- Runtime: `tensix-runner` (commit `e4361257` o superior), con `ttnn 0.83.0`.
- Despliegue: descarga con `hf download` de la carpeta `bfp4-packed/*` y ejecución con `tensix-runner run`. El desempaquetado a `bf16` se realiza con `python -m tensix_bfp.packed unpack` del repo `tensix-bfp-gptq`.
- Throughput: 98,00 tokens/s (tg128) en 1 chip, 125,93 en 4 chips; en contexto largo (d4096) baja a 81,92 tokens/s en 1 chip y 113,82 en 4 chips.
- Eficiencia: 0,765 J/tok en 1 chip, 0,960 en 2 chips, 1,403 en 4 chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4 | 4B | 256K (1M ampliable) | Apache 2.0 | Tenstorrent Tensix | Cuantizado bfp4/bfp8, KL 0,0284 vs BF16 |
| Qwen/Qwen3-VL-4B-Instruct (original) | 4B | 256K (1M ampliable) | Apache 2.0 | GPU estándar | Pesos BF16 sin cuantizar |
| Qwen3-VL-8B-Instruct | 8B | 256K (1M ampliable) | Apache 2.0 | GPU estándar | Misma familia, mayor tamaño |

No se dispone de datos de rendimiento comparativo entre esta versión cuantizada y el modelo base en benchmarks estándar dentro de la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible; al tratarse de un modelo entrenado con datos web, cabe esperar sesgos propios de la familia Qwen.
- Alucinación: riesgo inherente a modelos de lenguaje; la cuantización a bfloat4 en MLP introduce una degradación medible (KL 0,0284) que puede agravar errores en tareas sensibles.
- Contexto e idioma: aunque el modelo base soporta OCR en 32 idiomas, este repositorio etiqueta únicamente inglés y coreano; el rendimiento en otros idiomas no está verificado.
- Licencia: Apache 2.0 permite uso comercial, pero el proyecto es comunitario y no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- Dependencia de runtime: requiere `tensix-runner` (commit `e4361257`+) y `ttnn 0.83.0`; no es ejecutable directamente con transformers, vLLM ni llama.cpp.
- Los benchmarks publicados corresponden solo a la ruta de texto; el rendimiento multimodal en Tenstorrent no está medido en la información disponible.
- El recuento de parámetros del repo está marcado como no verificado; el tamaño de 4,1 GB corresponde a pesos cuantizados, no a BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat Qwen: https://chat.qwenlm.ai/
- Paper Qwen3-VL (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL (arXiv:2502.13923): https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL (arXiv:2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen-VL (arXiv:2308.12966): https://arxiv.org/abs/2308.12966
