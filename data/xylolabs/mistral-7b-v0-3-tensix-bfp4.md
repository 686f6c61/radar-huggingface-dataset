# Xylolabs/Mistral-7B-v0.3-Tensix-BFP4

## Resumen

Mistral-7B-v0.3-Tensix-BFP4 es una version cuantizada por Xylolabs del modelo base `mistralai/Mistral-7B-v0.3` (7.000 millones de parametros, transformer decoder-only) adaptada al formado de bloques `bfloat4_b` y `bfloat8_b` del acelerador Tensix de Tenstorrent. El objetivo es ejecutar el modelo de forma nativa sobre hardware Tenstorrent (Blackhole `p300c`, TT-QuietBox 2) mediante la herramienta `tensix-runner`, evitando las capas de traduccion a GPU convencionales y explotando el block floating point que soportan las unidades de matriz del chip.

La relevancia practica es que permite servir Mistral-7B con un consumo energetico medido de 0,969 J/token en un chip Blackhole y hasta 134,58 tokens/s en modo decode sostenido con 4 chips, ademas de un prefill de 8.946,90 tokens/s (bfp4, 4 chips). El repo pesa 11,9 GB y contiene dos carpetas con el mismo modelo en distintos formatos: `bfp4-packed/` (4.466 GB empaquetados, KL media 0,01882 frente a BF16) y `bfp8-packed/` (7.956 GB, KL media 0,00040) sobre 8.184 posiciones de texto en ingles y coreano.

