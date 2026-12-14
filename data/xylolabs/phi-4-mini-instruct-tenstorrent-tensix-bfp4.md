# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo microsoft/Phi-4-mini-instruct realizada por Xylolabs, optimizada especificamente para su ejecucion sobre aceleradores NPU de Tenstorrent (arquitectura Tensix). No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint cuantizado en formato block floating point (BFP) que empaqueta los pesos como tiles nativos de Tensix, permitiendo cargar y ejecutar el modelo directamente sobre hardware Tenstorrent mediante la herramienta tensix-runner.

El modelo base Phi-4-mini-instruct es un transformer denso de Microsoft orientado a instrucciones, con capacidades de razonamiento, codigo y matematicas, y una ventana de contexto notable para su tamano. Esta version cuantizada aplica bfloat4_b (BFP4) a las capas MLP y bfloat8_b (BFP8) a las capas de atencion, manteniendo el resto en bf16. El resultado es un repositorio de 4,7 GB que preserva una divergencia KL media de 0,0503 frente al modelo BF16 de referencia sobre 16.312 posiciones en un conjunto de referencia ingles/coreano.

Su relevancia radica en que demuestra una via practica para desplegar modelos de lenguaje de tamano medio en hardware de inferencia especializado no-GPU (NPUs Tensix de Tenstorrent), con un formato de pesos propietario empaquetado en tiles. Es una pieza de infraestructura mas que un modelo de proposito general: su valor esta en el pipeline de cuantizacion y en el runtime asociado, no en capacidades nuevas respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Phi-4-mini-instruct) |
| Parametros totales | no disponible (el recuento del repo no esta verificado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en MLP, BFP8 (bfloat8_b) en atencion, resto bf16; block floating point empaquetado en tiles Tensix |
| Idiomas soportados | en (segun metadatos); el conjunto de evaluacion KL incluye ingles y coreano |
| Licencia | MIT (pesos del modelo); adaptador bajo Apache 2.0 |
| Formato de pesos | safetensors / tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); no es GGUF ni safetensors estandar de Transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base microsoft/Phi-4-mini-instruct, un transformer denso con atencion por grupos (GQA) y entrenamiento por instrucciones. Esta ficha no dispone de los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, fases de RLHF/DPO) dentro de la informacion proporcionada, por lo que se remite al autor del modelo base.

La innovacion de esta version reside en el proceso de cuantizacion post-entrenamiento: se aplica block floating point con formato bfloat4_b a las matrices de las capas MLP y bfloat8_b a las de atencion, dejando el resto de tensores en bf16. Los pesos resultantes se almacenan como bytes de tile Tensix (formato nativo de la NPU), lo que elimina la necesidad de reformateo en tiempo de carga. La calidad de la cuantizacion se mide mediante divergencia KL frente al checkpoint BF16, con un valor medio de 0,0503 sobre 16.312 posiciones. El proceso de empaquetado y desmpaquetado lo proporciona la herramienta tensix-bfp-gptq, y la ejecucion requiere tensix-runner en version e4361257 o posterior. La conversion a un checkpoint bf16 compatible con Transformers es posible mediante `tensix_bfp.packed unpack`.

## Capacidades

