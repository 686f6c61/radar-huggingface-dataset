# Trecto/ThinkingCap-Qwen4-35B-A3B-BCQ

## Resumen

ThinkingCap-Qwen4-35B-A3B-BCQ es una cuantización en formato BCQ (BC-250-native Quantization) del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, un fine-tune de Qwen4-35B-A3B desarrollado por BottleCap AI. El modelo base es un transformer MoE de aproximadamente 35.000 millones de parámetros totales con 3.000 millones activos por token (de ahí el sufijo A3B), y ThinkingCap lo ajusta para reducir en un 29 % de media la salida de tokens de razonamiento manteniendo una precisión cercana al modelo original.

La contribución de este repositorio, publicado por Trecto, es exclusivamente el cambio de formato de pesos: no modifica el modelo, solo lo reempaqueta en BCQ, un formato nativo para GPU AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada). El pack ocupa 11,81 GiB de pesos residentes en GPU, más 10,13 GiB de tabla PLE n-gram en host-mmap y una cabeza MTP opcional de 259,7 MiB. Es relevante para quienes despliegan modelos MoE grandes en hardware AMD de gama baja o en placas BC-250 reutilizadas, donde los formatos GGUF estándar no aprovechan la GPU de forma nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet, hyper-connections y PLE (n-gram table) |
| Parametros totales | 20.480.458.752 (según metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible (los benchmarks usan 2K de contexto) |
| Tipos de cuantizacion | BCQ v3.0: expertos enrutados 2,670 bpw, trunk 7,05 bpw, cabeza bucketizada (q8r/nf4b), PLE n-gram table en q4 (opcional q8_0) |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ (no GGUF); requiere runtime PreonStar p36 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 expertos enrutados por capa a lo largo de 40 capas, routers, normas y hyper-connections. ThinkingCap, el fine-tune de BottleCap AI, modifica únicamente las proyecciones de atención q/k/v/o, las proyecciones de entrada/salida de GatedDeltaNet y el experto compartido (cambios de hasta 0,25 % relativo), dejando idénticos los 256 expertos enrutados, routers, normas, hyper-connections, `lm_head`, `embed_tokens`, las tablas PLE n-gram y la cabeza MTP. El objetivo del fine-tune es reducir la verbosidad en tokens de razonamiento (29 % menos de media) sin degradar la precisión.

La cuantización BCQ v3.0 se construyó con calibración y referencias de profesor regeneradas desde los pesos BF16 de ThinkingCap. Usa grupos de escala de 128, escalas de experto en u8 y una cabeza bucketizada donde 72.791 filas calientes permanecen en q8r (28.193 filas que concentran el 99,5 % de la masa eval6 más 44.598 filas para el 99,5 % de la masa en un conjunto de calibración de Wikipedia en 20 idiomas) y 175.529 filas frías pasan a nf4b. La tabla PLE n-gram en q4 es byte-idéntica a la del release base. El formato no es GGUF y solo funciona en PreonStar (commit 4882b3d o posterior, tag bcq-v3.0); binarios anteriores rechazan la cabeza bucketizada al cargar.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking mode), con reducción del 29 % en tokens de razonamiento respecto al modelo base.
- Generación de código y tareas agénticas de código (dominio agentic_code evaluado).
- Matemáticas (dominio math evaluado con PPL y KL).
- Uso de herramientas y function calling (dominio tools evaluado).
- Capacidades multilingües en al menos 8 idiomas declarados (en, zh, pt, es, ja, ko, ru, ar) más multilingüe.
- Decodificación especulativa mediante cabeza MTP opcional (aunque con menor aceptación que en el modelo base).
- Tabla PLE n-gram para memoria de contexto extendida en host-mmap.

## Casos de uso

- Despliegue en placas AMD BC-250: el formato BCQ está diseñado específicamente para esta GPU (40 CUs, 15,34 GiB de memoria unificada), permitiendo ejecutar un MoE de ~20B parámetros con pesos residentes de 11,81 GiB, algo inviable con formatos estándar en ese hardware.
- Asistentes de razonamiento con menor coste de salida: al reducir un 29 % los tokens de pensamiento, ThinkingCap es adecuado para aplicaciones donde la latencia de respuesta y el consumo de tokens importan, como chatbots de soporte técnico o agentes de análisis.
- Generación de código en pipelines agénticos: el dominio agentic_code muestra KL de 0,0598 y top-1 del 92,23 % frente al profesor BF16, lo que lo hace utilizable en tareas de edición de código y uso de herramientas.
- Atención al cliente multilingüe: soporta 8 idiomas declarados con KL de 0,0021 en el conjunto de 7 idiomas (pt/es/zh/ja/ru/ar/ko) respecto a la cabeza completa, adecuado para conversaciones multi-turno en español, portugués, chino, japonés, ruso, árabe y coreano.
- Resolución de problemas matemáticos: el dominio math obtiene PPL de 1,858 en BCQ frente a 1,862 en BF16, con top-1 del 94,63 %, útil para tutores o asistentes de cálculo.
- Investigación en cuantización de MoE: el pack sirve como referencia reproducible para estudiar el impacto de BCQ v3.0 en modelos MoE con expertos enrutados a 2,670 bpw, con métricas KL y top-1 publicadas por dominio.
- Evaluación comparativa de runtimes: permite comparar el rendimiento de PreonStar p36 frente a otros runtimes en hardware AMD, con datos de velocidad publicados (95,9–96,5 t/s sin MTP).

## Benchmarks y rendimiento

