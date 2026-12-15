# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4 es una cuantización en bloque de punto flotante (block floating point) de los pesos del decodificador de texto del modelo multimodal zai-org/GLM-4.6V-Flash, empaquetados en formato de tiles de Tensix para su ejecución en hardware Tenstorrent (Blackhole y Wormhole). Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y está pensado para el runtime `tensix-runner` sobre la pila `tt-metal`/`ttnn`.

El interés de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue: reduce los pesos del decodificador de texto a un esquema mixto `bfloat4_b`/`bfloat8_b`/`bf16` de 9,43 GB, manteniendo una fidelidad de 92,8 % de Top-1 y un KL medio de 0,02167 frente al modelo original en 16.256 posiciones de inglés y coreano. El codificador de visión se omite, por lo que el artefacto cubre solo la ruta de texto.

La relevancia actual es que permite ejecutar un modelo de la familia GLM-4.6V sobre aceleradores Tensix con un consumo medido de 50 W en un chip Blackhole p300c, lo que abre la puerta a inferencia local de bajo consumo fuera del ecosistema NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (GLM-4.6V); este artefacto contiene solo el decodificador de texto y el LM head, en tiles Tensix |
| Parametros totales | No disponible (el recuento de parámetros del Hub está sin verificar; no se debe inferir el tamaño a partir de él) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (atención y down de MLP, `bfloat8_b` en capas 0-2), `bfloat8_b` (gate/up de MLP), `bf16` (resto) |
| Idiomas soportados | zh, en (según etiquetas del Hub; los benchmarks de KL cubren inglés y coreano) |
| Licencia | MIT (heredada de la model card original) |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-mix-packed/`); descomprimibles a `bf16` para Transformers |
| Tamano del repo | 9,4 GB |
| Modelo base | zai-org/GLM-4.6V-Flash |
| Pipeline | image-text-to-text |
| Runtime | `tensix-runner` (`fc5416c` o posterior), `ttnn 0.83.0` |

## Arquitectura y entrenamiento

Este repositorio no entrena un modelo: cuantiza y reempaqueta los pesos del decodificador de texto de GLM-4.6V-Flash. La cuantización emplea block floating point, un esquema en el que cada bloque de valores comparte un exponente y los mantiene en un formato de baja precisión (`bfloat4_b` o `bfloat8_b`), lo que reduce el ancho de banda de memoria sin perder tanto rango dinámico como una cuantización entera uniforme. La asignación de precisión es mixta: atención y la proyección down del MLP usan `bfloat4_b` (con `bfloat8_b` en las capas 0-2 para proteger las capas iniciales), gate/up del MLP usan `bfloat8_b` y el resto permanece en `bf16`.

Los pesos se empaquetan en tiles Tensix, un formato específico del hardware de Tenstorrent que requiere el runtime `tensix-runner` o el desempaquetado con `tensix_bfp.packed unpack` para volver a `bf16` y cargar en Transformers. El codificador de visión del modelo base queda fuera del artefacto. No se dispone de datos sobre el entrenamiento original de GLM-4.6V-Flash (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto en inglés y chino (idiomas declarados en el Hub).
- Razonamiento y conversación multi-turno heredados del modelo base GLM-4.6V-Flash.
- Procesamiento de imagen y texto según el pipeline `image-text-to-text` del Hub, aunque el codificador de visión se omite en este artefacto, por lo que la ruta de visión no está operativa tal cual.
- Ejecución en hardware Tenstorrent Tensix (Blackhole p300c verificado; Wormhole mencionado en las etiquetas).
- Inferencia de baja potencia: 50 W medidos en Blackhole p300c con batch 1.
- Paridad greedy 32/32 frente al modelo de referencia en la ruta de texto.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de bajo consumo en aceleradores Tenstorrent: el artefacto está diseñado para ejecutarse en un chip Blackhole p300c con 50 W de consumo, lo que lo hace adecuado para despliegues en entornos con restricciones térmicas o de energía donde no se quiere depender de GPU NVIDIA.
- Evaluación de cuantización block floating point: investigadores que estudian el impacto de `bfloat4_b`/`bfloat8_b` en modelos multimodales pueden usar este artefacto como caso de estudio con métricas publicadas (KL medio 0,02167, Top-1 92,8 %).
- Prototipado de pipelines de texto en chino e inglés: el decodificador de texto funciona de forma autónoma para tareas de generación y razonamiento en ambos idiomas, útil para validar flujos antes de integrar la ruta de visión.
- Benchmarking de hardware Tensix: el repositorio publica métricas de pp512 (3.934 tok/s) y tg128 (11,57 tok/s a d0, 11,58 tok/s a d4096) que sirven como referencia reproducible para comparar configuraciones de `tt-metal`/`ttnn`.
- Integración en `tensix-runner`: desarrolladores que ya usan este runtime pueden descargar el artefacto y ejecutarlo directamente con el comando documentado, sin necesidad de convertir pesos.
- Conversión y desempaquetado a `bf16` para Transformers: el script `tensix_bfp.packed unpack` permite recuperar los pesos en `bf16` para ejecutar el modelo en GPUs convencionales o en CPU, útil como paso intermedio en pipelines de evaluación.
- Investigación sobre eficiencia energética: la métrica de 3,931 J/token publicada permite comparar el coste energético de la inferencia en Tensix frente a otras plataformas.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización (KL sobre 16.256 posiciones de inglés y coreano; WikiText-2 y Wikipedia en coreano):

| Carpeta | Precisión | Tamaño (GB) | KL medio | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-mix-packed/` | Atención y down de MLP `bfloat4_b` (`bfloat8_b` en capas 0-2); gate/up de MLP `bfloat8_b`; resto `bf16` | 9,430 | 0,02167 | 92,8 |

