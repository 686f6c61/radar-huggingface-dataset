# steampunque/gemma-4-12B-it-MP-GGUF

## Resumen

`steampunque/gemma-4-12B-it-MP-GGUF` es una cuantización GGUF de precisión mixta (denominada Q4_E_H) del modelo denso multimodal `google/gemma-4-12B-it` de Google, publicada por el usuario steampunque el 4 de junio de 2026 y actualizada el 24 de diciembre de 2026. El problema que resuelve es el habitual en despliegue local: reducir el peso de un modelo de 12B parámetros hasta unos 7,8 GB de repositorio manteniendo la calidad de un Q4_K_M o ligeramente por encima, mediante asignación de niveles de cuantización distintos por capa en lugar de un esquema uniforme.

La ficha técnica del autor describe la arquitectura base como un transformer denso con entrenamiento por refuerzo y capacidad de visión, que además puede procesar audio e imagen junto con su proyector multimodal (`mmproj`, incluido en el repositorio). El esquema de atención combina ventana deslizante (SWA) con capas de atención completa diezmadas: solo 1 de cada 6 capas usa atención completa, lo que según el autor permite contextos muy largos con un coste de prefill bajo.

Es relevante ahora porque demuestra que un GGUF híbrido de 4 bits puede ejecutarse completamente en una GPU de 12 GB de VRAM con contexto superior a 100.000 tokens, y porque el autor publica datos de velocidad con especulación MTP (multi-token prediction) que alcanzan entre 84 y 153 tokens por segundo en un Core i9-9900K con RTX 4070.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision, audio y texto); atención híbrida SWA + capas de atención completa diezmadas (1 de cada 6) |
| Parametros totales | 12B según el nombre del modelo base; no disponible el desglose verificado (el autor declara 7,43e9 en el fichero cuantizado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Ventana SWA de aproximadamente 204.000 tokens con atención QKV en F16; 256.000 tokens con QKV en Q8_0; el autor informa de pruebas con prompts de más de 100.000 tokens |
| Tipos de cuantizacion | GGUF por capas, todos en variantes K (Q2_K a Q6_K); esquema Q4_E_H: capas 0-43 mayoritariamente Q4_K, capas 44-46 en Q5_K, capa 47 en Q6_K_886, embeddings y tensor de salida en Q6_K |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (incluye fichero `mmproj` para el proyector multimodal) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B-it` es, según la model card del cuantizador, un modelo denso de 12B parámetros con entrenamiento de refuerzo (RL) y capacidad de visión, al que se añade un proyector multimedia que permite procesar audio, imagen y texto para generar salida de texto. El cuantizador remite explícitamente al repositorio de Google para cualquier detalle adicional, por lo que número exacto de tokens de entrenamiento, composición del dataset y método de alineación (RLHF, DPO, RL) no están disponibles en la información proporcionada.

La aportación técnica del repositorio no está en el entrenamiento, sino en la cuantización. El esquema Q4_E_H aplica niveles de cuantización distintos a cada capa mediante la opción `--layer-types-high` de llama.cpp: las primeras capas y las de atención usan combinaciones Q4_K con distintas asignaciones de bits para atención, SSM y bloques FFN (`attn_q`, `attn_k`, `attn_v`, `attn_o`, `ssm`, `ffn`, `ffn_g`, `ffn_u`, `ffn_d`), las capas finales suben a Q5_K y Q6_K, y los embeddings y el tensor de salida se mantienen en Q6_K. El autor evita cuantizaciones IQ para no penalizar el rendimiento en CPU y en GPU antiguas. El resultado es un fichero de 7,43e9 parámetros efectivos, un 0,05B mayor que Q4_K_M.

El modelo soporta modo de razonamiento: por defecto emite las etiquetas think vacías y responde de forma directa; para activar el bloque de razonamiento se debe anteponer el token especial correspondiente en el prompt de sistema. El autor señala que el modelo rinde bien incluso sin bloque de razonamiento. Además se publica un cabezal MTP (multi-token prediction) embebido para decodificación especulativa, recomendado frente a drafters convencionales por eficiencia de memoria y mejor precisión de borrador.

## Capacidades

- Generación de texto, razonamiento y código en un modelo denso de 12B parámetros.
- Capacidad multimodal: visión, imagen y audio como entrada y texto como salida, mediante el fichero `mmproj` incluido en el repositorio.
- Modo de razonamiento opcional activable mediante el token especial en el prompt de sistema; por defecto genera respuestas directas con bloque de pensamiento vacío.
- Contexto muy largo con atención SWA y capas de atención completa diezmadas, validado por el autor con prompts de más de 100.000 tokens.
- Decodificación especulativa con cabezal MTP embebido, con bloques de borrador fijos (ND=3 recomendado para propósito general, ND=8 para código de baja entropía).
- Compatibilidad con endpoints: el repositorio está etiquetado como `endpoints_compatible`.
- Capacidad de autocorrección en respuestas largas: el autor documenta un caso de autocorrección sobre un prompt de 106.000 tokens con muestreo greedy.
- Tool calling / function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- **Inferencia local en GPU de consumo de 12 GB**: el autor confirma que el modelo y el cabezal MTP caben completamente en una GPU con 12 GB de VRAM, lo que permite desplegar un modelo multimodal de 12B en equipos tipo RTX 4070 sin depender de la nube.
- **Análisis de documentos extensos**: con ventana de aproximadamente 204.000 tokens en F16 (256.000 en Q8_0) y prefill rápido gracias a SWA más atención diezmada, es adecuado para resumir, buscar y responder preguntas sobre documentos técnicos de cientos de miles de tokens.
- **Asistente de código y autocompletado con especulación MTP**: con ND=8 el autor mide 153 tokens por segundo en HumanEval sobre un 9900K más RTX 4070, lo que lo hace viable para edición asistida de código en un IDE local con latencias de antes de 10 ms por token.
- **Generación con modo de razonamiento para problemas matemáticos o lógicos**: activando el token especial de razonamiento en el prompt de sistema se obtiene el bloque de pensamiento completo; el autor recomienda ND=3 para prompts generales, donde la precisión de borrador baja a 0,8 y el rendimiento sube hasta 124 tokens por segundo.
- **Procesamiento multimodal de imagen y audio**: con el fichero `mmproj` del repositorio se puede describir imágenes, transcribir audio o razonar sobre flujos multimedia junto con texto, extremo a extremo en local.
- **Atención al cliente y chat multi-turno**: el contexto largo y la velocidad de prefill (aproximadamente 1400 tokens por segundo en batch 128 con QKV F16) permiten mantener conversaciones con historial extenso sin recortar contexto.
- **Evaluación y desarrollo de pipelines de llama.cpp**: el repositorio sirve como referencia práctica de cuantización híbrida con MTP y de atención SWA diezmada, útil para investigadores que quieran reproducir o comparar esquemas de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible. El autor sí publica métricas de perplejidad y de velocidad:

| Metrica | Q4_K_M | Q4_E_H | Comentario |
|---|---|---|---|
| Tamaño del fichero (parámetros efectivos) | 7,38e9 | 7,43e9 | Q4_E_H es 0,05B mayor que Q4_K_M |
| Perplejidad modificada | 14,4 | 13,6 | Métrica de perplejidad modificada del autor; Q6_K en embeddings y salida |

Rendimiento medido en un Core i9-9900K con RTX 4070, cuantización Q4_E_H sin torre multimodal:

| Configuracion | QKV | Ventana NKV | Especulacion | ND | Precision borrador | Gen tps | Prefill tps (batch 128) |
|---|---|---|---|---|---|---|---|
| goldcoin | F16 | ~204k | Ninguna | 0 | — | 54 | ~1400 |
| goldcoin | Q8_0 | 256k | Ninguna | — | — | 47 | ~1100 |
| goldcoin | F16 | ~204k | MTP | 1 | 0,9 | 84 | — |
| goldcoin | F16 | ~204k | MTP | 2 | 0,8 | 106 | — |
| goldcoin | F16 | ~204k | MTP | 3 | 0,8 | 124 | — |
| goldcoin | F16 | ~204k | MTP | 4 | 0,66 | 124 | — |
| humaneval | F16 | ~204k | MTP | 8 | 0,6 | 153 | — |

Recomendaciones del autor: bloque de borrador fijo ND=3 (tandas de borrador de 4) para propósito general, con más de 2x de aceleración en generación, y ND=8 para prompts de código de baja entropía, con aproximadamente 3x de aceleración. Los benchmarks de calidad empleados por el autor son `goldcoin.txt` y `humaneval.txt`, del dataset `steampunque/benchlm`.

## Requisitos de hardware

- **VRAM**: el autor indica que modelo y cabezal MTP caben completamente en una GPU de 12 GB de VRAM. El repositorio pesa 7,8 GB, coherente con un uso situado en la banda de 8 a 12 GB según cuantización QKV (F16 de KV cache o Q8_0) y longitud de contexto. No se proporciona un desglose exacto de VRAM por componente.
- **GPU medidas**: RTX 4070 (12 GB) con Core i9-9900K, ejecutando llama.cpp con servidor especulador MTP.
- **GPU recomendadas**: no disponibles más allá de la homologación sobre RTX 4070. La ausencia de cuantizaciones IQ indica que el autor prioriza compatibilidad con CPU y GPU antiguas, por lo que cabe esperar buen funcionamiento en arquitecturas inferiores a Ada Lovelace, aunque no se aportan datos.
- **Cabida en GPU de consumo**: sí, en GPU de 12 GB o más según el autor.
- **Opciones de despliegue**: llama.cpp (servidor con especulación MTP) es el único runtime documentado por el autor. GGUF es compatible con otros motores, pero no se han reportado pruebas en vLLM, TGI u Ollama.
- **Latencia y throughput**: entre 47 y 153 tokens por segundo en generación según configuración de avance QKV y de especulación; prefill de aproximadamente 1100 a 1400 tokens por segundo en batch 128 para prompts no especulativos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| steampunque/gemma-4-12B-it-MP-GGUF (Q4_E_H) | 12B densa, fichero 7,8 GB | ~204k (F16) / 256k (QKV Q8_0) | PPL modificada 13,6; 54-153 tps con MTP en 9900K + 4070 | apache-2.0 | Hugging Face, 1606 descargas |
| Mismo modelo en Q4_K_M del cuantizador | 12B densa, fichero 7,38e9 efectivos | Depende del runtime | PPL modificada 14,4 | apache-2.0 | Disponible en el mismo repositorio |
| google/gemma-4-12B-it | 12B densa, multimodal | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada (el repo base lo es, pero la licencia publicada por el cuantizador es apache-2.0) | Hugging Face |

No se han identificado en la información proporcionada otros modelos comparables del mismo tamaño y categoría (12B multimodal con contexto largo) con datos verificables.

## Limitaciones y advertencias

- **Ausencia de benchmarks estandarizados**: el autor solo publica perplejidad modificada y velocidad. No hay datos de MMLU, HumanEval estándar, GSM8K ni otras evaluaciones de calidad, lo que dificulta comparar objetivamente con otras cuantizaciones.
- **Perplejidad no estándar**: el autor aclara que su métrica es "perplejidad modificada", definida en una discusión no incluida en la información proporcionada; no debe compararse directamente con perplejidades WikiText convencionales.
- **Precisión de cuantización en 4 bits**: aunque el esquema es híbrido y coloca Q5_K y Q6_K en las capas finales, el grueso del modelo está en Q4_K, por lo que puede haber degradación en tareas sensibles frente al modelo en bf16/fp16.
- **Modo de razonamiento no activado por defecto**: si no se inyecta el token especial de razonamiento en el prompt de sistema, el modelo no rellena el bloque de pensamiento; los usuarios deben gestionar esto explícitamente.
- **Dependencia de llama.cpp con soporte MTP**: la aceleración por especulación requiere un servidor llama.cpp que soporte el cabezal MTP; otros motores no la aprovecharán.
- **Idiomas no documentados**: la model card no lista idiomas soportados, por lo que no puede asumirse cobertura fiable en castellano u otros idiomas.
- **Sesgos y alucinación**: no hay información específica publicada por el cuantizador; hereda los del modelo base `google/gemma-4-12B-it`, no documentados aquí.
- **Verificación de parámetros**: el recuento de parámetros no está verificado; el autor reporta 7,43e9 en el fichero, pero el modelo se etiqueta como 12B. Conviene no inferir tamaño de VRAM directamente a partir del nombre.
- **Licencia**: el repositorio declara apache-2.0. No se ha confirmado si la licencia del modelo base de Google es compatible con ese término, por lo que conviene verificar la licencia original antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/steampunque/gemma-4-12B-it-MP-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset de benchmarks del autor: https://huggingface.co/datasets/steampunque/benchlm
- Prompt `goldcoin.txt` (razonamiento): https://huggingface.co/datasets/steampunque/benchlm/blob/main/goldcoin.txt
- Prompt `humaneval.txt` (código): https://huggingface.co/datasets/steampunque/benchlm/blob/main/humaneval.txt
- Prompt de contexto largo usado en pruebas: https://thireus.com/REDDIT/Qwen3_Runescape_Massive_Prompt.txt
