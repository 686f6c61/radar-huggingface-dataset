# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4

## Resumen

Gemma-4-E2B-Tenstorrent-Tensix-BFP4 es una exportacion cuantizada en bloque (block floating point) del modelo google/gemma-4-E2B, preparada por Xylolabs para su ejecucion en aceleradores NPU Tensix de Tenstorrent (Blackhole y Wormhole). El repositorio incluye dos variantes empaquetadas en tiles Tensix: `bfp4-packed/` (MLP en `bfloat4_b`, atencion en `bfloat8_b` y resto en `bf16`) y `bfp8-packed/` (atencion y MLP en `bfloat8_b`, resto en `bf16`). El objetivo es habilitar inferencia de un modelo multimodal base en hardware NPU de bajo consumo, con pesos ya adaptados al formato de tiles que exige el stack `tt-metal`/`ttnn`.

La relevancia de esta ficha radica en que cuantiza un modelo base de la familia Gemma 4 a formatos de 4 y 8 bits en aritmetica de bloque, manteniendo una fidelidad numericamente documentada frente a la referencia en BF16 (KL media de 0,03708 y 0,00151 sobre 8.176 posiciones de texto en ingles y coreano). Sobre una placa Blackhole p300c con `ttnn 0.83.0` alcanza entre 85 y 102 tokens/s de generacion y hasta 5.229 tokens/s en prefill, con consumos de 55 a 186 W segun el modo de paralelismo.

El modelo se publica bajo licencia Apache 2.0 y requiere `tensix-runner` v0.2.0 o superior. No es un modelo nuevo: hereda la arquitectura, el contexto y las capacidades del Gemma-4-E2B original, que este repositorio no detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada del modelo base google/gemma-4-E2B; detalle de arquitectura no disponible en la informacion del repositorio |
| Parametros totales | No disponible (el recuento de parametros de la plataforma no esta verificado y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el benchmark usa posiciones hasta 4.096, pero no se declara la ventana maxima) |
| Tipos de cuantizacion | `bfloat4_b` (4 bits en bloque) y `bfloat8_b` (8 bits en bloque) en tiles Tensix; resto del modelo en `bf16` |
| Idiomas soportados | No disponible de forma oficial; el conjunto de evaluacion KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix y descomprimibles a `bf16` |

## Arquitectura y entrenamiento

El repositorio no aporta datos propios de entrenamiento: es una exportacion cuantizada de google/gemma-4-E2B, de modo que el preentrenamiento, el ajuste y los datos originales proceden del modelo base, no descritos en la model card. La contribucion tecnica de Xylolabs es el proceso de cuantizacion y empaquetado en block floating point (BFP) con granularidad de bloque, orientado a los tiles de los nucleos Tensix. La variante `bfp4-packed` aplica 4 bits en bloque a las capas MLP y 8 bits a la atencion; la `bfp8-packed` usa 8 bits en ambas, dejando el resto de modulos en `bf16`.

