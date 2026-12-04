# umarrasydan/meannit-35b

## Resumen

Meannit 35B es un ajuste fino del modelo Qwen3.6-35B-A3B, desarrollado por umarrasydan para Meannit, una aplicación de grabación y resumen de reuniones para macOS. El modelo está especializado en tres tareas concretas: pulido de transcripciones de reuniones, generación de resúmenes estructurados en JSON y redacción de guiones de briefing hablados. Se distribuye exclusivamente en formato GGUF cuantizado para su ejecución local mediante llama.cpp en equipos Apple Silicon con 32 GB o más de memoria unificada.

El modelo parte de una arquitectura MoE (Mixture of Experts) con 34.660.610.688 parámetros totales, heredada de Qwen3.6-35B-A3B, e incorpora capas de atención lineal GatedDeltaNet junto con atención densa. El ajuste se realizó con LoRA de rango 32 sobre 1.729 ejemplos verificados, con un total de 42,33 millones de parámetros entrenables (0,1204% del total). Su relevancia radica en que demuestra un caso de uso muy específico de IA en el dispositivo (on-device) para productividad personal, con métricas de calidad medidas sobre su propio pipeline de producción.

La versión publicada es `meannit-35b-v1-iq4_nl.gguf`, una cuantización mixta que ocupa 18,0 GB en el repositorio y requiere 19,59 GB de RAM residente con una ventana de contexto de 65.536 tokens. El modelo se entrenó en modo no-thinking (`enable_thinking=False`) y está pensado para integrarse en la aplicación mediante la API C de llama.cpp con Flash Attention y caché KV cuantizada en Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención densa y capas de atención lineal GatedDeltaNet (heredada de Qwen3.6-35B-A3B) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | No disponible (el nombre del modelo base indica A3B, pero no se detalla el número exacto de parámetros activos en la información proporcionada) |
| Longitud de contexto | 65.536 tokens (configuración de ejecución en Meannit) |
| Tipos de cuantizacion | IQ4_NL mixta (Q8_0 en embeddings, atención, ssm_out y expertos compartidos; Q6_K en cabeza de salida y capas 34, 38 y 39 de ffn_down_exps; IQ4_NL en el resto de ffn_down_exps; IQ3_S en ffn_gate_exps y ffn_up_exps) |
| Idiomas soportados | Inglés, malayo, indonesio y chino simplificado (según la composición del conjunto de entrenamiento); no se declara una lista oficial de idiomas |
| Licencia | meannit-model-license-1.0 (license: other) |
| Formato de pesos | GGUF (fichero `meannit-35b-v1-iq4_nl.gguf`, 18.027.370.752 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con mezcla de expertos (MoE) que combina atención densa con capas de atención lineal GatedDeltaNet, lo que reduce el coste computacional en secuencias largas. El ajuste fino se aplicó mediante LoRA (rango 32, alpha 32, dropout 0,05, 2 épocas, learning rate coseno de 1e-4, límite de secuencia de 49.152 tokens y pérdida solo sobre el turno del asistente) sobre un conjunto de 1.729 ejemplos verificados de resumen y pulido de transcripciones, generados con profesores de pesos abiertos. Tras el reequilibrado lingüístico quedaron 1.516 ejemplos únicos de entrenamiento, sin solapamiento con los conjuntos de evaluación reservados.

Los adaptadores LoRA se aplicaron a las 310 proyecciones lineales densas de atención, de atención lineal GatedDeltaNet y del MLP compartido, sumando 42,33 millones de parámetros entrenables. Los pesos se fusionaron en CPU, se convirtieron a GGUF en bfloat16 con `convert_hf_to_gguf.py` (commit `d81235049384534c167caea52b85a694f6103d14`, opciones `--no-nextn --outtype bf16`), generando 733 tensores en 40 bloques con 256 expertos enrutados por capa MoE (solo texto). Posteriormente se calculó una matriz de importancia con `llama-imatrix` sobre 94 fragmentos multilingües del split de entrenamiento y se cuantizó con `llama-quantize` usando el diseño mixto descrito en la tabla.

## Capacidades

- Generación de resúmenes estructurados de reuniones en JSON, con soporte de modo de razonamiento (etiquetas think) y un presupuesto de 1.024 tokens de razonamiento.
- Pulido de transcripciones de reuniones, con decodificación greedy y gramática GBNF dispersa que bloquea turnos medidos de 40 o más caracteres.
- Generación de guiones de briefing hablados a partir de resúmenes de reuniones.
- Capacidad multilingüe limitada a inglés, malayo, indonesio y chino simplificado, según la composición del entrenamiento.
- Ejecución offline en el dispositivo mediante llama.cpp, sin dependencia de servicios en la nube.
- Soporte de gramáticas GBNF para restringir la salida y validar formatos.
- Modo thinking configurable: activado para resúmenes y guiones, desactivado para pulido de transcripciones.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Resumen automático de reuniones en macOS: la aplicación graba una reunión, transcribe el audio y pasa la transcripción al modelo, que genera un resumen JSON estructurado con decisiones, asistentes y fechas límite. El contexto de 65.536 tokens permite procesar reuniones largas sin truncar.
- Pulido de transcripciones: el modelo corrige y normaliza transcripciones crudas por chunks de 1.200 tokens con 2 líneas de contexto previo, usando una gramática GBNF que preserva los turnos medidos y descarta muletillas. Es adecuado por su baja tasa de rechazos (2,5% en 40 chunks) y su tasa de edición del 0,0% sobre transcripciones limpias.
- Generación de guiones de briefing hablados: a partir del resumen JSON, el modelo redacta un guion que la aplicación puede convertir a voz para un briefing previo a la reunión. El modo thinking con 1.024 tokens de presupuesto favorece la coherencia del guion.
- Procesamiento por lotes de reuniones grabadas: al ejecutarse offline con llama.cpp, se pueden procesar múltiples transcripciones en local sin coste por token ni envío de datos a terceros, algo relevante para entornos con requisitos de privacidad.
- Integración en herramientas de productividad para equipos hispanohablantes o multilingües: aunque el entrenamiento se centra en inglés, malayo, indonesio y chino, el modelo base Qwen3.6 tiene capacidades multilingües más amplias que podrían aprovecharse con validación previa.
- Prototipado de pipelines de resumen estructurado: la combinación de gramáticas GBNF y salida JSON validable permite usar el modelo como componente de un sistema mayor que necesite extraer decisiones y acciones de texto conversacional.
- Evaluación de modelos on-device en Apple Silicon: sirve como referencia para medir latencia (prefill de 4.066 tok/s y decodificación de 122,5 tok/s en un M5 Ultra) en cargas de trabajo de resumen y pulido.

## Benchmarks y rendimiento

Los benchmarks publicados comparan Meannit 35B (IQ4_NL) con el Qwen3.6-35B-A3B base (UD-IQ4_NL), Meannit 4B (Q8_0) y un Gemma 4 26B-A4B-SFT (Q4_0), ejecutados a través del pipeline real de prompts y parser de Meannit.

| Métrica | Qwen3.6-35B-A3B base (UD-IQ4_NL) | Meannit 4B (Q8_0) | Meannit 35B (IQ4_NL) |
|---|---:|---:|---:|
| Errores estructurales de resumen en 75 reuniones (fast) | 139 | 0 | 6 |
| Etiquetas de hablante desnudas en 75 reuniones estructurales | 116 | 0 | 0 |
| Fugas de idioma en 131 reuniones (en, ms, id, zh) | 20 | 0 | 0 |
| Fechas límite válidas de octubre de 2026 (s_033 a s_042) | 3 de 10 | 3 de 10 | 10 de 10 |
| Parses correctos al primer intento en resumen de calidad en 28 reuniones (b=1024) | 89,3% (25 de 28) | 89,3% (25 de 28, fast) | 100,0% (28 de 28) |
| Errores estructurales de resumen de calidad en 28 reuniones (b=1024) | 43 | 3 (fast) | 11 |
| Rechazos estructurales de pulido en 75 casos (GBNF dispersa) | 0 (plain) | 0 | 0 |
| Rechazos de pulido multichunk en 40 chunks (GBNF dispersa, max_tokens=8192) | 12,5% (5 de 40, plain) | 7,5% (3 de 40, pre-GBNF) | 2,5% (1 de 40) |
| Transcripciones de pulido sin rechazos en 12 ficheros (GBNF dispersa, max_tokens=8192) | 8 de 12 (plain) | 9 de 12 (pre-GBNF) | 11 de 12 |
| Tasa de edición en transcripción limpia | 0,0% | 0,0% | 0,0% |
| RAM residente a 65.536 de contexto en Apple M5 Ultra (KV Q8_0) | 19,59 GB | 6,21 GB | 19,59 GB |
| Velocidad de prefill en Apple M5 Ultra | 3.881 tok/s | 4.934 tok/s | 4.066 tok/s |
| Velocidad de decodificación en Apple M5 Ultra | 125,7 tok/s | 130,5 tok/s | 122,5 tok/s |

Los 6 errores estructurales de resumen de Meannit 35B corresponden a decisiones individuales listadas en trampas de briefing de cero decisiones. Al elevar el `max_tokens` de pulido de 2.048 a 8.192 se eliminaron los dos rechazos por límite de salida en MeetingBank (`qp_03` y `qp_04`), quedando 1 rechazo de alineación de 40 chunks antes del bucle de reintentos de producción. La información proporcionada menciona una evaluación ciega por pares con Opus 5.5 contra oponentes no-Opus, pero los resultados no se detallan.

## Requisitos de hardware

- VRAM/RAM estimada: 19,59 GB residentes con contexto de 65.536 tokens y caché KV en Q8_0; el fichero GGUF ocupa 18,0 GB.
- Equipo objetivo: Macs con 32 GB o más de memoria unificada (Apple Silicon), ejecutando el modelo en la GPU mediante llama.cpp.
- GPU recomendadas: Apple M5 Ultra (medido); no se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 32 GB o más de memoria unificada; no se confirma compatibilidad con GPUs de consumo tipo RTX 4090 en la información disponible.
- Opciones de despliegue: llama.cpp (API C), con Flash Attention activado, caché KV en Q8_0, repeat penalty desactivado (1.0) y límite de salida de 8.192 tokens.
- Latencia y throughput: en Apple M5 Ultra, prefill de 4.066 tok/s y decodificación de 122,5 tok/s con el contexto de producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Meannit 35B (IQ4_NL) | 34.660.610.688 | 65.536 | meannit-model-license-1.0 | GGUF | Especializado en resumen y pulido de reuniones; 100% de parses correctos al primer intento en resumen de calidad |
| Qwen3.6-35B-A3B base (UD-IQ4_NL) | 35B (A3B) | No disponible | No disponible | GGUF | Modelo base sin ajuste; 139 errores estructurales de resumen frente a 6 de Meannit 35B |
| Meannit 4B (Q8_0) | 4B (aprox.) | 4.096 | No disponible | GGUF | Versión ligera para dictado; 6,21 GB de RAM y 130,5 tok/s de decodificación |
| Gemma 4 26B-A4B-SFT (Q4_0) | 26B (A4B) | No disponible | No disponible | GGUF | Ajuste fino alternativo evaluado en el mismo pipeline; resultados no detallados en la información disponible |

## Limitaciones y advertencias

- El modelo está especializado en tareas de reuniones (resumen, pulido y guiones) y no se ha evaluado como modelo de propósito general; su uso fuera de ese dominio puede degradar la calidad.
- Idiomas: el entrenamiento se limita a inglés, malayo, indonesio y chino simplificado; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Riesgo de alucinación: no se documentan medidas específicas de mitigación más allá de las métricas de errores estructurales y la validación por gramática GBNF.
- Sesgos conocidos: no se documentan en la información disponible.
- Licencia: meannit-model-license-1.0 (license: other); es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso comercial, ya que no se detallan los términos.
- El modelo se distribuye únicamente en GGUF cuantizado IQ4_NL; no hay pesos en safetensors ni otras cuantizaciones publicadas.
- Requiere hardware Apple Silicon con 32 GB o más de memoria unificada para el contexto completo; en equipos con menos memoria habría que reducir el contexto o usar la variante Meannit 4B.
- El modo thinking debe gestionarse con cuidado: si el modelo no cierra la etiqueta think en el presupuesto de 1.024 tokens, la aplicación fuerza el cierre en el siguiente límite de carácter UTF-8.
- La información sobre benchmarks incluye una evaluación ciega por pares cuyos resultados no se detallan, por lo que no se puede verificar esa comparación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umarrasydan/meannit-35b
- Modelo base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Meannit 4B: https://huggingface.co/umarrasydan/meannit-4b
- Sitio web de Meannit: https://meannit.com
