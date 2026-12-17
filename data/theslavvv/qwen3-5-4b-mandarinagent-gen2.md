# TheSlavvv/Qwen3.5-4B-MandarinAgent-Gen2

## Resumen

Qwen3.5-4B-MandarinAgent-Gen2 es un fine-tune LoRA (QLoRA de 4 bits, fusionado a escala 1.0) del modelo abliterado huihui-ai/Huihui-Qwen3.5-4B-abliterated, que a su vez deriva de Qwen/Qwen3.5-4B. Lo desarrolla el usuario TheSlavvv y su objetivo es reforzar las capacidades de agentic y tool calling (esquemas JSON, llamadas dependientes, secuenciales y paralelas, recuperación de errores) y la automatización de Windows 10/11, manteniendo cierta capacidad general y de código mediante filas de replay.

El modelo es un transformer híbrido de atención de Qwen3.5 con 4B de parámetros y una ventana de contexto configurada de 262.144 posiciones. La arquitectura combina 8 capas de atención completa y 24 capas de atención lineal; el adaptador LoRA solo modifica las capas de atención completa y sus bloques MLP (r=8, alpha=16, dropout=0.05), dejando intactas las 24 capas de atención lineal. Se entrenó durante 1 época sobre el dataset v4.1 (9.951 filas, no publicado) con 1.217 pasos de optimizador.

