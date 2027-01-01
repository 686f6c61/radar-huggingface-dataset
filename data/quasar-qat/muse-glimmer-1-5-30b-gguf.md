# QUASAR-QAT/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la colección de cuantizaciones GGUF de alta fidelidad publicada por QUASAR-QAT sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`, un modelo multimodal denso de aproximadamente 29,78B parámetros con licencia Apache 2.0 y pipeline image-text-to-text. La ficha corresponde al repositorio GGUF (16,0 GB en total), creado el 1 de enero de 2027, orientado a su ejecución en llama.cpp, Ollama y LM Studio en hardware de consumo.

El repositorio ofrece 11 niveles de cuantización no redundantes, desde IQ1_S (7,94 GB) hasta Q8_0 (29,61 GB), e incluye además los proyectores de visión (`mmproj` en BF16 y Q8_0) y borradores de decodificación especulativa DFlash (BF16, Q8_0 y Q4_0) para acelerar el razonamiento hasta 2,10× en `llama-server`. El autor publica métricas de divergencia KL frente a logits BF16 exactos en WikiText-2 y en un conjunto de chat retenido, lo que permite elegir el nivel de cuantización en función de la VRAM disponible sin sacrificar demasiada fidelidad.

La relevancia de esta publicación radica en que el nivel Q2_K_XL (12,41 GB) declara resultados de 78,79 % en GPQA-Diamond y 66,67 % en AIME25 (avg@8), igualando al modelo BF16 completo de 60 GB con una quinta parte del tamaño, lo que habilita razonamiento multimodal de alta capacidad en GPU de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (no disponible el detalle exacto de atencion) |
| Parametros totales | 29,78B en el modelo base; 2.772.159.744 segun metadatos del Hub para los pesos GGUF |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ2_XXS, IQ2_S, Q2_K_XL, IQ3_S, Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `mmproj` para vision y borradores `dflash` para decodificacion especulativa) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal denso de 29,78B parametros que procesa entradas de imagen y texto (`image-text-to-text`) y soporta modo de razonamiento con etiquetas think. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO; tampoco se especifica el mecanismo de atencion ni la longitud de contexto nativa.

QUASAR-QAT aplica una cuantizacion post-entrenamiento con calibracion orientada a calidad, evaluada mediante `llama-perplexity --kl-divergence` sobre 40 fragmentos de 2048 tokens en WikiText-2 y en un conjunto multi-turno de chat retenido, comparando siempre contra logits BF16 exactos. El repositorio empaqueta proyectores de vision en precision BF16 y Q8_0, y borradores DFlash para decodificacion especulativa en BF16, Q8_0 y Q4_0, que en `llama-server` alcanzan hasta 2,10× de aceleracion media y un pico de 145,2 tok/s en tareas de razonamiento.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text) mediante los proyectores `mmproj`.
- Razonamiento cientifico avanzado: el autor reporta 78,79 % en GPQA-Diamond en niveles de 12,41 GB.
- Razonamiento matematico competitivo: 66,67 % en AIME25 (avg@8) en Q2_K_XL.
- Decodificacion especulativa con borradores DFlash integrados, hasta 2,10× de aceleracion media.
- Compatibilidad con llama.cpp, Ollama, LM Studio y endpoints compatibles.
- Capacidad conversacional multi-turno (tag `conversational`); soporte de tool calling y function calling no disponible en la informacion.

## Casos de uso

- Razonamiento cientifico asistido en estaciones locales: cargar Q2_K_XL (12,41 GB) en una GPU de 16 GB para resolver preguntas de dominio tipo GPQA sin enviar datos a la nube, conservando 78,79 % de precision segun el autor.
- Analisis de documentos con imagenes en escritorio: usar `mmproj` junto con Q4_K_M (15,63 GB) en una RTX 4090 para extraer y razonar sobre graficos, tablas escaneadas y diagramas tecnicos en flujos de trabajo internos.
- Asistente de programacion local con razonamiento: desplegar Q4_K_XL (17,28 GB) en `llama-server` con el borrador `dflash-Q8_0` para reducir latencia en tareas de analisis de codigo y explicacion de errores.
- Prototipado de agentes en hardware de consumo: aprovechar el formato GGUF y la compatibilidad con Ollama y LM Studio para iterar rapidamente sobre prompts conversacionales y de razonamiento en un portatil con 16-24 GB de VRAM.
- Evaluacion comparativa de cuantizaciones: emplear los datos de KLD y Top-1 del repositorio para seleccionar el nivel optimo segun presupuesto de memoria en un pipeline de despliegue.
- Tutorizacion matematica offline: usar el nivel Q2_K_XL o superior en entornos educativos sin conexion, con el modo de pensamiento activado para problemas de competicion tipo AIME.
- Investigacion sobre decodificacion especulativa: reproducir los benchmarks `llama-bench` con los borradores DFlash en una A6000 para medir throughput real en tareas de razonamiento.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (KLD frente a BF16) y de rendimiento en GPQA-Diamond y AIME25. No se han publicado resultados de benchmarks estandar como MMLU o HumanEval en la informacion disponible.

