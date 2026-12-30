# Xylolabs/TML-d24-varloop-research-Tenstorrent-Tensix

## Resumen

TML-d24-varloop-research-Tenstorrent-Tensix es una cuantizacion especifica para aceleradores Tenstorrent Tensix (Wormhole y Blackhole) del modelo base thinkingmachines/TML-d24-varloop-research. La publica Xylolabs, proyecto comunitario independiente sin afiliacion con Tenstorrent Inc., y su objetivo es ejecutar el modelo de tres capas (d24, varloop) sobre la pila tt-metal/ttnn haciendo uso de formatos de bloque flotante propietarios del hardware (bfloat4_b y bfloat8_b) en lugar de cuantizacion entera convencional.

El modelo base tiene arquitectura MoE con 24 capas y etiquetas de bucle iterativo del tipo "inkling2-loop", disenado para generacion de texto en ingles. La cuantizacion reduce el repo a 20,041 GB en el directorio bfp4/ (frente a los 52,2 GB del repo completo), manteniendo embeddings, normalizaciones, convoluciones y pesos del router en bf16, y bias del router y queries del bucle en fp32 para preservar la fidelidad numerica en las operaciones criticas.

Es relevante ahora porque las mediciones de divergencia KL frente a la referencia F32 dequantizada son muy bajas: 0,011966 en WikiText-2 (95,29% de fidelidad), 0,033081 en Chat (90,33%) y 0,009906 en datos held-out (96,60%), lo que muestra la viabilidad practica de desplegar modelos MoE grandes en silicio de Tenstorrent con perdida numerica acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE) y mecanismo de bucle iterativo denotado "inkling2-loop" |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point: bfloat4_b (expertos enrutados gate/up), bfloat8_b (expertos enrutados down, proyecciones de atencion y LM head), bf16 (embeddings, norms, convoluciones, pesos del router), fp32 (bias del router y queries del bucle) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (top.safetensors y layers-00.safetensors a layers-23.safetensors), con valores bf16 sobre la rejilla de bloques flotantes de Tensix, indexados en export.json |

## Arquitectura y entrenamiento

El modelo base thinkingmachines/TML-d24-varloop-research emplea una arquitectura Mixture of Experts de 24 capas con una innovacion de bucle iterativo ("varloop" / "inkling2-loop") que repite pasadas adicionales sobre el bloque del modelo. Las mediciones de KL se realizan a 3 pases de bucle sobre chunks de 512 tokens, posiciones 256-510, lo que confirma que el bucle es un componente operativo de la inferencia y no solo un detalle de entrenamiento. El ratio de parametros activos frente a totales, el numero de expertos por capa y el numero de tokens de entrenamiento no se detallan en la informacion disponible.

El proceso de cuantizacion de Xylolabs es una GPTQ de bloque flotante (repo tensix-bfp-gptq) ajustada a los *grids* nativos bfloat4_b y bfloat8_b de Tensix. Los expertos enrutados gate/up se comprimen a 4 bits de bloque flotante, mientras que la proyeccion down, las proyecciones de atencion y el LM head mantienen 8 bits. Embeddings, normalizaciones, convoluciones y pesos del router se conservan en bf16; el bias del router y las queries del bucle se dejan en fp32, presumiblemente porque el enrutamiento y la iteracion amplifican errores numericos. Los tensores se empaquetan como valores bf16 ya situados en su rejilla objetivo, de modo que tt-metal/ttnn los consume sin conversion en tiempo de ejecucion.

## Capacidades

- Generacion de texto en ingles, pipeline declarado text-generation.
- Razonamiento multi-paso mediante el mecanismo de bucle iterativo ("varloop").
- Modelo de arquitectura MoE, lo que activa solo una fraccion del computo por token (ratio no disponible).
- Cuantizacion nativa para NPU Tenstorrent Tensix (Wormhole, Blackhole) con formatos bfloat4_b y bfloat8_b.
- Soporte de tool calling: no disponible segun la informacion publicada.
- Capacidades de agentes, vision, audio o thinking mode: no disponible segun la informacion publicada.
- Multilingue mas alla del ingles: no disponible.

## Casos de uso

