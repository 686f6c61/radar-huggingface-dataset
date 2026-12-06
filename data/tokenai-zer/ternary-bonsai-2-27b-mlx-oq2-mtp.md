# TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ2-mtp

## Resumen

Ternary-Bonsai-2-27B-MLX-oQ2-mtp es una cuantizacion de precision mixta en formato MLX del modelo Ternary-Bonsai-2-27B, un VLM de 27.781 millones de parametros derivado de Qwen/Qwen3.8-27B y ternarizado por Prism ML. El autor de esta build, TokenAI-zer, aplica cuantizacion oQ2 (3,00 bits por peso) mediante oMLX 0.6.4 y le injerta una cabeza de prediccion multi-token (MTP) de 0,42 B parametros procedente de Qwen3.8-27B para habilitar decodificacion autoespeculativa.

El modelo resuelve un problema concreto: el release oficial en MLX de Bonsai carece de torre de vision y de MTP, y el GGUF upstream requiere kernels propios de llama.cpp. Esta build usa cuantizacion estandar de MLX, conserva la torre de vision intacta en BF16 (333 tensores) y anade la cabeza MTP, de modo que funciona en oMLX sin modificar y en mlx-vlm estandar.

Es relevante ahora porque demuestra que un modelo ternario sigue beneficiandose de mas bits al cuantizar (la perdida es monotona y no plana), y porque cuantifica empiricamente el exito del injerto MTP: aceptacion de borradores del 44,5-67,4% y ganancia de throughput de hasta 1,8x frente a inferencia sin decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion hibrida (heredada de Qwen3.8-27B), VLM con torre de vision; pesos ternarios {-a, 0, +a} en el backbone |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2 (3,00 bpw), oQ3 (3,70 bpw), oQ4 (4,70 bpw), oQ6 (6,70 bpw), oQ8 (8,50 bpw); base ternaria a 1,72 bpw en GGUF upstream |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); no compatible con GGUF, llama.cpp, Ollama ni LM Studio |

## Arquitectura y entrenamiento

El backbone procede de Qwen/Qwen3.8-27B, un VLM de 27B con atencion hibrida bajo licencia Apache 2.0. Prism ML lo ternariza a 1,72 bpw aplicando una rotacion de Hadamard por bloques ejecutada en linea por sus propios kernels. Sobre esa base, esta build aplica cuantizacion afin de grupo con precision mixta: la rejilla se construye a partir del minimo y maximo del grupo, de modo que con 4 niveles sobre un grupo simetrico {−a, 0, +a} los niveles caen en −a, −a/3, +a/3, +a, y el cero no es representable pese a ser el valor mas frecuente en un tensor ternario. De ahi que mas bits mejoren la fidelidad de forma monotona.

La innovacion principal es el injerto de una cabeza MTP de 15 tensores y 0,42 B parametros tomada sin modificar de Qwen3.8-27B, que permite decodificacion autoespeculativa en oMLX. La torre de vision se mantiene en BF16 sin cuantizar. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision en BF16.
- Decodificacion especulativa mediante cabeza MTP injertada, con aceptacion medida del 44,5-67,4% segun longitud de generacion.
- Inferencia en Apple Silicon mediante oMLX (con MTP) o mlx-vlm estandar (sin MTP).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon con memoria unificada limitada: con 10,83 GiB en disco y aproximadamente la misma memoria unificada libre, el modelo cabe en equipos de 16-24 GB y permite ejecutar un VLM de 27B en un portatil Mac, algo inviable en BF16.
- Prototipado de pipelines de vision-lenguaje en macOS: la torre de vision intacta permite tareas de descripcion de imagenes y respuesta a preguntas visuales usando mlx-vlm estandar, sin necesidad de runtimes propietarios.
- Evaluacion de tecnicas de decodificacion especulativa: la cabeza MTP injertada y las metricas publicadas de aceptacion (31/46, 57/128, 178/364) sirven como banco de pruebas reproducible para estudiar el impacto del injerto entre backbone ternarizado y cabeza en precision completa.
- Servicio de chat en local con oMLX: el servidor oMLX expone el modelo por HTTP en el puerto 8000, adecuado para asistentes personales o demos internas donde la privacidad impide enviar datos a la nube.
- Investigacion sobre cuantizacion ternaria: las cinco builds (oQ2 a oQ8) con sus metricas de divergencia KL, error relativo maximo y acuerdo top-1/top-5 permiten estudiar empiricamente como escala la fidelidad con los bits en modelos ternarios.
- Seleccion de compromiso tamano-fidelidad en produccion: la tabla de variantes permite elegir oQ3 (mejor ratio tamano-fidelidad) u oQ6 (alta fidelidad) segun la memoria disponible, evitando oQ2 cuando la precision top-1 sea critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye metricas de fidelidad de cuantizacion y de eficiencia de decodificacion especulativa:

