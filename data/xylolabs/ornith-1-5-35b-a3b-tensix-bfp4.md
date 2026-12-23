# Xylolabs/Ornith-1.5-35B-A3B-Tensix-BFP4

## Resumen

Ornith-1.5-35B-A3B-Tensix-BFP4 es una cuantización del modelo Ornith-1.5-35B-A3B (desarrollado por ornith-ai) realizada por Xylolabs para su ejecución sobre aceleradores NPU de Tenstorrent, en concreto la arquitectura Tensix. Se trata de un modelo de generación de texto de tipo Mixture-of-Experts con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, según la nomenclatura del identificador. El modelo base es un derivado de componentes de Qwen3.5, de ahí que herede licencias Apache 2.0 en esas partes.

La relevancia de esta ficha concreta reside en que no es un modelo nuevo, sino un artefacto de despliegue optimizado: los pesos están cuantizados en formato de bloque (block floating point) con `bfloat4_b` para los expertos enrutados y `bfloat8_b` para atención, expertos compartidos y la cabeza LM, almacenados como tiles de Tensix. El repositorio ocupa 21,2 GB empaquetados y está pensado para ejecutarse con `tensix-runner` sobre chips Blackhole (TT-QuietBox 2), con soporte de 1, 2 o 4 chips.

El modelo está orientado a texto únicamente (el decodificador de texto), con soporte declarado para inglés y coreano, licencia MIT y una degradación medida de 0,058 de KL medio frente a BF16 sobre 8.188 posiciones de texto en bruto en inglés y coreano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (derivado de componentes Qwen3.5) |
| Parámetros totales | ~35B (según nomenclatura del identificador; recuento no verificado) |
| Parámetros activos | ~3B (según nomenclatura del identificador; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Block floating point: `bfloat4_b` (expertos enrutados), `bfloat8_b` (atención, expertos compartidos, LM head), BF16 para el resto; almacenado como tiles de Tensix |
| Idiomas soportados | Inglés y coreano |
| Licencia | MIT (con componentes heredados de Qwen3.5 bajo Apache 2.0) |
| Formato de pesos | Safetensors empaquetados en tiles de Tensix (`text-bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-35B-A3B es un transformer de tipo Mixture-of-Experts con aproximadamente 35B parámetros totales y ~3B activos, lo que lo sitúa en la categoría de modelos MoE de tamaño medio-grande con coste de inferencia reducido. La model card de esta cuantización indica que el modelo base incorpora componentes de Qwen3.5, lo que explica la licencia Apache 2.0 en esas partes y la existencia de un fichero `NOTICE` que documenta la herencia y los cambios realizados para el uso solo de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable de este artefacto no está en el entrenamiento, sino en la cuantización: Xylolabs aplica un esquema de block floating point (BFP) con precisión mixta por tipo de tensor, empaquetando los pesos en tiles nativos de Tensix para su ejecución en NPUs de Tenstorrent. El proceso se documenta en el repositorio `tensix-bfp-gptq`, que incluye una utilidad para desempaquetar los tiles a BF16.

## Capacidades

- Generación de texto en inglés y coreano.
- Razonamiento y respuesta a preguntas de propósito general, heredados del modelo base MoE.
- Ejecución en modo decodificación trazada (traced decode) sobre NPUs Tensix, con coincidencia verificada frente a decodificación eager en 32 de 32 tokens greedy.
- Soporte de decodificación multi-token (MTP) en el modelo base, aunque desactivada en las mediciones publicadas.
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el artefacto es explícitamente solo texto.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia de bajo consumo energético en hardware Tenstorrent: el modelo está diseñado para ejecutarse en chips Blackhole con 185,7 W de consumo sostenido y 1,722 J/token en configuración de 4 chips, lo que lo hace adecuado para despliegues donde la eficiencia energética es prioritaria frente al throughput bruto.
- Servicio de generación de texto en inglés y coreano en entornos con NPUs Tensix: la ventana de idiomas declarada permite atender consultas y generación de contenido en ambos idiomas sin necesidad de modelos adicionales.
- Prototipado y evaluación de pipelines MoE cuantizados: el repositorio incluye métricas de KL frente a BF16 y scripts de desempaquetado, lo que facilita comparar el impacto de la cuantización BFP4/BFP8 en la calidad de salida antes de pasar a producción.
- Despliegue en clústeres TT-QuietBox 2 de 2 o 4 chips: las mediciones publicadas muestran 2.219,78 tok/s de prefill (pp512) con 2 chips y 2.837,61 tok/s con 4 chips, lo que permite dimensionar infraestructura para cargas de prefill intensivo.
- Investigación en cuantización de bloques para NPUs: el artefacto sirve como referencia reproducible para estudiar la degradación de calidad (0,058 de KL medio) de esquemas `bfloat4_b`/`bfloat8_b` sobre un MoE de 35B.
- Integración en flujos de trabajo con `tensix-runner`: el comando de ejemplo del autor permite lanzar consultas directas desde línea de comandos, útil para pruebas de humo y validación de despliegues.
- Evaluación comparativa de hardware: las métricas de throughput y energía por token publicadas permiten comparar Tensix Blackhole frente a GPUs en cargas de decodificación de modelos MoE.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificación sostenida (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `text-bfp4-packed/` | 1 | 1.441,02 | 76,14 | 75,35 | - | - | - |
| `text-bfp4-packed/` | 2 | 2.219,78 | 105,12 | 104,16 | - | - | - |
| `text-bfp4-packed/` | 4 | 2.837,61 | 95,27 | 93,54 | 107,85 | 185,7 | 1,722 |

Calidad de cuantización: KL medio de 0,058006 frente a BF16 sobre 8.188 posiciones de texto en bruto en inglés y coreano. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, en concreto chips Blackhole `p300c` (TT-QuietBox 2). No se documenta ejecución en GPU.
- Tamaño del repositorio: 21,2 GB empaquetados (`text-bfp4-packed/`), lo que da una cota inferior del espacio de almacenamiento necesario.
- Configuraciones soportadas: 1, 2 o 4 chips, con paralelismo tensorial (TP2 y TP4) en `tensix-runner`.
- VRAM en GPU: no disponible; el artefacto no está pensado para GPUs.
- Despliegue: `tensix-runner` v0.2.0 o superior; también es posible desempaquetar los tiles a BF16 con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Throughput y latencia: ver tabla de benchmarks (pp512 entre 1.441 y 2.837 tok/s; decodificación entre 76 y 108 tok/s según número de chips).
- Eficiencia energética: 1,722 J/token en configuración de 4 chips con 185,7 W de consumo sostenido.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible; el formato de tiles de Tensix no es estándar de esas herramientas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Tensix-BFP4 | ~35B totales / ~3B activos (no verificado) | no disponible | KL 0,058 frente a BF16; 76-108 tok/s en decodificación sobre Blackhole | MIT (componentes Qwen3.5 Apache 2.0) | Hugging Face, 45 descargas |
| ornith-ai/Ornith-1.5-35B-A3B (modelo base) | ~35B totales / ~3B activos (no verificado) | no disponible | no disponible | MIT | Hugging Face |
| Qwen3.5 (componentes heredados) | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos suficientes para comparar el rendimiento de este artefacto con alternativas cuantizadas de la misma categoría (por ejemplo, versiones GGUF o AWQ del mismo modelo base), ya que la información proporcionada solo cubre ejecución en Tensix.

## Limitaciones y advertencias

- Solo texto: el artefacto es el decodificador de texto; no incluye componentes multimodales aunque el modelo base pudiera tenerlos.
- Idiomas limitados a inglés y coreano; no se declara soporte para castellano ni otros idiomas.
- La cuantización introduce degradación medible: 0,058 de KL medio frente a BF16, lo que puede afectar a tareas sensibles a la precisión numérica.
- Dependencia de hardware específico: requiere NPUs Tenstorrent Tensix y `tensix-runner`; no es directamente utilizable en GPUs ni en stacks estándar como vLLM o llama.cpp.
- El recuento de parámetros del identificador no está verificado; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; deben evaluarse empíricamente antes de uso en producción.
- Licencia MIT en el artefacto, pero con componentes Qwen3.5 bajo Apache 2.0; es necesario revisar `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de redistribuir.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- Longitud de contexto no disponible; no debe asumirse una ventana concreta para planificar cargas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo
