# tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-NVFP4-Basalt es un conjunto de paquetes cuantizados de un solo archivo en formato Basalt v2 (`.basalt`) derivados del modelo multimodal Qwen4-35B-A3B, en su variante sin censura HauhauCS Aggressive. El modelo original lo desarrolla el equipo Qwen de Alibaba Cloud; la cuantizacion la publica el usuario tuhoiisa y los pesos BF16 intermedios los genera HauhauCS.

El modelo es un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, con capacidad multimodal de entrada de texto e imagen y un bloque de expertos enrutados. Esta publicacion distribuye tres variantes (NVFP4-Q8, NVFP4-IQ4_NL y Q2_K_P) que incluyen un borrador de decodificacion especulativa DFlash-2, pesos MTP y el proyector de vision empaquetados en el mismo archivo.

Es relevante porque permite ejecutar un modelo MoE multimodal de 35B en GPU de consumo (desde 8-12 GB de VRAM en la variante Q2_K_P) mediante conversion directa de BF16 a NVFP4 sin recalibracion, lo que reduce el coste de inferencia frente a los pesos BF16 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen) con modulo MTP y borrador de decodificacion especulativa DFlash-2 |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q2_K_P (2 bits), tablas N-gram/PLE en Q8_0 o IQ4_NL, cabeza de salida en int8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-with-hauhaucs-addendum (Apache 2.0 con addendum de atribucion comercial y SHA de seguridad de HauhauCS) |
| Formato de pesos | Basalt v2 (`.basalt`), archivo unico; repo con 121,0 GB totales |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE con 40 capas y 256 expertos enrutados, con 35.000 millones de parametros totales y 3.000 millones activos por token. Incluye capacidad vision (pipeline `image-text-to-text`), un proyector multimodal `vision/mmproj` y pesos de prediccion multi-token (MTP). Detalles sobre corpus de entrenamiento, numero de tokens, composicion del dataset y si hubo RLHF o DPO: no disponible en la informacion proporcionada.

La conversion realizada por tuhoiisa no usa re-cuantizacion pasada por GGUF: los expertos enrutados se redondean en una sola pasada de BF16 a NVFP4 mediante RTN sin calibracion de activaciones. Cada paquete `.basalt` empaqueta los expertos cuantizados, la tabla N-gram/PLE (Q8_0 de 23,100 GiB o IQ4_NL), proyecciones densas, cabeza de salida en int8 (`head_i8`, 0,475 GiB), el borrador DFlash-2 de RadixArk (0,392 GiB), MTP embebido (denso, expertos y vocabulario de borrador) y el proyector de vision (0,841 GiB). El archivo NVFP4-Q8 consta de 19 secciones. El autor advierte de que no se ha ejecutado inferencia local sobre `sm_120` con el resultado.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Entrada multimodal de imagen y texto (`image-text-to-text`) gracias al proyector de vision incluido.
- Decodificacion especulativa integrada con el borrador DFlash-2 y, como alternativa, con la capa MTP embebida.
- Variante "uncensored" derivada de los pesos HauhauCS Aggressive, sin las capas de rechazo del modelo original.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito ("thinking"): no disponible.

## Casos de uso

- Inferencia multimodal en GPU de consumo: la variante Q2_K_P (35,94 GiB) cabe con 8-12 GB de VRAM y 32 GB de RAM, permitiendo describir imagenes o responder preguntas visuales en estaciones de trabajo domesticas.
- Despliegue en un unico archivo: `basalt serve` carga el `.basalt` completo con vision, borrador especulativo y MTP, lo que simplifica el aprovisionamiento en entornos de investigacion frente a gestionar pesos y drafter por separado.
- Evaluacion de seguridad y alineacion: al ser una variante sin censura, sirve para estudiar comportamientos del modelo base y comparar con la version alineada Qwen4-35B-A3B.
- Generacion de texto de alta velocidad con MoE disperso: con solo 3B parametros activos y decodificacion especulativa DFlash-2, es adecuado para tareas de chat o completado donde importa el throughput.
- Prototipado de pipelines vision-lenguaje: el proyector `vision/mmproj` incluido permite probar flujos de imagen-texto sin descargar los pesos BF16 de 70+ GB.
- Experimentacion con formatos de cuantizacion: el repositorio permite comparar NVFP4-Q8, NVFP4-IQ4_NL y Q2_K_P sobre el mismo modelo para medir el compromiso calidad-VRAM.
- Servicio local en multi-GPU: el flag `--drafter dflash2` o `--drafter mtp` permite elegir la estrategia de decodificacion especulativa segun el numero de GPUs disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun variante (datos del autor):
  - NVFP4-Q8: 43,12 GiB de tamaño; expertos NVFP4 16,875 GiB y tabla PLE Q8_0 23,100 GiB; recomendado 16 GB+ de VRAM y 32 GB+ de RAM.
  - NVFP4-IQ4_NL: 33,59 GiB; recomendado 12-16 GB de VRAM y 32 GB+ de RAM.
  - Q2_K_P: 35,94 GiB, con expertos en 2 bits; recomendado 8-12 GB de VRAM y 32 GB+ de RAM.
- Cabe en GPU de consumo: si, en las tres variantes con los rangos de VRAM indicados (8-16 GB de VRAM).
- GPU profesionales recomendadas: no disponible de forma explicita; el autor menciona `sm_120` (arquitectura Blackwell) pero no ha ejecutado inferencia local en ese objetivo.
- Opciones de despliegue: servidor Basalt (`basalt serve`); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-NVFP4-Basalt | 35B totales / 3B activos | no disponible | Apache 2.0 + addendum HauhauCS | Hugging Face, formato `.basalt` |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | 35B totales / 3B activos | no disponible | no disponible | Hugging Face, BF16 |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de modelos comparables externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una variante sin censura: puede generar contenido que el modelo original rechazaria, con implicaciones legales y de seguridad en produccion.
- Licencia Apache 2.0 con addendum de HauhauCS que exige atribucion comercial y conserva manifiestos SHA firmados; revisar el archivo LICENSE antes de uso comercial.
- La cuantizacion NVFP4 se realiza por redondeo RTN sin calibracion de activaciones, lo que puede degradar la calidad respecto a BF16.
- El autor no ha ejecutado inferencia local sobre `sm_120`, por lo que el funcionamiento en esa arquitectura no esta verificado.
- La variante Q2_K_P usa expertos en 2 bits, con perdida de precision esperable.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; aplicar medidas estandar de evaluacion en produccion.
- Idiomas soportados y longitud de contexto no disponibles, por lo que no se puede garantizar el rendimiento en idiomas distintos del original.
- El repositorio ocupa 121,0 GB y exige descargar archivos individuales de 33-43 GiB.

## Enlaces

- https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-NVFP4-Basalt
- https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- https://github.com/jesdga95/basalt
