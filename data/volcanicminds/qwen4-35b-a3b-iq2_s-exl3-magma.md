# volcanicminds/Qwen4-35B-A3B-IQ2_S-EXL3-magma

## Resumen

Qwen4-35B-A3B-IQ2_S-EXL3-magma es una cuantización híbrida de Qwen4-35B-A3B (modelo de mezcla de expertos de la familia Qwen) preparada por el usuario Volcanic Minds para el motor de inferencia magma, orientado a Macs con Apple Silicon. El archivo combina los expertos enrutados de las capas 0 a 38 en formato EXL3 (2 bits por peso) con el resto de los pesos en IQ2_S de GGUF, e incorpora un reajuste de escalas calibrado sobre italiano, inglés, código y conversaciones con herramientas.

El resultado es un único archivo de 22,8 GB que puede ejecutar un modelo MoE más grande que la memoria del equipo: en un MacBook Pro con M1 Pro y 16 GB de RAM consume entre 10,16 y 10,40 GB según el contexto y decodifica entre 72 y 88 tokens por segundo. Es relevante porque demuestra que la cuantización por niveles combinada con un motor que lee EXL3 permite llevar modelos MoE a memoria unificada de portátiles, con un impacto de calidad medido (91,4 % de coincidencia con Q5_K_M en código).

La información disponible no detalla los parámetros totales y activos del modelo base, su arquitectura interna ni sus datos de entrenamiento; la ficha refleja esos vacíos explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos); detalles del modelo base no disponibles; cuantización híbrida GGUF + EXL3 |
| Parametros totales | no disponible (el nombre del modelo base indica 35B, dato no verificado en la información disponible) |
| Parametros activos | no disponible (el nombre del modelo base indica A3B, dato no verificado) |
| Longitud de contexto | no disponible de forma oficial; las mediciones del autor llegan a 256K tokens con memoria estable |
| Tipos de cuantizacion | IQ2_S (pesos no expertos) + EXL3 2,0 bpw (expertos enrutados de capas 0-38); expertos de la capa 39 en IQ2_S |
| Idiomas soportados | no disponible de forma oficial; el reajuste de escalas se calibró con italiano, inglés, código y conversaciones con herramientas |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF con expertos en EXL3 (solo compatible con magma ≥ 0.2.0) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base Qwen4-35B-A3B ni su proceso de entrenamiento. El artefacto es una cuantización de tipo MoE: los expertos enrutados de las 40 capas (capas 0 a 38) provienen de Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw en cuantización EXL3 a 2 bits por peso, mientras que el resto de pesos (atención, embeddings, capa 39) proviene del archivo IQ2_S de bartowski/Qwen4-35B-A3B-GGUF.

Sobre las fuentes se aplicaron dos modificaciones: reordenar los códigos EXL3 al orden de lectura de magma y multiplicar las escalas de entrada de las matrices de bajada de los expertos (capas 0-38) por un factor por canal, ajustado con datos de italiano, inglés, código y conversaciones con herramientas. Los expertos nuevos ocupan 8,3 GB frente a los 10,1 GB del IQ2_S, y la capa 39 conserva su cuantización original por ser la más sensible a la precisión. El autor reporta que este reajuste reduce la divergencia KL media un 3,3 % en texto en italiano y un 1,4 % en código; en inglés y conversaciones la diferencia está dentro del error de medida.

## Capacidades

- Generación de texto en un modelo MoE de la familia Qwen (capacidades concretas del base no detalladas en la información disponible).
- Conversaciones con herramientas: el reajuste de escalas se calibró específicamente sobre conversaciones con herramientas, con 83,9 % de coincidencia con expertos de 4 bits frente al 80,7 % de IQ2_S.
- Generación de código: 91,4 % de coincidencia con Q5_K_M (KL media de 0,077 frente a 0,098 de IQ2_S sobre 15.345 tokens).
- Capacidades multilingües parciales: el ajuste abarca italiano e inglés, no hay lista oficial de idiomas.
- Solo texto: la model card indica explícitamente que "lee y escribe texto únicamente" (sin visión ni audio).
- Decodificación especulativa: magma descarga un drafter específicamente para acelerar la inferencia.
- API compatible con OpenAI y con Anthropic mediante el servidor de magma.
- Modo "thinking" y soporte de agentes: no disponible en la información disponible.

