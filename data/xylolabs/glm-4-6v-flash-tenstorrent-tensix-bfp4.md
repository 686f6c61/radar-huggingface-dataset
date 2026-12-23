# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4 es una cuantización en bloque de punto flotante (block floating point) del modelo multimodal zai-org/GLM-4.6V-Flash, publicada por Xylolabs y empaquetada específicamente para hardware Tenstorrent Tensix (Blackhole y Wormhole) mediante el stack tt-metal/ttnn. El repositorio contiene únicamente los pesos del decodificador de texto y de la cabeza LM en formato tile-packed, no el modelo completo: el codificador visual y el resto de componentes del pipeline image-text-to-text deben obtenerse del modelo base.

La relevancia de esta ficha radica en que es un ejemplo de cuantización de precisión mixta orientada a aceleradores no-GPU: las capas de atención y las proyecciones down del MLP usan `bfloat4_b` (con `bfloat8_b` en las capas 0-2), las proyecciones gate/up del MLP usan `bfloat8_b` y el resto se mantiene en `bf16`, todo en tiles nativos de Tensix. El resultado ocupa 9,43 GB en disco y se ejecuta con `tensix-runner` v0.2.0 o superior.

El modelo base es un modelo de visión-lenguaje de la familia GLM-4.6V de Zhipu (zai-org), con soporte declarado de chino e inglés y licencia MIT. Esta variante está pensada para despliegue en chips Tenstorrent, no en GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer multimodal (GLM-4.6V); empaquetado en tiles Tensix para tt-metal/ttnn |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precisión mixta: `bfloat4_b` (atención y MLP down, capas 3+), `bfloat8_b` (MLP gate/up y capas 0-2), `bf16` (resto); block floating point |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors tile-packed (`bfp4-mix-packed/`), compatible con `tensix-runner`; desempaquetable a `bf16` para Transformers |

Datos adicionales del repositorio: tamaño del repo 9,4 GB; pipeline `image-text-to-text`; librería declarada `transformers`; 40 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-4.6V-Flash es un modelo de visión-lenguaje de la familia GLM-4.6V, con pipeline image-text-to-text. Esta publicación no entrena un modelo nuevo: es una cuantización post-entrenamiento (GPTQ en block floating point, según el repositorio `tensix-bfp-gptq`) del decodificador de texto y de la cabeza LM, reorganizada en tiles Tensix para ejecutarse en el stack tt-metal/ttnn y en `tensix-runner`.

La estrategia de precisión es selectiva: se degradan a `bfloat4_b` las proyecciones de atención y las proyecciones down del MLP (a partir de la capa 3), se mantienen en `bfloat8_b` las proyecciones gate/up del MLP y las capas 0-2, y el resto permanece en `bf16`. La calidad de la cuantización se reporta con una KL media de 0,02167 y un Top-1 del 92,8 % sobre 16.256 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano). No se dispone de detalles sobre el dataset de entrenamiento del modelo base, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y comprensión de imagen en pipeline image-text-to-text (la parte visual depende del modelo base, no incluida en este repo).
- Razonamiento y respuesta conversacional en chino e inglés.
- Capacidad multimodal de entrada: imagen y texto (pipeline `image-text-to-text`).
- Ejecución en hardware Tenstorrent Tensix (Blackhole p300c verificado; Wormhole por el stack ttnn).
- Compatibilidad con `tensix-runner` v0.2.0+ y desempaquetado a `bf16` para uso con Transformers.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking ni audio en la información disponible.

## Casos de uso

- Inferencia multimodal en aceleradores Tenstorrent: desplegar un VLM en Blackhole p300c o Wormhole para tareas de imagen-texto sin GPU, usando `tensix-runner` y los pesos tile-packed.
- Evaluación de cuantización bfp4/bfp8 en producción: medir el impacto de `bfloat4_b`/`bfloat8_b` frente a `bf16` con las métricas KL y Top-1 publicadas antes de adoptar la precisión mixta en otros modelos.
- Servicio de preguntas y respuestas sobre imágenes en inglés o chino: el pipeline image-text-to-text permite consultas visuales con respuestas en ambos idiomas.
- Prototipado en entornos de bajo consumo: con 50 W medidos en Blackhole p300c y 3,931 J/token, es adecuado para despliegues con restricciones energéticas.
- Investigación en hardware abierto: usar el repo como referencia de empaquetado tile-packed y de cuantización block floating point para el stack tt-metal/ttnn.
- Integración en pipelines de Transformers: desempaquetar a `bf16` con `tensix_bfp.packed unpack` y ejecutar el modelo base en entornos estándar para comparar con la versión Tensix.
- Benchmarking de decodificación: usar los datos de pp512 (3.934 tok/s) y tg128 (11,57 tok/s a d0, 11,58 tok/s a d4096) como línea base en un chip.

## Benchmarks y rendimiento

Calidad de cuantización (KL media y Top-1 sobre 16.256 posiciones en inglés y coreano, WikiText-2 y Wikipedia en coreano):

| Carpeta | Precisión | Tamaño (GB) | KL media | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-mix-packed/` | Mixta bfp4/bfp8/bf16 | 9,430 | 0,02167 | 92,8 |

Rendimiento en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación eager, ttnn 0.83.0, paridad greedy 32/32, ruta de texto):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-mix-packed/` | 1 | 3.934 | 11,57 | 11,58 | 50,0 | 3,931 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Tensix (Blackhole p300c verificado; Wormhole soportado por tt-metal/ttnn).
- VRAM: no aplica; el despliegue es en chips Tenstorrent, no en GPU. El repo ocupa 9,4 GB en disco.
- GPU recomendadas: no disponible (no es un modelo para GPU).
- Consumo medido: 50 W en Blackhole p300c con batch 1 y decodificación eager; 3,931 J/token.
- Throughput medido: 3.934 tok/s en prefill (pp512) y ~11,6 tok/s en generación (tg128) en un solo chip.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior; desempaquetado a `bf16` con `tensix_bfp.packed unpack` para Transformers.
- No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: no disponible de forma explícita; puede estimarse a partir de tg128 (~11,6 tok/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Licencia | Hardware |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4 | No disponible | No disponible | bfp4/bfp8/bf16 mixta | MIT | Tenstorrent Tensix |
| zai-org/GLM-4.6V-Flash (base) | No disponible | No disponible | bf16 (original) | MIT | GPU/CPU estándar |
| Otras cuantizaciones de GLM-4.6V-Flash | No disponible | No disponible | No disponible | MIT | GPU (según formato) |

No se dispone de datos de benchmarks comparativos frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo contiene los pesos del decodificador de texto y la cabeza LM; el codificador visual y el resto del pipeline image-text-to-text deben obtenerse del modelo base zai-org/GLM-4.6V-Flash.
- La cuantización a `bfloat4_b`/`bfloat8_b` introduce degradación: KL media 0,02167 y Top-1 92,8 % (frente a `bf16` original, no reportado aquí).
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Idiomas soportados limitados a chino e inglés; no se documenta cobertura multilingüe adicional.
- Dependencia estricta de `tensix-runner` v0.2.0+ y del stack tt-metal/ttnn; no es ejecutable directamente en GPU sin desempaquetar a `bf16`.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los benchmarks de rendimiento se midieron en un único chip Blackhole p300c con batch 1 y decodificación eager; el rendimiento en otros chips o configuraciones puede diferir.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; aplican los del modelo base.
- Licencia MIT según la model card original; se debe citar zai-org/GLM-4.6V-Flash y respetar el archivo NOTICE con los cambios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/glm-4.6v-flash-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: ./BENCHMARKS.md (en el repositorio)