Su relevancia radica en que documenta de forma explícita un compromiso medido: gana capacidad de tool calling (15 válidas / 13 correctas de 100 frente a 0/0 del base) y mejora en general y MMLU, pero pierde 9,15 puntos porcentuales en HumanEval (78/164 frente a 93/164, McNemar p=0.028). El autor declara que no supera la puerta estricta de no inferioridad y que el base 4B sigue siendo el fallback cuando se exige paridad en benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 hybrid-attention transformer (8 capas de atención completa + 24 capas de atención lineal), base multimodal |
| Parametros totales | 4B (según nombre y model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 posiciones en la config; los límites prácticos dependen del runtime y la VRAM |
| Tipos de cuantizacion | Q4_K_M GGUF incluido en el repo; el fine-tune se hizo con QLoRA 4-bit; los safetensors se distribuyen en BF16 |
| Idiomas soportados | Inglés (en); el autor aclara que no se entrenó ni evaluó con datos en chino pese al nombre "MandarinAgent" |
| Licencia | Apache 2.0 (con archivos LICENSE, NOTICE y TRADEMARK.md) |
| Formato de pesos | Safetensors BF16 (multimodal, sin cabecera MTP) y GGUF Q4_K_M (solo texto, sin tensores de visión) |
| Metodo de fine-tuning | QLoRA (4-bit) fusionado en el checkpoint abliterado, escala de merge 1.0 |
| LoRA | r=8, alpha=16, dropout=0.05; solo atención completa y MLP de las 8 capas de atención completa |
| Cabecera MTP | No incluida (mtp_num_hidden_layers=0); generación estándar |
| Tamano del repo | 11,8 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer híbrido que alterna 8 capas de atención completa con 24 capas de atención lineal, y que en su versión original es multimodal (pipeline image-text-to-text). Sobre la variante abliterada de huihui-ai se aplicó un QLoRA de 4 bits que únicamente toca las capas de atención completa y sus MLP; las 24 capas de atención lineal no se modifican. El adaptador final (checkpoint-1217, 100 % de los pasos) se fusionó a escala 1.0, por lo que el objetivo agentic domina el comportamiento resultante.

El entrenamiento usó el dataset v4.1, no publicado, con 9.734 filas de entrenamiento y 217 de validación (9.951 en total). Es una ampliación aditiva de v4 con 951 filas nuevas: 280 de planificación, 222 de Java difícil, 234 de Rust difícil y 215 de llamadas a herramientas de OpenCode. La mezcla declarada es 20,19 % agentic, 41,37 % replay, 55,33 % coding y 10,72 % general (las filas pueden llevar varias etiquetas). La receta fue 1 época, learning rate 3e-6, max_length 1280, batch 1 con acumulación de gradiente 8 (batch efectivo 8), semilla 42 y 1.217 pasos de optimizador. Los objetivos concretos fueron esquemas JSON de herramientas con formato canónico `tools`/`calls`, llamadas dependientes, secuenciales y paralelas, recuperación de errores, planificación multi-paso con verificación y rollback, y automatización de Windows 10/11 (PowerShell, servicios, lectura de registro, reglas de firewall, winget, tareas programadas, diagnóstico de disco y actualizaciones). No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento general, con mejora medida en el conjunto general (32/40 frente a 29/40 del base) y en MMLU-100 v3.1 (68/100 frente a 61/100).
- Tool calling / function calling: esquemas JSON, formato canónico `tools`/`calls`, llamadas dependientes, secuenciales y paralelas, y recuperación de errores. Es la capacidad más reforzada (15 válidas / 13 correctas de 100 frente a 0/0 del base).
- Planificación multi-paso con verificación y rollback, orientada a flujos agénticos.
- Automatización de Windows 10/11: PowerShell, servicios, lectura del registro, reglas de firewall, winget, tareas programadas y diagnóstico de disco y actualizaciones.
- Generación de código en Python, Java y Rust, aunque con una regresión documentada en HumanEval y paridad en Rust.
- Capacidad multimodal en los safetensors BF16 (pipeline image-text-to-text); el GGUF Q4_K_M es solo texto y no incluye tensores de visión.
- Estilo de respuesta heredado del base abliterado: sin rechazos ni moralización añadidos.
- Multilingüe: no disponible; el modelo es inglés-céntrico y no se entrenó ni evaluó en chino.

## Casos de uso

- Orquestación de agentes con tool calling: el modelo puede emitir llamadas JSON a herramientas externas, encadenar llamadas dependientes y recuperarse de errores de esquema, lo que lo hace adecuado como planificador de bajo coste en pipelines agénticos donde el presupuesto de VRAM es reducido.
- Automatización de estaciones Windows: generación de scripts de PowerShell, consultas al registro, creación de reglas de firewall, gestión de servicios y tareas programadas mediante winget, un nicho poco cubierto por modelos generalistas.
- Asistente de operaciones y soporte técnico en Windows: diagnóstico de problemas de disco y actualizaciones con respuestas multi-turno, aprovechando la ventana de 262.144 posiciones para incluir logs extensos en el contexto.
- Planificación multi-paso con verificación: descomposición de tareas en subtareas con comprobación de resultados y rollback, útil en agentes que ejecutan acciones con efectos laterales.
- Generación de código en pipelines de CI/CD: con HumanEval en 78/164 y paridad en Rust (44/156), es viable para tareas de autocompletado y generación de pruebas en proyectos donde la regresión en Python es aceptable.
- Clasificación y extracción estructurada: el ajuste en esquemas JSON permite usarlo para extraer campos de documentos y emitir salidas estrictamente conformes a un esquema.
- Evaluación comparativa de técnicas de abliteración y fine-tuning agéntico: al publicar benchmarks con tests de McNemar e intervalos de confianza, sirve como caso de estudio reproducible de compromisos entre capacidades.

## Benchmarks y rendimiento

Evaluación local congelada, mismo runtime llama.cpp y cuantización Q4_K_M para el base y ambas generaciones. HumanEval 164 (pass@1 con tests unitarios), MultiPL-E Java 158 y Rust 156 (compilación + aserciones), tool-call 40, tool_100 (100 tareas con esquema canónico bloqueado por hash), general 40 y MMLU-100 v3.1.

| Benchmark | Base 4B | Gen 1 | Gen 2 (este modelo) |
|---|---:|---:|---:|
| HumanEval pass@1 (164) | 93 | 89 (−2,44 pp; p=0,557) | 78 (−9,15 pp; p=0,028) |
| Java compile+assert (158) | 48 | 46 (−1,27 pp; p=0,839) | 46 (−1,27 pp; p=0,851) |
| Rust compile+assert (156) | 44 | 44 (0,00 pp; p=1,0) | 44 (0,00 pp; p=1,0) |
| Tool válidas / correctas (40) | 1 / 0 | 2 / 1 | 2 / 1 |
| Tool válidas / correctas (100) | 0 / 0 | 2 / 2 | 15 / 13 |
| General (40) | 29 | 30 (+2,5 pp; p=1,0) | 32 (+7,5 pp; p=0,375) |
| MMLU-100 v3.1 (100) | 61 | 61 (0; p=1,0) | 68 (+7; p=0,065) |

Intervalos de confianza del 95 % por bootstrap emparejado para Gen 2: HumanEval [−16,46, −1,83] pp, Java [−7,59, +5,06] pp, Rust [−4,49, +4,49] pp, general [−2,5, +17,5] pp. La regresión en HumanEval es estadísticamente significativa (McNemar p=0,028) y se acepta como compromiso documentado a cambio de la mejora en tool calling y en general/MMLU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa del propio autor, los límites prácticos de contexto dependen del runtime y la VRAM; el repo incluye una cuantización Q4_K_M pensada para reducir el consumo.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible; el autor no especifica modelos concretos de GPU.
- Opciones de despliegue: llama.cpp (runtime usado en la evaluación con Q4_K_M), transformers (librería declarada), GGUF como formato de despliegue; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling (100) | HumanEval (164) | Licencia |
|---|---|---:|---:|---:|---|
| Qwen3.5-4B-MandarinAgent-Gen2 (este) | 4B | 262.144 | 15 válidas / 13 correctas | 78 | Apache 2.0 |
| Qwen3.5-4B-MandarinAgent-Gen1 | 4B | 262.144 | 2 válidas / 2 correctas | 89 | Apache 2.0 |
| Huihui-Qwen3.5-4B-abliterated (base) | 4B | 262.144 | 0 válidas / 0 correctas | 93 | Apache 2.0 |
| Qwen/Qwen3.5-4B (original) | 4B | 262.144 | no disponible | no disponible | Apache 2.0 |

La comparativa se limita a la familia derivada del mismo base, ya que la información proporcionada no incluye benchmarks de otros modelos de 4B de terceros.

## Limitaciones y advertencias

- Regresión significativa en HumanEval: 78/164 frente a 93/164 del base (−9,15 pp, McNemar p=0,028). El autor recomienda el base 4B cuando se exige paridad en benchmarks.
- No supera la puerta estricta de no inferioridad original: falla estricto en HumanEval y Java, y no inferioridad solo en HumanEval.
- El nombre "MandarinAgent" es el nombre del proyecto y no implica capacidad en mandarín o chino; el modelo es inglés-céntrico y no se entrenó ni evaluó con datos en chino.
- Es un derivado modificado, no el modelo original de Qwen; conviene revisar LICENSE, NOTICE y TRADEMARK.md antes de uso comercial.
- El dataset v4.1 no es público (9.734 train / 217 valid), por lo que la reproducibilidad del entrenamiento está limitada.
- El adaptador LoRA se fusionó a escala 1.0 y el objetivo agentic domina: el comportamiento puede desviarse del base en tareas generales no cubiertas por las filas de replay.
- Capacidad multimodal solo en los safetensors BF16; el GGUF Q4_K_M es únicamente de texto y no incluye tensores de visión.
- Sin cabecera MTP (mtp_num_hidden_layers=0): no hay decodificación especulativa con cabecera MTP, solo generación estándar.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; el modelo hereda el estilo sin rechazos del base abliterado, lo que reduce las salvaguardas de contenido.
- Contexto de 262.144 posiciones configurado, pero los límites prácticos dependen del runtime y la VRAM; no hay mediciones publicadas de rendimiento en contextos largos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheSlavvv/Qwen3.5-4B-MandarinAgent-Gen2
- Generación anterior (Gen 1): https://huggingface.co/TheSlavvv/Qwen3.5-4B-MandarinAgent-Gen1
- Modelo intermedio abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Autor del fine-tune: https://huggingface.co/TheSlavvv
