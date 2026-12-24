# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP es una exportación cuantizada en bloque (block floating point) del modelo microsoft/Phi-4-mini-reasoning, empaquetada en tiles para las NPU Tensix de Tenstorrent. La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent, y está pensada para ejecutarse con tensix-runner v0.2.0 o superior sobre chips Tenstorrent Blackhole.

El modelo conserva el propósito del base: razonamiento de tipo cadena de pensamiento en inglés con foco en matemáticas y código, aunque en esta exportación la capa MLP usa bfloat4_b, la atención bfloat8_b y el resto permanece en bf16 sobre tiles Tensix. Es relevante porque demuestra que modelos de razonamiento de tamaño pequeño pueden desplegarse en aceleradores NPU no-GPU con una degradación controlada: la KL media frente al bf16 es de 1,1629 sobre 16.192 posiciones de WikiText-2 y Wikipedia en coreano.

El repositorio ocupa 4,7 GB e incluye una única carpeta empaquetada (`bfp4-packed/`), con 27 descargas y ninguna interacción social desde su creación el 12 de noviembre de 2026.

## Especificaciones téncicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: transformer de la familia Phi-4-mini-reasoning) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b en MLP, bfloat8_b en atención, bf16 en el resto; block floating point empaquetado en tiles Tensix |
| Idiomas soportados | en (la evaluación KL incluye también posiciones en coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados (`bfp4-packed/`), descomprimibles a bf16 para Transformers |
| Tamaño del repo | 4,7 GB (4,689 GB la carpeta `bfp4-packed/`) |
| Libreria | transformers (desempaquetado previo con tensix_bfp) |
| Modelo base | microsoft/Phi-4-mini-reasoning |

## Arquitectura y entrenamiento

El modelo base es microsoft/Phi-4-mini-reasoning, un modelo de razonamiento de Microsoft de la familia Phi-4-mini, orientado a respuestas con cadena de pensamiento. Esta exportación no reentrena el modelo: parte del base ya entrenado y aplica una cuantización de bloque (GPTQ sobre formatos block floating point, según el repositorio tensix-bfp-gptq) empaquetada en tiles específicos de la arquitectura Tensix de Tenstorrent.

La cuantización es asimétrica por componente: las capas MLP se almacenan en bfloat4_b, las de atención en bfloat8_b y el resto en bf16, todas en formato de tiles Tensix. La métrica de calidad publicada es una KL media de 1,1629 frente al modelo en bf16, medida sobre 16.192 posiciones en inglés y coreano. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni técnicas de RLHF o DPO aplicadas en el base.

## Capacidades

- Generación de texto en inglés con razonamiento multi-paso y cadenas de pensamiento (herencia del base).
- Razonamiento matemático y resolución de problemas numéricos.
- Generación y análisis de código.
- Inferencia determinista con paridad greedy verificada frente al bf16 en 32/32 muestras (un chip) y coincidencia eager/traced en 32/32 con PCC mínima por capa de 0,999986 en configuraciones de 2 y 4 chips.
- Despliegue en NPU Tenstorrent Tensix (Blackhole) mediante tensix-runner, con soporte de ejecución trazada (`--kernels`) y paralelismo por tensor en 2 y 4 chips.
- Capacidad de tool calling, uso de agentes, visión o audio: no disponible en la información publicada.

## Casos de uso

- Razonamiento matemático en entornos con límite energético: su bajo consumo (0,653 J/token a un chip, 77,2 W) lo hace apto para despliegues en localización con presupuesto térmico estricto, por ejemplo estaciones de borde con Blackhole.
- Asistente de resolución de problemas paso a paso en inglés: el modelo base está afinado para reasoning, y la paridad greedy garantiza salidas reproduccibles frente al bf16.
- Generación y revisión de código en inglés dentro de pipelines con 2 o 4 chips: el modelo puede atender tareas de explicación o resumen de fragmentos, dado que la atención se mantiene en bfloat8_b y conserva fidelidad.
- Banco de pruebas de cuantización: la KL publicada (1,1629) y las tablas de BENCHMARKS.md permiten usar esta exportación como referencia para evaluar otras recetas BFP sobre el mismo base.
- Evaluación de infraestructura Tenstorrent: sirve como caso de estudio de throughput y potencia en Blackhole p300c (5.876 tok/s de prefill, 117,64 tok/s de decodificación a un chip).
- Investigación de despliegue en NPU para investigadores sin acceso a GPU: el repositorio se descomprime a bf16 para transformers, lo que permite comparar ejecución NPU frente a CPU/GPU con un mismo checkpoint.
- Generación offline en inglés con trazabilidad de licencia MIT: al heredar MIT del base, es apto para integrarse en proyectos con requisitos permisivos, siempre con atribución a Microsoft.

## Benchmarks y rendimiento

Métricas de calidad de cuantización publicadas por el autor:

| Metrica | Valor |
|---|---|
| Mean KL (bfp4-packed vs bf16) | 1,1629 |
| Posiciones evaluadas | 16.192 (WikiText-2, Wikipedia en coreano) |
| Paridad greedy | 32/32 en 1 chip |
| Coincidencia eager==traced | 32/32 en 2 y 4 chips |
| PCC mínima por capa (2c/4c) | 0,999986 |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode simple, kernel trazado, ttnn 0.83.0):

