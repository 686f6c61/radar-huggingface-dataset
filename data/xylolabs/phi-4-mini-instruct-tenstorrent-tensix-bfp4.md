# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4 es una cuantizacion de microsoft/Phi-4-mini-instruct preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el stack tt-metal/ttnn. El modelo no es un modelo nuevo: es una conversion de pesos del Phi-4-mini-instruct original a formatos de bloque de coma flotante propietarios del hardware Tensix, en concreto tiles `bfloat4_b` para las capas MLP y `bfloat8_b` para la atencion, dejando el resto de tensores en BF16.

El repositorio publica una unica carpeta, `bfp4-packed/`, de 4,689 GB empaquetados, con una divergencia media de KL frente a BF16 de 0,050273 medida sobre 16.312 posiciones en ingles y coreano. La relevancia de esta ficha es acotada pero clara: sirve para quien necesite desplegar un modelo de la familia Phi-4 en hardware Tenstorrent, no en GPU convencional, y quiera saber que nivel de degradacion acepta a cambio de reducir el peso de los pesos y aprovechar los tiles nativos del chip.

Al ser una cuantizacion derivada, las capacidades funcionales, el contexto y el comportamiento linguistico heredan las del modelo base. Esta ficha documenta tanto lo aportado por Xylolabs (formatos, metricas de fidelidad, rendimiento en Blackhole) como lo que no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de microsoft/Phi-4-mini-instruct); pesos almacenados como tiles Tensix en bloque de coma flotante |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros del repo figura sin verificar) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto de tensores en BF16; formato block-floating-point empaquetado (`bfp4-packed/`) |
| Idiomas soportados | Ingles declarado en la model card; la evaluacion de KL incluye tambien coreano |
| Licencia | MIT |
| Formato de pesos | Tensix tiles empaquetados (repositorio en safetensors); descompactables a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de microsoft/Phi-4-mini-instruct, un transformer denso orientado a texto. Xylolabs no reentrena el modelo: aplica una cuantizacion de bloque de coma flotante (block-floating-point) especifica de Tensix, donde cada bloque de valores comparte un exponente y los mantienen en un formato reducido (`bfloat4_b` o `bfloat8_b`). Las capas MLP se llevan al formato de 4 bits de bloque y las de atencion a 8 bits de bloque, mientras que el resto de tensores permanece en BF16.

La innovacion tecnica del repositorio es el empaquetado de esos tiles en un formato que el runtime `tensix-runner` puede cargar directamente, evitando la conversion en tiempo de ejecucion. La fidelidad de la conversion se documenta con una divergencia de KL media de 0,050273 frente a BF16 sobre 16.312 posiciones en ingles y coreano, y con una comprobacion por capas: las capas 0, 16 y 31 alcanzan un PCC mayor o igual que 0,999988 y la decodificacion greedy coincide con Transformers en 32 de 32 tokens. No se detallan en la informacion proporcionada los datos de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles, con el comportamiento del modelo base Phi-4-mini-instruct.
- Razonamiento y matematicas heredados del modelo base (no se documentan evaluaciones especificas en esta cuantizacion).
- Generacion de codigo, en la medida en que la soporte el modelo base.
- Ejecucion nativa sobre Tenstorrent Blackhole (`p300c`) y, segun las etiquetas del repositorio, tambien sobre Wormhole.
- Despliegue en configuraciones de 1, 2 y 4 chips con `tensix-runner`.
- Decodificacion trazada (traced decode) con MTP desactivado en las mediciones publicadas.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Inferencia de texto en aceleradores Tenstorrent: el caso principal. Con `tensix-runner` y la carpeta `bfp4-packed/`, el modelo se carga directamente sobre chips Blackhole `p300c` sin pasar por CUDA, lo que permite desplegar generacion de texto en infraestructura Tenstorrent existente.
- Servicio de generacion con requisitos de eficiencia energetica: las mediciones publicadas indican 0,629 J/token en un chip y 75,6 W de consumo en decodificacion sostenida, lo que hace al modelo adecuado para entornos con presupuesto de energia restringido.
- Evaluacion de cuantizacion en bloque de coma flotante: el repositorio incluye `BENCHMARKS.md` con la KL frente a BF16 y la comprobacion por capas, util para investigadores que quieran medir el impacto de `bfloat4_b` en MLP y `bfloat8_b` en atencion.
- Despliegue en configuraciones multi-chip: con 2 chips se alcanzan 148,35 tok/s en tg128 con d=0 y 154,63 tok/s en decodificacion sostenida; con 4 chips, 158,71 tok/s sostenidos. Util para escalar throughput en un nodo TT-QuietBox 2.
- Prototipado de pipelines de texto en ingles: al heredar el comportamiento de Phi-4-mini-instruct, sirve para tareas de generacion y resumen en ingles en entornos de desarrollo sobre Tenstorrent.
- Conversion y reempaquetado de pesos: el flujo `python -m tensix_bfp.packed unpack` permite recuperar BF16 desde los tiles empaquetados, util para auditar la cuantizacion o migrar los pesos a otro runtime.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.399,67 | 114,34 | 95,85 | 120,48 | 75,6 | 0,629 |
| `bfp4-packed/` | 2 | 7.505,50 | 148,35 | 121,82 | 154,63 | 123,0 | 0,796 |
| `bfp4-packed/` | 4 | 9.339,22 | 153,60 | 132,57 | 158,71 | 202,8 | 1,278 |

