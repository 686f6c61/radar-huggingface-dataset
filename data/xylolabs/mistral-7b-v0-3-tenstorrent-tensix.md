# Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix

## Resumen

Mistral-7B-v0.3-Tenstorrent-Tensix es una cuantizacion del modelo Mistral-7B-v0.3 de Mistral AI adaptada al formato de tiles del acelerador Tensix de Tenstorrent, publicada por Xylolabs. No es un modelo nuevo: se trata de los mismos pesos de un transformer decoder-only de 7,3 mil millones de parametros, reempaquetados en block floating point (`bfloat4_b` y `bfloat8_b`) para su ejecucion sobre hardware Tenstorrent mediante `tt-metal`, `ttnn` y `tt-forge`.

El problema que resuelve es la brecha entre el ecosistema de pesos en punto flotante o cuantizacion de GPU (GPTQ, AWQ, GGUF) y la infraestructura de Tenstorrent, que no ejecuta esos formatos de forma nativa. Xylolabs ofrece dos variantes empaquetadas: `bfp4-packed` (4,466 GB) y `bfp8-packed` (7,956 GB), con divergencia KL media respecto a BF16 de 0,01882 y 0,00040 respectivamente sobre 8.184 posiciones de texto en ingles y coreano.

Es relevante ahora porque el repositorio se actualizo el 24 de diciembre de 2026 e incluye mediciones de rendimiento sobre Blackhole `p300c` (TT-QuietBox 2) con configuraciones de 1, 2 y 4 chips, incluyendo paralelismo tensorial y protocolo `FABRIC_1D_RING`. La licencia Apache 2.0 heredada del modelo base facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3), cuantizado en tiles Tensix en block floating point |
| Parametros totales | Aproximadamente 7,3 mil millones (modelo base Mistral-7B-v0.3; la ficha no desglosa el numero exacto) |
| Parametros activos | No es MoE: no aplica |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no declarada en la ficha) |
| Tipos de cuantizacion | Block floating point en formato Temperatura Tensix: `bfloat4_b` (carpeta `bfp4-packed`) y `bfloat8_b` (carpeta `bfp8-packed`); atencion y MLP cuantizados, tensores restantes en BF16; empaquetado en tiles Tensix |
| Idiomas soportados | No disponible (las mediciones de KL se hicieron sobre texto en ingles y coreano, pero la ficha no declara una lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tensores `ttnn`/Tensix (`bfp4-packed/`, `bfp8-packed/`); no GGUF ni safetensors estandar |
| Tamano del repositorio | 11,9 GB |
| Revisión del modelo base | mistralai/Mistral-7B-v0.3 |

## Arquitectura y entrenamiento

La ficha no incluye detalles propios de arquitectura mas alla de identificar el modelo base como Mistral-7B-v0.3: un transformer decoder-only denso de aproximadamente 7,3 mil millones de parametros. No se documentan el numero de capas, las cabezas de atencion, la ventana de contexto deslizante, ni los detalles de entrenamiento (tokens, composicion del dataset, si hubo RLHF o DPO) en la informacion disponible. Tampoco se describe el procedimiento exacto de cuantizacion GPTQ que aplico Xylolabs (las etiquetas del repositorio mencionan `tensix-bfp-gptq`, pero la ficha no detalla calibracion, granularidad por bloque ni hiperparametros).

Lo que si se documenta es la innovacion tecnica central: el reempaquetado de los pesos en formato de bloque `bfloat4_b` y `bfloat8_b`, compatible con los tiles Tensix de Tenstorrent. El articulo tecnico del repositorio muestra que la atencion y las capas MLP se cuantizan en `bfloat4_b` o `bfloat8_b` y el resto de tensores permanece en BF16. Un dato de calidad interesante: la decodificacion greedy coincide 32 de 32 con Transformers en todas las filas probadas, con una PCC minima por capa de al menos 0,999990, lo que sugiere una fidelidad numerica muy alta comparada con el BF16 de referencia.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Mistral-7B-v0.3.
- Razonamiento y conocimiento general segun el modelo base (no hay evaluacion especifica en la ficha).
- Generacion de codigo y respuestas a preguntas descriptivas, como demuestra el ejemplo de quickstart ("What is the capital of France?").
- Ejecucion sobre hardware Tenstorrent Blackhole mediante `tensix-runner` (v0.2.0 o superior).
- Soporte de decodificacion especulativa con multi-token prediction desactivado por defecto en las pruebas documentadas.
- Soporte de paralelismo tensorial (TP2 y TP4) con comunicacion `FABRIC_1D_RING` en configuraciones multi-chip.
- No se documentan capacidades de vision, audio, tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Inferencia de bajo consumo en hardware Tenstorrent: con 86,4 W medidos en un solo chip Blackhole `p300c` a 80,51 tok/s (greedy, batch 1) en `bfp4-packed`, el modelo es adecuado para despliegues con presupuesto termico restrictivo y requisitos de eficiencia energetica de alrededor de 0,969 J/tok.
- Estaciones de desarrollo con aceleradores Tensix: los desarrolladores que ya disponen de TT-QuietBox 2 pueden ejecutar un modelo de 7B localmente sin GPU, usando `tensix-runner` como runtime y aprovechando las configuraciones TP2/TP4 documentadas.
- Evaluacion de cuantizacion block floating point: el repositorio sirve como caso de estudio de como `bfloat4_b` y `bfloat8_b` preservan la calidad frente a BF16 (KL 0,01882 para bfp4 y 0,00040 para bfp8), util para investigadores estudiando formatos de baja precision.
- Generacion de texto en produccion con throughput alto: el pp512 de 8.946,90 tok/s en cuatro chips `bfp4-packed` indica que el modelo puede procesar prefijos largos a velocidad competitiva para tareas de resumen o extraccion de informacion en batch.
- Servicio de chat en borde: con 4,466 GB en `bfp4-packed`, el paquete cabe en memoria de un dispositivo Tensix modesto, permitiendo asistentes conversacionales locales sin dependencia de la nube.
- Investigacion en hardware abierto: la ficha permite reproducir las mediciones de rendimiento con comandos concretos y sirve para comparar la eficiencia energetica frente a GPUs en tareas de decodificacion autoregresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha si proporciona mediciones de throughput e eficiencia energetica sobre Tenstorrent Blackhole `p300c` (TT-QuietBox 2), que se resumen a continuacion. Estas cifras no sustituyen a benchmarks academicos de calidad (MMLU, HumanEval, GSM8K), que no aparecen en la documentacion.

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed` | 1 | 4.008,45 | 80,51 | 70,43 | 89,21 | 86,4 | 0,969 |
| `bfp4-packed` | 2 | 5.715,76 | 125,72 | 107,63 | 133,35 | 151,3 | 1,135 |
| `bfp4-packed` | 4 | 8.946,90 | 125,83 | 111,72 | 134,58 | 227,7 | 1,692 |
| `bfp8-packed` | 1 | 3.721,26 | 53,23 | 49,45 | 57,57 | 78,7 | 1,367 |
| `bfp8-packed` | 2 | 4.988,53 | 90,56 | 80,93 | 94,26 | 155,7 | 1,652 |
| `bfp8-packed` | 4 | 7.214,97 | 106,16 | 95,27 | 113,33 | 249,5 | 2,201 |

Condiciones: batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`, decodificacion greedy con coincidencia 32 de 32 frente a Transformers. Las cifras de pp512 y tg128 son throughput de prefill y decode; `d=0` y `d=4096` indican la longitud de prefijo.

## Requisitos de hardware

- VRAM: no aplica; el despliegue es sobre hardware Tenstorrent, no sobre GPU.
- Hardware recomendado: aceleradores Tenstorrent Blackhole `p300c` (180 W TDP, reloj de fabrica); configuraciones de 1, 2 o 4 chips documentadas.
- Tamano de memoria en disco: 4,466 GB (`bfp4-packed`) y 7,956 GB (`bfp8-packed`), segun la tabla de la ficha; el repositorio completo ocupa 11,9 GB.
- Compatibilidad con consumidor: la ficha no menciona ejecucion en GPU de consumo; el formato de tiles Tensix no se carga en llama.cpp, Ollama, vLLM ni TGI.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o superior) en el repositorio XylolabsInc/tensix-runner; `tt-metal`, `ttnn` 0.83.0 y `tt-forge`; desembalado a BF16 con `python -m tensix_bfp.packed unpack` del repositorio XylolabsInc/tensix-bfp-gptq.
- Latencia y throughput: ver tabla de la seccion anterior. En un solo chip Blackhole, `bfp4-packed` alcanza 80,51 tok/s en greedy a prefijo zero y 4.008,45 tok/s en pp512.
- Eficiencia energetica: 0,969 J/tok en un chip `bfp4-packed`; la escalabilidad a cuatro chips sube a 1,692 J/tok, penalizando la eficiencia por la comunicacion entre chips.

