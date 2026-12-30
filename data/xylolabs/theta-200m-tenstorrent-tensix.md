# Xylolabs/theta-200m-Tenstorrent-Tensix

## Resumen

Theta-200M es un autoencoder de espacio de pesos (*weight-space*) de 200 millones de parámetros: codifica los pesos de una red neuronal en un espacio latente compacto y diferenciable, y los decodifica de vuelta a pesos funcionales. El modelo original lo desarrolla WeightSpace Labs y este repositorio, publicado por Xylolabs, ofrece una exportación cuantizada en formatos nativos de Tenstorrent Tensix (`bfloat8_b` y `bfloat4_b`) del checkpoint `weightspacelabs/theta-200m` (revisión `f7e7f518f777`).

La variante es relevante porque demuestra que un modelo de espacio de pesos puede empaquetarse en formatos de bloque de precisión reducida BFP8/BFP4 para hardware Tensix con una fidelidad de pesos mínima de 0,999966 (PCC) en BFP8 y 0,991989 en BFP4 sobre las 64 matrices lineales del transformer encoder/decoder, manteniendo sin cuantizar AdaLN, proyecciones de E/S, capas del sampler y la tabla LAPE. Con licencia MIT y un tamaño de repositorio de 2,2 GB, sirve como referencia práctica para desplegar modelos de espacio de pesos en aceleradores Tenstorrent (Wormhole, Blackhole) y como base para experimentos de comparación, reconstrucción y optimización de modelos en espacio latente.

