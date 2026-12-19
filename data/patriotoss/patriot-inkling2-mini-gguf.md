# PatriotOSS/Patriot-Inkling2-Mini-GGUF

## Resumen

Patriot-Inkling2-Mini-GGUF es una cuantizacion GGUF del modelo multimodal Inkling 2 Mini (thinkingmachines/Inkling-2-Mini), publicada por PatriotOSS. Se trata de un modelo MoE de 26,4 mil millones de parametros totales con aproximadamente 3,5 mil millones de parametros activos, arquitectura de transformer con bucles (looped transformer) y capacidad de vision y uso de herramientas. El objetivo declarado del proyecto es ofrecer un kit todo-en-uno que permita ejecutar el modelo en GPUs de consumo de 6 y 8 GB de VRAM con contexto de hasta 64K tokens y sin derrame a memoria compartida de Windows (WDDM).

La relevancia del lanzamiento radica en la combinacion de tecnicas de optimizacion: cuantizacion IQ2_XXS con empalme de tensores sensibles a la precision, fusion de un adaptador LoRA de atencion orientado a agentes de programacion (sin sobrecoste en tiempo de ejecucion) y cuantizacion a Q8_0 de tensores de router y control de bucles para liberar VRAM. El repositorio incluye tambien un proyector de vision en Q8_0 y un borrador especulativo DFlash2 que, segun el autor, aumenta la velocidad de decodificacion de codigo un 59 %.

El modelo esta publicado bajo licencia Apache 2.0, con pesos en formato GGUF v3 estandar (711 tensores), compatible con llama.cpp sin modificaciones, LM Studio y Ollama. El repositorio ocupa 9,7 GB y acumula 877 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (looped-MoE), multimodal (image-text-to-text) |
| Parametros totales | 26.070.386.048 (26,4B) |
| Parametros activos | Aproximadamente 3,5B (segun la model card) |
| Longitud de contexto | Hasta 64K tokens en 8 GB de VRAM; 32K en 6 GB; 64K-128K en 12-16 GB+ |
| Tipos de cuantizacion | IQ2_XXS (archivo principal, 9,10 GB); Q8_0 (proyector de vision); Q4_K_M (borrador DFlash2); KV cache Q4_0 o Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (711 tensores estandar) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con mecanismo de bucles (looped transformer), segun la descripcion del autor. El modelo base es thinkingmachines/Inkling-2-Mini, con 26,4B de parametros totales y aproximadamente 3,5B activos por token. Incluye capacidad de vision mediante un proyector multimodal separado (`mmproj-Inkling-2-Mini-Q8_0.gguf`, 0,35 GB) y esta orientado a tareas agenticas y de programacion.

La cuantizacion realizada por PatriotOSS aplica tres tecnicas documentadas en la model card: (1) empalme de tensores sensibles a la precision, partiendo de `oracomputing/Inkling-2-Mini-Ora-GGUF` (2,6 bpw) y sustituyendo `token_embd.weight` y `output.weight` por los de `ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF` para mejorar la fidelidad lexica y de codigo; (2) fusion de un adaptador LoRA de atencion para agentes de programacion (`harness-hub/Inkling-2-Mini-pi-adapted`, rango 32, alpha 64, escala 1.0) sobre 96 tensores de atencion, dequantizados a F32, fusionados y recuantizados a su formato nativo; y (3) cuantizacion a Q8_0 de 168 tensores F32 de router (`ffn_gate_inp.weight`) y control de bucles (`loop_*_ctrl_*.weight`), ahorrando aproximadamente 100 MB de VRAM.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento.
- Generacion y edicion de codigo, incluyendo ediciones multi-argumento.
- Capacidad multimodal de vision (image-text-to-text) mediante proyector Q8_0.
- Soporte de tool calling / function calling con formato OpenAI.
- Comportamiento agentico: multi-step reasoning, absteccion de herramientas cuando no son necesarias y salida JSON estricta.
- Capacidades matematicas y ejecucion de pruebas unitarias de Python (segun la evaluacion del autor).
- Recuerdo de aguja en contexto (needle recall) hasta 4K tokens, segun la evaluacion del autor.
- Decodificacion especulativa opcional con el borrador DFlash2 incluido.

## Casos de uso

- Asistente de programacion local en equipos de desarrollo: el modelo puede ejecutar ediciones de codigo multi-argumento y llamadas a herramientas con salida JSON estricta, integrándose en flujos de trabajo de agentes de codigo que corren sobre una GPU de 8 GB sin depender de la nube.
- Atencion al cliente automatizada en local: con ventana de 64K tokens en 8 GB de VRAM, puede gestionar conversaciones multi-turno con historial extenso y documentacion de referencia sin derrame a memoria compartida.
- Analisis de imagenes en entornos con recursos limitados: el proyector de vision Q8_0 (0,35 GB) permite procesar imagenes junto con texto en GPUs de consumo, util para clasificacion de capturas, extraccion de informacion de documentos escaneados o asistencia visual.
- Pipelines de CI/CD con agentes autonomos: el soporte de tool calling y la capacidad de abstenerse de usar herramientas lo hacen adecuado para tareas de revision de codigo, generacion de parches y ejecucion de pruebas unitarias dentro de un flujo automatizado.
- Prototipado de agentes en portatiles con GPU de 6 GB: el tier Lean IQ2_XXS con contexto de 32K y `k=6` permite desarrollar y depurar agentes localmente antes de desplegarlos en infraestructura mayor.
- Despliegue en servidores con multiples GPUs pequeñas: al ser GGUF estandar compatible con llama.cpp, LM Studio y Ollama, puede servirse con `llama-server` y repartir expertos entre VRAM y RAM del sistema.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye manifiesto SHA-256 y configuraciones de referencia, util para reproducir mediciones de rendimiento y validar cuantizaciones en hardware concreto.