Rendimiento en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación eager simple, `ttnn 0.83.0`; paridad greedy 32/32, ruta de texto):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-mix-packed/` | 1 | 3.934 | 11,57 | 11,58 | 50,0 | 3,931 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Hardware objetivo: chip Tenstorrent Blackhole p300c (verificado) o Wormhole (mencionado en las etiquetas); no está pensado para GPU NVIDIA ni CPU.
- VRAM equivalente: no aplica; el artefacto ocupa 9,43 GB en el repositorio y se ejecuta en la memoria del acelerador Tensix.
- GPU recomendadas: no disponible; el artefacto requiere hardware Tensix.
- Cabe en GPU de consumo: no, al menos no en su formato empaquetado; sería necesario desempaquetar a `bf16` (tamaño resultante no disponible) para ejecutarlo en Transformers sobre GPU convencional.
- Opciones de despliegue: `tensix-runner` (`fc5416c` o posterior) sobre `ttnn 0.83.0`; desempaquetado a `bf16` con `tensix_bfp.packed unpack` para Transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: pp512 de 3.934 tok/s y tg128 de 11,57 tok/s (d0) y 11,58 tok/s (d4096) en un Blackhole p300c a 50 W, con 3,931 J/token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4 (este) | No disponible | No disponible | MIT | Hugging Face, 113 descargas, 0 likes | Cuantización BFP para Tensix; solo decodificador de texto; 9,43 GB |
| zai-org/GLM-4.6V-Flash | No disponible | No disponible | MIT (según la model card original) | Hugging Face | Modelo base multimodal completo, incluido codificador de visión |
| Otras cuantizaciones de GLM-4.6V-Flash | No disponible | No disponible | No disponible | No disponible | No se han identificado en la información proporcionada |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (cuantizaciones para Tensix de otros modelos multimodales) más allá del modelo base.

## Limitaciones y advertencias

- El codificador de visión se omite: el artefacto no puede procesar imágenes por sí solo, pese a que el pipeline del Hub sea `image-text-to-text`.
- Solo se ha verificado la ruta de texto con paridad greedy 32/32; el comportamiento en otras tareas no está documentado.
- La cuantización `bfloat4_b` introduce pérdida de fidelidad (KL medio 0,02167, Top-1 92,8 %); no es equivalente al modelo en `bf16`.
- Los benchmarks de KL cubren inglés y coreano, pero los idiomas declarados son zh y en; no hay datos de calidad en chino.
- Requiere hardware Tenstorrent Tensix y el runtime `tensix-runner` (`fc5416c` o posterior) con `ttnn 0.83.0`; no es ejecutable directamente en GPU NVIDIA, CPU o ecosistemas como vLLM o llama.cpp sin desempaquetado previo.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; son los heredados del modelo base GLM-4.6V-Flash.
- La licencia MIT se hereda de la model card original; los cambios se documentan en `NOTICE`. Se debe citar a zai-org/GLM-4.6V-Flash.
- El recuento de parámetros del Hub está sin verificar; no se debe inferir el tamaño del modelo a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/desempaquetado `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- `BENCHMARKS.md`: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
