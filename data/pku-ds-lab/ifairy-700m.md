# PKU-DS-LAB/iFairy-700M

## Resumen

Fairy±i (iFairy) es un modelo de lenguaje presentado por PKU-DS-LAB como el primer LLM de 2 bits con pesos de valor complejo, restringidos al conjunto {±1, ±i}. Frente a los esquemas de cuantizacion ternaria habituales (como BitNet b1.58), el trabajo propone una arquitectura de valor complejo que eleva el techo de precision del modelo completo en lugar de limitarse a minimizar el error de cuantizacion. El repositorio aloja la variante de 700M, aunque los pesos en safetensors suman 1.555.983.360 parametros, lo que sugiere que el checkpoint incluye componentes adicionales o la variante de mayor tamano.

La relevancia del modelo reside en su enfoque de compresion extrema: con pesos de 2 bits, aspira a acercarse al rendimiento de modelos en precision completa (BF16) manteniendo un coste de memoria y computo muy reducido. La model card reporta resultados de perplejidad y de evaluacion zero-shot que superan a BitNet b1.58 reproducido y, en algunos casos, al propio modelo BF16 de referencia.

La informacion disponible es limitada: no se detallan idiomas soportados, pipeline, ni el proceso completo de entrenamiento. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors junto con codigo personalizado (tag custom_code) para la arquitectura complexnet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ComplexNet (transformer de valor complejo, segun tag custom_code) |
| Parametros totales | 1.555.983.360 (safetensors) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (evaluacion con secuencia de 2048 tokens) |
| Tipos de cuantizacion | Pesos de 2 bits en {±1, ±i}; variante full-precision complex iFairy° |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

iFairy emplea una arquitectura de valor complejo (complexnet) en la que todos los pesos estan restringidos a {±1, ±i}, es decir, 2 bits por peso. El planteamiento central es que, en lugar de solo reducir el error de cuantizacion sobre un modelo de precision completa, se eleva el techo de precision del modelo completo mediante representaciones complejas, de modo que la cuantizacion a 2 bits parte de una base mas capaz. La model card compara esta estrategia con cuantizacion simetrica INT2 (codebook {-2,-1,0,+1}) y con BitNet b1.58, tanto en su version reportada en trabajos previos como en una reproduccion propia.

El entrenamiento es de tipo QAT (quantization-aware training), integrando la cuantizacion en el bucle de entrenamiento. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron RLHF o DPO. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal. La evaluacion de perplejidad usa longitud de secuencia 2048 con add_bos_token=true, empaquetado voraz de documentos, corte de documentos de mas de 2048 tokens y exclusion del primer token tras cada EOS del calculo de perdida.

## Capacidades

- Generacion de texto y modelado del lenguaje, evaluado mediante perplejidad en WikiText2 y C4.
- Razonamiento y conocimiento en once benchmarks zero-shot (ARC easy/Challenge, HellaSwag, BoolQ, OpenBookQA, PIQA, WinoGrande, LAMBADA, SciQ, RACE, LogiQA).
- Compresion extrema con pesos de 2 bits, orientada a despliegue con bajo footprint de memoria.
- Variante full-precision complex iFairy° disponible como referencia de techo de precision.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion.

## Casos de uso

- Investigacion en cuantizacion extrema: servir como referencia reproducible para comparar esquemas de 2 bits (INT2 simetrico, BitNet b1.58) frente a pesos complejos {±1, ±i} en tareas de modelado del lenguaje.
- Despliegue con restricciones severas de memoria: al almacenar cada peso en 2 bits, el checkpoint de 700M ocupa un espacio muy reducido frente a un modelo BF16 equivalente, lo que facilita su ejecucion en entornos con VRAM limitada.
- Evaluacion de modelos en hardware de borde: la baja huella de memoria permite experimentar con inferencia en dispositivos embebidos o GPU de gama baja, siempre que se implemente el kernel de complexnet.
- Reproduccion de benchmarks academicos: el modelo encaja en pipelines de lm-evaluation-harness v0.4.9 para validar resultados zero-shot en las once tareas reportadas.
- Estudio de la relacion entre precision completa y cuantizada: la variante iFairy° permite medir cuanto se pierde al pasar de precision completa compleja a 2 bits en el mismo modelo.
- Base para fine-tuning de bajo coste: al partir de pesos de 2 bits, el ajuste posterior puede realizarse con requisitos de memoria muy inferiores a los de un modelo denso convencional, aunque requiere soporte del codigo personalizado.

## Benchmarks y rendimiento

Perplejidad en WikiText2 y C4 (menor es mejor):

