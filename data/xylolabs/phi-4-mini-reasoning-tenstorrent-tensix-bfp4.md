# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4 es una exportación cuantizada en block floating point del modelo microsoft/Phi-4-mini-reasoning, preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El resultado es un paquete de pesos empaquetados por tiles (`bfp4-packed/`) que conserva la semántica del modelo base de razonamiento, pero adaptado al formato nativo de la arquitectura Tensix y al runtime `tt-metal`/`ttnn`.

La relevancia de esta ficha es concreta: se trata de una de las pocas exportaciones públicas que permiten correr un modelo de razonamiento de la familia Phi-4 en hardware Tenstorrent de bajo consumo, con cuantización de 4 y 8 bits en bloque (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`). El repositorio ocupa 4,7 GB y requiere `tensix-runner` v0.2.0 o superior.

El modelo base, Phi-4-mini-reasoning, es un transformer denso de Microsoft entrenado específicamente para razonamiento matemático y de varios pasos. Esta exportación hereda la licencia MIT y el idioma declarado (inglés), con benchmarks propios medidos sobre Blackhole p300c en términos de tokens por segundo, potencia y energía por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (modelo base Phi-4-mini-reasoning); exportación adaptada a tiles Tensix |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Block floating point: MLP `bfloat4_b`, atención `bfloat8_b`, resto `bf16` (formato tile Tensix) |
| Idiomas soportados | Inglés (declarado); la evaluación KL cubre también coreano en el set de calibración |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados por tiles (`bfp4-packed/`); desempacables a `bf16` para Transformers |

## Arquitectura y entrenamiento

Esta exportación no reentrena el modelo: parte de `microsoft/Phi-4-mini-reasoning` y aplica una cuantización post-entrenamiento en block floating point orientada a los tiles Tensix. En concreto, las capas MLP se almacenan en `bfloat4_b`, la atención en `bfloat8_b` y el resto de tensores permanecen en `bf16`, lo que reduce el tamaño del repositorio a 4,689 GB para el directorio `bfp4-packed/`. El proceso de cuantización se documenta en el repositorio `XylolabsInc/tensix-bfp-gptq` y la conversión inversa a `bf16` para Transformers se realiza con `python -m tensix_bfp.packed unpack`.

El modelo base Phi-4-mini-reasoning es un transformer dirigido a razonamiento multi-paso, entrenado por Microsoft con un pipeline que combina pretraining y ajuste específico para tareas de razonamiento. Los detalles exactos de datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La exportación añade solo la adaptación de layout a tiles Tensix y la cuantización; no se documenta ningún cambio en los pesos semánticos más allá de la pérdida introducida por la cuantización, cuantificada en un KL medio de 1,1629 sobre 16.192 posiciones (WikiText-2 y Wikipedia en coreano).

## Capacidades

- Generación de texto en inglés con razonamiento multi-paso (heredado de Phi-4-mini-reasoning).
- Razonamiento matemático y resolución de problemas paso a paso.
- Generación de código y explicaciones técnicas, dentro de las capacidades del modelo base.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte explícito de agentes o multi-step tool use.
- Capacidad multilingüe limitada: el tag de idioma declara solo inglés, aunque el conjunto de evaluación KL incluye coreano.
- Capacidades especiales: ejecución sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante `tt-metal`/`ttnn`; no se documentan modos de "thinking" en la exportación, solo los del modelo base.

## Casos de uso

- Inferencia de bajo consumo en Blackhole p300c: el modelo corre a 117,64 tok/s de generación en un solo chip con 77,2 W, lo que permite desplegar razonamiento en entornos con presupuesto energético ajustado.
- Despliegue en clústeres Tenstorrent con tensor parallelism: la exportación soporta TP2 y TP4 en Blackhole, alcanzando 135,20 tok/s en 4 chips, útil para servir múltiples peticiones concurrentes con baja latencia.
- Servicios de razonamiento matemático en el edge: el modelo base está optimizado para cadenas de razonamiento paso a paso, y la cuantización BFP4 permite ejecutarlo en hardware que no soporta `bf16` completo.
- Evaluación de pipelines de cuantización: el repositorio incluye métricas KL y benchmarks reproducibles, lo que lo hace útil como caso de estudio para comparar block floating point frente a cuantizaciones enteras.
- Prototipado de aplicaciones de razonamiento en inglés sobre Tenstorrent: útil para equipos que ya trabajan con `ttnn` y quieren validar modelos de razonamiento sin depender de GPUs.
- Investigación en eficiencia energética: los datos de energía por token (0,653 J/tok en 1 chip) permiten comparar costes energéticos frente a GPUs para tareas de razonamiento.

## Benchmarks y rendimiento

La model card reporta mediciones propias de throughput y eficiencia sobre Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`):

