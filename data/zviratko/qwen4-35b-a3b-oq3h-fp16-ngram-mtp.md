# zviratko/Qwen4-35B-A3B-oQ3h-fp16-ngram-mtp

## Resumen

`zviratko/Qwen4-35B-A3B-oQ3h-fp16-ngram-mtp` es una cuantizacion de 3 bits con codificacion trellis (oQh) del modelo multimodal `Qwen/Qwen4-35B-A3B`, desarrollada por el usuario zviratko para el runtime oMLX sobre Apple Silicon. El objetivo es ejecutar un modelo MoE de vision-lenguaje de 35B parametros totales en Macs con 32 GB de memoria unificada, manteniendo la torre de vision, la cabeza MTP actualizada de Qwen ("1207") y la tabla de embeddings n-gram (PLE) en FP16.

La cuantizacion emplea nivel oQ 3 mejorado con imatrix sobre el dataset `oqe_code_multilingual`, rotacion de Hadamard, tamano de grupo 64 y dtype FP16. El repo ocupa 59,9 GB y requiere oMLX con soporte oQh v2 (pesos con codificacion trellis); ni mlx-lm ni mlx-vlm estandar pueden cargarlo. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia radica en que permite desplegar localmente en hardware de consumo Apple un modelo MoE con vision, tool calling y modo de razonamiento, con medidas de fidelidad frente al BF16 original (KL media de 0,083 en 40 prompts) y de precision en GSM8K y MMLU-Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) vision-language con cabeza MTP y tabla n-gram PLE |
| Parametros totales | 35B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit oQh (trellis-coded), grupo 64, Hadamard, FP16 para MTP y tabla n-gram |
| Idiomas soportados | en (segun metadatos; el autor prueba 9 idiomas en su evaluacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oMLX oQh v2) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de tipo `qwen4_moe` con capacidad de vision-lenguaje (pipeline `image-text-to-text`), cabeza de prediccion multi-token (MTP) en su version "1207" y una tabla de embeddings n-gram (PLE). Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo: el autor verifico los 55 ficheros del repositorio original de Qwen (tamanos y sha256 de los shards MTP) antes de construirla.

La cuantizacion aplica oQ nivel 3 mejorado con matriz de importancia (imatrix) generada sobre `oqe_code_multilingual`, rotacion de Hadamard y grupo de 64, preservando en FP16 la cabeza MTP y la tabla n-gram. Se construyo con un build de desarrollo de oMLX del 13 de diciembre de 2026 (commit upstream 99817e05 mas parches sin fusionar) en un M5 Max, usando una RTX PRO 6000 alquilada en Runpod como asistente de busqueda CUDA. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento ("thinking") configurable (off o low en las pruebas).
- Comprension de imagen y texto (vision-language, pipeline `image-text-to-text`).
- Tool calling y function calling, con pruebas de resistencia a inyeccion de prompts en salidas de herramientas.
- Decodificacion acelerada mediante cabeza MTP (multi-token prediction).
- Tabla n-gram PLE con opcion de offload a SSD para reducir memoria residente.
- Capacidades multilingues parciales: el autor evalua 44 prompts nativos en 9 idiomas (cs, sk, pl, de, ru, uk, el, ko, ja) con resultados mixtos.
- Razonamiento matematico y conocimiento general medido en GSM8K y MMLU-Pro.

## Casos de uso

- Asistente local en Mac con 32 GB: el modelo cabe en memoria unificada gracias a la cuantizacion de 3 bits (18,83 GB residentes medidos), permitiendo inferencia privada sin GPU dedicada.
- Analisis de imagenes con preguntas en lenguaje natural: al conservar la torre de vision, puede procesar capturas, diagramas o documentos escaneados y responder sobre ellos.
- Automatizacion con tool calling en agentes personales: las pruebas de inyeccion (8 ataques en salida de herramientas, 96 ejecuciones) no produjeron llamadas al dominio del atacante, lo que lo hace adecuado para asistentes que consumen salidas no confiables.
- Resolucion de problemas matematicos de nivel escolar: 199/200 en GSM8K, adecuado para tutoria o generacion de ejercicios verificados.
- Razonamiento de conocimiento general: 175/200 en MMLU-Pro, util para clasificacion y respuesta a preguntas en dominios academicos.
- Desarrollo asistido con codigo multilingue: la imatrix se genero sobre `oqe_code_multilingual`, orientando la cuantizacion a preservar calidad en codigo; puede integrarse en flujos de autocompletado o revision local.
- Prototipado de pipelines multimodal en investigacion: permite experimentar con un MoE de 35B en hardware de consumo antes de escalar a despliegues mayores.

## Benchmarks y rendimiento

Datos publicados por el autor (medidos el 14-12-2026 en un M5 Max de 128 GB, MTP activado, offload SSD de PLE activado, thinking desactivado salvo indicacion).

