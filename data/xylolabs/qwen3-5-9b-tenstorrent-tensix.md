# Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix

## Resumen

Qwen3.5-9B-Tenstorrent-Tensix es una cuantizacion empaquetada del modelo multimodal Qwen/Qwen3.5-9B, publicada por Xylolabs para su ejecucion en aceleradores Tenstorrent (familia Tensix y Blackhole). El repositorio no contiene pesos en el formato habitual de Hugging Face, sino tiles Tensix en precision de bloque `bfloat4_b` y `bfloat8_b`, listos para cargarse con el runtime `tensix-runner` y los kernels `tensix-kernels`.

Resuelve un problema concreto: permitir que un modelo de 9.000 millones de parametros con pipeline image-text-to-text se ejecute sobre hardware Tenstorrent en lugar de GPU NVIDIA, con dos niveles de cuantizacion que ponderan fidelidad frente a huella de memoria. La variante BFP4 ocupa 9,374 GB empaquetados y la BFP8 12,833 GB, con una divergencia media medida (KL) de 0,03473 y 0,00074 respectivamente frente al modelo original.

Es relevante ahora porque amplia las opciones de despliegue de la familia Qwen3.5 fuera del ecosistema CUDA y porque las mediciones publicadas incluyen throughput, consumo y energia por token en configuraciones de 1, 2 y 4 chips Blackhole, lo que permite evaluar el coste real de inferencia antes de invertir en hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (family Qwen3.5); incluye capas Attention, DeltaNet y MLP segun la model card; no se detalla la arquitectura interna del modelo base |
| Parametros totales | 9B (segun denominacion del modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en block floating point, empaquetados en tiles Tensix; resto de tensores en BF16/FP32 |
| Idiomas soportados | no disponible (la evaluacion KL cubre 16.312 posiciones en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El paquete es una cuantizacion post-entrenamiento del modelo base Qwen/Qwen3.5-9B, no un modelo entrenado desde cero. La model card indica que se aplican precisiones `bfloat4_b` y `bfloat8_b` a las capas de atencion, DeltaNet y MLP, manteniendo el resto de tensores en BF16 o FP32, y que el resultado se almacena en el formato de tiles propio de Tensix, de forma que el runtime `ttnn` puede consumirlo sin transformacion adicional. Las capas DeltaNet apuntan a una arquitectura hibrida con mecanismos de estado lineal junto a atencion clasica, aunque la ficha no detalla la proporcion de cada tipo.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se especifica el metodo de cuantizacion mas alla de la referencia a block floating point y a la herramienta `tensix-bfp-gptq`, que aparece en los enlaces del autor y sugiere una calibracion tipo GPTQ. La evaluacion de la perdida por cuantizacion se ha hecho con divergencia KL sobre 16.312 posiciones en ingles y coreano, con y sin plantilla de chat.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.5.
- Procesamiento de imagen y texto (pipeline `image-text-to-text` declarado en Hugging Face).
- Razonamiento y matematicas: las capacidades del base no se detallan de forma especifica en la ficha del paquete.
- Codigo: no se documenta de forma explicita para el paquete cuantizado.
- Tool calling y function calling: no documentado en la informacion disponible.
- Modo agente y razonamiento multi-paso: no documentado; la model card menciona decodificacion con MTP (multi-token prediction) pero las mediciones se hacen con `MTP off`.
- Capacidades multilingues: no disponibles a nivel oficial; la evaluacion KL incluye ingles y coreano.
- Decodificacion especulativa / multi-token prediction: soportada por el modelo base pero desactivada en los benchmarks publicados.
- Ejecucion en aceleradores Tenstorrent: todas las operaciones se mapean a `ttnn`/`tt-metal`, con kernels especificos de `tensix-kernels` v0.4.0.

## Casos de uso

- Inferencia local en appliance con Tenstorrent: despliegue de un asistente de texto en una TT-QuietBox 2 con un chip Blackhole; la variante BFP4 cabe en 9,374 GB empaquetados y rinde 60,48 tokens/s en decodificacion con 74,3 W medidos.
- Escalado horizontal con tensor paralelo: con 4 chips en TP4 la variante BFP4 alcanza 124,11 tokens/s de decodificacion y 5.667,33 tokens/s de prefill en pp512, adecuado para servir peticiones concurrentes en un nodo dedicado.
- Pipeline multimodal imagen-texto: el pipeline declarado `image-text-to-text` habilita descripcion de imagenes, generacion de captions o extraccion de informacion visual; el formato de tiles permite alimentar el modelo directamente desde `tensix-runner`.
- Evaluacion comparativa de cuantizacion: usar las dos carpetas (`bfp4-packed` y `bfp8-packed`) sobre las mismas entradas para medir el compromiso entre KL (0,03473 frente a 0,00074) y throughput (60,48 frente a 41,37 tokens/s por chip).
- Informe de eficiencia energetica: las metricas publicadas de J/tok (1,214 en BFP4 con 1 chip, 2,315 en BFP8 con 4 chips) sirven para calcular coste operativo en centros de datos con restricciones de potencia.
- Integracion en agentes de codigo: la model card incluye un prompt listo para que un agente de programacion descargue y ejecute el modelo; util para entornos de prototipado donde se quiere validar Qwen3.5-9B sobre silicio Tenstorrent sin escribir kernel nuevo.
- Uso embebido en oTensix: la short name `qwen3.5:9b` permite invocarlo desde esa aplicacion sin gestionar manualmente los ficheros empaquetados.
- Evaluacion de viabilidad de sustituir GPU por aceleradores dedicados: escenarios de proyectos con requisitos de TDP (180 W por chip) y privacidad de datos, donde el modelo se ejecuta fuera de nubes publicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card publica metricas de inferencia en Tenstorrent Blackhole `p300c` (180 W TDP por chip, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`), con 32/32 de paridad greedy frente a BF16:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.038,46 | 60,48 | 58,23 | 61,19 | 74,3 | 1,214 |
| `bfp4-packed/` | 2 (TP2) | 2.917,20 | 83,41 | 81,93 | 91,82 | 131,5 | 1,433 |
| `bfp4-packed/` | 4 (TP4) | 5.667,33 | 124,11 | 120,57 | 118,53 | 202,3 | 1,707 |
| `bfp8-packed/` | 1 | 2.711,90 | 41,37 | 41,63 | 45,94 | 74,7 | 1,625 |
| `bfp8-packed/` | 2 (TP2) | 3.752,66 | 67,48 | 66,46 | 71,83 | 137,2 | 1,910 |
| `bfp8-packed/` | 4 (TP4) | 4.353,16 | 97,91 | 94,16 | 107,19 | 248,1 | 2,315 |

Compromiso entre fidelidad y rendimiento:

| Carpeta | Tamano empaquetado (GB) | Mean KL | tg128 d0 (1 chip) |
|---|---:|---:|---:|
| `bfp4-packed/` | 9,374 | 0,03473 | 60,48 tok/s |
| `bfp8-packed/` | 12,833 | 0,00074 | 41,37 tok/s |

La divergencia KL cubre 16.312 posiciones en ingles y coreano, con y sin plantilla de chat; los detalles PCC completos se remiten a `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent de la familia Blackhole (se han medido sobre Blackhole `p300c`, TT-QuietBox 2) y, segun las etiquetas, tambien `tensix`/`tt-metal`. No se documenta soporte sobre GPU NVIDIA, AMD ni CPU.
- Memoria: BFP4 ocupa 9,374 GB empaquetados y BFP8 12,833 GB, sin contar memoria de trabajo del runtime; las cifras de VRAM efectiva por chip no estan disponibles.
- Configuraciones validadas: 1, 2 (TP2) y 4 (TP4) chips Blackhole.
- Consumo: 74,3 W en 1 chip con BFP4, 202,3 W en 4 chips; 74,7 W a 248,1 W en BFP8. TDP de referencia del chip `p300c`: 180 W.
- Latencia y throughput: 60,48 tokens/s en 1 chip con BFP4 (tg128 d0), 124,11 tokens/s con 4 chips; prefill pp512 de 3.038,46 a 5.667,33 tokens/s.
- Despliegue: `tensix-runner` v0.4.0 o superior, `tensix-kernels` rama v0.4.0, y la aplicacion oTensix con short name `qwen3.5:9b`. Los pesos se descargan con `hf download` y se descomprimen a BF16 con `tensix_bfp.packed unpack` cuando se necesita formato de referencia.
- Compilacion inicial: la model card advierte que la primera ejecucion compila los kernels y tarda mas de lo habitual.
- No cabe en GPU de consumo como RTX 4090 o equivalente con este formato, porque el layout de pesos es especifico de tiles Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Hardware objetivo | Licencia | Rendimiento publicado |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix (BFP4) | 9B | `bfloat4_b` + BF16/FP32 | Tenstorrent Blackhole | Apache 2.0 | 60,48 tok/s (1 chip), KL 0,03473 |
| Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix (BFP8) | 9B | `bfloat8_b` + BF16/FP32 | Tenstorrent Blackhole | Apache 2.0 | 41,37 tok/s (1 chip), KL 0,00074 |
| Qwen/Qwen3.5-9B | 9B | BF16 (referencia) | GPU NVIDIA/AMD, CPU | Apache 2.0 | no disponible en la informacion |
| Otros paquetes cuantizados de Qwen3.5-9B en GGUF/AWQ/GPTQ | 9B | 4-8 bits | GPU NVIDIA, CPU, Apple Silicon | Apache 2.0 (segun origen) | no disponible en la informacion |

Ninguno de los modelos comparable se ha incluido en las metricas de la model card; los datos de la tabla de Qwen/Qwen3.5-9B y otros paquetes cuantizados no figuran en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan; el modelo base Qwen3.5-9B hereda los sesgos de sus datos de entrenamiento, que la ficha del paquete no detalla.
- Alucinacion: no hay evaluacion especifica de alucinacion en la informacion disponible; la cuantizacion BFP4 introduce una divergencia media de 0,03473 frente a BF16, que puede degradar precisión en tareas sensibles.
- Contexto e idiomas: la longitud de contexto no se indica en esta ficha; la evaluacion KL solo cubre ingles y coreano, de modo que el comportamiento en castellano u otros idiomas no esta medido.
- Licencia: Apache 2.0 segun el modelo base; la model card remite a `LICENSE` y a `NOTICE` para los cambios introducidos, que no se detallan. Antes de uso comercial conviene revisar `NOTICE`.
- Hardware: el paquete solo es ejecutable sobre Tenstorrent con `tensix-runner` v0.4.0 o superior; no es portable a GPU sin re-cuantizar o convertir el modelo original.
- Primera ejecucion lenta: la compilacion de kernels de `tensix-kernels` anade una latencia inicial que no se cuantifica.
- TP2 en BFP4 rinde peor en prefill que 1 chip (2.917,20 frente a 3.038,46 tok/s en pp512), por lo que escalar no es monotonicamente beneficioso en todas las metricas.
- El paquete se publica desde Xylolabs como proyecto comunitario independiente, sin afiliacion ni respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha compania.
- Adopcion muy temprana: 12 descargas y 1 like en el momento de la consulta, lo que implica poca validacion externa sobre el comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-9b-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Kernels `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Aplicacion oTensix: https://github.com/XylolabsInc/oTensix
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio de Hugging Face del modelo
