# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix es una cuantizacion del modelo microsoft/Phi-4-mini-reasoning realizada por Xylolabs para su ejecucion en las NPU Tensix de Tenstorrent. El modelo base es un transformer denso de Microsoft orientado a razonamiento, y esta version reempaqueta sus pesos en formatos de bloque de coma flotante (block floating point) compatibles con la pila de software tt-metal/ttnn de Tenstorrent.

El objetivo de esta publicacion no es ofrecer un modelo nuevo, sino adaptar un modelo de razonamiento ya existente para que pueda desplegarse en hardware de aceleracion no-GPU, en concreto las tarjetas Tensix de Tenstorrent. La cuantizacion aplica bfloat4_b a las capas MLP y bfloat8_b a la atencion, manteniendo el resto en bf16, lo que reduce el peso empaquetado a unos 3,444 GB frente al modelo original.

Es relevante para desarrolladores que trabajan con hardware de Tenstorrent o que necesitan ejecutar modelos de razonamiento en entornos con restricciones de memoria y de plataforma. La licencia MIT del modelo base se mantiene, lo que facilita su uso comercial. El modelo esta etiquetado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-mini-reasoning) |
| Parametros totales | no disponible (heredados del modelo base; no especificados en la informacion) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto); pesos empaquetados en formato BFP4 |
| Idiomas soportados | ingles (etiqueta `en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (indexado con `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Microsoft disenado para tareas de razonamiento, con el que comparte arquitectura y datos de entrenamiento. Esta publicacion no reentrena ni modifica el comportamiento del modelo: se limita a cuantizar y reempaquetar los pesos para Tensix.

La innovacion tecnica reside en el esquema de cuantizacion por bloques: las capas MLP se almacenan en bfloat4_b y las de atencion en bfloat8_b, mientras el resto de tensores permanece en bf16. El autor reporta una divergencia media de KL respecto a BF16 de 1,162884, medida sobre 16.192 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar matrices en ttnn y verificar la ida y vuelta de los valores cuantizados.

## Capacidades

- Generacion de texto con enfasis en razonamiento paso a paso, heredado del modelo base Phi-4-mini-reasoning.
- Razonamiento matematico y resolucion de problemas de varios pasos (capacidad del modelo base).
- Generacion de codigo (capacidad del modelo base).
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Ejecucion en NPU Tensix mediante ttnn, con conversion de tensores a `bfloat4_b`/`bfloat8_b` y layout TILE.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision/audio): no disponibles; el modelo es solo texto.
- Capacidades multilingues: limitadas al ingles segun la etiqueta del modelo.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar un modelo de razonamiento sobre NPU Tensix en lugar de GPU, aprovechando el empaquetado BFP4 para reducir la huella de memoria a unos 3,444 GB.
- Prototipado en entornos sin GPU: usar la version cuantizada en transformadores con `dtype="bfloat16"` y `device_map="auto"` para pruebas de razonamiento en maquinas con recursos limitados.
- Verificacion de pipelines de cuantizacion: emplear `pack_tensix.py` y `verify_grid.py` para validar la ida y vuelta de pesos entre safetensors y ttnn.
- Evaluacion comparativa de precision: medir la divergencia KL frente a BF16 en tareas de texto en ingles con WikiText-2 para decidir si la perdida de calidad es aceptable.
- Razonamiento asistido en ingles: generar cadenas de razonamiento y respuestas para problemas matematicos o logicos en flujos de trabajo donde el idioma de entrada sea ingles.
- Investigacion en aceleradores: estudiar el impacto de la cuantizacion por bloques (bfloat4_b/bfloat8_b) en la calidad de un modelo de razonamiento sobre una plataforma no-GPU.

## Benchmarks y rendimiento

La model card incluye unicamente la metrica de divergencia KL respecto a BF16, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Formato | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) |
| Tamano empaquetado | 3,444 GB |
| Media de KL a BF16 | 1,162884 |
| Corpus de evaluacion KL | 16.192 posiciones (WikiText-2 test y Wikipedia en coreano) |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 3,444 GB de pesos empaquetados en BFP4; en ejecucion con ttnn los tensores se cargan en DRAM del dispositivo Tensix.
- GPU recomendadas: no aplica para el objetivo principal; el modelo esta pensado para NPU Tensix de Tenstorrent. La model card muestra un ejemplo de carga con `transformers` y `device_map="auto"`, que puede ejecutarse en GPU o CPU.
- Cabe en GPU de consumo: no hay datos especificos; el tamano empaquetado (3,444 GB) es reducido, pero el formato BFP4 esta orientado a Tensix, no a GPU estandar.
- Opciones de despliegue: ttnn/tt-metal (Tensix), tt-forge, y `transformers` con `AutoModelForCausalLM` para carga en bf16.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix | no disponible (base Phi-4-mini-reasoning) | no disponible | BFP4 (safetensors) | MIT | Tensix / transformers |
| microsoft/Phi-4-mini-reasoning (base) | no disponible en la informacion | no disponible | bf16 | MIT | GPU/CPU |
| Otras cuantizaciones del mismo base (GGUF, AWQ, etc.) | no disponible | no disponible | GGUF, etc. | MIT | llama.cpp, vLLM |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: la divergencia media de KL de 1,162884 respecto a BF16 puede degradar la calidad en tareas sensibles al razonamiento fino.
- El modelo esta etiquetado solo para ingles; el coreano aparece solo en el corpus de evaluacion de KL, no como idioma soportado.
- No hay datos publicados de benchmarks de tareas, por lo que no se puede garantizar el rendimiento en MMLU, HumanEval, GSM8K u otras pruebas.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificarlo.
- El objetivo principal es hardware Tensix; ejecutarlo en GPU o CPU mediante `transformers` no aprovecha el formato BFP4 y puede requerir conversion a bf16.
- La licencia MIT del modelo base se mantiene, pero los scripts `pack_tensix.py` y `verify_grid.py` son Apache-2.0; revisar `NOTICE` para los cambios.
- No se especifican sesgos conocidos en la informacion disponible.
- La longitud de contexto del modelo base no se detalla en la model card proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio de codigo (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix/blob/main/LICENSE