Se distribuye bajo licencia Apache 2.0, la misma que el modelo base, y solo es utilizable en el formato Tensix empaquetado, no como checkpoint estandar de `transformers` sin desempaquetar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA (heredada de Mistral-7B-v0.3), pesos cuantizados a bloques Tensix `bfloat4_b`/`bfloat8_b` |
| Parametros totales | ~7.000 millones (heredados del modelo base; recuento oficial del repo no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no indicada en la model card (el modelo base Mistral-7B-v0.3 soporta 32.768 tokens) |
| Tipos de cuantizacion | Block floating point Tensix: `bfloat4_b` (carpeta `bfp4-packed/`) y `bfloat8_b` (carpeta `bfp8-packed/`); tensores restantes en BF16 |
| Idiomas soportados | no disponibles oficialmente; las evaluaciones KL cubren textos en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (no cargables directamente en `transformers`; desempaquetables a BF16 con `tensix_bfp.packed unpack`) |
| Tamano del repo | 11,9 GB |
| Tamanos de carpeta | 4,466 GB (`bfp4-packed/`) y 7,956 GB (`bfp8-packed/`) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-v0.3 (decoder-only con atencion de grupo de consultas y capas MLP SwiGLU). Xylolabs no reentrena el modelo: aplica un proceso de cuantizacion post-entrenamiento (GPTQ) sobre los tensores de atencion y MLP, convirtiendolos a bloques Tensix `bfloat4_b` o `bfloat8_b`, y empaquetandolos como tiles para ser consumidos por `ttnn`/`tt-metal`.

La innovacion tecnica del modelo es el uso de block floating point propio de Tenstorrent, donde cada bloque de valores comparte un exponente, reduciendo la huella de memoria manteniendo precision suficiente. Se documentan dos variantes con su degradacion medida: `bfp4` con KL media 0,01882 y `bfp8` con KL 0,00040 frente a BF16 sobre 8.184 posiciones de texto en ingles y coreano. En cuanto a los datos de entrenamiento originales, son los de Mistral-7B-v0.3 y no se detallan en esta model card.

## Capacidades

- Generacion de texto autoregresiva, con decodificacion greedy que coincide exactamente (32/32) con `transformers` en las pruebas documentadas.
- Inferencia trazada (`traced decode`) en `tensix-runner`, con soporte de decodificacion especulativa tipo MTP (desactivada en las mediciones publicadas).
- Ejecucion en paralelo tensor (TP2 y TP4) sobre Blackhole con enlaces `FABRIC_1D_RING`.
- Prefill de alta velocidad: 4.008,45 tokens/s en un solo chip y 8.946,90 con cuatro (bfp4).
- Degradacion controlada frente a BF16 (min layer PCC >= 0,999990).
- Procesamiento de idiomas ingles y coreano en las evaluaciones de KL.
- Capacidades tool calling, agentes y multimodal: no disponibles en la model card.

## Casos de uso

- Servicio de inferencia sobre hardware Tenstorrent en la nube o en edge: el modelo se carga directamente con `tensix-runner` y ofrece decode sostenido de 89,21-134,58 tokens/s según el numero de chips, adecuado para endpoints de chat controlados por energia.
- Despliegue en entornos con restricciones energeticas: con 0,969 J/token en un solo chip Blackhole (bfp4), resulta viable para datacenters con limites de consumo o estaciones moviles alimentadas por bateria.
- Evaluacion comparativa de hardware: sirve como benchmark reproducible para medir rendimiento de chips Blackhole frente a GPU mediante las metricas pp512, tg128 y tiempo por token ya documentadas.
- Prototipado de aplicaciones con modelo 7B sin GPU: equipos con TT-QuietBox 2 pueden ejecutar Mistral-7B sin depender de CUDA, integrarlo en entornos embebidos o en la industria.
- Investigacion sobre cuantizacion block floating point: la pareja bfp4/bfp8 permite estudiar el trade-off precision-perdida (KL 0,0188 vs 0,0004) sin reentrenar.
- Pipelines de generacion con contexto largo moderado: aunque la ventana del base es 32K, las pruebas publicadas de `tg128 d=4096` muestran un impacto controlado al ampliar la profundidad de contexto.
- Integracion en un stack de razonamiento offline con licencia permisiva: Apache 2.0 permite incrustar el modelo en produtos comerciales sin obligaciones de redistribucion de codigo.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole `p300c` (180 W TDP, batch 1, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| bfp4-packed | 1 | 4.008,45 | 80,51 | 70,43 | 89,21 | 86,4 | 0,969 |
| bfp4-packed | 2 | 5.715,76 | 125,72 | 107,63 | 133,35 | 151,3 | 1,135 |
| bfp4-packed | 4 | 8.946,90 | 125,83 | 111,72 | 134,58 | 227,7 | 1,692 |
| bfp8-packed | 1 | 3.721,26 | 53,23 | 49,45 | 57,57 | 78,7 | 1,367 |
| bfp8-packed | 2 | 4.988,53 | 90,56 | 80,93 | 94,26 | 155,7 | 1,652 |
| bfp8-packed | 4 | 7.214,97 | 106,16 | 95,27 | 113,33 | 249,5 | 2,201 |

Calidad frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 | Posiciones evaluadas |
| --- | ---: | ---: | ---: |
| bfp4 | 4,466 | 0,01882 | 8.184 (ingles y coreano) |
| bfp8 | 7,956 | 0,00040 | 8.184 (ingles y coreano) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU estandar: no aplicable; los pesos estan empaquetados como tiles Tensix y requieren un acelerador Tenstorrent (Blackhole `p300c` / TT-QuietBox 2).
- Configuracion minima verificada: 1 chip Blackhole, 4,466 GB para bfp4 o 7,956 GB para bfp8.
- Configuraciones escalables: 1, 2 y 4 chips con TP2 y TP4 soportados (`FABRIC_1D_RING`).
- Herramientas: `tensix-runner` (v0.2.0 o posterior) y `tensix-bfp-gptq` para desempaquetar a BF16.
- Libreria: `ttnn 0.83.0` para las mediciones publicadas.
- No cabe en GPU de consumo (NVIDIA/AMD); el analogo fuera de Tenstorrent seria descomprimir a BF16 y ejecutar Mistral-7B-v0.3 en `transformers`, vLLM o llama.cpp, lo cual requiere un hardware distinto al objetivo de este repo.
- Latencia y throughput documentados: hasta 134,58 tok/s de decode sostenido y 8.946,90 tok/s de prefill en 4 chips (bfp4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-v0.3 (base) | ~7B | 32.768 (base) | safetensors BF16, GPU/CPU | Apache 2.0 | Abierto en HF |
| Mistral-7B-Instruct-v0.3 | ~7B | 32.768 | safetensors BF16, GPU | Apache 2.0 | Abierto en HF |
| BFP4/BFP8 Mistral-7B (este) | ~7B | no indicada | Tiles Tensix bfp4/bfp8 | Apache 2.0 | Blackhole/TT-QuietBox 2 |

No se dispone de datos de rendimiento comparativo con alternativas cuantizadas en GPU (por ejemplo, AWQ o GPTQ) dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Solo ejecutable en hardware Tenstorrent; no funciona en GPU convencional sin desempaquetar y reconstruir el modelo.
- Cuantizacion bfp4 introduce degradacion de calidad apreciable (KL media 0,01882 frente a BF16); para tareas sensibles a precision, preferir `bfp8-packed/`.
- La model card no especifica los idiomas soportados ni la longitud de contexto efectiva; no se debe asumir ventana de 32K salvo verificacion empirica.
- No se han publicado benchmarks academicos (MMLU, HumanEval, GSM8K) que respalden el rendimiento cualitativo.
- Las mediciones son de un sistema especifico con versiones concretas de `ttnn` y `tensix-runner`; el rendimiento puede variar con actualizaciones de firmware o drivers.
- El proyecto es una iniciativa comunitaria de Xylolabs y no tiene respaldo de Tenstorrent Inc.; las marcas mencionadas pertenecen a Tenstorrent.
- Riesgo de alucinacion normal de un modelo 7B: el modelo base es de agosto de 2024 y no conoce eventos posteriores.
- Aunque la licencia es Apache 2.0, el uso comercial depende de la adhesion al proyecto base y de las condiciones de `tensix-runner` (revisar sus licencias de software).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks: `BENCHMARKS.md` (en el repositorio del modelo)