- Servicio de generacion de texto en appliance Tenstorrent: el modelo se carga directamente desde bfp4/ en Wormhole o Blackhole mediante tensix-runner y se expone como endpoint en un nodo con NPU, sin GPUs NVIDIA en la ruta de inferencia.
- Investigacion de algoritmos de bucle iterativo: el modelo ejecuta 3 pases del bucle por defecto en las mediciones de KL, lo que permite estudiar el efecto del numero de iteraciones sobre la perplejidad y la fidelidad numerica.
- Evaluacion de fidelidad de cuantizacion en silicio no-GPU: los valores KL por dominio (WikiText-2, chat, held-out) permiten trazar curvas de calidad frente a coste de memoria, muy utiles para comparar politicas bfloat4_b vs bfloat8_b.
- Migracion de modelos MoE de GPU a NPU: el repo exporta export.json con el indice de formatos por tensor, lo que permite construir pipelines de conversion reutilizables para otros modelos de la familia TML.
- Pruebas de integracion de tt-metal/ttnn: al ser un modelo de 24 capas con un unico directorio bfp4/, resulta manejable para CI de kernels que verifican la ejecucion de ops MoE cuantizadas.
- Generacion asistida en entornos donde NVIDIA esta restringido o no disponible: la licencia Apache-2.0 y el formato empaquetado reducen la barrera de despliegue a un solo comando hf download con --include "bfp4/*".
- Benchmarking de comparativas bfp: el README referencia rivales en BENCHMARKS.md, lo que permite usar el modelo como referencia de base en estudios comparativos de formatos de bloque flotante.

## Benchmarks y rendimiento

| Metrica | Xylolabs BFP4 (bfp4/) | Referencia |
|---|---:|---|
| Tamano empaquetado (GB) | 20,041 | 52,2 (repo completo) |
| WikiText-2 KL | 0,011966 | F32 dequantizado |
| WikiText-2 fidelidad | 95,29% | F32 dequantizado |
| Chat KL | 0,033081 | F32 dequantizado |
| Chat fidelidad | 90,33% | F32 dequantizado |
| Held-out KL | 0,009906 | F32 dequantizado |
| Held-out fidelidad | 96,60% | F32 dequantizado |

Las metricas se obtienen por emulacion en host frente a la referencia F32 dequantizada, a 3 pases de bucle sobre chunks de 512 tokens (posiciones 256-510). No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Acelerador: NPU Tenstorrent Tensix, familias Wormhole y Blackhole (formato bfloat4_b y bfloat8_b).
- Memoria: el directorio bfp4/ ocupa 20,041 GB empaquetado; el repo completo con otros formatos ocupa 52,2 GB. Requiere al menos ~20 GB de memoria de dispositivo para los pesos en Tensix.
- GPU convencional: no disponible; los pesos estan en rejillas de bloque flotante Tensix y no estan pensados para ejecucion directa en GPU.
- Despliegue: XylolabsInc/tensix-runner sobre tt-metal/ttnn; guia en modelzoo.xylolabs.com. Se descarga con hf download --include "bfp4/*".
- VRAM estimada en GPU: no disponible.
- Latencia y throughput: no disponibles en la informacion publicada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano empaquetado | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs BFP4 (este repo) | Cuantizacion bfp4/bfp8 para Tensix | 20,041 GB | no disponible | Apache-2.0 | Hugging Face, tensix-runner |
| thinkingmachines/TML-d24-varloop-research | Modelo base original (no cuantizado) | 52,2 GB (repo con formatos) | no disponible | Apache-2.0 segun base_model | Hugging Face |
| Rivales listados en BENCHMARKS.md | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes para comparar frente a modelos MoE de tamano similar fuera de la familia TML.

## Limitaciones y advertencias

- Solo ingles: el campo language declara unicamente en.
- Doble cuantizacion (4/8 bits de bloque) sobre un modelo base ya investigativo aumenta la divergencia en dominios fuera de los medidos; chat es el dominio con peor fidelidad (90,33%).
- Los KL se han medido con emulacion en host y no sobre hardware Wormhole/Blackhole real, por lo que el comportamiento numerico en silicio puede diferir.
- Contexto maximo y consumo de memoria por token no estan documentados; no se puede garantizar ejecucion en configuraciones distintas a las de tensix-runner.
- Restriccion de plataforma: los pesos bfp no son portables a GPU/CPU sin dequantizacion adicional; el repo base es la ruta adecuada para otros entornos.
- Licencia Apache-2.0 en este repo; la licencia del modelo base figura como Apache-2.0 en el metadata, pero se recomienda verificar antes de uso comercial.
- Proyecto comunitario: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; probablemente similares o superiores a los del base por la cuantizacion.
- Sin resultados de benchmarks academicos (MMLU, HumanEval, GSM8K), por lo que la calidad de tareas no se puede verificar con datos publicados aqui.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/TML-d24-varloop-research-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research (revision 657b53ba5da7baefe9ff15dca5cd25f5bd3dbaa2)
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/tml-d24-varloop-research-tenstorrent-tensix/
- BENCHMARKS.md (ruta relativa al repo de Hugging Face): ./BENCHMARKS.md
- Licencia: ./LICENSE