| Chips | pp512 (tok/s) | tg128 d0 (tok/s) | Potencia (W) | Energia (J/tok) |
|---:|---:|---:|---:|---:|
| 1 | 5.876 | 117,64 | 77,2 | 0,653 |
| 2 | 2.732 | 123,62 | 130,7 | 0,736 |
| 4 | 5.149 | 135,20 | 209,9 | 1,242 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole; los benchmarks usan p300c en TT-QuietBox 2). No está documentada la compatibilidad con Wormhole pese a figurar como marca registrada en el aviso.
- VRAM: no disponible; no es un despliegue sobre GPU. El repositorio ocupa 4,7 GB y el modelo se empaqueta en tiles para la NPU.
- Memoria y cómputo: se requiere tensix-runner v0.2.0 o superior; la ejecución con 1, 2 o 4 chips está soportada (TP2 y TP4).
- Despliegue: tensix-runner para la carpeta `bfp4-packed/`; transformers tras descomprimir a bf16 con `python -m tensix_bfp.packed unpack` del repositorio tensix-bfp-gptq.
- Latencia y throughput: 117,64 tok/s de decodificación y 5.876 tok/s de prefill a un chip; 135,20 tok/s y 5.149 tok/s con cuatro chips, a batch 1.
- Consumo: 77,2 W (1 chip), 130,7 W (2 chips) y 209,9 W (4 chips) medidos en p300c; el TDP de referencia es 180 W.
- Cabe en GPU de consumo: no disponible; no hay información sobre soporte fuera de Tenstorrent.

## Comparativa con modelos similares

| Modelo | Formato / destino | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP (este) | Tiles Tensix + safetensors | BFP bfloat4_b/bfloat8_b/bf16 | MIT | 27 descargas, sin likes |
| microsoft/Phi-4-mini-reasoning | Safetensors para transformers y frameworks estándar | bf16 | MIT | Modelo oficial de Microsoft |
| Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix | Tiles Tensix sin empaquetar | distintas recetas BFP | MIT | Referenciado en la cartera del autor |
| Otras exportaciones GGUF/AWQ del mismo base | GGUF/AWQ | 4-8 bits | MIT | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Es una cuantización de 4 bits en las capas MLP: la KL de 1,1629 implica pérdida measurable de calidad frente al bf16 en colas de probabilidad y en tareas sensibles al detalle numérico.
- Requiere tensix-runner v0.2.0 o superior; no funciona directamente con transformers sin descomprimir a bf16, lo que anula el ahorro de memoria.
- La model card está en inglés y solo documenta el idioma "en"; el uso en castellano no está validado.
- Los benchmarks se midieron con batch 1 y decodificación simple; no hay datos de throughput con concurrencia ni de latencia por petición.
- El rendimiento de prefill con 2 chips (2.732 tok/s) es inferior al de 1 chip (5.876 tok/s), lo que sugiere sobrecarga de comunicación o de reparto en esa configuración; si el caso de uso exige prefill intensivo, conviene medir antes de elegir TP2.
- El repositorio incluye una sola carpeta (`bfp4-packed/`), sin variantes de mayor precisión publicadas en esta versión.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc., y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- Licencia MIT heredada del base; se exige atribuir a microsoft/Phi-4-mini-reasoning y conservar el aviso de cambios (NOTICE).
- Riesgo de alucinación propio de los modelos de razonamiento pequeños: no hay evaluación publicada de tasas de error factual en esta exportación.

## Enlaces

- [Página de Hugging Face de la ficha](https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP)
- [Modelo base microsoft/Phi-4-mini-reasoning](https://huggingface.co/microsoft/Phi-4-mini-reasoning)
- [Repositorio tensix-runner](https://github.com/XylolabsInc/tensix-runner)
- [Repositorio tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Guía de ejecución del Model Zoo](https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-tenstorrent-tensix/)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md)
- [LICENSE](https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP/blob/main/LICENSE) y [NOTICE](https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP/blob/main/NOTICE)
