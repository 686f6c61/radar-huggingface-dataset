# Xylolabs/Qwen3.6-27B-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.6-27B-Tensix-BFP4 es una cuantizacion de los pesos de Qwen/Qwen3.6-27B empaquetada en formato de bloques flotantes (block floating point) para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). La desarrolla Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y se distribuye bajo licencia Apache 2.0, la misma del modelo base.

El problema que resuelve es la falta de formatos de precision reducida nativos para el silicio Tensix: en lugar de servir los pesos en bf16, el repositorio ofrece dos variantes empaquetadas (BFP4 con `bfloat4_b` en atencion, DeltaNet y MLP, y BFP8 con `bfloat8_b` en las mismas capas) que reducen el peso en disco de 46,5 GB a 20,6 GB (BFP4) o 32,8 GB (BFP8), manteniendo el resto en bf16. La variante BFP4 reporta una divergencia media de KL de 0,03097 frente a BF16 sobre 16.240 posiciones (WikiText-2 y Wikipedia en coreano, con y sin plantilla de chat).

Es relevante ahora porque permite ejecutar un modelo de 27B con vision sobre hardware Tensix con un consumo de 78 W por chip en Blackhole p300c, y porque incluye datos de rendimiento medidos en configuraciones de 1, 2 y 4 chips con paralelismo tensorial (TP2/TP4), algo poco habitual en cuantizaciones para aceleradores no-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (segun las capas cuantizadas mencionadas: Attention, DeltaNet y MLP) |
| Parametros totales | 27B (segun el nombre del modelo base Qwen/Qwen3.6-27B; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8), con el resto de capas en `bf16` |
| Idiomas soportados | no disponible (el modelo base no declara lista de idiomas en la informacion disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (GPTQ, segun el nombre del repositorio `tensix-bfp-gptq`) del modelo base Qwen/Qwen3.6-27B. La cuantizacion aplica formatos de bloque flotante propietarios del flujo de trabajo de Tensix: `bfloat4_b` para BFP4 y `bfloat8_b` para BFP8, con un bloque compartido de exponente y mantisas de 4 u 8 bits. Las capas cuantizadas son atencion, DeltaNet y MLP; el resto de los tensores permanece en `bf16`. Los pesos se empaquetan en tiles Tensix, con una precision por carpeta, de modo que el runtime TT-NN puede consumirlos directamente sin reordenado en tiempo de carga.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO) en la informacion proporcionada. Como innovacion tecnica destacable, la cuantizacion reporta fidelidad numerica verificada: coincidencia greedy-32 con transformers en configuracion de 1 chip (`31+1/32`), con PCC por capa mayor o igual a 0,999995; en TP2, PCC mayor o igual a 0,999985; y en TP4, PCC mayor o igual a 0,999976. La variante BFP8 reduce la KL media a 0,00081, frente a 0,03097 de BFP4.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.6-27B (las capacidades concretas del base no se detallan en la informacion disponible).
- Procesamiento de imagen y texto: el pipeline declarado es `image-text-to-text`, y el runtime `tensix-runner` soporta la bandera `--image` en Blackhole a partir del commit `75a66da`.
- Inferencia en hardware Tensix (Wormhole y Blackhole) mediante TT-NN 0.83.0 y los kernels de `tensix-kernels`.
- Ejecucion multi-chip con paralelismo tensorial TP2 y TP4.
- Desempaquetado a BF16 para inspeccion o reutilizacion con `tensix-bfp-gptq`.
- Soporte de plantilla de chat: las metricas de KL se midieron tambien con chat-templated.
- No se documenta en la informacion disponible soporte de tool calling, modo de razonamiento explicito ni capacidades de audio.

## Casos de uso

