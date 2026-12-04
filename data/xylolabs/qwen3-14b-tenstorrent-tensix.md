# Xylolabs/Qwen3-14B-Tenstorrent-Tensix

## Resumen

Qwen3-14B-Tenstorrent-Tensix es una cuantizacion del modelo Qwen3-14B de Alibaba Qwen, adaptada por Xylolabs para ejecutarse en aceleradores NPU Tensix de Tenstorrent (familia Blackhole) mediante el stack tt-metal/ttnn. El modelo base es un transformer denso de 14.000 millones de parametros con capacidad de razonamiento hibrido (modo thinking y modo directo), entrenado por Qwen Team y publicado bajo licencia Apache 2.0. Esta version no modifica la arquitectura ni el entrenamiento: solo cambia el formato numerico de los pesos para que encajen en la ruta de computo de los NPU Tensix.

La innovacion principal es el uso de block floating point de 4 bits (bfloat4_b) en las proyecciones de atencion y MLP, mientras el resto de tensores permanece en bf16. El resultado empaquetado ocupa 10,544 GB frente a los 29,54 GB del BF16 original, con una divergencia media de KL de 0,0327 respecto a BF16 y un top-1 del 92,40 % sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 y Wikipedia coreana). Es relevante para quien quiera desplegar Qwen3-14B en hardware Tenstorrent con un consumo de memoria cercano a un tercio del original.

El repositorio incluye utilidades de empaquetado (`pack_tensix.py`, `verify_grid.py`) y un fichero `quant4.json` que describe el formato de cada proyeccion. El runner oficial (`tensix-runner`) solo soporta Blackhole en esta release, lo que limita el hardware objetivo. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos cuantizados a block floating point |
| Parametros totales | 14.000 millones (heredados de Qwen3-14B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-14B) |
| Tipos de cuantizacion | bfloat4_b (BFP4) en atencion y MLP; bf16 en el resto |
| Idiomas soportados | no disponible (evaluado en ingles y coreano para la metrica de cuantizacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para Tensix con ttnn) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-14B: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU en el MLP, tal como describe el informe tecnico de Qwen3 (arXiv:2505.09388). El modelo base fue entrenado por Qwen Team con un corpus multilingue a gran escala e incluye fases de post-entrenamiento con refuerzo y preferencias, lo que le confiere modos de razonamiento explicito e implicito. Esta ficha no cubre los detalles de ese entrenamiento porque la model card del export no los reproduce.

