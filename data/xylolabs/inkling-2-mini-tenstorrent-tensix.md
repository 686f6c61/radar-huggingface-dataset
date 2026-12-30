# Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix

## Resumen

Inkling-2-Mini Tenstorrent Tensix es una versión cuantizada del modelo Inkling-2-Mini de Thinking Machines Lab, publicada por Xylolabs y preparada específicamente para ejecutarse en aceleradores Tensix de Tenstorrent (Wormhole y Blackhole). El modelo emplea una arquitectura de mezcla de expertos (MoE) y ha sido cuantizado a formatos BFP4 y BFP8 nativos del formato de bloques de Tensix. Resuelve el problema de desplegar modelos MoE de gran tamaño sobre hardware alternativo a las GPU NVIDIA, permitiendo inferencia local en NPU de Tenstorrent con un consumo energético reducido.

Su relevancia radica en que el modelo cuantizado ocupa 20,041 GB empaquetados en la carpeta `bfp4/`, lo que permite ejecutarlo en un solo chip Blackhole p300c con alrededor de 35,6 W de potencia de placa y 4,99 tok/s en decodificación trazada de 512 tokens. La licencia Apache 2.0 facilita su adopción comercial, aunque exige cumplir también la política de uso aceptable del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), derivada de thinkingmachines/Inkling-2-Mini |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP4 y BFP8: `bfloat4_b` para proyecciones gate/up de expertos enrutados; `bfloat8_b` para proyecciones down, atención y cabeza LM; `bf16` para embeddings, normas, convoluciones y pesos de router; `fp32` para sesgos de router y consultas de bucle |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (sujeta además a la Política de Uso Aceptable de Thinking Machines Lab) |
| Formato de pesos | safetensors (`top.safetensors` y `layers-00.safetensors` a `layers-23.safetensors`), con valores `bf16` almacenados sobre la rejilla Tensix BFP de destino según `export.json` |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini de Thinking Machines Lab, una arquitectura de mezcla de expertos, según se deduce de las etiquetas (`moe`) y de la estructura de expertos enrutados descrita en la ficha. La versión de Xylolabs no reentrena el modelo, sino que cuantiza los pesos de la revisión `1fb4134b9a74f9681054f4ef82e4bf1f458a2337` para que se adapten a las rejillas de bloques BFP de los NPU Tensix. Las proyecciones gate/up de los expertos enrutados se almacenan en `bfloat4_b`; las proyecciones down de expertos, las proyecciones de atención y la cabeza LM en `bfloat8_b`; los embeddings, normas, convoluciones y pesos de router en `bf16`; y los sesgos de router y las consultas de bucle (etiqueta `inkling2-loop`) en `fp32`.

El número de tokens de entrenamiento, la composición del dataset, la longitud de contexto y si el modelo base empleó RLHF o DPO no están disponibles en la información proporcionada. La ficha incluye un archivo `BENCHMARKS.md` con comparaciones de precisión, pero sus resultados no se han incluido en los datos disponibles. Es relevante señalar que las versiones anteriores de `tensix-runner` a v0.2.1 intercambian las matrices gate y up de cada experto, por lo que se requiere v0.4.0 o posterior para evitar salidas repetitivas.

## Capacidades

- Generación de texto en inglés mediante pipeline `text-generation`.
- Arquitectura MoE con enrutamiento por experto, cuantizada para NPU Tensix.
- Soporte de formato de bloques BFP4 y BFP8 específico de Tenstorrent.
- Inferencia local en chip Wormhole o Blackhole (un solo chip Blackhole p300c validado).
- No se ha especificado soporte de tool calling o function calling.
- No se ha especificado soporte de agentes o razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (etiqueta `language: en`).
- No se ha especificado modo de razonamiento extendido, visión ni audio.

## Casos de uso