| Build | bpw | Tamano en disco | Shards | KL(bf16‖q) | Error rel. max | Top-1 | Top-5 |
|---|---|---|---|---|---|---|---|
| oQ2 | 3,00 | 10,83 GiB (11,63 GB) | 3 | 0,37658 | 0,2472 | 4/5 | 16/25 |
| oQ3 | 3,70 | 12,91 GiB (13,86 GB) | 3 | 0,03478 | 0,1077 | 5/5 | 21/25 |
| oQ4 | 4,70 | 15,85 GiB (17,02 GB) | 4 | 0,01476 | 0,0519 | 5/5 | 23/25 |
| oQ6 | 6,70 | 22,09 GiB (23,72 GB) | 5 | 0,00074 | 0,0164 | 5/5 | 24/25 |
| oQ8 | 8,50 | 27,94 GiB (30,00 GB) | 6 | 0,00008 | 0,0083 | 5/5 | 25/25 |

Eficiencia de la cabeza MTP (medida en oMLX sobre oQ6):

| Tokens generados | Borradores aceptados | Tokens/ciclo |
|---|---|---|
| 57 | 31/46 (67,4%) | 2,38 |
| 175 | 57/128 (44,5%) | 1,51 |
| 470 | 178/364 (48,9%) | 1,62 |

Throughput extremo a extremo en M5 Max: 13,1-13,4 tok/s sin MTP frente a 15,9-23,9 tok/s con MTP, hasta 1,8x en la ejecucion mas larga. Como referencia, un modelo de esta familia con cabeza MTP nativa acepta alrededor del 74% en la misma configuracion.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 10,83 GiB libres para prompt corto en la build oQ2; mas para contexto largo. oQ6 requiere unos 22,09 GiB y oQ8 unos 27,94 GiB.
- Plataforma: exclusivamente Apple Silicon con macOS 15 o superior; construido y probado en un M5 Max de 128 GB.
- GPU consumer: si, en equipos Mac con memoria unificada suficiente (24 GB o mas para oQ2-oQ4; 32 GB o mas para oQ6).
- GPU NVIDIA: no soportado; el formato MLX no carga en CUDA.
- Despliegue: oMLX 0.6.4 o superior para decodificacion especulativa con MTP; mlx-vlm 0.7 o superior para inferencia simple. No compatible con vLLM, llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: 13,1-23,9 tok/s en M5 Max segun uso de MTP y longitud de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-27B-MLX-oQ2-mtp | 27,78 B | no disponible | MLX safetensors | Apache 2.0 | Vision + MTP injertado, 3,00 bpw |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27 B (aprox.) | no disponible | GGUF | no disponible en la informacion | 1,72 bpw, kernels propios de llama.cpp, sin vision ni MTP en el release MLX oficial |
| Qwen/Qwen3.8-27B | 27 B (aprox.) | no disponible | safetensors | Apache 2.0 | Modelo original en BF16, fuente de la cabeza MTP y del backbone |

## Limitaciones y advertencias

- La build oQ2 es la unica que invierte una prediccion top-1 en la muestra de cinco prompts; debe tratarse como opcion de bajo consumo, no como sustituto sin perdida. El error relativo maximo es 0,2472 y la KL 0,37658.
- La rejilla de cuantizacion afin no representa el cero, el valor mas comun en un tensor ternario; esto explica la perdida medible y afecta mas a las builds de menos bits.
- La medicion de fidelidad usa como referencia la conversion a bf16, no el GGUF original; cualquier error en esa conversion se heredaria en todas las builds sin aparecer en la tabla.
- La cabeza MTP injertada acepta menos borradores que una nativa (44,5-67,4% frente a aproximadamente 74%), porque fue entrenada con estados ocultos en precision completa y ahora lee estados ternarizados.
- El formato MLX safetensors no carga en llama.cpp, Ollama ni LM Studio; requiere oMLX o mlx-vlm.
- La model card no documenta sesgos conocidos, riesgo de alucinacion, limitaciones de contexto o idioma, ni restricciones adicionales de uso comercial mas alla de Apache 2.0.
- El autor declara no estar afiliado a Prism ML, pipenetwork ni Alibaba Cloud; el modelo se creo usando Bonsai de Prism ML.
- Solo hay 125 descargas y 0 likes, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ2-mtp
- Variante oQ3: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ3-mtp
- Variante oQ4: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ4-mtp
- Variante oQ6: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ6-mtp
- Variante oQ8: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ8-mtp
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