La fidelidad frente a la implementacion BF16 se mide con la divergencia KL sobre 8.176 posiciones de texto plano en ingles (WikiText-2 test) y coreano (Wikipedia en coreano): 0,03708 para la variante de 4 bits y 0,00151 para la de 8 bits. La model card indica que todas las filas de benchmark coinciden con `transformers` en 32 de 32 tokens con decodificacion avida y que la PCC minima por capa es mayor o igual a 0,999972. Tambien se documenta la posibilidad de descomprimir los pesos empaquetados a `bf16` mediante `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.

## Capacidades

- Hereda las capacidades del modelo base Gemma-4-E2B, etiquetado en Hugging Face con el pipeline `any-to-any`, lo que implica entrada y salida multimodal.
- Generacion de texto y decodificacion autoregresiva verificada frente a `transformers` en 32 tokens voraces.
- Soporte multilingue no documentado; la evaluacion de cuantizacion incluye ingles y coreano.
- Ejecucion en NPU Tensix mediante `tensix-runner` y trama de paralelismo tensor (TP2 y TP4 con `FABRIC_1D_RING`).
- No se documentan en el repositorio capacidades de tool calling, agentes, vision o audio, ni modos de razonamiento extendido; deben consultarse en la model card del modelo base.

## Casos de uso

- Despliegue en el borde sobre NPU Tenstorrent: ejecutar Gemma-4-E2B en placas Blackhole p300c con 48-60 W de consumo en modo monochip y 85-87 tokens/s, util para asistentes locales con restricciones termicas.
- Inferencia de bajo consumo energetico: la variante `bfp4-packed` en configuracion 1c consume 0,566 J/token, adecuada para dispositivos con presupuesto energetico estricto.
- Servicio con paralelismo tensor en dos o cuatro chips: con TP2 se alcanzan 98,48 tokens/s y 4.726 tokens/s de prefill; con TP4 se llega a 5.229 tokens/s de prefill en `bfp8-packed`, util para servir peticiones concurrentes en un TT-QuietBox 2.
- Aplicaciones sensibles a la fidelidad numerica: la variante `bfp8-packed` presenta una KL de 0,00151 frente a BF16, apropiada cuando se requiere maxima fidelidad con pesos reducidos al 8 bits.
- Prototipado de pipelines `any-to-any`: al conservar el pipeline multimodal del modelo base, sirve para probar entradas y salidas multimodales sobre hardware NPU.
- Desarrollo y evaluacion de stacks `tt-metal`/`ttnn`: el repositorio se acompania de un runner y de tablas de benchmark reproducibles, util para validar nuevas versiones de `tensix-runner` y kernel.
- Uso como base cuantizada para experimentacion academica: la compresion de un modelo multimodal a 4 y 8 bits con metrica KL documentada permite estudiar el impacto de la cuantizacion por bloques.

## Benchmarks y rendimiento

Resultados medidos en chips Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decodificacion plano con trazado, `ttnn 0.83.0`):

| Variante | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed` | 1c trazado con kernels | 3.572 | 86,74 | 88,40 | 60,8 | 0,566 |
| `bfp4-packed` | 2c TP2 trazado con kernels | 4.726 | 98,48 | 96,24 | 99,6 | 0,833 |
| `bfp4-packed` | 4c TP4 trazado con kernels | 4.285 | 98,05 | 97,92 | 174,1 | 1,447 |
| `bfp8-packed` | 1c trazado con kernels | 5.122 | 85,16 | 82,19 | 55,6 | 0,556 |
| `bfp8-packed` | 2c TP2 trazado con kernels | 5.045 | 97,95 | 92,62 | 105,1 | 0,937 |
| `bfp8-packed` | 4c TP4 trazado con kernels | 5.229 | 101,80 | 98,01 | 186,0 | 1,573 |
| `bfp4-packed` | 1c trazado stock | 8.024 | 45,1 | 43,9 | 48,6 | 1,08 |
| `bfp8-packed` | 1c trazado stock | 7.747 | 42,4 | 41,4 | 54,0 | 1,27 |

No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible; las tablas anteriores corresponden a rendimiento de inferencia y a la divergencia KL frente a BF16.

## Requisitos de hardware

- NPU requerida: nucleos Tensix de Tenstorrent (Blackhole p300c medidos; se mencionan tambien Wormhole como familia soportada).
- VRAM: no aplica directamente; el repositorio ocupa 10,6 GB y las carpetas empaquetadas ocupan 8,585 GB (`bfp4-packed`) y 9,364 GB (`bfp8-packed`).
- No es ejecutable en GPU consumer convencionales: requiere el stack `tt-metal`/`ttnn` y `tensix-runner` v0.2.0 o superior.
- Configuraciones de despliegue validadas: 1 chip, 2 chips con TP2 y 4 chips con TP4 sobre TT-QuietBox 2.
- Herramientas de despliegue: `tensix-runner` y `tensix_bfp.packed` para desempaquetar a `bf16`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 85-102 tokens/s de generacion en 1-4 chips, 3.572-8.024 tokens/s de prefill en un chip segun modo stock o con kernels, y 48,6-186 W de potencia segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-Tenstorrent-Tensix-BFP4 | No disponible | No disponible | 85-102 tok/s tg128; KL 0,03708 (bfp4) y 0,00151 (bfp8) | Apache 2.0 | Hugging Face, 35 descargas |
| google/gemma-4-E2B (modelo base) | No disponible | No disponible | Referencia BF16; sin datos de tok/s en esta ficha | No indicada en esta ficha | Hugging Face |
| Otras exportaciones Tensix del mismo modelo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con modelos cuantizados equivalentes de otros proveedores.

## Limitaciones y advertencias

- La cuantizacion a `bfloat4_b` introduce una divergencia medible: KL media de 0,03708 frente a 0,00151 en la variante de 8 bits; en tareas sensibles se recomienda `bfp8-packed`.
- El repositorio es una exportacion para hardware Tenstorrent; no es ejecutable en GPU o CPU convencionales sin procesar los pesos empaquetados.
- Proyecto comunitario independiente: la model card desmiente afiliacion, aval o patrocinio de Tenstorrent Inc., y las marcas Tensix, Blackhole y Wormhole son de dicha compania.
- Los datos de idiomas, contexto, sesgos y alucinacion deben consultarse en la model card del modelo base; no estan documentados en este repositorio.
- Los resultados de rendimiento dependen de versiones concretas de `ttnn` (0.83.0) y `tensix-runner`; el repositorio distingue modos stock y con kernels, con diferencias de casi 2x en velocidad de generacion.
- Licencia Apache 2.0, con cambios listados en `NOTICE`; verificar obligaciones de atribucion antes de redistribuir.
- No hay resultados de benchmarks de calidad (MMLU, HumanEval y similares) que permitan estimar mermas funcionales por la cuantizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-tenstorrent-tensix/
- Runner de ejecucion: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