| Tamano | Modelo | WikiText2 | C4 | Media |
|---|---|---|---|---|
| 700M | BF16 LLaMA | 10.65 | 11.53 | 11.09 |
| 700M | iFairy° (full-precision complex) | 9.58 | 10.80 | 10.19 |
| 700M | Symmetric INT2 | 11.22 | 12.68 | 11.95 |
| 700M | BitNet b1.58 (reportado) | – | – | 12.87 |
| 700M | BitNet b1.58 (reproducido) | 10.94 | 12.30 | 11.62 |
| 700M | iFairy | 10.57 | 11.93 | 11.25 |
| 1.3B | BF16 LLaMA | 9.82 | 10.82 | 10.32 |
| 1.3B | iFairy° (full-precision complex) | 8.78 | 10.04 | 9.41 |
| 1.3B | BitNet b1.58 (reportado) | – | – | 11.29 |
| 1.3B | BitNet b1.58 (reproducido) | 9.74 | 11.13 | 10.44 |
| 1.3B | iFairy | 9.59 | 11.03 | 10.31 |

Precision zero-shot en once benchmarks (%, mayor es mejor):

| Tamano | Modelo | ARCe | ARCc | HS | BQ | OQ | PQ | WGe | LAMB | SciQ | RACE | LogiQA | Media |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 700M | BF16 LLaMA | 53.20 | 23.04 | 36.14 | 59.63 | 18.40 | 68.01 | 52.41 | 50.53 | 83.90 | 30.43 | 19.97 | 45.06 |
| 700M | BitNet b1.58 (reproducido) | 51.68 | 22.10 | 35.37 | 59.24 | 19.60 | 65.72 | 52.09 | 48.77 | 83.50 | 32.06 | 21.97 | 44.74 |
| 700M | iFairy | 53.79 | 22.78 | 35.96 | 57.49 | 22.00 | 67.90 | 53.91 | 50.01 | 84.50 | 31.96 | 21.35 | 45.60 |
| 1.3B | BF16 LLaMA | 55.98 | 25.34 | 37.72 | 58.07 | 22.60 | 69.64 | 54.78 | 52.67 | 83.20 | 33.40 | 21.35 | 46.80 |
| 1.3B | BitNet b1.58 (reproducido) | 55.93 | 23.98 | 37.99 | 58.96 | 20.80 | 68.82 | 56.12 | 53.43 | 84.40 | 33.59 | 20.74 | 46.80 |
| 1.3B | iFairy | 56.57 | 24.40 | 38.39 | 60.12 | 23.20 | 69.64 | 53.75 | 54.32 | 86.50 | 32.92 | 21.20 | 47.36 |

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos de 2 bits, el checkpoint de 700M ocupa aproximadamente 0,4 GB en pesos puros; el repositorio completo pesa 3,1 GB, lo que incluye otros artefactos. La variante de 1.555.983.360 parametros requeriria en torno a 0,4 GB adicionales en pesos de 2 bits.
- GPU recomendadas: no disponible en la informacion. Por tamano, cualquier GPU consumer moderna con al menos 4-8 GB de VRAM deberia poder alojar el modelo, siempre que exista un kernel compatible con complexnet.
- Cabe en GPU consumer: si, segun el tamano de los pesos, aunque la informacion no confirma soporte de kernels optimizados.
- Opciones de despliegue: no disponible. El tag custom_code implica que se requiere codigo especifico del autor; no consta integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Perplejidad media (700M) | Licencia |
|---|---|---|---|---|---|
| iFairy (700M) | 1.555.983.360 (safetensors) | no disponible | 2 bits {±1, ±i} | 11.25 | Apache 2.0 |
| BitNet b1.58 (reproducido, 700M) | no disponible | no disponible | 1.58 bits ternario | 11.62 | no disponible |
| BF16 LLaMA (700M) | no disponible | no disponible | BF16 | 11.09 | no disponible |
| Symmetric INT2 (700M) | no disponible | no disponible | 2 bits {-2,-1,0,+1} | 11.95 | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones idiomaticas; no hay informacion al respecto.
- El modelo es de investigacion y de tamano reducido (700M-1.5B), por lo que su capacidad de razonamiento y generacion es acotada frente a modelos de mayor escala.
- Requiere codigo personalizado (tag custom_code) para cargar la arquitectura complexnet; no se garantiza compatibilidad con frameworks de inferencia estandar.
- No se especifican los idiomas soportados ni la composicion del dataset de entrenamiento, lo que limita la evaluacion de su cobertura linguistica.
- La licencia Apache 2.0 permite uso comercial, pero la falta de documentacion sobre procedencia de datos y evaluaciones de seguridad debe tenerse en cuenta en produccion.
- La longitud de contexto no esta declarada; la evaluacion se realizo con secuencias de 2048 tokens, por lo que no se debe asumir una ventana mayor.
- El numero de descargas (3) y likes (0) indica que el modelo es muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/PKU-DS-LAB/iFairy-700M
- Paper (arXiv:2508.05571): https://arxiv.org/abs/2508.05571
- lm-evaluation-harness v0.4.9: https://github.com/EleutherAI/lm-evaluation-harness
