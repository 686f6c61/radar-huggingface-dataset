# Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4 es una cuantización de Qwen/Qwen3.6-35B-A3B realizada por Xylolabs para su despliegue nativo sobre las NPU Tensix de Tenstorrent, en particular la tarjeta Blackhole p300c. El export empaqueta en formato *block floating point* de 4 bits (`bfloat4_b`) las capas de atención, el módulo DeltaNet y los expertos enrutados y compartidos del modelo base, mientras que el resto de pesos permanece en `bf16` en disposición de tiles Tensix. El resultado es un directorio `bfp4-packed/` de 23,586 GB que mantiene una divergencia media KL de 0,05013 frente al modelo original sobre 8.188 posiciones de texto plano en inglés y coreano.

La relevancia de este repositorio reside en que demuestra que un modelo híbrido de 35.000 millones de parámetros con 3.000 millones activos puede ejecutarse en inferencia local sobre hardware acelerador no-GPU con una fidelidad numérica medida, y con un consumo de 54,8 W por chip en configuración de un solo dispositivo. No es un checkpoint para CUDA ni para GPUs convencionales: su valor está en habilitar la arquitectura Tensix de Tenstorrent con un formato de cuantización diseñado para las unidades de tile de bfloat4.

El modelo mantiene el pipeline `image-text-to-text` del base, lo que implica capacidad multimodal de entrada imagen y texto, y conserva la licencia Apache 2.0 del original. Requiere `tensix-runner` v0.2.0 o superior para inferencia y permite desempaquetar a `bf16` para usarlo desde Transformers mediante la herramienta `tensix_bfp.packed unpack`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida con atención Transformer + DeltaNet y mezcla de expertos (MoE), según el modelo base Qwen3.6-35B-A3B; export en tiles Tensix |
| Parametros totales | 35B (designación del modelo base; recuento sin verificar según Hugging Face) |
| Parametros activos | 3B (designación del modelo base; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block floating point de 4 bits) en atención, DeltaNet y expertos enrutados y compartidos; `bf16` en el resto |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano, pero no se declara la lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`), 23,586 GB; desempaquetable a `bf16` |
| Tamaño del repositorio | 23,6 GB |
| Pipeline declarado | image-text-to-text |
| Librería declarada | transformers |
| Runtime requerido | `tensix-runner` v0.2.0 o superior; `ttnn` 0.83.0 para los benchmarks publicados |

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: es una conversión de pesos de Qwen/Qwen3.6-35B-A3B, un modelo híbrido que combina atención de tipo Transformer con DeltaNet —un mecanismo de estado linealizado— y una arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token. La cuantización se aplica sobre atención, DeltaNet, expertos enrutados y expertos compartidos con el formato `bfloat4_b`, un esquema de block floating point de 4 bits con exponente compartido por bloque, que reduce el coste de memoria y encaja con la unidad de cómputo por tiles de Tensix. El resto de las capas se mantiene en `bf16` con disposición de datos en tiles Tensix, de modo que el runtime `ttnn` puede procesarlas sin reordenamientos en tiempo de ejecución.

No se documenta en la información disponible el proceso de calibración o cuantización post-entrenamiento más allá del nombre de la herramienta asociada (`tensix-bfp-gptq`) y del directorio `bfp4-packed/`. Tampoco se publican datos sobre volúmenes de entrenamiento originales, composición del dataset ni fases de RLHF o DPO del modelo base. La métrica de fidelidad ofrecida por el autor es la divergencia media de Kullback-Leibler de 0,05013 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano), que cuantifica la degradación introducida por el paso a bfloat4_b.

La innovación técnica concreta de este export es el empaquetado en tiles y la explotación de `FABRIC_1D_RING` en configuraciones multiproceso (4 chips), lo que permite escalar la inferencia por tensor-parallel de 1 a 2 y 4 chips con ganancias medidas en `pp512` y `tg128`.

## Capacidades

- Generación de texto autoregresiva con decodificación plano (`plain decode`) validada en benchmarks.
- Razonamiento y matemáticas inherentes al modelo base Qwen3.6-35B-A3B.
- Generación de código y uso de herramientas, heredados del modelo base.
- Capacidad multimodal de entrada imagen y texto, según el pipeline declarado `image-text-to-text`; la ejecución con `--image` requiere `tensix-runner` v0.2.0 o posterior.
- Razonamiento multi-paso y soporte de agentes, inherentes al modelo base.
- Capacidades multilingües: la evaluación del export cubre inglés y coreano; no se declara lista oficial de idiomas.
- Modo de cómputo agregado: inferencia sobre NPU Tensix (Blackhole p300c) con escalado de 1 a 4 chips por tensor-parallel.
- No se documentan en la información disponible capacidades de salida de audio, visión generativa ni etiquetas think explícitas para este export.

## Casos de uso

- Inferencia de modelos grandes en servidores sin GPU: despliegue en un TT-QuietBox 2 con 4 Blackhole p300c para servir un modelo de 35B con 3B activos con hasta 116,97 tok/s en régimen sostenido, evitando dependencias de CUDA.
- Prototipado de arquitecturas híbridas: validar el comportamiento de un modelo con DeltaNet + MoE cuantizado a bfloat4_b frente al original usando la métrica KL sobre textos de evaluación propios.
- Evaluación comparativa de formatos de cuantización: usar `bfp4-packed/` como punto de referencia en experimentos de block floating point contra int4, GGUF Q4_K y afines.
- Investigación en hardware no-GPU: estudiar cómo los tiles Tensix y `ttnn` asignan operadores de atención, DeltaNet y expertos MoE, y cómo escala el rendimiento con el número de chips (`pp512` de 1.958 a 2.906 tok/s y `tg128` de 80,31 a 104,99 tok/s).
- Servicio de generación de texto con restricción de consumo energético: con 54,8 W por chip en inferencia de un solo dispositivo y 0,606 J/tok, adecuado para nodos edge con potencia limitada.
- Flujos de imagen-texto: transcripción, descripción o preguntas sobre imágenes mediante la interfaz `--image` de `tensix-runner`.
- Conversión de pesos para pipelines mixtos: desempaquetar el `bfp4-packed` a `bf16` con `python -m tensix_bfp.packed unpack` para ejecutarlo en Transformers y comparar resultados frente al modelo base en el mismo entorno.

## Benchmarks y rendimiento

Los resultados publicados corresponden exclusivamente a la eficiencia de ejecución en Tenstorrent Blackhole p300c (TT-QuietBox 2, TDP de 180 W, batch 1, decodificación plana, trazas con `--kernels`, `ttnn` 0.83.0). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 90,53 | 54,8 | 0,606 |
| `bfp4-packed/` | 2 (TP2) | 2.521 | 97,85 | 95,80 | 108,28 | 103,1 | 0,952 |
| `bfp4-packed/` | 4 (TP4) | 2.906 | 104,99 | 101,87 | 116,97 | 183,9 | 1,573 |

Fidelidad numérica: la divergencia KL media es de 0,05013 sobre 8.188 posiciones de texto plano en inglés y coreano. Coincidencia frente a ejecución eager: 32/32 en las configuraciones de 1, 2 y 4 chips. En la configuración de 4 chips se usó el código fuente de `tensix-runner` del 2026-12-19 y de `tensix-kernels` del 2026-12-17 con `FABRIC_1D_RING`.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, en concreto Blackhole p300c. No hay soporte documentado para GPUs NVIDIA, AMD ni Apple.
- Unidad de alojamiento: TT-QuietBox 2 con 1, 2 o 4 chips de 180 W de TDP.
- Memoria: el export `bfp4-packed/` ocupa 23,586 GB; el repositorio completo ocupa 23,6 GB. La VRAM por chip no está detallada; no disponible.
- GPU de consumo: no aplica; el modelo no está preparado para CUDA ni para tarjetas RTX 4090, A100 o H100.
- Despliegue: `tensix-runner` v0.2.0 o superior; `ttnn` 0.83.0; `tt-metal`; `tt-forge`. Para Transformers es necesario desempaquetar a `bf16`, lo que aumenta el tamaño por encima de los 23,6 GB.
- Latencia y throughput: `pp512` de 1.958 a 2.906 tok/s; `tg128` de 80,31 a 104,99 tok/s según número de chips; hasta 116,97 tok/s de decodificación sostenida; 0,606 a 1,573 J/tok.
- Escalado multiproceso: tensor-parallel de 1 a 2 y 4 chips con rendimiento creciente, aunque con consumo proporcional al número de dispositivos.

## Comparativa con modelos similares

No hay información disponible sobre versiones comparables del mismo modelo (por ejemplo, cuantizaciones GGUF, AWQ o int4 de Qwen3.6-35B-A3B) ni sobre el rendimiento numérico del modelo base sin cuantizar en los mismos benchmarks. Los únicos puntos de comparación internos son las configuraciones de 1, 2 y 4 chips y la fidelidad KL frente al modelo base.

| Modelo | Parámetros | Contexto | Cuantización | Hardware | Licencia |
| --- | --- | --- | --- | --- | --- |
| Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4 | 35B totales / 3B activos (recuento sin verificar) | no disponible | bfloat4_b + bf16 | NPU Tensix (Blackhole p300c) | Apache 2.0 |
| Qwen/Qwen3.6-35B-A3B | 35B / 3B | no disponible | bf16 original | GPU convencional | Apache 2.0 |
| Otras cuantizaciones del base | no disponible | no disponible | no disponible | no disponible | Apache 2.0 (según base) |

Si el lector necesita comparar con cuantizaciones alternativas para GPU, conviene consultar el Model Zoo de Xylolabs y la model card del base, ya que no se han recogido esos datos en esta ficha.

## Limitaciones y advertencias

- Dependencia estricta de hardware: el checkpoint solo se ejecuta en NPU Tensix con `tensix-runner` v0.2.0 o superior; en GPU o CPU hay que desempaquetar a `bf16` y perder el formato `bfloat4_b`.
- Divergencia numérica conocida: KL media de 0,05013 frente al original, que puede acumularse en tareas de código o razonamiento de precisión; no es una cuantización sin pérdida.
- Riesgo de alucinación: heredado del modelo base; no se documentan mitigaciones específicas para este export.
- Evaluación limitada: solo se publica KL sobre 8.188 posiciones en inglés y coreano, no resultados de benchmarks estándar de calidad, por lo que no se puede cuantificar la degradación en tareas complejas.
- Contexto: la longitud de contexto no está documentada en esta ficha; los benchmarks solo alcanzan `d4096` en decodificación, con un rendimiento ligeramente inferior (`tg128 d4096` frente a `tg128 d0`).
- Idiomas: la lista oficial de idiomas soportados no está disponible; la evidencia de calidad cubre únicamente inglés y coreano.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse el archivo `LICENSE` y revisar `NOTICE`, que recoge los cambios del export.
- Advertencia de marcas: proyecto comunitario no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Prestaciones: la inferencia en 4 chips multiplica el consumo (183,9 W frente a 54,8 W en uno) y la energía por token (1,573 frente a 0,606 J/tok), por lo que el escalado no es energéticamente neutral.
- Herramienta de desempaquetado: `tensix_bfp.packed unpack` proviene de `XylolabsInc/tensix-bfp-gptq`; no se documenta su matriz de soporte para versiones de Transformers ni el impacto en memoria de la conversión.
- Contador de descargas bajo (102) y un solo like: superficie de validación externa reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas de benchmarks completas: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4/blob/main/LICENSE
- Notas de cambios: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4/blob/main/NOTICE