- Generacion de texto e instrucciones en ingles, heredadas del modelo base Phi-4-mini-instruct.
- Razonamiento, matematicas y generacion de codigo (capacidades del modelo base, no reentrenadas).
- Ejecucion sobre NPUs Tenstorrent Tensix mediante el runtime tensix-runner.
- Desempaquetado a bf16 para su uso con Transformers (version 5.23.0 indicada en la model card).
- Capacidades multilingues limitadas: los metadatos declaran solo ingles; el conjunto de evaluacion KL incluye coreano, pero no se garantiza soporte funcional en otros idiomas.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada para esta version cuantizada.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar el modelo sobre NPUs Tensix (por ejemplo, en placas con arquitectura Wormhole o Blackhole) usando tensix-runner, aprovechando el formato de tiles nativo para evitar conversion en tiempo de carga.
- Evaluacion de pipelines de cuantizacion BFP: usar este checkpoint como referencia para medir el impacto de bfloat4_b y bfloat8_b en calidad (via KL) frente a bf16 en tareas de generacion.
- Prototipado en entornos sin GPU: ejecutar un modelo de instrucciones de tamano medio en infraestructura basada en NPU cuando no se dispone de aceleradores NVIDIA o AMD.
- Generacion de texto asistida en ingles: tareas de resumen, redaccion y respuesta a preguntas en ingles sobre el modelo base, con la fidelidad limitada por la cuantizacion.
- Investigacion en formatos block floating point: analisis de la degradacion de calidad por capa comparando la salida cuantizada con el checkpoint bf16 desmpaquetado.
- Desmpaquetado a Transformers para benchmarking: convertir el modelo a bf16 y ejecutarlo en frameworks estandar para comparar latencia y calidad entre NPU y GPU.
- Educacion y demostraciones de hardware especializado: mostrar el flujo completo de cuantizacion, empaquetado en tiles y ejecucion en una NPU Tenstorrent.

## Benchmarks y rendimiento

La model card reporta unicamente la divergencia KL frente al modelo BF16 de referencia. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Divergencia KL media vs BF16 | 0,0502733368136 |
| Posiciones evaluadas | 16.312 |
| Conjunto de referencia | 16 secuencias en ingles/coreano |
| Tamano empaquetado | 4,689 GB |
| Resultado en Blackhole (TT-QuietBox 2) | no disponible (sin resultado principal publicado) |

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix (por ejemplo, TT-QuietBox 2 con Blackhole, Wormhole). No esta pensado para ejecucion directa en GPU.
- VRAM: no disponible; el modelo se ejecuta en memoria de la NPU, no en VRAM de GPU.
- GPU recomendadas: no aplica para este formato; para ejecutar el modelo base en GPU se requiere el checkpoint original o el desmpaquetado bf16.
- Consumer GPU: no aplica al formato empaquetado; el checkpoint bf16 desmpaquetado (4,7 GB de repo) podria caber en GPUs de consumo con suficiente memoria, pero no se proporcionan cifras de VRAM.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) para el formato empaquetado; Transformers 5.23.0 tras desmpaquetar a bf16. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4 (este) | no disponible | no disponible | Tiles Tensix BFP4/BFP8 | MIT | NPU Tenstorrent |
| microsoft/Phi-4-mini-instruct | no disponible en esta ficha | no disponible en esta ficha | safetensors bf16 | MIT | GPU/CPU |
| Otras cuantizaciones de Phi-4-mini (GGUF, AWQ, GPTQ) | no disponible | no disponible | GGUF / cuantizacion GPU | segun autor | GPU/CPU |

La comparativa detallada con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el punto diferencial de este checkpoint es el formato de tiles Tensix y el runtime asociado, no el rendimiento en tareas.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: la divergencia KL media de 0,0503 frente a bf16 implica perdida de fidelidad en la generacion, especialmente en tareas sensibles al detalle.
- El formato de pesos es propietario (tiles Tensix empaquetados) y no es directamente cargable por Transformers, vLLM ni llama.cpp; requiere tensix-runner o desmpaquetado previo.
- Dependencia de una version concreta del runtime: tensix-runner e4361257 o posterior, y Transformers 5.23.0 para el flujo de desmpaquetado.
- Idiomas: los metadatos declaran solo ingles; el conjunto de evaluacion incluye coreano, pero no se garantiza calidad multilingue.
- Sin resultados de benchmarks de tareas publicados; no se puede afirmar el rendimiento en MMLU, HumanEval o GSM8K para esta version cuantizada.
- Sin resultado principal en Blackhole (TT-QuietBox 2) publicado en la model card.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Licencia MIT en los pesos y Apache 2.0 en el adaptador; el uso comercial esta permitido, pero conviene revisar el fichero NOTICE para los cambios documentados.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano del modelo a partir del tamano del repo ni usarse para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
