# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP es una exportación cuantizada en formato block-floating-point (BFP) del modelo microsoft/Phi-4-mini-reasoning, publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (NPUs de la familia Blackhole). El modelo base es un transformer de razonamiento de la familia Phi-4-mini, optimizado para tareas de razonamiento matemático y de sentido común, y aquí se distribuye en un formato empaquetado por tiles específico para la pila de software tt-metal/ttnn y el runtime tensix-runner.

La relevancia de esta ficha radica en que no se trata de una cuantización convencional para GPU, sino de una adaptación de precisión mixta orientada a hardware NPU de Tenstorrent: las capas MLP usan bfloat4_b (4 bits en bloque), la atención usa bfloat8_b y el resto de capas permanece en bf16. El repositorio ocupa 4.7 GB y la variante principal (`bfp4-packed/`) tiene un tamaño de 4.689 GB, con una divergencia media de KL de 1.1629 frente al modelo original en 16.192 posiciones de inglés y coreano.

El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc., y se distribuye bajo licencia MIT, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Phi-4-mini-reasoning) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block-floating-point: MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16 (tiles Tensix) |
| Idiomas soportados | Ingles (segun metadatos); la evaluacion KL incluye tambien coreano |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetado por tiles Tensix (`bfp4-packed/`), descomprimible a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Phi-4-mini-reasoning de Microsoft, especializado en razonamiento. Xylolabs no ha reentrenado el modelo: ha aplicado una cuantizacion post-entrenamiento en formato block-floating-point con empaquetado por tiles Tensix, pensada para las unidades de cómputo del NPU de Tenstorrent. La precisión es mixta: las capas MLP se cuantizan a bfloat4_b, las capas de atención a bfloat8_b y el resto de parámetros se mantienen en bf16.

El proceso de cuantización se apoya en la herramienta tensix-bfp-gptq (repositorio de XylolabsInc), que permite tanto empaquetar como desempaquetar los pesos a bf16 para su uso con Transformers. La evaluación de fidelidad reportada es una divergencia media de KL de 1.1629 medida sobre 16.192 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano). No se dispone de información sobre datos de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en esta ficha.

## Capacidades

- Generacion de texto en ingles con enfasis en razonamiento (el modelo base Phi-4-mini-reasoning esta disenado para tareas de razonamiento matematico y logico).
- Razonamiento multi-paso, incluyendo cadenas de pensamiento (el modelo base emplea etiquetas think para el modo de razonamiento).
- Generacion de codigo y resolucion de problemas matematicos (capacidades heredadas del modelo base).
- Inferencia de precision mixta optimizada para NPUs Tenstorrent Tensix (Blackhole) mediante el runtime tensix-runner.
- Ejecucion en configuraciones multi-chip con paralelismo tensorial (TP2 y TP4) sobre Blackhole.
- Desempaquetado a bf16 para ejecucion con Transformers en GPU/CPU convencionales.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion proporcionada.

## Casos de uso

- Inferencia de razonamiento en NPUs Tenstorrent: el modelo esta empaquetado para ejecutarse directamente sobre chips Blackhole p300c con tensix-runner, lo que permite desplegar un modelo de razonamiento en hardware no-GPU con un consumo medido de 77,2 W en configuracion de un chip.
- Evaluacion de hardware NPU en laboratorio: util para investigadores que quieran medir throughput y eficiencia energetica de Tenstorrent frente a GPU, con datos de referencia publicados (5.876 tok/s en pp512 y 117,64 tok/s en tg128 con un chip).
- Despliegue en entornos con restricciones energeticas: la variante de un chip consume 0,653 J/token, lo que la hace adecuada para inferencia de bajo consumo en edge o en racks con presupuesto termico limitado.
- Prototipado de modelos cuantizados en BFP: el repositorio sirve como referencia para estudiar el impacto de la cuantizacion bfloat4_b/bfloat8_b en la calidad de un modelo de razonamiento, con metricas KL publicadas.
- Ejecucion multi-chip escalable: las configuraciones TP2 y TP4 permiten distribuir el modelo entre varios chips Blackhole para mayor throughput (135,20 tok/s en tg128 con 4 chips), util en servicios de inferencia con demanda concurrente.
- Conversión y reutilizacion en pipelines Transformers: mediante `python -m tensix_bfp.packed unpack` se puede recuperar el modelo en bf16 y usarlo en flujos estandar de Hugging Face para tareas de generacion de texto y razonamiento en ingles.