La contribucion de Xylolabs es puramente de cuantizacion: aplica GPTQ con formatos block floating point (bfloat4_b y bfloat8_b) sobre las proyecciones de atencion y MLP, dejando el resto en bf16. Cada matriz se empaqueta en tiles TILE_LAYOUT de ttnn y se verifica con un round-trip a torch para garantizar que los valores empaquetados coinciden con los originales. El fichero `quant4.json` documenta el formato asignado a cada proyeccion, y los scripts `pack_tensix.py` y `verify_grid.py` (de tensix-bfp-gptq v0.4.1) permiten reproducir el empaquetado y validar la rejilla de cuantizacion. No hay entrenamiento adicional ni ajuste fino: solo conversion numerica y verificacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat compatible con `apply_chat_template`.
- Razonamiento hibrido: el modelo base Qwen3 soporta modo thinking y modo directo mediante etiquetas think en la plantilla.
- Generacion de codigo y matematicas, heredadas de las capacidades de Qwen3-14B.
- Soporte multilingue amplio (el modelo base cubre decenas de idiomas; la evaluacion de cuantizacion se hizo en ingles y coreano).
- Tool calling y function calling, segun las capacidades del modelo base.
- Razonamiento multi-paso y uso en agentes, limitado por la ventana de contexto del modelo base.
- No incluye vision ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Despliegue en hardware Tenstorrent Blackhole: el export esta pensado para ejecutarse en NPU Tensix mediante `tensix-runner`, reduciendo el coste energetico frente a GPU en inferencia de texto.
- Servicio de chat en produccion con presupuesto de memoria ajustado: los 10,544 GB empaquetados permiten alojar el modelo en un solo acelerador Blackhole sin recurrir a bf16 completo.
- Generacion de codigo asistida en entornos con aceleradores Tenstorrent: el modelo base mantiene capacidad de codigo y la cuantizacion preserva un top-1 del 92,40 % en la evaluacion realizada.
- Razonamiento y respuesta a preguntas en ingles y coreano: la metrica de calidad se midio sobre WikiText-2 y Wikipedia coreana, por lo que esos idiomas estan validados en la cuantizacion.
- Prototipado de pipelines de agentes con tool calling: se puede integrar en flujos multi-paso usando la plantilla de chat de Qwen3.
- Investigacion en cuantizacion BFP4: el repositorio incluye scripts de empaquetado y verificacion que permiten reproducir y auditar el proceso sobre otras proyecciones.
- Evaluacion comparativa de precision numerica: util para medir el impacto de bfloat4_b frente a bf16 en tareas de generacion con el mismo modelo base.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | bfp4 | BF16 (Qwen3-14B) |
|---|---|---|
| Tamano empaquetado (GB) | 10,544 | 29,54 |
| KL medio a BF16 | 0,0327 | 0 |
| Top-1 (%) | 92,40 | 100 |
| Cobertura de evaluacion | 16.240 posiciones (WikiText-2 test + Wikipedia coreana, plantilla plana y chat) | - |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Acelerador: NPU Tenstorrent Blackhole (unico soportado por `tensix-runner` en esta release).
- Memoria: 10,544 GB de pesos empaquetados en bfp4; el resto de tensores en bf16 anade overhead, por lo que se recomienda un dispositivo con DRAM suficiente para el modelo completo mas activaciones.
- GPU consumer: no aplica; el export esta pensado para Tensix, no para CUDA. La carga en `transformers` con `device_map="auto"` funciona como referencia, pero no es la ruta de inferencia optimizada.
- Despliegue: `tensix-runner` (Blackhole), ttnn/tt-metal para empaquetado, y `transformers` para validacion en CPU/GPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-14B-Tenstorrent-Tensix | 14B | no disponible | BFP4 + bf16 | Apache 2.0 | Tenstorrent Blackhole |
| Qwen/Qwen3-14B | 14B | no disponible | bf16 | Apache 2.0 | GPU/CPU |
| Otras cuantizaciones de Qwen3-14B (GPTQ/AWQ/GGUF) | 14B | no disponible | 4-8 bits | Apache 2.0 | GPU/CPU |

La comparativa con alternativas de cuantizacion para GPU no es directa porque el formato BFP4 esta disenado para la ruta Tensix; en GPU el equivalente habitual seria GPTQ o AWQ de 4 bits. No se dispone de datos de rendimiento de tareas para comparar de forma cuantitativa.

## Limitaciones y advertencias

- Solo se ha validado en hardware Tenstorrent Blackhole; no hay soporte para otras generaciones de Tensix en esta release.
- La evaluacion de calidad cubre solo ingles y coreano; el comportamiento en otros idiomas no esta medido.
- La cuantizacion BFP4 introduce una divergencia media de KL de 0,0327 y un top-1 del 92,40 %, por lo que hay perdida de precision respecto a BF16 en tareas sensibles.
- No se publican benchmarks de tareas (razonamiento, codigo, matematicas), lo que impide estimar el impacto real de la cuantizacion en uso productivo.
- Riesgo de alucinacion inherente al modelo base Qwen3-14B; la cuantizacion puede amplificarlo en casos limite.
- Sesgos heredados del corpus de entrenamiento de Qwen3-14B, no evaluados en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero cada carpeta incluye su propio LICENSE y NOTICE; conviene revisarlos antes de redistribuir.
- El repositorio pesa 29,5 GB porque incluye tanto los pesos empaquetados como material auxiliar; la descarga selectiva con `--include "bfp4/*"` reduce el volumen.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-14B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Qwen3: https://arxiv.org/abs/2505.09388
