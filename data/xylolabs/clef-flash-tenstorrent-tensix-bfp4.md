# Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4

## Resumen

Clef-Flash para Tenstorrent Tensix (`Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4`) es una compilacion cuantizada del modelo clasificador `Cloudflare/clef-flash`, adaptada específicamente al hardware de aceleracion Tensix de Tenstorrent (Blackhole y Wormhole) mediante tiles `bfloat4_b` en formato block floating point. La publica el proyecto comunitario Xylolabs, no afiliado a Tenstorrent Inc., bajo licencia Apache 2.0, y el葫 repo incluye un runbook de model zoo y el runtime `tensix-runner` que permite ejecutar el modelo directamente sobre las tarjetas de Tenstorrent sin pasar por PyTorch en tiempo de inferencia.

El modelo resuelve la ejecucion eficiente de un clasificador de decisiones sobre hardware no NVIDIA: frente a una ejecucion en BF16, los pesos de atencion, DeltaNet y MLP se comprimen a tiles de 4 bits empaquetados, manteniendo el resto de tensores en BF16 y una divergencia media de solo 0.008462 KL respecto a la distribucion BF16 de referencia. Segun las mediciones del autor, una sola tarjeta Blackhole p300c de 180 W TDP entrega 3,032 tok/s de prefill y 60 tok/s de decodificacion con un ripple energetico de 1.09 J/tok.

