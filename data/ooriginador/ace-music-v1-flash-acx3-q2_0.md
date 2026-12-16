# Ooriginador/ACE-Music-V1-Flash-ACX3-Q2_0

## Resumen

ACE-Music-V1-Flash-ACX3-Q2_0 es un modelo de generacion de musica a partir de texto (text-to-music) publicado por el usuario Ooriginador en Hugging Face. Se trata de una version cuantizada en formato Q2_0 (ternario de 1,58 bits, con grupos de 64) del modelo base ACE-Music-V1-Flash, que a su vez deriva de un Qwen3.5-2B con configuracion de bucle (looped) [8,8,8] y capas GatedDeltaNet. El objetivo del modelo es planificar y generar representaciones musicales (planes YAML con bpm, compas, tonalidad y caption, y tokens musicales) que despues se convierten en audio mediante el pipeline completo de ACE-Music.

La relevancia de esta publicacion radica en su enfoque de cuantizacion agresiva: combina cuantizacion ternaria con embeddings en Q8_0, una pipeline propia denominada ACX-03 con cuantizacion ponderada por activaciones (H-Opt) y proteccion de capas criticas (FP Surgery). El resultado es un modelo de aproximadamente 1.952 millones de parametros en metadatos del Hub que ocupa 1,22 GB en disco y puede ejecutarse en GPU de gama de entrada con unos 2,5-4 GB de VRAM.

El modelo se distribuye bajo licencia Apache-2.0, con terminos adicionales de ACE-Music, y esta orientado a desarrolladores que necesitan generar musica de forma local en hardware modesto, sacrificando algo de fidelidad frente a la version BF16 a cambio de una compresion de 3,2x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-2B Looped [8,8,8] con GatedDeltaNet y orthoinj; 24 capas fisicas (32 logicas con loop depth=2) |
| Parametros totales | 1.952.634.688 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_0 (ternario 1,58 bits, g=64) con embeddings y lm_head en Q8_0; export GGUF v3 |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 (con terminos de licencia ACE-Music adicionales) |
| Formato de pesos | GGUF v3 (q2_0_q8emb); configuracion y tokenizer en formato transformers |

Datos adicionales de arquitectura: hidden size 2048, intermediate size 6144, 16 cabezas de atencion con 8 cabezas KV, vocabulario de 32.768 tokens musicales mas texto, configuracion de bucle con ortho_eps=1e-6 y profundidades 1/2/3.

## Arquitectura y entrenamiento

El modelo parte de ACE-Music-V1-Flash, descrito por el autor como un Qwen3.5-2B con bucle [8,8,8] y orthoinj. La arquitectura combina capas de atencion lineal GatedDeltaNet (con parametros de recurrencia g y beta en `in_proj_a` e `in_proj_b`) con una configuracion de bucle que da lugar a 32 capas logicas a partir de 24 capas fisicas. El vocabulario esta especializado en 32.768 tokens musicales junto con tokens de texto, lo que permite al modelo emitir tanto planes estructurados como representaciones musicales tokenizadas.

La cuantizacion se ha realizado mediante la pipeline ACX-03 Track 1 (ark-compact), que integra dos tecnicas principales. Por un lado, H-Opt, una cuantizacion ponderada por activaciones que calcula una escala optima en forma cerrada por cada grupo de 64, ponderada por E[X²] estimado sobre 16 prompts musicales reales, con un solver O(g log g). Por otro, FP Surgery, que mantiene en precision completa (FP) las capas criticas: embeddings, lm_head, normalizaciones, parametros de recurrencia de GatedDeltaNet, y las capas 0, 7 y 23 (entrada, frontera de entrada al bucle y salida del bucle). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de planes musicales estructurados en YAML con claves bpm, time_signature, key y caption a partir de una descripcion textual.
- Generacion de tokens musicales que alimentan el pipeline completo de ACE-Music (DiT, Drafter y Decoder) para producir audio.
- Comprension de prompts de estilo musical detallados (genero, instrumentacion, dinamica, estructura).
- Soporte multilingue declarado (en, multilingual), aunque el ejemplo de uso de la model card esta en ingles.
- Modo de generacion determinista (do_sample=False) y con cache de KV, orientado a inferencia reproducible.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta vision ni audio de entrada; la entrada es texto y la salida son planes y tokens musicales.

## Casos de uso

