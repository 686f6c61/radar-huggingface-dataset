# Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix-BFP8

## Resumen

Spark-X2.6-4B-Tenstorrent-Tensix-BFP8 es una cuantizacion del modelo XHToken/Spark-X2.6-4B preparada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base es un transformer de 4B parametros orientado a generacion de texto en ingles y chino, y esta publicacion redistribuye sus pesos en formatos de bloque de punto flotante (bfloat8_b y bfloat4_b) compatibles con la pila de software tt-metal/ttnn/tt-forge.

La ficha corresponde concretamente a la variante BFP8, que cuantiza las capas de MLP y atencion a bfloat8_b manteniendo el resto en bf16. El paquete incluye los directorios `bfp8/` y `bfp4/`, con tamanos empaquetados de 4,685 GB y 2,798 GB respectivamente, y publica metricas de divergencia KL frente a BF16 asi como cifras de rendimiento medidas en una chip Blackhole p300c. Es relevante porque muestra un flujo de cuantizacion especifico para hardware no-GPU y permite evaluar el coste de precision de los formatos de bloque en NPUs Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base XHToken/Spark-X2.6-4B); detalles internos no disponibles |
| Parametros totales | 4B segun el nombre del modelo; recuento no verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b en MLP y atencion, resto bf16) y BFP4 (bfloat4_b en MLP y atencion, resto bf16) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, empaquetados por formato en carpetas `bfp8/` y `bfp4/` |
| Tamano del repo | 16,4 GB |
| Modelo base | XHToken/Spark-X2.6-4B |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el procedimiento de cuantizacion aplicado por Xylolabs: las capas de MLP y atencion se convierten a formatos de bloque de punto flotante propietarios de Tensix (`bfloat8_b` y `bfloat4_b`), mientras que el resto de los tensores permanecen en bf16. Los pesos se distribuyen en carpetas separadas por formato para facilitar la carga en el runtime `tensix-runner`.

La metrica de fidelidad publicada es la divergencia KL media frente a BF16, calculada sobre 16.288 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). Para BFP8 la KL media es 0,00091, mientras que BFP4 sube a 0,06221, lo que cuantifica el coste de precision de bajar a 4 bits de bloque. El modelo base esta etiquetado como text-generation y no se mencionan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles y chino.
- Inferencia cuantizada en NPUs Tenstorrent Tensix mediante `tt-metal`, `ttnn` y `tt-forge`.
- Ejecucion con trazas (`--trace`) en `tensix-runner`, con coincidencia exacta greedy 32/32 entre modo eager y trazado.
- Soporte de dos niveles de precision (BFP8 y BFP4) seleccionables por carpeta.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta `bfp8/` en una Blackhole p300c o Wormhole para servir generacion de texto en ingles y chino con un consumo medido de 63,2 W y 1,307 J/token.
- Evaluacion de cuantizacion en NPUs: comparar `bfp8/` (KL 0,00091) frente a `bfp4/` (KL 0,06221) para decidir el compromiso precision/memoria en un pipeline de inferencia.
- Prototipado con `tensix-runner`: usar el comando de ejemplo (`tensix-runner run ... "What is the capital of France?" --trace`) para validar el flujo eager frente al trazado antes de integrar en produccion.
- Servicio de bajo consumo energetico: el perfil de 63,2 W y 1,307 J/token lo hace adecuado para entornos con restricciones termicas o de energia donde no se dispone de GPU.
- Investigacion en formatos de bloque: emplear los pesos BFP8/BFP4 como referencia reproducible para estudiar el impacto de bfloat8_b y bfloat4_b en la calidad de un modelo de 4B.
- Despliegue multilingue limitado: atender consultas en ingles y chino en aplicaciones de generacion de texto donde el contexto requerido no exceda la ventana no documentada del modelo base.

## Benchmarks y rendimiento

Rendimiento medido en una chip Tenstorrent Blackhole p300c (QuietBox 2, `tensix-runner` y `tensix-kernels` del 2026-12-21, decodificacion trazada de usuario unico, mediana de 3 ejecuciones):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia placa | Energia |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8/` | 1 | 4.096,63 | 47,06 | 45,09 | 48,33 | 63,2 W | 1,307 J/tok |

Fidelidad frente a BF16 (KL media sobre 16.288 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---:|---:|
| `bfp4/` | MLP y atencion bfloat4_b; resto bf16 | 2,798 | 0,06221 |
| `bfp8/` | MLP y atencion bfloat8_b; resto bf16 | 4,685 | 0,00091 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole.
- Medicion disponible en una unica chip Blackhole p300c (QuietBox 2).
- Tamano empaquetado: 4,685 GB para `bfp8/` y 2,798 GB para `bfp4/`; el repositorio completo ocupa 16,4 GB.
- No se indica compatibilidad con GPU consumer (RTX 4090 u otras) ni con CUDA; el formato de pesos esta pensado para Tensix.
- Despliegue mediante `tensix-runner` (repositorio XylolabsInc/tensix-runner) y la pila tt-metal/ttnn/tt-forge.
- Rendimiento en Blackhole p300c: 4.096,63 tok/s en pp512, 47,06 tok/s en tg128 con d0, 45,09 tok/s en tg128 con d4096 y 48,33 tok/s en tg512.
- Consumo de placa: 63,2 W; energia: 1,307 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Tenstorrent-Tensix-BFP8 (esta ficha) | 4B (no verificado) | No disponible | Apache 2.0 | Tenstorrent Tensix | Cuantizado BFP8/BFP4; KL 0,00091 / 0,06221 |
| XHToken/Spark-X2.6-4B | 4B (no verificado) | No disponible | No disponible en esta ficha | GPU/CPU generico | Modelo base sin cuantizar |
| Alternativas de 4B en formato GGUF | No disponible | No disponible | No disponible | CPU/GPU | No se dispone de datos en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Los pesos estan cuantizados especificamente para Tensix; no son directamente utilizables en GPU con CUDA ni en runtimes estandar como vLLM o llama.cpp sin conversion.
- La cuantizacion BFP4 introduce una divergencia KL de 0,06221 frente a BF16, considerablemente mayor que la de BFP8 (0,00091); usar BFP4 solo si la perdida de calidad es aceptable.
- El modelo base solo declara soporte de ingles y chino; no hay datos de otros idiomas.
- La longitud de contexto no esta documentada, lo que impide planificar cargas con prompts largos.
- El recuento de parametros de 4B proviene del nombre y no esta verificado por el autor.
- Se desconoce el riesgo de alucinacion y los sesgos del modelo base; no hay evaluaciones de seguridad publicadas.
- Las metricas de rendimiento corresponden a una unica chip Blackhole p300c con versiones concretas de software (2026-12-21); pueden variar con otras configuraciones.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE` con los cambios documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/spark-x2.6-4b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: BENCHMARKS.md en el repositorio del modelo
