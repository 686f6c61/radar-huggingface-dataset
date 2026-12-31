# Xylolabs/Qwen2.5-14B-Tensix-BFP8

## Resumen

Qwen2.5-14B-Tensix-BFP8 es una cuantizacion en block floating point (BFP) del modelo base Qwen/Qwen2.5-14B, publicada por Xylolabs y empaquetada en tiles Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). No es un modelo nuevo ni un ajuste fino: es el checkpoint preentrenado de Qwen2.5 de 14.000 millones de parametros, sin alineamiento por conversacion, redistribuido en formatos de precision por bloque (`bfloat8_b` y `bfloat4_b`) que el hardware Tensix procesa de forma nativa.

Su relevancia es de despliegue: permite ejecutar un modelo de 14B en tarjetas Tenstorrent con un consumo medido de entre 70,5 W y 225,4 W segun el numero de chips, con una divergencia media de KL frente a BF16 de 0,00178 en la variante BFP8 y de 0,08835 en la variante BFP4. El repositorio ocupa 27,8 GB e incluye pesos empaquetados, un script de desempaquetado a BF16 y un runner (`tensix-runner`) con kernels versionados.

La ficha describe el paquete tal como lo publica el autor; los datos de rendimiento proceden de las mediciones de Blackhole p300c incluidas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de Qwen2.5-14B), con pesos en block floating point por bloques para Tensix |
| Parametros totales | No disponible en la informacion proporcionada; el modelo base es Qwen2.5-14B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat8_b` (atencion y MLP) con resto en `bf16` en `bfp8-packed/`; `bfloat4_b` en gate/up del MLP y `bfloat8_b` en atencion y down del MLP en `bfp4-packed/` |
| Idiomas soportados | Ingles (etiqueta `en`); la evaluacion de KL incluye Wikipedia en coreano |
| Licencia | Apache 2.0 (coincide con el modelo base) |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp8-packed/`, `bfp4-packed/`); desempaquetado a BF16 disponible |

Tamanos del repositorio por carpeta:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---:|---:|
| Xylolabs BFP4 (`bfp4-packed/`) | MLP gate/up `bfloat4_b`; atencion y MLP down `bfloat8_b`; resto `bf16` | 13,764 | 0,08835 |
| Xylolabs BFP8 (`bfp8-packed/`) | Atencion y MLP `bfloat8_b`; resto `bf16` | 17,161 | 0,00178 |

La KL se mide sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano.

## Arquitectura y entrenamiento

El modelo es el checkpoint preentrenado Qwen2.5-14B de Alibaba, sin modificaciones de entrenamiento: Xylolabs no realiza ajuste fino ni RLHF adicional. El trabajo se limita a la cuantizacion post-entrenamiento en block floating point por bloques (los formatos `bfloat8_b` y `bfloat4_b` mantienen un exponente compartido por bloque) y al reempaquetado de los tensores en tiles Tensix. Las capas no cuantizadas permanecen en `bf16`, de modo que la precision se degrada solo en los proyectores de atencion y en las matrices del MLP.

La distribucion de precision es asimetrica entre las dos carpetas: BFP8 cuantiza atencion y MLP completos, mientras que BFP4 rebaja unicamente las matrices gate y up del MLP a 4 bits y deja el resto en `bfloat8_b`. Segun el autor, el desempaquetado a BF16 se realiza con `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`). En la integracion oTensix el modelo aparece con el nombre corto `qwen2.5-base:14b`.

No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni el uso de tecnicas de alineamiento (RLHF/DPO) por parte de Qwen, ya que esta carpeta hereda esas caracteristicas del original.

## Capacidades

- Generacion de texto: el modelo es un checkpoint base, orientado a continuacion de texto (text completion), no a conversacion instruida.
- Razonamiento y conocimiento general heredados de Qwen2.5-14B, sin modificar durante la cuantizacion.
- Ejecucion nativa en Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y kernels de `tensix-kernels` v0.4.0.
- Trazado y compilacion de kernels: la primera ejecucion compila los kernels y es mas lenta; las siguientes usan trazas.
- Inferencia con decodificacion determinista (greedy): coincidencia 32/32 con transformers en 1, 2 y 4 chips y PCC minimo por capa de >= 0,999977.
- Desempaquetado a BF16 para ejecucion alternativa en transformers.
- Decodificacion especulativa: no disponible; las mediciones se realizan con MTP desactivado.
- Tool calling, modo razonamiento, vision y audio: no disponibles en la informacion proporcionada (el pipeline es text-generation).
- Multilingue: la etiqueta oficial es `en`; no hay declaracion de capacidades multilingues aunque la evaluacion KL incluya coreano.