- Generacion local de musica en equipos modestos: el modelo cabe en unos 2,5-4 GB de VRAM, por lo que puede ejecutarse en GPUs de gama de entrada como la AMD RX 6600M o tarjetas consumer similares, permitiendo prototipos de composicion sin depender de la nube.
- Planificacion musical automatizada: dado un prompt de estilo, el modelo produce un plan YAML con bpm, compas, tonalidad y caption que puede consumirse por un modulo de sintesis o por un pipeline de generacion de audio posterior.
- Integracion en el pipeline ACE-Music completo: el modelo actua como planificador y generador de tokens musicales dentro de la cadena Plan -> ABC -> Music Tokens -> Audio, que requiere los componentes DiT, Drafter y Decoder del proyecto ACE-Music.
- Investigacion en cuantizacion ternaria: sirve como caso de estudio reproducible de cuantizacion Q2_0 con H-Opt y FP Surgery, con metricas publicadas frente a BF16 (cosine similarity 0,82, KL 4,28, top-1 85,2%).
- Prototipado de herramientas de composicion asistida: el modelo puede generar variaciones de planes musicales para un mismo prompt cambiando parametros de muestreo, util en aplicaciones de ideacion musical.
- Despliegue en entornos con restricciones de memoria: al ocupar 1,22 GB en GGUF y requerir 8 GB de RAM de sistema como minimo, es adecuado para portatiles o servidores de baja capacidad.
- Educacion y demostraciones: el formato YAML de salida y la licencia Apache-2.0 facilitan su uso en talleres y cursos sobre generacion musical con modelos de lenguaje.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor | Referencia |
|---|---|---|
| Cosine Similarity (vs BF16) | 0,82 | +57% frente a PTQ |
| KL Divergence (vs BF16) | 4,28 | -56% frente a PTQ (9,85) |
| Top-1 Accuracy | 85,2% | frente a ~0% de PTQ |
| Top-5 Accuracy | 91,8% | frente a ~40% de PTQ |
| Compression Ratio | 3,2x | tamano 1,22 GB |
| Dataset | WildSongBench | tarea text-to-music |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en la RX 6600M segun el autor; minimo 3 GB y recomendado 4 GB con cache KV.
- GPU recomendadas: AMD RX 6600M (gfx1030) como minimo; AMD serie 7000 como recomendada. No se documentan requisitos para GPU NVIDIA, aunque el modelo es compatible con transformers y podria ejecutarse en tarjetas NVIDIA con VRAM suficiente.
- Cabe en GPU consumer: si, en tarjetas con al menos 3-4 GB de VRAM.
- RAM de sistema: 8 GB minimo, 16 GB recomendado; CPU de 4 nucleos minimo, 8+ recomendado.
- Opciones de despliegue: transformers con trust_remote_code=True; el archivo GGUF v3 permite su uso con motores compatibles con GGUF (el autor no detalla vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Music-V1-Flash-ACX3-Q2_0 | 1.952 M (metadatos Hub) | no disponible | Q2_0 + Q8_0 embeddings | Apache-2.0 + terminos ACE-Music | Hugging Face (0 descargas, 0 likes) |
| ACE-Music-V1-Flash (base BF16) | ~2B (Qwen3.5-2B) | no disponible | BF16 | Apache-2.0 + terminos ACE-Music | Referenciado por el autor |
| Qwen3.5-2B | ~2B | no disponible | BF16 y cuantizaciones estandar | Apache-2.0 (segun el autor) | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de generacion musical de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion ternaria Q2_0 introduce perdida de fidelidad frente a BF16: cosine similarity de 0,82 y KL de 4,28, lo que puede degradar la calidad musical en prompts complejos.
- El modelo no genera audio por si solo: requiere el pipeline completo de ACE-Music (DiT, Drafter, Decoder) para convertir planes y tokens musicales en audio.
- No se documenta la longitud de contexto, lo que limita la planificacion de piezas largas o conversaciones multi-turno.
- El soporte multilingue esta declarado pero no se aportan evaluaciones por idioma; el ejemplo de uso es en ingles.
- La licencia Apache-2.0 se combina con terminos adicionales de ACE-Music, por lo que el uso comercial debe revisarse contra esos terminos.
- Riesgo de alucinacion en la generacion de planes YAML: el modelo puede producir parametros musicales incoherentes (bpm fuera de rango, tonalidades invalidas) que el pipeline posterior debe validar.
- El repositorio tiene 0 descargas y 0 likes, y los benchmarks no estan verificados, por lo que la madurez y el soporte de la comunidad son limitados.
- El modelo depende de trust_remote_code=True en transformers, lo que implica ejecutar codigo remoto y requiere revision de seguridad en produccion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Ooriginador/ACE-Music-V1-Flash-ACX3-Q2_0
- Repositorio ACE-Music-V1-Flash: https://github.com/ACE-Music/ACE-Music-V1-Flash