## Benchmarks y rendimiento

Los datos de rendimiento publicados por el autor se midieron en una RTX 4060 de 8 GB con Windows 11 y 32 GB de RAM, partiendo de una linea base de escritorio de 591/8.188 MiB de VRAM.

| Configuracion | Contexto | KV cache | VRAM pico | Margen libre | Prefill ~4K (pp) | Decodificacion de codigo (tg) |
|---|---|---:|---:|---:|---:|---:|
| llama.cpp estandar (8 GB) | 64K | Q4_0 | 6.467 / 8.188 MiB | 1.490 MiB | 562,8 tok/s | 34,5 tok/s |
| Con DFlash2 + vision Q8_0 (8 GB) | 64K | Q4_0 | 7.077 MiB | 880 MiB | 612,6 tok/s | 55,0 tok/s |
| Tier de 6 GB (`k=6`) | 32K | Q4_0 | 5.877 MiB (5,29 GB sobre escritorio) | 2.080 MiB (en 8 GB) | No disponible | 39,2 tok/s |

El autor declara una puntuacion de 10/10 en su "Patriot Agentic Quality Gate", que cubre tool calling de OpenAI, ediciones de codigo multi-argumento, absteccion de herramientas, JSON estricto, matematicas, pruebas unitarias de Python ejecutadas y recuerdo de aguja en 4K. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,9 GB en el tier de 6 GB (contexto 32K, KV Q4_0); 6,5 GB en 8 GB con llama.cpp estandar (contexto 64K); 7,1 GB con DFlash2 y vision activos.
- GPU recomendadas: RTX 4060 de 8 GB (medicion de referencia del autor); GPUs de 6 GB con 16 GB+ de RAM del sistema; GPUs de 12-16 GB o superiores para carga completa en GPU (`-ngl 99`) y contexto de 64K-128K con KV Q8_0.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB y 8 GB con las configuraciones documentadas; en 12-16 GB+ funciona con todos los tensores en GPU.
- Opciones de despliegue: llama.cpp (version igual o superior a b12894, sin modificar), `llama-server`, LM Studio, Ollama.
- Latencia y throughput estimados: prefill de 562,8 tok/s (estandar) o 612,6 tok/s (con DFlash2); decodificacion de codigo de 34,5 tok/s (estandar), 55,0 tok/s (con DFlash2) o 39,2 tok/s (tier de 6 GB).
- El proyector de vision puede mantenerse fuera de VRAM con `--no-mmproj-offload` (0 MiB de VRAM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Patriot-Inkling2-Mini-GGUF | 26,4B totales / ~3,5B activos | 64K en 8 GB; 128K en 12-16 GB+ | Apache 2.0 | GGUF v3 | Cuantizacion optimizada para 6-8 GB con adaptador de agente fusionado |
| oracomputing/Inkling-2-Mini-Ora-GGUF | 26,4B (base) | No disponible | No disponible | GGUF | Fuente de partida de la cuantizacion (2,6 bpw) |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | 26,4B (base) | No disponible | No disponible | GGUF | Fuente de los tensores de embedding y salida empalmados |
| thinkingmachines/Inkling-2-Mini | 26,4B / ~3,5B activos | No disponible | No disponible | No disponible | Modelo base original |

No se dispone de datos de benchmarks comparativos frente a modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ2_XXS (2,6 bpw) implica una perdida de precision significativa respecto al modelo base; el rendimiento en tareas sensibles a la precision numerica o al razonamiento complejo puede degradarse.
- No hay informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones independientes de fidelidad.
- Los idiomas soportados no estan documentados; no se garantiza un rendimiento multilingue equilibrado.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion y las condiciones del modelo base deben verificarse en el repositorio original.
- Las mediciones de rendimiento provienen del propio autor y de un unico hardware (RTX 4060 8 GB, Windows 11); el rendimiento en otras configuraciones puede variar.
- El adaptador LoRA fusionado esta orientado a agentes de programacion; su efecto en otras tareas no esta evaluado de forma independiente.
- El uso de decodificacion especulativa con DFlash2 requiere el borrador incluido y consume VRAM adicional (aproximadamente 610 MiB en la medicion del autor).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PatriotOSS/Patriot-Inkling2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizacion fuente Ora-GGUF: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- Cuantizacion fuente GSQ-RCO-GGUF: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Adaptador LoRA de agente: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