Metricas de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,050273 |
| Posiciones evaluadas | 16.312 (ingles y coreano) |
| PCC en capas 0, 16 y 31 | >= 0,999988 |
| Coincidencia greedy con Transformers | 32/32 tokens |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: chips Tenstorrent Blackhole `p300c` (mediciones publicadas) y, segun las etiquetas, Wormhole. No es un modelo para GPU NVIDIA o AMD en su formato actual.
- Tamano en disco: 4,689 GB empaquetados en `bfp4-packed/`; el repositorio completo ocupa 4,7 GB.
- Configuraciones validadas: 1, 2 y 4 chips Blackhole; nodo de referencia TT-QuietBox 2.
- VRAM equivalente: no disponible en la informacion proporcionada (el modelo no se distribuye en formato para GPU).
- Despliegue: `tensix-runner` (`ce67aea` o posterior) para carga directa; `tensix-bfp-gptq` para desempaquetar tiles a BF16.
- Throughput: de 114,34 a 158,71 tok/s en decodificacion segun numero de chips; prefill pp512 de 5.399,67 a 9.339,22 tok/s.
- Consumo: de 75,6 W (1 chip) a 202,8 W (4 chips) en decodificacion sostenida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4 | No disponible | No disponible | Tensix tiles `bfloat4_b`/`bfloat8_b`, Tenstorrent | MIT | Hugging Face, 136 descargas |
| microsoft/Phi-4-mini-instruct | No disponible en esta ficha | No disponible en esta ficha | BF16, GPU/CPU convencional | MIT | Hugging Face (modelo base) |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria (mismo tamano o mismo hardware) para ampliar la comparativa.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia media de KL de 0,050273 frente a BF16; no es una copia exacta del modelo base y puede degradar tareas sensibles a precision numerica.
- Solo se declara ingles como idioma soportado, aunque la evaluacion de KL incluya coreano; no hay garantia de calidad multilingue.
- El modelo esta empaquetado para Tenstorrent Tensix; no se puede cargar directamente en vLLM, llama.cpp, Ollama ni TGI sin desempaquetar a BF16.
- No se documentan evaluaciones de calidad (MMLU, HumanEval, GSM8K) de esta cuantizacion, por lo que el impacto real en tareas downstream es desconocido.
- El recuento de parametros del repositorio figura sin verificar; no debe inferirse tamano ni VRAM a partir de el.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia MIT heredada del modelo base; se recomienda revisar `LICENSE`, `NOTICE` y `CODE_LICENSE` del repositorio antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: `BENCHMARKS.md` (en el propio repositorio de Hugging Face)
