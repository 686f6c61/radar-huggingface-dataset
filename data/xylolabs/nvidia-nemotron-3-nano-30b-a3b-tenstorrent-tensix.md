# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix es una exportación cuantizada del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole). El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 30 000 millones de parámetros totales y 3 000 millones activos por token, lo que reduce de forma drástica el coste de inferencia frente a un modelo denso del mismo tamaño. La variante aquí descrita no cambia la arquitectura, sino el formato numérico de los pesos: emplea block floating point (bfloat4_b y bfloat8_b) empaquetado en el directorio `bfp4-packed/`, con un tamaño de repositorio de 19,0 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 30B en hardware Tenstorrent con un presupuesto energético bajo: en una Blackhole p300c de 1 chip se miden 132,84 tok/s de generación y 61,8 W de consumo (0,459 J/token), con una fidelidad de capa PCC de 0,999989 y paridad greedy en 31 de 32 casos respecto al modelo base. Está pensada para desarrolladores que despliegan modelos en clústeres TT-QuietBox o en placas Blackhole/Wormhole mediante `tensix-runner` y la pila `tt-metal`/`ttnn`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capas Mamba-2 y atención; exportación en block floating point para Tenstorrent Tensix |
| Parametros totales | 30B (según el identificador del modelo base: 30B-A3B) |
| Parametros activos | 3B (según el identificador del modelo base: 30B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (Mamba-2 de entrada, expertos enrutados y compartidos up/down), bfloat8_b (atención y Mamba-2 de salida), bf16/fp32 en el resto |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license (código auxiliar bajo Apache 2.0) |
| Formato de pesos | safetensors empaquetados en block floating point (directorio `bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo base combina bloques de atención con capas Mamba-2 dentro de una arquitectura MoE, con 30B parámetros totales y 3B activos por token. La exportación de Xylolabs aplica cuantización block floating point selectiva: los pesos de entrada de Mamba-2 y las proyecciones up/down de expertos enrutados y compartidos se almacenan en `bfloat4_b`, mientras que las capas de atención y la salida de Mamba-2 usan `bfloat8_b`; el resto permanece en `bf16`/`fp32`. El resultado ocupa 19,006 GB empaquetados y presenta una divergencia media KL de 0,0543 frente al modelo BF16, medida sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. Tampoco se describen innovaciones de decodificación especulativa ni mecanismos de atención lineal más allá de la propia arquitectura Mamba-2. La exportación se apoya en la pila `tt-metal`/`ttnn` (versión 0.83.0 en las mediciones) y en el runner `tensix-runner`.

## Capacidades

- Generación de texto en seis idiomas: inglés, español, francés, alemán, japonés e italiano.
- Razonamiento y respuesta a instrucciones heredados del modelo base Nemotron-3 Nano.
- Procesamiento de contexto largo mediante capas Mamba-2, si bien la longitud máxima de contexto no está documentada en esta ficha.
- Ejecución en aceleradores Tenstorrent Tensix (Blackhole y, por la pila `ttnn`, potencialmente Wormhole), con soporte de paralelismo tensorial TP2 y TP4.
- Compatibilidad con el runner de referencia `tensix-runner` y el flujo de descarga vía `hf download`.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Inferencia de bajo consumo en placas Blackhole: el modelo consume 61,8 W y 0,459 J/token en un solo chip p300c, lo que lo hace adecuado para despliegues en edge o en clústeres con presupuesto térmico y eléctrico restringido.
- Servicio de chat multilingüe en producción: cubre inglés, español, francés, alemán, japonés e italiano, por lo que puede atender una base de usuarios europea y japonesa con un único modelo.
- Generación de texto a gran escala con coste reducido: al activar solo 3B parámetros por token, el coste computacional por petición es mucho menor que el de un modelo denso de 30B, lo que abarata el throughput en lote.
- Evaluación y prototipado en hardware Tenstorrent: útil para equipos que quieran validar la pila `tt-metal`/`ttnn` y el runner `tensix-runner` con un modelo MoE real antes de pasar a producción.
- Investigación sobre cuantización block floating point: la exportación sirve como referencia reproducible para estudiar el impacto de `bfloat4_b`/`bfloat8_b` en calidad (KL de 0,0543) y rendimiento.
- Despliegue en clústeres TT-QuietBox 2: con TP2 se alcanzan 185,60 tok/s a 111,1 W, lo que permite escalar el servicio horizontalmente manteniendo la eficiencia energética.
- Sustitución de modelos densos en pipelines de generación de texto donde el hardware disponible sea Tenstorrent en lugar de GPU NVIDIA.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`; PCC de capa 0,999989, paridad greedy 31/32):

| Configuración | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 chip | 1 | 365 | 132,84 | 130,04 | 61,8 | 0,459 |
| TP2 | 2 | no disponible | 185,60 | 182,76 | 111,1 | 0,599 |
| TP4 | 4 | no disponible | 127,17 | 127,11 | 177,8 | 1,398 |

| Métrica de calidad | Valor |
|---|---|
| KL media frente a BF16 (8.188 posiciones, WikiText-2 + Wikipedia coreano) | 0,0543 |
| PCC de capa | 0,999989 |
| Paridad greedy | 31/32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/tamaño de pesos: 19,006 GB empaquetados en `bfp4-packed/`; el repositorio completo ocupa 19,0 GB.
- Hardware objetivo: aceleradores Tenstorrent Tensix, con mediciones en Blackhole p300c y clúster TT-QuietBox 2 (180 W TDP).
- Escalado: soporta TP2 (2 chips) y TP4 (4 chips); TP2 mejora el throughput (185,60 tok/s) a costa de mayor consumo (111,1 W); TP4 reduce el throughput (127,17 tok/s) y aumenta el consumo (177,8 W).
- GPU consumer: no aplica; el formato block floating point está orientado a Tensix y no se documenta compatibilidad con CUDA ni con GPUs NVIDIA/AMD.
- Despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) sobre `tt-metal`/`ttnn` 0.83.0; descarga con `hf download`.
- Latencia y throughput: 365 tok/s de prefill (pp512) y 132,84 tok/s de generación en 1 chip; 130,04 tok/s con contexto de 4.096 tokens.
- Eficiencia energética: 0,459 J/token en 1 chip, 0,599 J/token en TP2 y 1,398 J/token en TP4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix (este) | 30B totales / 3B activos | no disponible | nvidia-nemotron-open-model-license | Hugging Face (Xylolabs) | Exportación bfp4/bfp8 para Tenstorrent Tensix; 19,0 GB |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | nvidia-nemotron-open-model-license | Hugging Face (NVIDIA) | Modelo base en BF16; referencia de calidad (KL 0 frente a sí mismo) |
| Alternativas MoE de ~30B con ~3B activos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La cuantización introduce una divergencia media KL de 0,0543 frente al modelo BF16; aunque pequeña, puede afectar a tareas sensibles a la precisión numérica.
- La paridad greedy es de 31/32, por lo que existe un caso de divergencia en la generación determinista.
- La longitud máxima de contexto no está documentada en esta ficha; no debe asumirse un valor concreto sin consultar la model card del modelo base.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La licencia nvidia-nemotron-open-model-license no es Apache 2.0 ni MIT; es necesario revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial. Los scripts auxiliares sí están bajo Apache 2.0 (`CODE_LICENSE`).
- El formato block floating point está orientado a Tensix; no se documenta su ejecución en GPUs convencionales, lo que limita la portabilidad.
- El escalado TP4 empeora el throughput y la eficiencia energética frente a TP2 y 1 chip en las mediciones publicadas.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas de sesgo ni de tasa de alucinación en la información disponible.
- El modelo está etiquetado para seis idiomas; no se garantiza un rendimiento homogéneo fuera de ellos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia: LICENSE (en el repositorio de Hugging Face)