| Folder | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.876 | 117,64 | 77,2 | 0,653 |
| `bfp4-packed/` | 2 | 2.732 | 123,62 | 130,7 | 0,736 |
| `bfp4-packed/` | 4 | 5.149 | 135,20 | 209,9 | 1,242 |

Precisión de cuantización: KL medio de 1,1629 sobre 16.192 posiciones (WikiText-2 y Wikipedia en coreano). Se reporta paridad greedy 32/32 en 1 chip y paridad eager/traced 32/32 con PCC mínimo de capa de 0,999986 en 2 y 4 chips.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/espacio: el directorio `bfp4-packed/` ocupa 4,689 GB; el repositorio completo, 4,7 GB.
- Hardware objetivo: Tenstorrent Blackhole p300c (medido) y, por la naturaleza del runtime `ttnn`, presumiblemente Wormhole; no se documentan GPUs.
- No cabe en GPU consumer porque los pesos están en formato tile Tensix y requieren `tensix-runner` v0.2.0+.
- Despliegue: `tensix-runner` sobre `tt-metal`/`ttnn`; para Transformers es necesario desempacar a `bf16` con `tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Throughput medido: 5.876 tok/s en prefill (pp512) y hasta 135,20 tok/s en decode (tg128) con 4 chips.
- Latencia implícita: no se reporta latencia por token en milisegundos de forma separada; se deduce de tg128 y del batch 1, con decodificación simple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision/Formato | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4 | No disponible | No disponible | BFP4/BFP8 tile Tensix | Blackhole/Wormhole | MIT |
| microsoft/Phi-4-mini-reasoning | No disponible | No disponible | bf16 | GPU/CPU | MIT |
| Otros exports Tenstix de Phi-4-mini-reasoning | No disponible | No disponible | No disponible | Tensix | MIT |

No se dispone de datos comparativos de rendimiento entre esta exportación y las alternativas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida: KL medio de 1,1629 sobre el set de calibración; no se reporta evaluación de tareas downstream.
- El idioma declarado es solo inglés; el rendimiento en otros idiomas no está validado.
- Requiere runtime propietario/alternativo (`tensix-runner` v0.2.0+); no es directamente ejecutable en Transformers sin desempacar a `bf16`, lo que duplica el espacio y anula la ganancia de compresión.
- No se documentan contextos de longitud, parámetros exactos ni ventana de atención del modelo base en la información disponible.
- Riesgo de alucinación inherente al modelo base en tareas de razonamiento fuera de dominio; no hay evaluación publicada en esta exportación.
- Licencia MIT: permite uso comercial, pero conviene citar `microsoft/Phi-4-mini-reasoning` y revisar el `NOTICE` del repositorio.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Los benchmarks están medidos en un entorno muy concreto (TT-QuietBox 2, batch 1, kernels trazados); no se garantiza que se reproduzcan en otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía de ejecución del model zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-tenstorrent-tensix/
- Tabla completa de benchmarks: `BENCHMARKS.md` (dentro del repositorio de Hugging Face)
