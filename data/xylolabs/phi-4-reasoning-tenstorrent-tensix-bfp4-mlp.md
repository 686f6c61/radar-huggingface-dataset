# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion del modelo microsoft/Phi-4-reasoning preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole y anteriores). No se trata de un modelo nuevo, sino de una distribucion de pesos optimizada para el stack tt-metal/ttnn/tt-forge, con cuantizacion de punto flotante en bloques (block floating point, BFP) aplicada de forma selectiva: las capas MLP en bfloat4_b, las capas de atencion en bfloat8_b y el resto de tensores en bf16.

El interes practico esta en que permite desplegar un modelo de razonamiento de la familia Phi-4 en hardware NPU de Tenstorrent sin reentrenamiento, con una divergencia medida frente al checkpoint BF16 original de 0,015808 de KL medio sobre 14.528 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). Los pesos se almacenan como tiles Tensix empaquetados, no como safetensors convencionales, y requieren el runner especifico del autor para cargarse.

La relevancia actual es doble: por un lado, amplia el ecosistema de inferencia no-GPU para modelos de razonamiento; por otro, introduce un formato de cuantizacion propio (BFP4 con tiles Tensix) que conviene conocer si se trabaja con hardware Tenstorrent. El modelo base Phi-4-reasoning esta orientado a tareas de razonamiento multi-paso, matematicas y codigo, y esta cuantizacion hereda esas capacidades con la perdida de precision indicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de microsoft/Phi-4-reasoning); pesos cuantizados para Tensix |
| Parametros totales | no disponible (el recuento del Hub no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 selectivo: MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16; almacenado como tiles Tensix (tensix_pack.json, quant4.json) |
| Idiomas soportados | en (ingles; la evaluacion KL incluye tambien coreano) |
| Licencia | MIT |
| Formato de pesos | Tiles Tensix empaquetados (bfp4-packed/), no safetensors estandar; convertible a bf16 para Transformers |
| Tamano del repositorio | 11,0 GB |
| Divergencia vs BF16 | KL medio 0,015808 sobre 14.528 posiciones (WikiText-2 test + Wikipedia coreano) |
| Requisito de runtime | tensix-runner e4361257 o posterior |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base microsoft/Phi-4-reasoning, un transformer decoder-only afinado para razonamiento. Esta publicacion no entrena ni afina el modelo: aplica un proceso de cuantizacion post-entrenamiento (GPTQ con block floating point, segun el repositorio tensix-bfp-gptq) y reempaqueta los pesos en el formato de tiles que consume el stack TT-NN de Tenstorrent.

La innovacion tecnica esta en el esquema de cuantizacion mixta por modulo: las matrices de las capas MLP se comprimen a bfloat4_b (4 bits con exponente compartido por bloque), las proyecciones de atencion se mantienen en bfloat8_b y el resto de parametros permanecen en bf16. El resultado se almacena como bytes de tile Tensix, lo que permite carga directa en NPU; alternativamente, el paquete tensix_bfp.packed del repositorio tensix-bfp-gptq permite desempaquetar a un checkpoint bf16 cargable con Transformers. No se dispone de datos sobre el dataset de calibracion, el numero de tokens de entrenamiento del modelo base ni el proceso de RLHF/DPO empleado en Phi-4-reasoning dentro de la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados de Phi-4-reasoning.
- Resolucion de problemas matematicos y tareas de codigo, propias del modelo base.
- Inferencia sobre aceleradores Tenstorrent Tensix mediante tensix-runner.
- Conversion a bf16 para su uso con Transformers (desempaquetado con tensix_bfp.packed).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para esta cuantizacion.
- Capacidades de agente y multi-step reasoning: no verificadas en esta publicacion.
- Capacidades multilingues: el modelo declara solo ingles; la evaluacion KL incluye coreano, pero no se garantiza calidad de generacion en ese idioma.
- Modo thinking: el modelo base lo incorpora; esta cuantizacion no documenta cambios al respecto (etiquetas think del modelo original).

## Casos de uso

- Despliegue en NPU Tenstorrent: ejecutar Phi-4-reasoning sobre TT-QuietBox 2 u otros sistemas Tensix usando tensix-runner, evitando dependencia de GPUs NVIDIA.
- Razonamiento en el borde con hardware especializado: tareas de resolucion de problemas y matematicas en entornos donde se prefiere un acelerador de bajo consumo frente a una GPU.
- Evaluacion de cuantizacion BFP4: medir el impacto de bfloat4_b en MLP frente a bf16 usando la metrica KL publicada como referencia para experimentos propios.
- Prototipado de pipelines de razonamiento: generar cadenas de razonamiento en ingles para tareas de analisis, con la advertencia de que la calidad depende del modelo base y de la perdida de cuantizacion.
- Investigacion en formatos de tiles: estudiar el empaquetado tensix_pack.json y quant4.json para desarrollar herramientas de conversion o inspeccion de pesos.
- Generacion de codigo asistida: usar el modelo desempaquetado a bf16 con Transformers en pipelines de desarrollo, aceptando el coste de memoria de un checkpoint bf16.
- Benchmarking de hardware: comparar latencia y throughput entre Tensix y GPU para un mismo modelo de razonamiento, usando la divergencia KL como control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato cuantitativo publicado es la divergencia de cuantizacion:

| Metrica | Valor |
|---|---|
| KL medio vs BF16 | 0,015808 |
| Posiciones evaluadas | 14.528 |
| Corpus de evaluacion | WikiText-2 test (ingles) + Wikipedia coreano |
| Resultado en Blackhole (TT-QuietBox 2) | Sin resultado principal publicado aun |

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (arquitectura Blackhole, p. ej. TT-QuietBox 2); el autor indica que aun no hay resultado principal en Blackhole.
- VRAM: no aplica en el sentido de GPU; el paquete ocupa 11,0 GB en disco y se carga en memoria del acelerador Tensix.
- GPU: no es el destino de esta cuantizacion; para uso en GPU seria necesario desempaquetar a bf16, con el coste de memoria correspondiente al modelo base (no disponible en la informacion proporcionada).
- Consumer GPU: no documentado para este paquete; el formato de tiles no es compatible con llama.cpp, Ollama ni vLLM de forma directa.
- Despliegue: tensix-runner e4361257 o posterior; desempaquetado a bf16 mediante python -m tensix_bfp.packed unpack para usar con Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP | no disponible | no disponible | BFP4/BFP8 mixta | MIT | Tensix |
| microsoft/Phi-4-reasoning (base) | no disponible | no disponible | bf16 | MIT | GPU/CPU |
| Otras cuantizaciones GGUF/AWQ de Phi-4-reasoning | no disponible | no disponible | 4-8 bits | MIT | GPU/CPU |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles declarado; la evaluacion KL en coreano no implica calidad de generacion en ese idioma.
- Divergencia de cuantizacion medible (KL 0,015808): puede degradar tareas sensibles a precision, como matematicas de varios pasos.
- Formato propietario de tiles Tensix: no es un checkpoint safetensors estandar y requiere herramientas especificas para cargarse o convertirse.
- Dependencia de una version concreta del runner (e4361257 o posterior); versiones anteriores pueden fallar.
- Sin resultados de benchmark de tareas publicados; no se puede comparar su calidad con el modelo base en MMLU, HumanEval u otras pruebas.
- Sin resultado principal en Blackhole publicado; el soporte en esa arquitectura debe validarse.
- El modelo base puede alucinar y presentar sesgos; la cuantizacion no corrige esos comportamientos.
- Licencia MIT permite uso comercial, pero conviene revisar el NOTICE del autor y la licencia del modelo base.
- El recuento de parametros del Hub no esta verificado; no debe usarse para estimar memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
