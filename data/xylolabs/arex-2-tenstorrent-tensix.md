# Xylolabs/AREX-2-Tenstorrent-Tensix

## Resumen

AREX-2-Tenstorrent-Tensix es una distribucion cuantizada de BAAI/AREX-2, un fine-tune orientado a agentes del modelo Qwen/Qwen3.8-27B, empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El trabajo lo publica Xylolabs y no esta afiliado a Tenstorrent. El problema que resuelve es doble: reducir el peso de un modelo de 27B de parametros hasta formatos de 18,5 GB o 31,9 GB, y entregar los pesos ya troceados en tiles Tensix con una precision por carpeta, de modo que puedan ejecutarse directamente sobre hardware Tenstorrent mediante `tensix-runner` y `tt-metal`/`ttnn`.

La cuantizacion emplea block floating point (BFP) con formatos `bfloat4_b` y `bfloat8_b`, aplicados a las capas de atencion, DeltaNet y MLP, mientras que el LM head queda en `bfloat8_b` y el resto en `bf16`. La model card reporta una divergencia KL media frente a BF16 de 0,03640 para BFP4 y 0,00082 para BFP8, medida sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, con y sin plantilla de chat.

La relevancia actual es que el modelo sale del ecosistema GPU convencional: el pipeline declarado es `image-text-to-text`, la licencia es Apache 2.0 y el repositorio ocupa 47,0 GB. Es una pieza de infraestructura para quien quiera evaluar modelos de 27B con capacidad de vision y agentes sobre aceleradores Tenstorrent en lugar de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (hibrida lineal/atencion), segun la model card |
| Parametros totales | 27B (heredados de Qwen/Qwen3.8-27B, indicado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block floating point: `bfloat4_b`, `bfloat8_b`, y `bf16` para las capas no cuantizadas |
| Idiomas soportados | no disponibles (la evaluacion KL incluye WikiText-2 en ingles y Wikipedia en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); conversion a BF16 mediante `tensix-bfp-gptq` |
| Tamano del repositorio | 47,0 GB |
| Carpeta BFP4 | 18,572 GB empaquetados; KL medio 0,03640 |
| Carpeta BFP8 | 31,927 GB empaquetados; KL medio 0,00082 |
| Modelo base | BAAI/AREX-2 (relacion: quantized) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La model card describe el modelo base como un fine-tune para agentes de Qwen/Qwen3.8-27B. La arquitectura combina atencion con capas DeltaNet, un mecanismo de atencion lineal recurrente que reduce el coste de memoria frente a atencion completa; la cuantizacion BFP actua precisamente sobre atencion, DeltaNet y MLP. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el fine-tune de agentes.

La innovacion tecnica de esta publicacion es el empaquetado: los pesos se almacenan como tiles Tensix con una precision por carpeta, de forma que el runtime no necesita reconvertir formatos en tiempo de carga. La cuantizacion es de tipo GPTQ con block floating point, implementada en el proyecto `tensix-bfp-gptq`, que tambien permite desempaquetar a BF16. La model card indica que la decodificacion trazada en las pruebas se ejecuta con MTP desactivado y que la coincidencia greedy-32 con transformers es de 32/32 en todas las filas medidas, con PCC por capa igual o superior a 0,999972.

## Capacidades

- Generacion de texto y razonamiento en un modelo de 27B de parametros.
- Procesamiento de imagen y texto: el pipeline declarado es `image-text-to-text` y la model card indica que las ejecuciones con `--image` funcionan en Blackhole con `tensix-runner` v0.2.0 o posterior.
- Fine-tune orientado a agentes, segun la descripcion del modelo base.
- Ejecucion sobre NPU Tenstorrent Wormhole y Blackhole mediante `tensix-runner`, `tt-metal`, `ttnn` y `tt-forge`.
- Cuantizacion seleccionable por carpeta: BFP4 para menor huella y BFP8 para mayor fidelidad numerica.
- Soporte multilingue: no disponible como lista explicita; la evaluacion de KL cubre ingles y coreano.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en NPU Tenstorrent Blackhole: descargar `bfp4-packed/` y ejecutar con `tensix-runner` sobre TT-QuietBox 2, aprovechando el escalado de 1 a 4 chips medido en la model card (de 21,45 a 45,73 tokens/s en tg128).
- Despliegue con restriccion de memoria: la carpeta BFP4 ocupa 18,572 GB empaquetados frente a 31,927 GB de BFP8, lo que permite encajar el modelo en configuraciones de un solo chip o en nodos con presupuesto de memoria ajustado.
- Evaluacion de fidelidad de cuantizacion: usar las dos carpetas para comparar el impacto de BFP4 frente a BFP8 con la metrica KL reportada (0,03640 frente a 0,00082) antes de fijar una precision en produccion.
- Flujos multimodal imagen-texto: emplear `--image` en Blackhole con `tensix-runner` v0.2.0 o superior para tareas de descripcion o pregunta-respuesta sobre imagenes.
- Investigacion en atencion lineal: el modelo incluye capas DeltaNet, por lo que sirve para estudiar el comportamiento de arquitecturas hibridas cuantizadas en hardware no CUDA.
- Conversion y reempaquetado: usar `tensix-bfp-gptq` para desempaquetar a BF16 y reutilizar los pesos en otros runtimes, o para generar nuevas carpetas con precisiones distintas.
- Benchmarking de infraestructura: las tablas de pp512, tg128, d4096, vatios y J/tok permiten comparar configuraciones de 1, 2 y 4 chips bajo carga real.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP:

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.008,12 | 21,45 | 20,99 | 22,08 | 77,9 | 3,529 |
| `bfp4-packed/` | 2 | 1.599,82 | 31,85 | 31,36 | 33,58 | 143,4 | 4,270 |
| `bfp4-packed/` | 4 | 1.785,25 | 45,73 | 45,41 | 52,70 | 264,6 | 5,020 |
| `bfp8-packed/` | 2 | 1.348,05 | 23,17 | 22,89 | 24,03 | 148,3 | 6,171 |
| `bfp8-packed/` | 4 | 2.017,04 | 37,83 | 36,58 | 40,35 | 277,1 | 6,869 |

Fidelidad numerica frente a BF16:

| Carpeta | Mean KL | Posiciones evaluadas |
|---|---:|---:|
| `bfp4-packed/` | 0,03640 | 16.240 |
| `bfp8-packed/` | 0,00082 | 16.240 |

Las mediciones se tomaron con `tensix-runner` del 15 al 18 de diciembre de 2026 y `tensix-kernels` del 14 al 17 de diciembre de 2026 sobre TT-NN 0.83.0. La coincidencia greedy-32 con transformers es de 32/32 en todas las filas. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole. No es un modelo para GPU NVIDIA o AMD en su formato empaquetado.
- Memoria: 18,572 GB empaquetados en BFP4 y 31,927 GB en BFP8; el repositorio completo ocupa 47,0 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole en TT-QuietBox 2, con limite de placa de 180 W.
- Consumo: entre 77,9 W (1 chip, BFP4) y 277,1 W (4 chips, BFP8); eficiencia de 3,529 a 6,869 J/tok.
- Despliegue: `tensix-runner` (v0.2.0 o superior para imagen), con `tensix-kernels` y TT-NN 0.83.0. La descarga se hace con `hf download` incluyendo la carpeta deseada.
- Conversion: `tensix-bfp-gptq` permite desempaquetar a BF16 para su uso en otros entornos.
- Latencia y throughput: tg128 de 21,45 tokens/s con 1 chip BFP4 hasta 37,83 tokens/s con 4 chips BFP8; pp512 de 1.008,12 a 2.017,04.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| AREX-2-Tenstorrent-Tensix (BFP4) | 27B | no disponible | bfloat4_b / bfloat8_b | Apache 2.0 | Tenstorrent Wormhole y Blackhole |
| AREX-2-Tenstorrent-Tensix (BFP8) | 27B | no disponible | bfloat8_b | Apache 2.0 | Tenstorrent Wormhole y Blackhole |
| BAAI/AREX-2 (base) | 27B | no disponible | BF16 sin cuantizar | no disponible | GPU convencional |
| Qwen/Qwen3.8-27B (modelo original) | 27B | no disponible | BF16 | no disponible | GPU convencional |

La comparativa se limita a las variantes del mismo linaje, porque la informacion disponible no incluye otros modelos cuantizados para Tensix con los que contrastar. La diferencia medible entre las dos carpetas es de fidelidad (KL 0,03640 frente a 0,00082) y de tamano (18,572 GB frente a 31,927 GB).

## Limitaciones y advertencias

- Dependencia fuerte del ecosistema Tenstorrent: los pesos estan empaquetados en tiles Tensix y requieren `tensix-runner`, `tensix-kernels` y TT-NN 0.83.0; no se cargan directamente en vLLM, llama.cpp u Ollama sin desempaquetar a BF16.
- La cuantizacion BFP4 introduce una divergencia KL de 0,03640 frente a BF16, ordenes de magnitud mayor que la de BFP8 (0,00082); para tareas sensibles a la precision conviene validar con BFP8.
- El soporte de imagen requiere `tensix-runner` v0.2.0 o posterior y se ha probado en Blackhole; no hay datos de imagen en Wormhole.
- No se dispone de lista de idiomas soportados ni de evaluaciones de sesgo; la evaluacion KL solo cubre ingles y coreano.
- No hay datos publicados de benchmarks de tareas (razonamiento, codigo, matematicas), por lo que el rendimiento cualitativo del modelo base no esta verificado en esta ficha.
- La model card declara que el proyecto es independiente y no esta afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El numero de descargas (42) y de likes (0) indica una adopcion muy baja, con soporte comunitario limitado.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse en el fichero `NOTICE`, segun indica la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/arex-2-tenstorrent-tensix/
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