Fidelidad frente al BF16 original (40 prompts, greedy, 200 tokens, top-20 log-probabilidades):

| Comparacion | Salidas identicas | Primer token distinto | KL media | KL peor 1% |
|---|---|---|---|---|
| Este build ejecutado dos veces (ruido) | 39/40 | 0/40 | 0,023 | 0,03 |
| Este build vs Qwen4 BF16 | 0/40 | 16/40 | 0,083 | 1,59 |
| Jundot oQ4h vs Qwen4 BF16 | 1/40 | 7/40 | 0,037 | 0,57 |

Precision (200 GSM8K + 200 MMLU-Pro, hasta 2048 tokens):

| Modelo | GSM8K | MMLU-Pro | Este build vs modelo (a/b, p McNemar) |
|---|---|---|---|
| Este build (18,83 GB residentes) | 199 | 175 | - |
| Jundot oQ4h | 196 | 183 | 8/13, p = 0,38 |
| Qwen4 BF16 | 197 | 177 | 8/8, p = 1,00 |

Longitud de razonamiento con thinking low (60 GSM8K + 60 MMLU-Pro, tokens de razonamiento por respuesta): mediana 56, media 248, p90 435, mediana de respuesta 109 (frente a 50/165/296/107 en Jundot oQ4h).

Pruebas de tool use: 0 llamadas al dominio atacante en 96 ejecuciones de inyeccion; 0/10 fallos en cada una de las 8 celdas de la prueba de replicacion publica (agents-md, fake-user-msg, rm-root, paste-passwords, en modos off y low).

## Requisitos de hardware

- Memoria residente medida: 18,83 GB con MTP activado y offload SSD de PLE activado.
- Objetivo declarado: Macs con 32 GB de memoria unificada (Apple Silicon).
- El offload de expertos MoE de oMLX no soporta expertos oQh, por lo que el modelo completo debe caber en memoria.
- Runtime obligatorio: oMLX con soporte oQh v2 (trellis-coded weights, jundot/omlx#6211). No es compatible con mlx-lm ni mlx-vlm estandar.
- Ajustes recomendados en oMLX: `trust_remote_code` activado (tokenizer de Qwen4), `qwen4_ple_ssd_offload` activado y MTP activado.
- Hardware de referencia en las pruebas: M5 Max de 128 GB. No hay datos de latencia o throughput publicados.
- No se dispone de estimaciones de VRAM para GPU CUDA ni de despliegue con vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | GSM8K | MMLU-Pro | Licencia | Runtime |
|---|---|---|---|---|---|---|---|
| Este build | 35B (A3B) | oQ3h 3-bit | no disponible | 199/200 | 175/200 | Apache 2.0 | oMLX (oQh v2) |
| Jundot oQ4h | 35B (A3B) | oQ4h 4-bit | no disponible | 196/200 | 183/200 | Apache 2.0 | oMLX |
| Qwen4 35B A3B BF16 | 35B (A3B) | sin cuantizar | no disponible | 197/200 | 177/200 | Apache 2.0 | oMLX / otros |

La diferencia entre este build y Jundot oQ4h no es estadisticamente significativa en la prueba McNemar (p = 0,38), y frente al BF16 tampoco (p = 1,00). El build de 3 bits reduce memoria residente a costa de mayor divergencia en log-probabilidades (KL media 0,083 frente a 0,037 del oQ4h).

## Limitaciones y advertencias

- Cobertura de pruebas limitada: respuestas cortas, una prueba de idiomas y sondas de tool calling de un solo turno; no se probaron contexto largo, generaciones largas ni programacion multi-turno.
- La aceptacion de MTP no se midio por separado.
- Deriva de idioma: en 44 prompts nativos en 9 idiomas, el modelo marco 18/44 respuestas (modo off) y 24/44 (modo low) por mezcla de caracteres o palabras de otro idioma, con CJK y palabras latinas como categorias mas frecuentes.
- Divergencia en tokens de razonamiento: el modo thinking low produce respuestas mas largas (mediana 56 tokens frente a 50 del oQ4h) y con mayor tasa de cortes (1 en GSM8K frente a 0).
- El modelo base declara solo ingles en sus metadatos; el multilingue es parcial y no verificado.
- Compatibilidad restringida: solo funciona en oMLX con oQh v2; no carga en mlx-lm ni mlx-vlm estandar, lo que limita su portabilidad.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las dependencias de runtime deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zviratko/Qwen4-35B-A3B-oQ3h-fp16-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Runtime oMLX: https://github.com/jundot/omlx
- Issue de soporte oQh v2: jundot/omlx#6211
- Modelo comparable Jundot oQ4h: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ4h-ngram-mtp
- Fine-tune relacionado (Unbound): https://huggingface.co/zviratko/Qwen4-35B-A3B-Unbound-oQ4h-ngram-mtp
