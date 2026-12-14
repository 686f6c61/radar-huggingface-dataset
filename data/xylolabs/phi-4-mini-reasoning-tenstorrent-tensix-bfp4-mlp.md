# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion del modelo microsoft/Phi-4-mini-reasoning realizada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores Tensix de Tenstorrent. No es un modelo nuevo ni un fine-tuning: es el mismo checkpoint de Microsoft con los pesos del bloque MLP convertidos a formato block floating point de 4 bits (bfloat4_b), las capas de atencion en bfloat8_b y el resto de tensores en bf16, almacenados como tiles nativos de Tensix (TT-NN).

El modelo base, Phi-4-mini-reasoning, es un transformer denso de la familia Phi-4 de Microsoft, disenado para tareas de razonamiento con cadenas de pensamiento. Esta version cuantizada reduce el peso del repositorio a 4,689 GB empaquetados y esta pensada para ejecutarse con el runtime tensix-runner sobre hardware Tenstorrent (Grayskull, Wormhole o Blackhole), no sobre GPU convencional.

La relevancia de esta ficha es practica: documenta una ruta de despliegue alternativa a CUDA para un modelo de razonamiento compacto, con una licencia MIT heredada del modelo base y una penalizacion de calidad medida en terminos de divergencia KL respecto a BF16. Es un artefacto de infraestructura mas que un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Phi-4-mini-reasoning de Microsoft); pesos almacenados como tiles Tensix |
| Parametros totales | no disponible (el conteo del repo no esta verificado) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLP en bfloat4_b (block floating point 4 bits); atencion en bfloat8_b; resto en bf16 |
| Idiomas soportados | en (segun metadatos); el calculo de KL incluye texto en ingles y coreano |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`tensix_pack.json`, `quant4.json`); no es un checkpoint Transformers directo |
| Tamano del repositorio | 4,689 GB (carpeta `bfp4-packed/`) |
| Divergencia KL media vs BF16 | 1,162884 (sobre 16.192 posiciones de WikiText-2 test y Wikipedia en coreano) |
| Runtime requerido | tensix-runner e4361257 o posterior |
| Hardware objetivo | NPU Tensix de Tenstorrent (tt-metal, ttnn, tt-forge) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Microsoft entrenado con un pipeline de datos sinteticos y curados orientado a razonamiento, con fases de post-entrenamiento para producir cadenas de pensamiento. Xylolabs no ha reentrenado ni ajustado el modelo: ha aplicado cuantizacion post-entrenamiento con su herramienta tensix-bfp-gptq, que convierte los pesos a block floating point y los reempaqueta en el layout de tiles que espera TT-NN.

La innovacion tecnica de esta version no esta en el modelo sino en el formato: bfloat4_b es un block floating point con exponente compartido por bloque, lo que permite comprimir el MLP a 4 bits manteniendo la atencion en 8 bits para preservar la calidad donde mas impacta. El resultado se almacena como bytes de tile Tensix, lo que elimina el coste de conversion en tiempo de carga a costa de atar el artefacto a un runtime concreto. La carpeta empaquetada es identica a la rejilla sin empaquetar salvo por el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredadas del modelo base Phi-4-mini-reasoning, que emplea cadenas de pensamiento con etiquetas think.
- Razonamiento matematico y resolucion de problemas de varios pasos.
- Generacion y explicacion de codigo, en linea con el perfil del modelo base.
- Capacidades multilingues limitadas en la practica: los metadatos declaran solo ingles, aunque la evaluacion KL incluye coreano.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes, vision ni audio en la informacion disponible.
- Inferencia sobre NPU Tensix mediante tensix-runner; no esta pensado para ejecucion directa con Transformers salvo que se desempaquete a bf16.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: equipos que ya operan aceleradores Grayskull, Wormhole o Blackhole pueden servir este modelo con tensix-runner sin depender de GPU NVIDIA, aprovechando el formato de tile nativo.
- Razonamiento en el borde con hardware no-CUDA: al ser un modelo mini de razonamiento, encaja en entornos donde se quiere capacidad de cadena de pensamiento sin una GPU dedicada.
- Evaluacion comparativa de cuantizacion: la metrica KL frente a BF16 permite medir el coste de bajar el MLP a 4 bits en un pipeline de investigacion sobre block floating point.
- Prototipado de asistentes tecnicos en ingles: generacion de explicaciones paso a paso y resolucion de problemas matematicos en herramientas internas.
- Investigacion en eficiencia de inferencia: util como referencia reproducible para estudiar el equilibrio entre precision por capa (4 bits en MLP, 8 en atencion) y calidad de salida.
- Base para experimentos de desempaquetado: la ruta `tensix_bfp.packed unpack` permite recuperar un checkpoint bf16 y reutilizarlo en Transformers para tareas de analisis o evaluacion offline.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL media frente a BF16 y remite a BENCHMARKS.md para el resto. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Valor |
|---|---|
| KL media vs BF16 (BFP4 MLP) | 1,162884 |
| Corpus de evaluacion KL | 16.192 posiciones (WikiText-2 test + Wikipedia en coreano) |
| Tamano empaquetado | 4,689 GB |

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent (tt-metal, ttnn, tt-forge). No esta pensado para GPU NVIDIA ni AMD.
- VRAM: no aplica en el sentido convencional; el modelo se carga en memoria del acelerador Tensix. El tamano empaquetado es de 4,689 GB.
- GPU consumer: no es la via de despliegue soportada. Para ejecucion en GPU habria que desempaquetar a bf16 con tensix-bfp-gptq y usar el checkpoint resultante con Transformers, lo que incrementa notablemente el peso en memoria.
- Despliegue: tensix-runner e4361257 o posterior para el formato empaquetado; Transformers solo tras desempaquetar a bf16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia |
|---|---|---|---|---|
| Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP (este) | no disponible | no disponible | Tiles Tensix, NPU Tenstorrent | MIT |
| microsoft/Phi-4-mini-reasoning (base) | no disponible | no disponible | safetensors, GPU/CPU | MIT |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | no disponible | no disponible | GGUF / cuantizacion GPU | MIT |

La comparativa relevante es frente al modelo base sin cuantizar: esta version reduce el peso a 4,689 GB y lo ata a hardware Tenstorrent, a cambio de una KL media de 1,162884 frente a BF16. No se dispone de datos para comparar con cuantizaciones GGUF o AWQ del mismo checkpoint.

## Limitaciones y advertencias

- Artefacto atado al hardware: los pesos estan en formato de tile Tensix y requieren tensix-runner e4361257 o posterior; no cargan directamente en Transformers sin desempaquetar.
- Perdida de calidad medible: la KL media de 1,162884 frente a BF16 indica divergencia no trivial en la distribucion de salida, especialmente por el MLP a 4 bits.
- Idioma: los metadatos declaran solo ingles; el rendimiento en castellano no esta documentado ni evaluado.
- Riesgo de alucinacion: inherente al modelo base de razonamiento; la cuantizacion puede amplificarlo en tareas de varios pasos.
- Trazabilidad de parametros: el conteo de parametros del repositorio no esta verificado y no debe inferirse del tamano de los pesos.
- Licencia: MIT heredada del modelo base, con cambios documentados en NOTICE; permite uso comercial, pero conviene revisar el NOTICE por si impone condiciones adicionales.
- Mantenimiento: la model card registra cambios frecuentes de estructura (renombrado, eliminacion de la carpeta sin empaquetar), lo que puede romper scripts de descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: BENCHMARKS.md en el repositorio del modelo
