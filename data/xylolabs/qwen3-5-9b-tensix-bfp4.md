# Xylolabs/Qwen3.5-9B-Tensix-BFP4

## Resumen

Qwen3.5-9B-Tensix-BFP4 es una cuantizacion en formato de bloque de punto flotante (block floating point, BFP) de Qwen/Qwen3.5-9B, publicada por Xylolabs y empaquetada especificamente para el hardware Tensix de Tenstorrent (arquitecturas Blackhole y Wormhole). El modelo conserva la modalidad image-text-to-text del modelo base, por lo que acepta imagenes y texto como entrada y genera texto. La cuantizacion se aplica a los bloques de atencion, DeltaNet y MLP en `bfloat4_b`, mientras que el resto de pesos permanece en BF16/FP32; los pesos se almacenan como tiles nativos de Tensix en lugar de tensores convencionales.

La relevancia de esta publicacion es de infraestructura: permite ejecutar un modelo de 9B parametros sobre aceleradores Tenstorrent con un consumo medido de 74,3 W por chip en el caso BFP4 de un solo chip, y escalar hasta 4 chips en tensor parallel (TP4) alcanzando 124,11 tokens/s en generacion. El repositorio ocupa 16,7 GB e incluye dos carpetas empaquetadas (`bfp4-packed/` de 9,374 GB y `bfp8-packed/` de 12,833 GB), con una divergencia KL media de 0,03473 y 0,00074 respectivamente frente al modelo base en 16.312 posiciones de ingles y coreano.

No es un modelo para inferencia en GPU convencional: el formato de pesos esta pensado para el runtime `tensix-runner` y las librerias `tt-metal`, `ttnn` y `tt-forge`. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas DeltaNet (hibrida), segun la nomenclatura de la model card; arquitectura interna detallada no disponible |
| Parametros totales | 9B (segun el identificador del modelo base Qwen/Qwen3.5-9B; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point Tensix: `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8); resto de pesos en BF16/FP32 |
| Idiomas soportados | No disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`), safetensors; desempaquetado a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal de 9B parametros con capacidad image-text-to-text. Segun la model card de la cuantizacion, la red incluye bloques de atencion, bloques DeltaNet y bloques MLP; la cuantizacion BFP se aplica precisamente a esos tres tipos de bloque, dejando el resto de parametros en BF16/FP32. La cuantizacion se realiza mediante GPTQ en formato de bloque de punto flotante (`tensix-bfp-gptq`), con dos niveles de precision: `bfloat4_b` para la variante BFP4 y `bfloat8_b` para la BFP8. Los pesos resultantes se almacenan como tiles con el layout nativo de Tensix, de modo que el runtime no necesita reorganizarlos en tiempo de ejecucion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ni sobre innovaciones de decodificacion especulativa. La model card menciona que las mediciones se realizaron con MTP desactivado ("MTP off") y decodificacion de texto trazada, lo que sugiere que el modelo base soporta multi-token prediction, aunque no se detalla su funcionamiento. La fidelidad de la cuantizacion se evaluo con divergencia KL media sobre 16.312 posiciones en ingles y coreano, con y sin plantilla de chat: 0,03473 para BFP4 y 0,00074 para BFP8.

## Capacidades

- Generacion de texto autoregresiva en modo texto plano y con plantilla de chat.
- Entrada multimodal image-text-to-text, heredada del modelo base Qwen/Qwen3.5-9B.
- Razonamiento y generacion de codigo: capacidades del modelo base, no verificadas de forma independiente en esta cuantizacion.
- Multilingue: la evaluacion de la cuantizacion cubre ingles y coreano; el conjunto completo de idiomas del modelo base no esta disponible.
- Ejecucion en hardware Tenstorrent Tensix mediante `tensix-runner`, con soporte de tensor parallel (TP2 y TP4) y kernels compilados (`tensix-kernels` v0.4.0).
- Decodificacion trazada (`--trace`) para reducir overhead de dispatch en el runtime.
- Modo de paridad greedy verificado: 32/32 coincidencias con el modelo de referencia en las pruebas del autor.

## Casos de uso