## Casos de uso

- Servidor de continuacion de texto en un TT-QuietBox 2: con 4 chips Blackhole se obtienen 4.324,86 tok/s de prefill (pp512) y 42,92 tok/s de decodificacion sostenida en BFP8, suficientes para tareas de autocompletado en lote y generacion documental.
- Despliegue de bajo consumo: con un solo chip a 70,5 W (BFP8) o 75,4 W (BFP4) el sistema mantiene 24,22 y 28,23 tok/s sostenidos respectivamente, lo que permite ejecutar un modelo de 14B en entornos con restricciones de potencia como equipamiento de laboratorio o edge controlado.
- Optimizacion de coste energetico: la eficiencia medida es de 2,669 J/tok en BFP4 con un chip frente a 5,252 J/tok en BFP8 con cuatro, un dato util para dimensionar granjas de inferencia segun la restriccion dominante (rendimiento agregado o energia por token).
- Experimentacion academica con aceleradores Tenstorrent: la comparativa BFP4 frente a BFP8 (KL 0,08835 frente a 0,00178) permite estudiar el impacto del block floating point de 4 bits en la fidelidad del modelo sin salir del ecosistema Tensix.
- Integracion en aplicaciones de generacion de texto: el modelo se usa como backend base para tareas de completado en pipelines que hoy corren sobre GPU, portando el codigo a `tt-metal`/`ttnn` y reutilizando el runner oficial.
- Evaluacion de hardware: el paquete sirve como referencia para validar nuevas versiones de TT-NN, kernels o configuraciones de interconexion (`FABRIC_1D_RING` en TP2/TP4) midiendo throughput, consumo y PCC por capa frente a la ejecucion en BF16 de transformers.
- Generacion de codigo o matematicas: no es un caso de uso recomendado en esta carpeta, ya que el checkpoint es base y no ha recibido ajuste por instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo publica divergencia de KL y metricas de inferencia en Blackhole.

Rendimiento en Tenstorrent Blackhole p300c (limite de placa 180 W, batch 1, decodificacion trazada sin MTP, TT-NN 0.83.0, `tensix-runner` de 2026-12-14 a 2026-12-18):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.151,12 | 27,59 | 26,11 | 28,23 | 75,4 | 2,669 |
| `bfp4-packed/` | 2 | 824,14 | 36,73 | 33,38 | 37,55 | 122,2 | 3,255 |
| `bfp4-packed/` | 4 | 4.324,86 | 43,27 | 39,12 | 46,23 | 219,1 | 4,739 |
| `bfp8-packed/` | 1 | 2.144,01 | 24,17 | 22,57 | 24,22 | 70,5 | 2,913 |
| `bfp8-packed/` | 2 | 819,49 | 32,93 | 30,16 | 33,65 | 127,3 | 3,783 |
| `bfp8-packed/` | 4 | 3.697,36 | 42,02 | 37,83 | 42,92 | 225,4 | 5,252 |

Fidelidad numerica:

| Metrica | Valor |
|---|---|
| KL media BFP4 frente a BF16 | 0,08835 (8.184 posiciones) |
| KL media BFP8 frente a BF16 | 0,00178 (8.184 posiciones) |
| Coincidencia greedy-32 frente a transformers | 32/32 en 1, 2 y 4 chips |
| PCC minimo por capa | >= 0,999977 |

## Requisitos de hardware