| Nivel | Tamano | Wiki-2048 KLD ↓ | Chat KLD ↓ | Chat p99.9 ↓ | Chat Top-1 ↑ | A6000 tg128 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| IQ1_S | 7,94 GB | 0,29360 | 0,33684 | 6,891 | 80,96 % | 56,1 |
| IQ2_XXS | 8,89 GB | 0,18455 | 0,22546 | 4,807 | 84,60 % | 51,9 |
| IQ2_S | 10,72 GB | 0,08691 | 0,11644 | 3,713 | 89,08 % | 46,3 |
| Q2_K_XL | 12,41 GB | 0,04393 | 0,06717 | 3,129 | 91,84 % | 46,2 |
| IQ3_S | 13,09 GB | 0,03654 | 0,05492 | 2,901 | 92,67 % | 45,2 |
| Q3_K_XL | 14,09 GB | 0,02561 | 0,04267 | 2,942 | 93,81 % | 43,7 |
| Q4_K_M | 15,63 GB | 0,01540 | 0,02669 | 2,116 | 95,47 % | 41,3 |
| Q4_K_XL | 17,28 GB | 0,01015 | 0,01968 | 1,855 | 96,30 % | 37,5 |
| Q5_K_M | 19,13 GB | 0,00517 | 0,01628 | 1,639 | 96,81 % | 33,7 |
| Q6_K | 26,26 GB | 0,00146 | 0,00534 | 0,569 | 98,16 % | 26,3 |
| Q8_0 | 29,61 GB | 0,00081 | 0,00411 | 0,594 | 98,66 % | 20,2 |

Resultados declarados de tarea en niveles concretos:

| Nivel | GPQA-Diamond | AIME25 (avg@8) |
|---|---:|---:|
| Q2_K_XL | 78,79 % | 66,67 % |
| Q4_K_M | 78,79 % | No disponible |
| BF16 completo (60 GB) | No disponible | 65,83 % |

Comparacion directa con otras cuantizaciones publicadas (rango 2,5-4 bits):

| Publicacion | Tamano | Wiki-2048 KLD ↓ | Chat KLD ↓ | Chat p99.9 ↓ | Chat Top-1 ↑ |
|---|---:|---:|---:|---:|---:|
| QUASAR Q2_K_XL | 12,41 GB | 0,04393 | 0,06717 | 3,129 | 91,84 % |
| Unsloth UD-Q2_K_XL | 12,44 GB | 0,05078 | 0,07173 | 4,154 | 91,59 % |
| QUASAR IQ3_S | 13,09 GB | 0,03654 | 0,05492 | 2,901 | 92,67 % |
| Unsloth UD-IQ3_XXS | 13,12 GB | 0,03713 | 0,06024 | 3,857 | 92,55 % |
| QUASAR Q3_K_XL | 14,09 GB | 0,02561 | 0,04267 | 2,942 | 93,81 % |
| Unsloth UD-Q3_K_XL | 14,12 GB | 0,02743 | 0,04532 | 3,157 | 93,73 % |
| bartowski Q3_K_M | 13,96 GB | 0,06104 | 0,12612 | 4,257 | 88,55 % |
| QUASAR Q4_K_M | 15,63 GB | 0,01540 | 0,02669 | 2,116 | 95,47 % |
| Unsloth UD-IQ4_XS | 15,68 GB | 0,01590 | 0,02819 | 2,595 | 95,22 % |
| Meta Official INT4-Q4_K | 15,69 GB | 0,04636 | 0,08861 | 4,395 | 91,14 % |
| Unsloth UD-Q4_K_XL | 15,69 GB | 0,04629 | 0,08876 | 4,439 | 91,20 % |
| QUASAR Q4_K_XL | 17,28 GB | 0,01015 | 0,01968 | 1,855 | 96,30 % |
| bartowski Q4_K_M | 17,31 GB | No disponible (tabla cortada) | No disponible | No disponible | No disponible |

