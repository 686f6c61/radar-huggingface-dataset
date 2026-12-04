# ReintAI/rose-blockap4

## Resumen

Rose 12B es un modelo de lenguaje conversacional de aproximadamente 11.900 millones de parametros, derivado de una base Gemma-4 (arquitectura `gemma4_unified`, 48 capas, hidden 3840) a la que se le ha aplicado un adaptador LoRA con rango 16 y alpha 32 en 328 matrices. El autor, ReintAI, lo distribuye en este repositorio no como pesos completos en precision original, sino como un artefacto de cuantizacion agresiva: un unico fichero GGUF de 4,87 GB generado mediante el metodo Block-AP, que combina cuantizacion ternaria en la mayoria de bloques con int4 en un subconjunto seleccionado de ellos.

El interes del repositorio es fundamentalmente metodologico: documenta con detalle el proceso de cuantizacion post-entrenamiento (escalas latentes en fp32, cuantizador duro con STE, calibracion de escalas por descenso de coordenadas) y publica curvas de perplejidad frente a la version fp32 de referencia. El modelo base fp32 ocupa 23,83 GB y alcanza una perplejidad de 16,12; el GGUF final se queda en 4,87 GB con una perplejidad de 63,41 sobre el mismo holdout en ruso.

No hay informacion publica sobre licencia, idiomas declarados, pipeline ni resultados de benchmarks estandar. El unico dato de evaluacion disponible es la NLL medida por el propio autor sobre un holdout de 52.992 tokens en ruso, por lo que cualquier uso en produccion deberia ir precedido de una evaluacion propia en la tarea objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma4_unified`), 48 capas, hidden 3840 |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (block 64, keep=43) e int4 (block 32, 16 niveles); embeddings en Q4_0 |
| Idiomas soportados | no disponible (evaluacion realizada sobre texto en ruso) |
| Licencia | no disponible |
| Formato de pesos | GGUF (`rose-blockap4-q4emb.gguf`, 4.873.335.552 bytes); escalas y checkpoints en el repo |

## Arquitectura y entrenamiento

La base es un transformer decoder-only de tipo Gemma-4 con 48 capas y dimension oculta 3840, sobre el que se aplico un LoRA (r=16, alpha=32, 328 matrices) fusionado en los pesos con multiplicador 2.0. Los valores de `layer_output_scale` se conservan reales (rango 0,004547 a 0,886719) en lugar de normalizarse a 1.0, detalle relevante para reproducir el comportamiento numerico. El embedding `token_embd.weight` esta atado a `lm_head` (`tie_word_embeddings=true`) y se cuantiza en Q4_0.

El proceso de cuantizacion Block-AP sigue el esquema EfficientQAT: se procesa bloque a bloque, manteniendo pesos latentes en fp32 y escalas entrenables, con estimador de gradiente recto (STE) a traves de un cuantizador duro, y un calentamiento inicial de 4 epocas en los primeros bloques. Los bloques 0, 5, 8, 9, 10, 11, 14, 28, 29, 30, 31, 33, 41, 42, 43, 44, 45, 46 y 47 se cuantizan en int4; los 29 restantes en ternario. Posteriormente se aplica calibracion de escalas por descenso de coordenadas sobre 64 ventanas del corpus de entrenamiento, y se empaqueta el GGUF con un multiplicador global de escalas de 1.12. No se documenta el volumen total de tokens de preentrenamiento de la base Gemma-4 ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato de chat (tag `conversational` en el repositorio).
- Razonamiento y respuesta multi-turno, limitado por la perdida de calidad introducida por la cuantizacion ternaria.
- Capacidad multilingue heredada de la base Gemma-4, sin lista oficial de idiomas publicada; la evaluacion del autor se hizo en ruso.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware con VRAM limitada: con 4,87 GB de pesos, el modelo cabe en GPUs de consumo de 8 GB o mas y permite ejecutar un 12B cuantizado donde un fp32 de 23,83 GB no entraria. Adecuado para prototipos y entornos de desarrollo con recursos restringidos.
- Experimentacion con tecnicas de cuantizacion: el repositorio incluye scripts, checkpoints y journal del proceso Block-AP, lo que lo convierte en material de referencia para quien quiera replicar o comparar metodos de cuantizacion post-entrenamiento sobre una base Gemma.
- Generacion de texto offline en estaciones de trabajo: al ser un unico GGUF compatible con llama.cpp, puede ejecutarse sin conexion en portatiles con GPU modesta para tareas de redaccion asistida o resumen.
- Chat de bajo coste en CPU: la cuantizacion ternaria reduce el ancho de banda de memoria, lo que permite inferencia en CPU a velocidades utilizables para respuestas cortas, aunque con la perdida de calidad documentada.
- Evaluacion comparativa de perplejidad: util como punto de datos en estudios sobre el compromiso tamano-calidad, dado que el autor publica NLL para seis configuraciones distintas sobre el mismo holdout.
- Filtrado y clasificacion de texto en lote: para tareas donde la precision exacta no es critica y el coste por token importa, el modelo puede procesar grandes volumenes en hardware de gama media.

## Benchmarks y rendimiento

Unicos datos publicados, medidos por el autor sobre `holdout_ru2.txt` (52.992 tokens, 207 ventanas de 256), con NLL en natos y PPL = exp(NLL):

| Configuracion | NLL | PPL | Tamano |
|---|---|---|---|
| fp32 (base + LoRA, sin cuantizar) | 2,7798 | 16,12 | 23,83 GB |
| QAT ternario `codes_tr` (resultado previo) | 8,1904 | 3.606 | 4,15 GB |
| Block-AP `blockap3` + embedding Q4_0 | 4,7043 | 110,45 | 4,340 GB |
| Block-AP `blockap4` + embedding Q4_0 | 4,4957 | 89,63 | 4,854 GB |
| `blockap4` + multiplicador global 1.12 | 4,1495 | 63,41 | 4,854 GB |
| `blockap4` + calibracion por grupos | 4,1314 | 62,27 | 4,854 GB |
| GGUF `rose-blockap4-q4emb.gguf` | 4,1495 | 63,41 | 4,873 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica ademas que el multiplicador 1.12, ajustado sobre el holdout, produce una mejora de -0,3638 natos sobre texto independiente (fineweb, 32 ventanas).

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 5-6 GB para los pesos mas el contexto y las estructuras de atencion; con ventanas de contexto largas la reserva debe ampliarse proporcionalmente.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en datacenter, A100 o H100 para servir varias instancias concurrentes.
- Cabe en GPU de consumo: si, en cualquier tarjeta con 8 GB o mas de VRAM; en 6 GB puede requerir reducir el contexto.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) al ser formato GGUF; vLLM y TGI no soportan de forma nativa este esquema de cuantizacion ternaria mixta, por lo que requeririan conversion previa.
- Latencia y throughput: no disponibles. El autor senala que la verificacion del GGUF en llama.cpp no se realizo en su servidor por ausencia de la herramienta, de modo que ni siquiera la correccion del fichero esta validada de forma independiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rose 12B (Block-AP) | 11,9 B | no disponible | Ternaria + int4, GGUF 4,87 GB | no disponible | Hugging Face, 0 descargas |
| Gemma 2 9B (referencia) | 9,2 B | 8.192 tokens | Q4_K_M, GGUF ~5,8 GB | Gemma Terms | Amplia, muy testeada |
| Llama 3.1 8B (referencia) | 8,0 B | 131.072 tokens | Q4_K_M, GGUF ~4,9 GB | Llama 3.1 Community | Amplia, muy testeada |

La comparacion con Gemma 2 9B y Llama 3.1 8B es orientativa por tamano y formato de distribucion; no hay datos de benchmarks comunes que permitan una comparacion de rendimiento rigurosa. Frente a ambos, Rose 12B ofrece mas parametros en un tamano de fichero similar, pero carece de licencia publicada, de evaluacion estandar y de verificacion independiente en llama.cpp.

## Limitaciones y advertencias

- Perdida de calidad severa: la perplejidad pasa de 16,12 en fp32 a 63,41 en el GGUF final, casi cuatro veces peor. La cuantizacion ternaria en 29 de los 48 bloques degrada la generacion de forma notable.
- El multiplicador de escalas 1.12 esta ajustado sobre el mismo holdout usado para reportar, lo que introduce riesgo de sobreajuste en la metrica; el autor reconoce que la mejora en texto independiente es menor.
- Sin licencia declarada: no se puede asumir uso comercial permitido. Al derivar de Gemma-4, probablemente hereda las condiciones de Google, pero esto no esta confirmado en el repositorio.
- Sin verificacion en llama.cpp: el propio autor no pudo probar el GGUF, por lo que la compatibilidad y correccion del fichero no estan garantizadas.
- Idiomas no declarados y evaluacion unicamente en ruso; el comportamiento en castellano u otras lenguas no esta medido.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin pruebas propias.
- Riesgo de alucinacion elevado por la cuantizacion agresiva; no recomendado para tareas que exijan fidelidad factual sin validacion posterior.
- Cero descargas y cero likes: no hay evidencia de uso en la comunidad ni reportes independientes de calidad.
- El repositorio mezcla artefactos de investigacion (checkpoints, logs, scripts) con el modelo final; conviene revisar el journal antes de confiar en el binario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReintAI/rose-blockap4
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