## Benchmarks y rendimiento

Rendimiento medido en chips Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion simple, kernels trazados, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.876 | 117,64 | 77,2 | 0,653 |
| `bfp4-packed/` | 2 | 2.732 | 123,62 | 130,7 | 0,736 |
| `bfp4-packed/` | 4 | 5.149 | 135,20 | 209,9 | 1,242 |

Calidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| Divergencia media KL (16.192 posiciones, WikiText-2 + Wikipedia coreano) | 1,1629 |
| Paridad greedy 1 chip | 32/32 |
| Paridad eager vs traced (2c/4c) | 32/32 |
| PCC minimo por capa (2c/4c) | 0,999986 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU Tenstorrent Tensix: el formato `bfp4-packed/` requiere chips Blackhole (probado en p300c, TT-QuietBox 2) y el runtime tensix-runner en version `e4361257` o posterior.
- Configuraciones soportadas: 1 chip, 2 chips (TP2) y 4 chips (TP4), con benchmarks publicados para cada una.
- VRAM en GPU: no disponible como requisito directo, ya que el modelo esta orientado a NPU; el repositorio ocupa 4,7 GB y la carpeta empaquetada 4,689 GB.
- Despliegue en GPU/CPU convencional: posible tras desempaquetar a bf16 con tensix-bfp-gptq y cargar con Transformers, aunque no se documentan requisitos de VRAM para ese caso.
- Opciones de despliegue: tensix-runner (recomendado para Tensix), Transformers (tras desempaquetar), y la pila tt-metal/ttnn/tt-forge para integracion en el stack de Tenstorrent.
- Latencia y throughput: 117,64 tok/s (tg128) en 1 chip, 123,62 tok/s en 2 chips y 135,20 tok/s en 4 chips; prefill pp512 de 5.876 tok/s en 1 chip.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP | No disponible | No disponible | safetensors BFP empaquetado para Tensix | MIT | Hugging Face (Xylolabs) |
| microsoft/Phi-4-mini-reasoning (base) | No disponible | No disponible | safetensors bf16 para GPU/CPU | MIT | Hugging Face (Microsoft) |
| Otras cuantizaciones de Phi-4-mini-reasoning (GGUF, AWQ, GPTQ) | No disponible | No disponible | GGUF/GPTQ/AWQ para GPU/CPU | MIT | Hugging Face (comunidad) |

La diferencia principal frente al modelo base y a cuantizaciones convencionales es el destino de ejecucion: esta version esta optimizada para NPUs Tenstorrent Tensix con precision mixta BFP y empaquetado por tiles, mientras que el modelo base y las cuantizaciones GGUF/GPTQ/AWQ estan orientadas a GPU y CPU. No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta etiquetado solo para ingles; aunque la evaluacion KL incluye coreano, no se garantiza un soporte multilingue robusto.
- La cuantizacion a bfloat4_b en MLP introduce una divergencia media de KL de 1,1629 frente al modelo original, lo que puede degradar la calidad en tareas de razonamiento sensibles.
- Requiere hardware Tenstorrent Tensix (Blackhole) y el runtime tensix-runner para ejecutarse en su formato nativo; no es directamente ejecutable en GPU sin desempaquetar a bf16.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; no hay garantia de soporte oficial.
- No se documentan datos sobre sesgos, riesgo de alucinacion ni limitaciones de contexto del modelo base en esta ficha.
- La licencia MIT permite uso comercial, pero se debe citar microsoft/Phi-4-mini-reasoning y respetar las condiciones del modelo base.
- Los benchmarks publicados son especificos de Blackhole p300c con batch 1 y decodificacion simple; el rendimiento en otros escenarios (batch mayor, cargas concurrentes) no esta documentado.
- No se dispone de informacion sobre tool calling, agentes o modo de vision en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