## Comparativa con modelos similares

No se han documentado comparativas con modelos comparables en la informacion disponible. Como referencia, la tabla siguiente contrasta lo que la ficha describe del formato base frente al modelo original, sin datos de rendimiento de terceros.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix (`bfp4-packed`) | Aprox. 7,3B | No disponible | Tensix tiles `bfloat4_b` | Apache 2.0 | Hugging Face, 28 descargas |
| Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix (`bfp8-packed`) | Aprox. 7,3B | No disponible | Tensix tiles `bfloat8_b` | Apache 2.0 | Hugging Face, 28 descargas |
| mistralai/Mistral-7B-v0.3 (modelo base) | Aprox. 7,3B | No disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

No hay datos de comparacion con cuantizaciones GPTQ, AWQ o GGUF de Mistral-7B-v0.3 en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware propietario: los pesos solo son cargables en runtime Tensix; no se ejecutan en GPUs NVIDIA, AMD ni CPU con las herramientas habituales.
- La ficha no declara lista de idiomas ni longitud de contexto; las mediciones de KL se limitan a 8.184 posiciones de texto en ingles y coreano, por lo que no hay validacion de otros idiomas.
- Riesgo de alucinacion heredado del modelo base: no hay evaluacion de calidad por tarea publicada en esta ficha.
- Precision: `bfp4-packed` introduce una divergencia KL media de 0,01882 frente a BF16; `bfp8-packed` reduce esa cifra a 0,00040, por lo que para tareas sensibles a la precision conviene la variante `bfloat8_b`.
- No es un proyecto oficial de Tenstorrent: la ficha declara explicitamente que es un proyecto comunitario independiente sin afiliacion, aval ni patrocinio de Tenstorrent Inc.
- El repositorio tiene muy pocas descargas (28) y ninguna interaccion social (0 likes); su madurez de ecosistema es limitada.
- Los datos de rendimiento son de una sola configuracion de software (`ttnn 0.83.0`, versiones concretas de `tensix-runner`); puede variar en otras builds.
- Licencia Apache 2.0: permite uso comercial, pero conviene citar y revisar el aviso `NOTICE` del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks del repositorio: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