Calidad en runtime p36 (eval6, tokens de turno de asistente, profesor BF16 de ThinkingCap, top-4096, K q8_0 / V q4_0):

| Dominio | Tokens | BF16 PPL | BCQ PPL | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,440 | 1,460 | 0,0323 | 97,09 % | 99,93 % |
| agentic_code | 10.013 | 2,430 | 2,447 | 0,0598 | 92,23 % | 99,53 % |
| math | 14.916 | 1,862 | 1,858 | 0,0734 | 94,63 % | 99,83 % |
| chat | 17.080 | 3,083 | 3,103 | 0,0833 | 89,85 % | 99,72 % |
| Todos los tokens de asistente | 47.398 | 2,294 | 2,305 | 0,0694 | 92,68 % | 99,74 % |

Evaluador Torch (bcq_eval6.py, sin cuantización KV en runtime):

| Modelo | KL todos-asistente | Top-1 |
|---|---:|---:|
| ThinkingCap BCQ | 0,0663 | 92,93 % |
| Qwen4-35B-A3B BCQ v2.0/v3.0 (misma receta) | 0,0671 | 92,79 % |

Cabeza bucketizada frente a cabeza q8r completa: KL eval6 de 0,0694 en ambos casos (IC 95 % pareado de la diferencia [−0,0001, 0,0000]); KL en 7 idiomas de 0,0021 con acuerdo top-1 del 99,09 % (pt 0,0015; es 0,0010; zh 0,0034; ja 0,0017; ru 0,0017; ar 0,0018; ko 0,0038).

Velocidad en AMD BC-250 (p36-bench, contexto 2K, 128 tokens, PreonStar 2dd0e50, 2026-12-11, 3 repeticiones intercaladas):

| Decodificación | Qwen4-35B-A3B-BCQ v3.0 | ThinkingCap BCQ |
|---|---:|---:|
| MTP off | 95,7–96,0 t/s | 95,9–96,5 t/s |
| MTP on (--mtp-draft 5 --mtp-margin 1.0) | 150,1–154,0 t/s | 110,9–111,7 t/s |

## Requisitos de hardware

- VRAM estimada: 11,81 GiB de pesos residentes en GPU más 10,13 GiB de tabla PLE n-gram en host-mmap (opcional q8_0) y 259,7 MiB de cabeza MTP opcional. El total del repo es de 46,6 GB.
- GPU objetivo: AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada). El formato BCQ es específico de esta placa.
- No hay datos sobre compatibilidad con GPUs NVIDIA (A100, H100, RTX 4090) ni con GPUs AMD de escritorio; el runtime PreonStar está orientado a BC-250.
- Opciones de despliegue: exclusivamente PreonStar (p36), commit 4882b3d o posterior (tag bcq-v3.0). No es compatible con llama.cpp, Ollama, vLLM ni TGI porque BCQ no es GGUF.
- Latencia y throughput: 95,9–96,5 t/s en decodificación sin MTP y 110,9–111,7 t/s con MTP en BC-250 a contexto 2K, 128 tokens generados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-BCQ | 20,48B (metadatos Hub); 35B-A3B nominal | No disponible (benchmarks a 2K) | KL 0,0694, top-1 92,68 % (eval6); 95,9–96,5 t/s en BC-250 | Apache 2.0 | Hugging Face, requiere PreonStar |
| Qwen4-35B-A3B-BCQ v3.0 | 35B-A3B nominal | No disponible | KL 0,0655 en p36; 95,7–96,0 t/s sin MTP, 150,1–154,0 t/s con MTP | Apache 2.0 | Hugging Face, requiere PreonStar |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (BF16) | 35B-A3B nominal | No disponible | Profesor BF16 de referencia (PPL 2,294 en eval6) | Apache 2.0 | Hugging Face |

La comparativa directa con el pack base Qwen4-35B-A3B-BCQ muestra que ThinkingCap BCQ tiene un KL ligeramente superior en runtime p36 (0,0694 frente a 0,0655) pero inferior en el evaluador Torch (0,0663 frente a 0,0671), diferencia que el autor atribuye a ruido del path de runtime. La ventaja de ThinkingCap es la reducción del 29 % en tokens de salida, que puede compensar la menor velocidad con MTP.

## Limitaciones y advertencias

- El formato BCQ no es GGUF y solo funciona en PreonStar p36 (commit 4882b3d o posterior); binarios anteriores rechazan la cabeza bucketizada al cargar.
- La cabeza MTP no fue reentrenada por ThinkingCap, por lo que la decodificación especulativa acepta menos borradores: 110,9–111,7 t/s frente a 150,1–154,0 t/s del pack base.
- El tiempo hasta la respuesta con ThinkingCap no fue medido directamente en el benchmark, aunque la reducción del 29 % en tokens de salida podría compensar la menor velocidad con MTP.
- No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas publicadas son PPL, KL y top-1/top-5 sobre eval6.
- La longitud de contexto máxima no está especificada; los benchmarks usan 2K.
- El modelo está orientado a hardware AMD BC-250; no hay información sobre despliegue en GPUs NVIDIA ni sobre latencia en otras plataformas.
- Riesgo de alucinación y sesgos: no hay información específica publicada en la model card; aplican los riesgos generales de modelos de lenguaje de este tamaño.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime PreonStar y del hardware BC-250 limita la portabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/ThinkingCap-Qwen4-35B-A3B-BCQ
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Formato BCQ: https://github.com/Trecto34/bcq-quant
- Documentación de hardware BC-250: https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
- Pack base Qwen4-35B-A3B-BCQ: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