## Requisitos de hardware

- 10-12 GB de VRAM: IQ1_S (7,94 GB) o IQ2_XXS (8,89 GB); IQ2_S (10,72 GB) cabe en 12-16 GB.
- 16 GB de VRAM: Q2_K_XL (12,41 GB, recomendado por el autor), IQ3_S (13,09 GB) o Q3_K_XL (14,09 GB); GPUs citadas: RTX 4060 Ti, 4080, 5080.
- 20-24 GB de VRAM: Q4_K_M (15,63 GB, opcion diaria recomendada) o Q4_K_XL (17,28 GB); GPUs citadas: RTX 3090, RTX 4090, A5000; ambos dejan espacio para `mmproj` y `dflash`.
- 24-32 GB de VRAM: Q5_K_M (19,13 GB) o Q6_K (26,26 GB); GPUs citadas: RTX 5090, Mac de 32 GB.
- 32-48 GB de VRAM: Q6_K o Q8_0 (29,61 GB); GPUs citadas: A6000, RTX 6000 Ada, Mac de 64 GB, con `mmproj-BF16` y `dflash-Q8_0`.
- Throughput medido en una RTX A6000 con `llama-bench -p 512 -n 128 -ngl 99`: de 56,1 tok/s (IQ1_S) a 20,2 tok/s (Q8_0).
- Con decodificacion especulativa DFlash en `llama-server`: hasta 2,10× de aceleracion media y pico de 145,2 tok/s en razonamiento.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio; existe tambien una variante MLX 4-bit para Apple Silicon.
- Modelo BF16 completo: aproximadamente 60 GB, segun los datos del autor.

## Comparativa con modelos similares

No se dispone de datos de otros modelos multimodales de tamano comparable en la informacion proporcionada. La unica comparacion disponible es entre cuantizaciones del mismo modelo base:

| Version | Tamano | Wiki-2048 KLD ↓ | Chat KLD ↓ | Chat Top-1 ↑ | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| QUASAR Q4_K_M | 15,63 GB | 0,01540 | 0,02669 | 95,47 % | Apache 2.0 | Repo actual |
| Unsloth UD-IQ4_XS | 15,68 GB | 0,01590 | 0,02819 | 95,22 % | Apache 2.0 | Publicada |
| Meta Official INT4-Q4_K | 15,69 GB | 0,04636 | 0,08861 | 91,14 % | Apache 2.0 | Publicada |
| Unsloth UD-Q4_K_XL | 15,69 GB | 0,04629 | 0,08876 | 91,20 % | Apache 2.0 | Publicada |
| bartowski Q4_K_M | 17,31 GB | No disponible | No disponible | No disponible | Apache 2.0 | Publicada |

## Limitaciones y advertencias

- Los datos de benchmarks de tarea (GPQA-Diamond, AIME25) proceden del propio autor de la cuantizacion; no se han verificado de forma independiente.
- La tabla comparativa frente a bartowski Q4_K_M aparece cortada en la informacion disponible; faltan sus metricas KLD y Top-1.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto; no se puede garantizar su comportamiento multilingue.
- Riesgo de alucinacion inherente a modelos de 30B en modo razonamiento; las metricas de KLD miden fidelidad frente al BF16, no veracidad.
- Los niveles IQ1_S e IQ2_XXS presentan KLD alto (0,29 y 0,18 en WikiText-2) y Top-1 por debajo del 85 %, por lo que no son adecuados para tareas sensibles a la precision.
- El modo de pensamiento (etiquetas think) incrementa el numero de tokens generados y, por tanto, la latencia y el consumo de memoria de contexto.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse tambien la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` en su propia ficha.
- El uso de decodificacion especulativa requiere borradores DFlash compatibles y versiones recientes de llama.cpp; versiones antiguas pueden no soportarlos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/QUASAR-QAT/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante MLX 4-bit: https://huggingface.co/QUASAR-QAT/Muse-Glimmer-1.5-30B-MLX-4bit
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