## Casos de uso

- Asistente local de programación en un portátil: en un MacBook Pro M1 Pro de 16 GB, el modelo decodifica código a 88 tokens/s con hasta 256K de contexto en unos 10,3 GB de memoria, lo que permite editores con ventana de contexto grande sin servidor remoto.
- Desarrollo de aplicaciones con API compatible con OpenAI: el servidor magma expone endpoints compatibles con OpenAI y Anthropic, por lo que se puede conectar sin cambios a SDKs existentes y ejecutar pruebas en local.
- Conversaciones con herramientas y agentes ligeros: es la tarea para la que se calibró específicamente el reajuste de escalas, con un 83,9 % de coincidencia con expertos de 4 bits; adecuado para prototipos de tool calling en local.
- Procesamiento de documentos muy largos (hasta 256K tokens): el consumo de memoria se mantiene estable (10,26-10,40 GB entre 8K y 256K) gracias al diseño de lectura de solo exposición de expertos de magma.
- Evaluación de precisión y comparación de cuantizaciones: útil para quienes investigan cuantización extrema (2 bits) en modelos MoE midiendo KL y coincidencia frente a Q5_K_M.
- Dependencia de repositorio corporativo en Mac: dado que el archivo sirve pesos fijos con SHA-256 verificado, se puede desplegar en flotas de Mac sin conexión externa.
- Nota: no es un artefacto para servidores Linux con tarjetas gráficas; el formato EXL3 solo lo lee magma en Apple Silicon.

## Benchmarks y rendimiento

Mediciones del autor en un MacBook Pro M1 Pro con 16 GB de memoria, con el drafter de decodificación especulativa activado, 256 tokens decodificados, magma 0.2.4 (este archivo) y 0.2.0 (IQ2_S):

| Métrica | IQ2_S | Este archivo |
|---|---|---|
| Decodificación tras 8K tokens (tok/s) | 78 | 88 |
| Decodificación tras 128K tokens (tok/s) | 71 | 87 |
| Decodificación tras 256K tokens (tok/s) | 60 | 72 |
| Lectura de prompt 8K/128K/256K (tok/s) | 516 / 507 / 483 | 534 / 521 / 503 |
| Memoria en uso 8K/128K/256K (GB) | 10,23 / 10,40 / 10,34 | 10,16 / 10,28 / 10,26 |

Fidelidad frente a copias menos comprimidas (frecuencia con la que la primera elección coincide):

| Texto | Comparado con | IQ2_S | Este archivo |
|---|---|---|---|
| Código | Q5_K_M | 90,2 % | 91,4 % |
| Prosa italiana | Expertos 4 bits | 77,7 % | 79,9 % |
| Prosa inglesa | Expertos 4 bits | 84,1 % | 87,1 % |
| Conversaciones con herramientas | Expertos 4 bits | 80,7 % | 83,9 % |