- Inferencia de bajo consumo en aceleradores Tenstorrent: el modelo esta empaquetado para ejecutarse en Blackhole p300c con 74,3 W medidos por chip en BFP4, lo que lo hace adecuado para despliegues con restricciones termicas o de energia donde no se quiere depender de GPU.
- Servicio de chat multimodal en edge o on-premise: al conservar la modalidad image-text-to-text, puede atender consultas sobre imagenes acompanadas de texto sin salir del nodo Tenstorrent.
- Escalado horizontal con tensor parallel: la variante BFP4 en TP4 alcanza 124,11 tokens/s en tg128 y 5.667,33 tokens/s en pp512, util para servir varios usuarios concurrentes en un TT-QuietBox 2.
- Prototipado de pipelines de agentes sobre hardware no-NVIDIA: el runtime `tensix-runner` permite integrar el modelo en flujos automatizados con un comando de linea, lo que simplifica la evaluacion de agentes en entornos Tenstorrent.
- Evaluacion de calidad de cuantizacion: las dos carpetas publicadas (BFP4 y BFP8) permiten comparar el compromiso entre tamano (9,374 GB frente a 12,833 GB), velocidad (60,48 frente a 41,37 tokens/s en un chip) y fidelidad KL (0,03473 frente a 0,00074).
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede incorporarse a productos comerciales sin restricciones de uso derivadas de la licencia.
- Investigacion sobre formatos de bloque de punto flotante: el repositorio y las herramientas asociadas (`tensix-bfp-gptq`, `tensix-kernels`) sirven como referencia reproducible para estudiar cuantizacion BFP en aceleradores con tiles nativos.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Tenstorrent Blackhole p300c (180 W TDP por chip, relojes de fabrica, batch 1, decodificacion de texto trazada, MTP desactivado, `ttnn 0.83.0`, con `--kernels`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | Steady (tok/s) | Vatios | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.038,46 | 60,48 | 58,23 | 61,19 | 74,3 | 1,214 |
| `bfp4-packed/` | 2 (TP2) | 2.917,20 | 83,41 | 81,93 | 91,82 | 131,5 | 1,433 |
| `bfp4-packed/` | 4 (TP4) | 5.667,33 | 124,11 | 120,57 | 118,53 | 202,3 | 1,707 |
| `bfp8-packed/` | 1 | 2.711,90 | 41,37 | 41,63 | 45,94 | 74,7 | 1,625 |
| `bfp8-packed/` | 2 (TP2) | 3.752,66 | 67,48 | 66,46 | 71,83 | 137,2 | 1,910 |
| `bfp8-packed/` | 4 (TP4) | 4.353,16 | 97,91 | 94,16 | 107,19 | 248,1 | 2,315 |

Metricas de fidelidad de la cuantizacion (divergencia KL media sobre 16.312 posiciones en ingles y coreano, texto plano y plantilla de chat):

| Carpeta | Tamano empaquetado (GB) | Mean KL |
|---|---:|---:|
| `bfp4-packed/` | 9,374 | 0,03473 |
| `bfp8-packed/` | 12,833 | 0,00074 |

No se han publicado en la informacion disponible resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K para esta cuantizacion. La model card indica paridad greedy 32/32 frente al modelo de referencia.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c y, segun las etiquetas, tambien Wormhole). No se documenta soporte para GPU NVIDIA, AMD ni Apple.
- VRAM estimada: no aplica en el sentido convencional; el modelo se ejecuta sobre memoria del chip Tenstorrent. El tamano empaquetado es de 9,374 GB (BFP4) y 12,833 GB (BFP8).
- Configuraciones probadas: 1 chip, 2 chips en TP2 y 4 chips en TP4 sobre TT-QuietBox 2.
- Consumo medido: 74,3 W con BFP4 en un chip; 131,5 W en TP2; 202,3 W en TP4. Con BFP8: 74,7 W, 137,2 W y 248,1 W respectivamente.
- Eficiencia energetica: 1,214 J/tok en BFP4 de un chip, la mejor de la tabla; empeora al escalar a TP2 (1,433) y TP4 (1,707).
- Despliegue: `tensix-runner` v0.4.0 o superior, con `tensix-kernels` v0.4.0. La primera ejecucion compila los kernels y tarda mas.
- Desempaquetado: `tensix_bfp.packed unpack` (herramienta `tensix-bfp-gptq`) para convertir a BF16 si se necesita otro runtime.
- Latencia y throughput: ver tabla de benchmarks; en un chip BFP4 se obtienen 60,48 tokens/s en tg128 y 3.038,46 tokens/s en pp512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Tensix-BFP4 | 9B (no verificado) | No disponible | Tiles Tensix BFP4/BFP8, Tenstorrent | Apache 2.0 | Hugging Face, 19 descargas |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | BF16, GPU/CPU convencional | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-9B-Tensix-BFP8 | 9B (no verificado) | No disponible | Tiles Tensix BFP8, Tenstorrent | Apache 2.0 | Hugging Face (misma familia) |

La comparativa con alternativas de otros fabricantes (por ejemplo, cuantizaciones GGUF o AWQ del mismo modelo base para GPU) no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es el formato de pesos y el hardware objetivo: la cuantizacion BFP4 reduce el tamano empaquetado a 9,374 GB con una KL media de 0,03473, mientras que BFP8 sube a 12,833 GB con KL 0,00074.

## Limitaciones y advertencias

- Exclusividad de hardware: los pesos estan almacenados como tiles Tensix y requieren `tensix-runner` y kernels `tt-metal`/`ttnn`; no son cargables directamente en vLLM, llama.cpp, Ollama o TGI sin desempaquetado previo a BF16.
- Perdida de calidad en BFP4: la divergencia KL media de 0,03473 es aproximadamente 47 veces mayor que la de BFP8 (0,00074), lo que puede afectar a tareas sensibles a la precision.
- Idiomas: la evaluacion de la cuantizacion solo cubre ingles y coreano; el comportamiento en castellano u otros idiomas no esta documentado.
- Contexto: no se especifica la longitud de contexto soportada, dato critico para planificar despliegues.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual para esta cuantizacion; el riesgo es el del modelo base, no cuantificado aqui.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero la model card pide citar Qwen/Qwen3.5-9B y respetar el archivo `NOTICE` con los cambios realizados.
- Marcas: proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Madurez: el repositorio tiene 19 descargas y 1 like, y las mediciones corresponden a una fuente de `tensix-runner` de 2026-12-15; conviene validar el rendimiento en el entorno propio antes de usarlo en produccion.
- Primera ejecucion lenta: la compilacion de kernels anade latencia inicial significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio alternativo citado en la model card: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