Es relevante ahora porque el ecosistema de inferencia open source se expande a aceleradores fuera del cuello de botella NVIDIA: Tensix es la apuesta propia de Tenstorrent (tiles en SRAM, matriz de cores tenidos como "tensix") y esta es una de las primeras cuantizaciones publicas de un modelo Cloudflare para esa ISA, con una receta reproducible y benchmarks energéticos medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques de atencion y DeltaNet; tiles Tensix `bfloat4_b` (block floating point, 4 bits) en atencion, DeltaNet y MLP |
| Parametros totales | no disponible (alcance de parametros no verificado; tamano del repo 9.1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no indicada en la ficha; las medidas de KL cubren de 152 a 16,384 tokens |
| Tipos de cuantizacion | `bfloat4_b` (tiles de block floating point empaquetados en `bfp4-packed/`); resto de tensores en BF16 |
| Idiomas soportados | ingles (`en`) y coreano (`ko`) |
| Licencia | Apache 2.0 (heredada de `Cloudflare/clef-flash`; cambios documentados en `NOTICE`) |
| Formato de pesos | `safetensors` empaquetados como tiles Tensix (`bfp4-packed/`, 9.14 GB) |
| Pipeline | `text-classification` |
| Runtime de inferencia | `tensix-runner` v0.2.0 o superior; libreria `ttnn` (referencia 0.83.0) |
| Despliegue | `python -m tensix_bfp.packed unpack` para convertir a BF16 |

## Arquitectura y entrenamiento

El modelo base `Cloudflare/clef-flash` es un clasificador de decisiones (decision-model) con bloques de atencion hibridos donde aparecen capas DeltaNet, segun se desprende de la descripcion de los tensores cuantizados ("Attention, DeltaNet, and MLP `bfloat4_b`"). La publicacion de Xylolabs no documenta el numero de capas, dimensiones ocultas, numero de cabezas ni el dataset de preentrenamiento: no hay informacion de tokens de entrenamiento, RLHF, DPO ni datos de composicion. Si hay un detalle tecnico observable: la cuantizacion es "per-tile" (no por canal) y se aplica solo a los tensores mas pesados, dejando el resto en BF16 para limitar la degradacion, y se compara cada configuracion con la referencia BF16 del modelo base usando KL media sobre las distribuciones de opciones permitidas (44 registros, 55 preguntas, 40 etiquetadas, contexto de 152 a 16,384 tokens). El resultado es 0.008462 de KL media, con PCC de capas 0, 16 y 31 por encima de 0.999951 y coincidencia exacta de decodificacion voraz con Transformers (32/32 en 1 chip; 31+1/32 en 2 y 4 chips).

Los pesos no se pueden usar con Transformers de forma directa: el repo tipo `custom-code` requiere cargar via `tensix-runner` o desempaquetar con el modulo `tensix_bfp.packed unpack` del proyecto `XylolabsInc/tensix-bfp-gptq` para volver a BF16 y ejecutar en otra pila. El proceso de cuantizacion se apoya en el kernel de GPTQ implementado sobre Tensix, con soporte opcional de paralelismo por tensor (`--parallel`) y diferentes configuraciones para 2 y 4 chips.

## Capacidades

- Clasificacion de decisiones: dada una pregunta o contexto con una lista de opciones, produce una distribucion sobre opciones validas; asi se midio la KL frente al modelo base (55 preguntas de evaluacion, 40 etiquetadas).
- Generacion de texto autoregresiva (decodificacion voraz y muestreo) en la pila de runtime de Tensix, con coincidencia con Transformers en decodificacion voraz.
- Contexto largo: las comparaciones del autor llegan a 16,384 tokens; no se anuncia longitud de contexto maxima formal.
- Multilingue limitado a ingles y coreano segun la model card.
- Thinking mode, tool calling, function calling, vision, audio y agentes multietapa: no disponibles en la informacion proporcionada.
- Ejecucion sobre Tenstorrent Blackhole (p300c, TT-QuietBox 2), con soporte para 1, 2 y 4 chips y paralelismo tensorial (`TP2`/`TP4`).
- Inferencia trazada (`traced decode`) y decodificacion especulativa con MTP (multi-token prediction), desactivada en las mediciones publicadas.

## Casos de uso

- Clasificacion de decisiones en produccion: el modelo acepta un contexto con opciones etiquetadas y devuelve una distribucion probabilistica, lo que permite construir un enrutador de decisiones (p. ej. eligir categoria o accion) donde la incertidumbre importa; se ejecuta sobre Tenstorrent para ahorrar energia.
- Inferencia de bajo consumo en hardware Tensix: con 1.09 J/tok y 69.9 W medidos en 1 chip, el modelo es adecuado para despliegues en borde o centros de datos donde la factura energetica sea critica y no se disponga de GPU NVIDIA.
- Procesamiento de documentos largos en ingles y coreano: la ventana evaluada llega a 16,384 tokens, permitiendo clasificar fragmentos extensos sin trocear y sin perder informacion contextual.
- Atencion al cliente automatizada multilingue (en/ko): el clasificador puede etiquetar intenciones o rutas de escalado en conversaciones de soporte con historial largo, sirviendo de paso previo a un modelo generativo.
- Pipeline de moderacion y triaje: como modelo de `text-classification`, se puede colocar delante de un LLM generativo para filtrar, priorizar o descartar peticiones; el coste por token es minimo comparado con un generador.
- Validacion de cuantizacion en I+D: la receta KL y las comparaciones BF16 permiten usar este repo como referencia para estudiar el impacto de `bfloat4_b` sobre modelos Cloudflare antes de cuantizar otros pesos.
- Inferencia multi-chip en nodos TT-QuietBox 2: con 2 y 4 chips se alcanzan 94.83 y 131.99 tok/s de decodificacion sostenida, valido para lotes moderados en un servicio interno con paralelismo de tensores.

## Benchmarks y rendimiento

Rendimiento medido por el autor sobre Tenstorrent Blackhole p300c (180 W TDP, reloj de stock, batch 1, decodificacion trazada, MTP off, `ttnn 0.83.0`, `tensix-runner` de diciembre de 2026):

| Configuracion | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3,032.29 | 60.01 | 59.52 | 64.13 | 69.9 | 1.090 |
| `bfp4-packed/` | 2 | 4,326.19 | 88.19 | 86.32 | 94.83 | 134.1 | 1.414 |
| `bfp4-packed/` | 4 | 5,112.71 | 118.95 | 109.09 | 131.99 | 236.9 | 1.794 |

Calidad de la cuantizacion:

| Metrica | Valor |
|---|---:|
| KL media frente a BF16 | 0.008462 (44 registros, 55 preguntas, 40 etiquetadas, 152 a 16,384 tokens) |
| PCC en capas 0, 16, 31 | >= 0.999951 |
| Coincidencia de decodificacion voraz | 32/32 (1 chip), 31+1/32 (2 y 4 chips) |

No se han publicado en la informacion disponible resultados de benchmarks academicos tipo MMLU, HumanEval o GSM8K para este modelo. Los unicos numeros publicados son los anteriores de estabilidad y rendimiento energetico.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole p300c (180 W TDP) sobre TT-QuietBox 2; no hay indicacion de soporte para Wormhole u otros productos, aunque las etiquetas mencionan `tensix` y `tt-metal`.
- Repositorio: 9.1 GB en `bfp4-packed/`; se requiere memoria de dispositivo Tensix suficiente para cargar los tiles (no se detalla la ocupacion SRAM por chip).
- GPU NVIDIA/AMD: no disponible; el modelo no se ejecuta en CUDA/ROCm segun la informacion proporcionada.
- Despliegue: `tensix-runner` v0.2.0 o superior; `ttnn` 0.83.0 como referencia; el repo `tensix-bfp-gptq` permite desempaquetar a BF16.
- Escalado: TP2 y TP4 (2 y 4 chips) con las cifras de la tabla de rendimiento; paralelismo tensorial documentado.
- Latencia y throughput: prefill de 3,032 a 5,112 tok/s; decodificacion de 60 a 132 tok/s segun numero de chips; coste energetico de 1.09 a 1.79 J/tok.

## Comparativa con modelos similares

| Modelo | Hardware objetivo | Formato | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4` | Tenstorrent Tensix (Blackhole) | Tensix tiles `bfloat4_b` (safetensors) | 9.14 GB empaquetado | no anunciada; evaluado hasta 16,384 tokens | Apache 2.0 | Hugging Face, 26 descargas |
| `Cloudflare/clef-flash` | GPU NVIDIA/AMD/CPU | BF16 (safetensors) | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Cuantizaciones GGUF/BF16 de clasificadores Cloudflare | GPU y CPU | GGUF, safetensors | no disponible | no disponible | Apache 2.0 | no disponible |

El comparativo con otros gemelos cuantizados del mismo modelo base para TensorRT-LLM o vLLM no esta publicado en la informacion disponible. Tampoco se han localizado clasificadores de tamano equivalente con despliegue oficial sobre Tensix.

## Limitaciones y advertencias

- Cobertura de idiomas limitada a ingles y coreano; otros idiomas, incluido el castellano, no estan soportados oficialmente.
- No hay cifras de MMLU, HumanEval, GSM8K ni evaluaciones academicas que permitan comparar su calidad frente a otros clasificadores; solo se publica la KL frente a BF16.
- La cuantizacion a 4 bits puede acumular error; el autor reporta 31+1/32 de coincidencia en decodificacion voraz con 2 y 4 chips, lo que implica una pequena desviacion ocasional.
- Riesgo de alucinacion no cuantificado en la model card; como clasificador que distribuye probabilidad sobre opciones, conviene calibrar umbrales antes de usarlo en produccion.
- El repo depende de codigo personalizado (`custom-code`) y de `tensix-runner`; no es un modelo ejecutable solo con `transformers.pipeline`.
- Las medidas de rendimiento se tomaron con MTP desactivado y batch 1; throughput en batch mayor no se ha publicado.
- El modelo se probo con `ttnn 0.83.0` y una version concreta de `tensix-runner` (diciembre de 2026); el comportamiento con otras versiones no esta garantizado.
- Licencia Apache 2.0 heredada del modelo base; revisar `NOTICE` y `CODE_LICENSE` para los cambios introducidos por Xylolabs.
- Proyecto comunitario no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son de Tenstorrent.
- No hay MR descargable ni garantia de servicio; la adopcion del modelo es experimental (26 descargas en el momento de la redaccion).

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Runbook de el model zoo: https://modelzoo.xylolabs.com/m/clef-flash-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Cuantizacion `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