Comparativa con llama.cpp (commit `a730967`, mismas condiciones, IQ2_S plano): 29, 12 y 11 tok/s de decodificación y 298, 204 y 182 tok/s de lectura de prompt para 8K, 128K y 256K respectivamente. NO se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Solo se ejecuta en Apple Silicon mediante magma 0.2.0 o posterior; el propio servidor debe servir de interfaz. No es compatible con llama.cpp, LM Studio, Ollama ni TGI.
- VRAM/RAM en uso medida: 10,16 GB (8K), 10,28 GB (128K) y 10,26 GB (256K) sobre un Mac con 16 GB de memoria unificada.
- Tamaño del archivo: 22,8 GB (según el autor); el repositorio completo ocupa 68,3 GB.
- Hardware probado: MacBook Pro M1 Pro con 16 GB de memoria. No hay datos publicados para M2/M3/M4 ni para modelos con más memoria.
- Latencia y throughput: 88 tok/s de decodificación a 8K, 72 tok/s a 256K, con spec d drafter; lectura de prompt 534 tok/s a 8K.
- Instalación vía Homebrew: `brew tap volcanicminds/magma https://github.com/volcanicminds/magma`, `brew install`, `magma setup` y `magma serve`.
- Desde magma 0.2.4 es el modelo por defecto: `setup` lo propone, lo descarga y verifica su SHA-256 `f2e8e17a1bc6c182a1ce422ab170b7e090ddb8bfa08968324aae2d2f063aa03c`.

## Comparativa con modelos similares

| Modelo / archivo | Formato | Compatibilidad | Tamaño | Contexto probado | Licencia |
|---|---|---|---|---|---|
| Este archivo (IQ2_S + EXL3, magma) | GGUF + EXL3 | Solo magma (Apple Silicon) | 22,8 GB | 256K | Apache-2.0 |
| IQ2_S de bartowski (Qwen4-35B-A3B-GGUF, revisión `beca70c`) | GGUF | llama.cpp, LM Studio, Ollama | no disponible | 256K (medido) | Apache-2.0 |
| Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw (revisión `6d94438`) | EXL3 | ExLlamaV3 / magma | no disponible | no disponible | Apache-2.0 |
| Qwen/Qwen4-35B-A3B (base original) | safetensors (presumible, no confirmado) | transformers y motores de la familia Qwen | no disponible | no disponible | Apache-2.0 |

Comparativa de rendimiento directa: este archivo supera a IQ2_S en decodificación (88 frente a 78 tok/s a 8K) y fidelidad de código (91,4 % frente a 90,2 % frente a Q5_K_M), a costa de perder portabilidad: IQ2_S funciona en llama.cpp y este no.

## Limitaciones y advertencias

- Incompatibilidad de formato: explicítamente no se puede abrir con llama.cpp, LM Studio ni Ollama; en esta página existen botones a esas herramientas que llevan a error.
- Licencia Apache-2.0: uso comercial permitido con atribución; sin cláusulas adicionales conocidas.
- El modelo base puede presentar sesgos y alucinaciones; la cuantización a 2 bits amplifica los errores, especialmente en prosa italiana (79,9 % de coincidencia con expertos de 4 bits frente a 87,1 % en inglés).
- La capa 39 (última) conserva el cuantizado IQ2_S original, lo que introduce un punto de precisión distinto al resto.
- Calibración limitada a cuatro distribuciones (italiano, inglés, código y conversaciones con herramientas); otros idiomas y dominios no están validados.
- La model card advierte que no debe inferirse tamaño de pesos ni VRAM a partir del recuento de parámetros no verificado.
- Las mediciones de 256K provienen de una única ejecución y no tienen intervalo de confianza.
- El autor no está afiliado a Qwen, bartowski, Mia-AiLab ni ExLlamaV3; es un artefacto de terceros.
- La versión anterior con expertos EXL3 en las 40 capas ("Qwen4-35B-A3B-IQ2_S-EXL3.gguf") quedó retirada y es más distante del original.

## Enlaces

- Repositorio HF: https://huggingface.co/volcanicminds/Qwen4-35B-A3B-IQ2_S-EXL3-magma
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GGUF de bartowski: https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF
- Cuantización EXL3 de Mia-AiLab: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw
- Motor magma: https://github.com/volcanicminds/magma
- Formato EXL3: https://github.com/turboderp-org/exllamav3
- Revisión anterior (`2708c7b`): https://huggingface.co/volcanicminds/Qwen4-35B-A3B-IQ2_S-EXL3-magma/tree/2708c7be0073e21fd1e8a8c5b1919438c187c6d6