- VRAM: no aplica; el formato esta disenado para NPU Tenstorrent, no para GPU. Como referencia de tamano, `bfp8-packed/` ocupa 17,161 GB y `bfp4-packed/` 13,764 GB, y el repo completo 27,8 GB.
- Hardware previsto: Tenstorrent Wormhole y Blackhole, incluido TT-QuietBox 2 con 1, 2 o 4 chips Blackhole p300c (limite de placa 180 W). No se declara soporte para GPU NVIDIA o AMD.
- Configuraciones escalables: TP2 y TP4 han sido validadas con `FABRIC_1D_RING`; la decodificacion escala de 27,59 a 43,27 tok/s (BFP4) al pasar de un chip a cuatro, mientras que el prefill por chip es mayor en configuracion de un chip (2.151 tok/s) que en dos (824 tok/s).
- Despliegue: `tensix-runner` (v0.4.0 o posterior) con `tensix-kernels` v0.4.0, descarga mediante `hf download`, y desempaquetado opcional a BF16 para transformers con `tensix-bfp-gptq`. vLLM, llama.cpp, Ollama y TGI no estan soportados en la informacion disponible.
- Latencia y throughput: los datos anteriores son la unica referencia; no se publican latencias por token ni percentiles.
- Compilacion de kernels: la primera ejecucion compila y tarda mas; de ahi que convenga usar la ruta de trazas (`--trace`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión | Licencia | Hardware | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Tensix-BFP8 (`bfp8-packed/`) | 14B (Qwen2.5-14B) | No disponible | `bfloat8_b` + `bf16` | Apache 2.0 | Tensix (Wormhole/Blackhole) | 42,92 tok/s sostenidos en 4 chips; KL 0,00178 |
| Xylolabs/Qwen2.5-14B-Tensix-BFP8 (`bfp4-packed/`) | 14B (Qwen2.5-14B) | No disponible | `bfloat4_b` + `bfloat8_b` | Apache 2.0 | Tensix (Wormhole/Blackhole) | 46,23 tok/s sostenidos en 4 chips; KL 0,08835 |
| Qwen/Qwen2.5-14B (original BF16) | 14B | No disponible en la informacion proporcionada | `bfloat16` | Apache 2.0 | GPU / CPU | Referencia de KL y de coincidencia greedy-32 |
| Qwen2.5-14B en cuantizacion GGUF (INT4/INT8) | 14B | No disponible en la informacion proporcionada | INT4/INT8 | Apache 2.0 | CPU, GPU consumer | No disponible en la informacion proporcionada |

No se dispone de modelos comparables medidos en el mismo hardware Tensix, por lo que la comparativa se limita a las dos carpetas del propio paquete y al modelo base.

## Limitaciones y advertencias

- El checkpoint es un modelo base: no responde a instrucciones ni sigue un formato de conversacion; usarlo como asistente sin ajuste produce continuaciones de texto.
- La variante BFP4 eleva la divergencia media de KL a 0,08835, unas 50 veces la de BFP8 (0,00178); este dato es la senal de perdida de calidad cuantizacion, y conviene validar en la tarea concreta antes de usarla en produccion.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; se heredan los del modelo base Qwen2.5-14B.
- Riesgo de alucinacion: el modelo cede este comportamiento a la familia base; no hay evaluaciones de fidelidad factual en la ficha.
- Idioma: la etiqueta oficial solo declara ingles; el uso en castellano no esta evaluado.
- Longitud de contexto: no declarada en la informacion disponible.
- Licencia Apache 2.0, permisiva para uso comercial, con la condicion de conservar avisos y anotar modificaciones (`NOTICE`).
- Proyecto comunitario independiente: segun la ficha, no esta afiliado, respaldado ni patrocinado por Tenstorrent; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Dependencia estricta del ecosistema: sin kernels compatibles (`tensix-kernels` v0.4.0) y runner actualizado, no hay inferencia; ademas, hay que fijar versiones de TT-NN, porque las mediciones corresponden a 0.83.0.
- Rendimiento de prefill no monotonico: con dos chips el prefill cae a ~820 tok/s frente a ~2.150 con un chip, lo que advierte sobre configuraciones TP2 para cargas dominadas por prefill.
- Despliegue fuera de Tensix: solo existe la via de desempaquetado a BF16; no se documentan integraciones con vLLM, llama.cpp u otros servidores.
- Alcance del recuento de parametros sin verificar segun Hugging Face: no debe deducirse VRAM del campo de parametros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels: https://github.com/XylolabsInc/tensix-kernels (rama v0.4.0)
- Integracion oTensix: https://github.com/XylolabsInc/oTensix
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Benchmarks detallados (referenciado como BENCHMARKS.md en la model card; no se enlaza URL propia en la informacion disponible)