- Inferencia de un modelo de 27B con vision sobre TT-QuietBox 2: el modelo esta empaquetado para Blackhole y soporta entrada de imagen con `--image`, lo que permite desplegar cargas multimodal en un chasis de 4 chips sin GPU.
- Servicio de chat de baja potencia: con 78 W por chip en Blackhole p300c y 21,1 tok/s de decode en 1 chip, es adecuado para entornos con restricciones termicas o de consumo donde una GPU de 300-700 W no es viable.
- Escalado horizontal por TP: en TP4 el decode sube a 45,28 tok/s (49,86 tok/s sostenidos) con 262,1 W, lo que permite ajustar latencia y consumo segun la carga sin cambiar de modelo.
- Evaluacion de precision reducida en produccion: la carpeta BFP8 (KL 0,00081) sirve para validar el pipeline de inferencia antes de pasar a BFP4 (KL 0,03097), comparando ambos en el mismo runtime.
- Investigacion en cuantizacion de bloques flotantes: el repositorio publica KL sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano, lo que permite reproducir y comparar metodologias de cuantizacion BFP.
- Despliegue en entornos aislados: al ser Apache 2.0 y distribuirse como safetensors descargables con `hf download`, se puede replicar el entorno sin dependencias de servicios en la nube.
- Conversion y reempaquetado: el comando `unpack` a BF16 permite integrar los pesos en otros runtimes o auditar los tensores cuantizados.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decode trazado sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.005,91 | 21,10 | 20,71 | 21,91 | 78,0 | 3,561 |
| `bfp4-packed/` | 2 (TP2) | 1.166,74 | 31,32 | 30,68 | 33,15 | 143,0 | 4,314 |
| `bfp4-packed/` | 4 (TP4) | 1.221,09 | 45,28 | 43,72 | 49,86 | 262,1 | 5,257 |

Fidelidad frente a BF16:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| BFP4 | `bfloat4_b` en Attention, DeltaNet y MLP; resto `bf16` | 20,606 | 0,03097 |
| BFP8 | `bfloat8_b` en Attention, DeltaNet y MLP; resto `bf16` | 32,770 | 0,00081 |

La KL se calcula sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat. No se publican resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole. No es un formato para GPU.
- Memoria: los pesos empaquetados ocupan 20,606 GB (BFP4) o 32,770 GB (BFP8), por lo que el despliegue en 1 chip requiere al menos esa capacidad de memoria en el dispositivo.
- Configuracion medida: Blackhole p300c con limite de placa de 180 W; 78 W en 1 chip, 143 W en TP2 y 262,1 W en TP4.
- Multi-chip: soporte de TP2 y TP4 sobre TT-QuietBox 2, con ganancia de decode de 21,10 a 31,32 y 45,28 tok/s respectivamente.
- Software: TT-NN 0.83.0, `tensix-runner` (commits `ce67aea` para texto y `75a66da`+ para imagen+texto) y `tensix-kernels` `02d7470`.
- No cabe en GPU consumer: el formato de pesos es especifico de Tensix y no se distribuye en GGUF ni en safetensors estandar para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill pp512 de 1.005,91 tok/s en 1 chip y 1.221,09 tok/s en TP4; decode sostenido de 21,91 tok/s en 1 chip y 49,86 tok/s en TP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-Tensix-BFP4 | 27B (sin verificar) | no disponible | safetensors Tensix BFP4/BFP8 | Apache 2.0 | Hugging Face, 86 descargas |
| Qwen/Qwen3.6-27B (base) | 27B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.6-27B-Tensix-BFP8 | 27B (sin verificar) | no disponible | safetensors Tensix BFP8 | Apache 2.0 | Incluida en el mismo repositorio (`bfp8-packed/`) |

No se dispone de datos de benchmarks de tarea para comparar con modelos de la misma categoria (27B multimodales) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia de KL media de 0,03097 frente a BF16; para tareas sensibles a la precision conviene evaluar BFP8 (KL 0,00081) o el modelo base.
- El formato de pesos es exclusivo de Tenstorrent Tensix; no es directamente utilizable en GPU ni en runtimes estandar (vLLM, llama.cpp, Ollama, TGI).
- El recuento de parametros de 27B proviene del nombre del modelo base y no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo es un proyecto comunitario independiente, no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de contexto o idioma en la informacion disponible; al ser una cuantizacion, hereda las limitaciones del modelo base Qwen3.6-27B.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el archivo `NOTICE`, tal como indica el autor.
- Las mediciones de rendimiento corresponden a configuraciones concretas de software (TT-NN 0.83.0, commits especificos de `tensix-runner` y `tensix-kernels`) y a Blackhole p300c con limite de 180 W; otros entornos pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