El modelo no es un modelo de lenguaje: no genera texto ni atiende instrucciones. Su entrada y salida son tensores de pesos de redes neuronales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoencoder de espacio de pesos; matrices del encoder/decoder empaquetadas en bloques BFP (formato Tensix) |
| Parametros totales | 200M (modelo base `weightspacelabs/theta-200m`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no procesa texto) |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`, `bfp8-packed/`) y BFP4 (`bfloat4_b`, `bfp4-packed/`, ~4,5 bits); AdaLN, proyecciones de E/S, sampler y `preprocessing/lape.safetensors` sin cuantizar |
| Idiomas soportados | no disponible (modelo de espacio de pesos, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetado por tiles (`bfp8-packed/`, `bfp4-packed/`), con utilidad de verificación y desempaquetado `tensix_bfp.packed` |

## Arquitectura y entrenamiento

Theta es un modelo fundacional de redes neuronales basado en transformer, que aprende codificando y decodificando directamente los pesos de otras redes. El checkpoint de 200M forma parte de una familia cuyo mayor tamaño es un transformer de 3B parámetros entrenado sobre 50.000 modelos de pesos abiertos, seleccionados de más de 3,2 millones disponibles en Hugging Face. El objetivo de entrenamiento es de reconstrucción de pesos, sin RLHF ni DPO; la capacidad emergente es que modelos relacionados se agrupan en el espacio latente, lo que habilita comparación, reconstrucción y optimización de redes en ese espacio.

La innovación concreta de este repositorio es la cuantización por bloques BFP orientada a hardware Tenstorrent Tensix, mediante `tensix-bfp-gptq`: se empaquetan por tiles las 64 matrices lineales del encoder y el decoder (BFP8 con 0,27 GB y BFP4 con 0,17 GB), mientras que AdaLN, proyecciones de entrada/salida, capas del sampler y la tabla LAPE permanecen en su precisión original. La reconstrucción de pesos se valida en CPU (PyTorch 2.15.0) contra el checkpoint original con PCC y error relativo L2 por matriz.

## Capacidades

- Codificación de los pesos de una red neuronal en un vector latente compacto y diferenciable.
- Decodificación del latente a un conjunto de pesos funcionales de la red original.
- Refinamiento en espacio latente: unos pasos de optimización sobre el latente mejoran la precisión del modelo reconstruido.
- Optimización de pesos en espacio latente frente a Adam: reducción del número de pasos para alcanzar la misma precisión de test.
- Agrupamiento en espacio latente: redes relacionadas quedan próximas entre sí.
- Reconstrucción y comparación de modelos de distinta arquitectura (CNN, ViT, MLP).
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades de agente, visión ni audio.
- Soporte de precisión reducida nativa para tensores Tensix (BFP8 y BFP4) mediante desempaquetado a BF16/float.

## Casos de uso

- Exploración en hardware Tenstorrent: cargar los pesos empaquetados BFP8/BFP4 en Wormhole o Blackhole para evaluar rendimiento y acierto del encoder/decoder fuera de NVIDIA, verificando primero con `tensix_bfp.packed verify`.
- Reconstrucción y depuración de checkpoints: reconstruir una red pública a partir de su latente Theta y medir su precisión top-1 antes y después de 10 pasos de refinamiento para decidir si es reutilizable.
- Compresión del almacenamiento de catálogos de modelos: el export BFP4 ocupa 0,17 GB frente a 0,27 GB en BFP8 y al tamaño BF16 completo, lo que reduce el coste de servidor y transferencia en catálogos internos.
- Búsqueda de modelos similares: usar los latentes para agrupar redes por proximidad y detectar duplicados o variantes derivadas en un catálogo interno antes de desplegarlas.
- Investigación en aprendizaje en espacio de pesos: comparar curvas de entrenamiento de modelos pequeños optimizando sus latentes frente a Adam (por ejemplo, CNN CIFAR-10 o MLP de Higgs), usando el export BFP8 como sustituto del checkpoint original.
- Integración en pipelines de CI para modelos pequeños: verificar automáticamente en cada versión del checkpoint original que las métricas de reconstrucción (PCC mínimo y rel-L2 medio) no regresionan tras cambios de cuantización.
- Estudio de cuantización TI: servir el export empaquetado como referencia para validar implementaciones propias de BFP8/BFP4 en kernels Tensix sin depender de los pesos sin comprimir.

## Benchmarks y rendimiento

Fidelidad del export cuantizado respecto al checkpoint original de `weightspacelabs/theta-200m`, medida en CPU con PyTorch 2.15.0 sobre las 64 matrices del transformer:

| Carpeta | Tamano | Matrices empaquetadas | Min weight PCC | Mean weight PCC | Mean rel-L2 |
|---|---:|---:|---:|---:|---:|
| BFP8 `bfp8-packed/` | 0,27 GB | 64 | 0,999966 | 0,999973 | 0,00728 |
| BFP4 `bfp4-packed/` | 0,17 GB | 64 | 0,991989 | 0,993694 | 0,11205 |

Precisión reconstruida del checkpoint base Theta-200M (datos del modelo original, no de este export):

| Red | Original | Theta-200M (reconstrucción → 10 pasos de refinamiento) |
|---|---:|---:|
| ResNet-18, CIFAR-10 (no visto) | 86,3% | 79,0% → 80,6% |
| ResNet-18, CIFAR-100 (no visto) | 69,6% | 59,1% → 63,2% |
| ViT-S, CIFAR-10 (no visto) | 85,1% | 39,2% → 60,9% |
| ResNet-18, ImageNet | 69,7% | 34,0% → 42,6% |

Métricas agregadas de la familia Theta (checkpoint base, no del export): Theta-200M alcanza 37,9% top-1 medio de reconstrucción y 44,6% tras 10 pasos de refinamiento, con una aceleración de 1,33× en optimización latente frente a Adam.

| Modelo | Reconstrucción top-1 | Tras 10 pasos | Aceleración frente a Adam |
|---|---:|---:|---:|
| Theta-200M | 37,9% | 44,6% | 1,33× |
| Theta-1B | 47,7% | 55,1% | 1,23× |
| Theta-3B | 55,0% | 65,3% | 1,46× |

No se han publicado benchmarks de inferencia (latencia, throughput) para el export Tensix en la información disponible.

## Requisitos de hardware

- VRAM estimada: el export BFP8 ocupa 0,27 GB y el BFP4 0,17 GB en disco; una vez desempaquetado a BF16, el checkpoint base de 200M ocupa en torno a 0,4 GB, más las copias de trabajo del encoder/decoder.
- GPU recomendadas: no aplica para la ruta nativa Tenstorrent (requiere aceleradores Wormhole o Blackhole con soporte Tensix). La verificación y el desempaquetado funcionan en CPU con PyTorch 2.15.0.
- GPU de consumo: cabe en cualquier GPU de gama media o incluso en CPU, dado el tamaño de 200M parámetros, aunque no se ha publicado un plan de despliegue en CUDA para el formato empaquetado.
- Opciones de despliegue: utilidades `tensix_bfp.packed verify` y `tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`; el checkpoint base se puede cargar con el código `weightspacelabs/theta`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|
| theta-200m-Tenstorrent-Tensix (este) | 200M | Autoencoder de espacio de pesos, export BFP8/BFP4 para Tensix | MIT | Hugging Face, pesos empaquetados |
| weightspacelabs/theta-200m | 200M | Autoencoder de espacio de pesos, pesos originales | MIT | Hugging Face |
| weightspacelabs/theta-1B | 1B | Misma familia, mayor capacidad de reconstrucción | MIT | Hugging Face |
| weightspacelabs/theta-3B | 3B | Misma familia, entrenado sobre 50.000 modelos abiertos | MIT | Hugging Face |

No se dispone de otros modelos comparables de cuantización BFP para Tensix evaluados en la información proporcionada; el repositorio publica una comparación con RTN en `BENCHMARKS.md`, cuyos números detallados no están en los datos disponibles.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no responde instrucciones, no genera texto ni admite tool calling o agentes. El prompt de la model card está pensado para que un agente de código lo ejecute, no para el modelo.
- La cuantización BFP4 degrada apreciablemente respecto a BFP8: rel-L2 medio de 0,112 frente a 0,00728 y PCC mínimo de 0,991989 frente a 0,999966. Para trabajo de precisión se recomienda BFP8.
- La fidelidad publicada es de pesos (PCC y rel-L2), no de precisión downstream tras decodificar; no hay medición de caída de precisión de las redes reconstruidas con el export cuantizado.
- El export no incluye todas las capas: AdaLN, proyecciones de E/S, sampler y `preprocessing/lape.safetensors` quedan sin cuantizar y el fichero LAPE se distribuye aparte en `preprocessing/`.
- El formato empaquetado no se carga directamente con el código de Theta; requiere el paso de desempaquetado previo con `tensix-bfp-gptq`.
- Requiere una revisión concreta del modelo base (`f7e7f518f777`); versiones posteriores del checkpoint original pueden no ser compatibles.
- Proyecto comunitario independiente, no afiliado, patrocinado ni avalado por Tenstorrent Inc.
- La licencia MIT permite uso comercial sin restricciones de atribución adicionales más allá del aviso de copyright y de las marcas de terceros.
- Modelo pequeño dentro de la familia: la reconstrucción top-1 media (37,9%) es inferior a la de Theta-1B y Theta-3B, por lo que la calidad de las redes decodificadas es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/theta-200m-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/weightspacelabs/theta-200m/tree/f7e7f518f777035b8cb0dedf835603145c3caedf
- Guía de ejecución en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/theta-200m-tenstorrent-tensix/
- Repositorio de cuantización Tensix BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark publicado del export: https://huggingface.co/Xylolabs/theta-200m-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Informe de cuantización: https://huggingface.co/Xylolabs/theta-200m-Tenstorrent-Tensix/blob/main/quant_report.json
- Blog de Theta: https://weightspacelabs.ai/theta/?utm_source=huggingface&utm_medium=readme&utm_campaign=theta-release
- Paper de Theta: https://arxiv.org/abs/2612.25075
- Código de Theta: https://github.com/weightspacelabs/theta
- Notebook de inicio rápido: https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Referencias citadas en los tags: arXiv:2406.09997, arXiv:2603.23408, arXiv:2510.02096, arXiv:2607.03551, arXiv:2409.04434, arXiv:2303.04143, arXiv:2603.10090