- Inferencia local en NPU Tenstorrent: el modelo está cuantizado para ejecutarse en un único chip Blackhole p300c con 35,6 W de potencia de placa, lo que lo hace adecuado para despliegues con restricciones energéticas o sin GPU NVIDIA, usando `tensix-runner` v0.4.0 o superior.
- Pruebas de precisión de cuantización: dado que la ficha referencia `BENCHMARKS.md` y la carpeta `bfp4/` de 20,041 GB, el modelo sirve para evaluar pérdidas de precisión al cuantizar MoE a BFP4/BFP8 frente al modelo base `thinkingmachines/Inkling-2-Mini`.
- Generación de texto en inglés en entornos embebidos o de borde: la etiqueta de pipeline `text-generation` y el soporte de un solo dispositivo permiten integrarlo en aplicaciones de autocompletado o respuesta a preguntas de un solo turno en inglés.
- Investigación en cuantización y formatos de bloques: la ficha documenta el mapeo exacto de cada tensor a su rejilla BFP (`bfloat4_b`, `bfloat8_b`, `bf16`, `fp32`) en `export.json`, útil para estudiar cuantización adaptada a hardware específico.
- Referencia reproducible de ejecución: el procedimiento de inicio rápido (`hf download` más compilación de kernels con `tensix-kernels` v0.4.0) permite reproducir resultados en investigación académica o industrial sin infraestructura de GPU.
- Prototipado de carga de modelos MoE en `tensix-runner`: el modelo cuantizado y los kernels de Xylolabs sirven como base para desarrollar y probar nuevos kernels de MoE sobre Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión en la información disponible (`BENCHMARKS.md` se menciona pero no se incluyen sus cifras). Los únicos datos medidos disponibles son de velocidad de inferencia:

| Métrica | Valor |
|---|---|
| Carpeta evaluada | `bfp4/` |
| Chips | 1 |
| Hardware | Blackhole p300c en QuietBox 2 |
| Fecha de medición | 29 de diciembre de 2026 |
| Versión de software | `tensix-runner` y `tensix-kernels` v0.4.0 |
| Condición | Decodificación trazada de 512 tokens nuevos tras prompt de 32 tokens, mediana de 3 ejecuciones |
| Velocidad | 4,99 tok/s (tg512) |
| Potencia de placa | 35,6 W |
| Energía | 7,15 J/tok |

## Requisitos de hardware

- NPU compatible: chip Tenstorrent Wormhole o Blackhole; validado en un único chip Blackhole p300c en QuietBox 2.
- No cabe en GPU consumer: el modelo está cuantizado en formatos BFP propietarios de Tensix y requiere `tensix-runner` v0.4.0 o posterior junto con `tensix-kernels` v0.4.0.
- Tamaño empaquetado de la carpeta `bfp4/`: 20,041 GB; tamaño total del repositorio: 52,2 GB.
- Despliegue: `tensix-runner` (v0.4.0 o posterior) con `tensix-kernels` v0.4.0. La primera ejecución compila kernels y tarda más tiempo.
- Latencia y throughput: 4,99 tok/s en decodificación trazada de 512 tokens después de un prompt de 32 tokens en un Blackhole p300c (mediana de 3 ejecuciones).
- Consumo: 35,6 W de placa y 7,15 J/tok en el escenario anterior.
- No se dispone de datos de VRAM ni de requisitos para GPU NVIDIA o AMD.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini Tenstorrent Tensix (`bfp4/`) | BFP4/BFP8 en safetensors | Tensix (Wormhole, Blackhole) | Apache 2.0 + Política de Uso Aceptable | Hugging Face, repo `Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix` |
| thinkingmachines/Inkling-2-Mini (base) | no disponible en la información | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos MoE cuantizados de la misma clase | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos cuantizados comparables de la misma categoría ni cifras de rendimiento del modelo base que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Idiomas: únicamente inglés (`language: en`); no se ha confirmado capacidad multilingüe.
- Datos ausentes: no se han publicado el número de parámetros, la longitud de contexto ni las cifras de precisión en benchmarks.
- Compatibilidad de software: las versiones de `tensix-runner` anteriores a v0.2.1 intercambian las matrices gate y up de cada experto y producen respuestas que repiten una frase; se requiere v0.4.0 o posterior.
- Rendimiento bajo en decodificación: 4,99 tok/s en Blackhole p300c para el escenario medido, adecuado para pruebas o tareas por lotes, no para interacción en tiempo real de alta velocidad.
- Licencia: el uso derivado de `thinkingmachines/Inkling-2-Mini` también está sujeto a la Política de Uso Aceptable de Thinking Machines Lab; conviene revisar `LICENSE`, `NOTICE` y dicha política antes de desplegar en producción.
- Riesgo de alucinación: no se dispone de evaluaciones de fiabilidad factual en la información proporcionada.
- Sesgos: no se dispone de información sobre sesgos evaluados o mitigados.
- Primera ejecución: la compilación inicial de kernels incrementa la latencia de arranque.
- Esta es una cuantización del modelo base; las diferencias frente al original se documentan en `NOTICE`, pero no se detallan en la información disponible.
- Proyecto comunitario independiente: no está afiliado, avalado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/inkling-2-mini-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-bfp-gptq (rama `v0.4.0`)
- Política de uso aceptable de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
- Archivo de benchmarks: `BENCHMARKS.md` en el repositorio del modelo
- Archivos de licencia y cambios: `LICENSE` y `NOTICE` en el repositorio del modelo
