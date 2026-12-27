# qmint-ai/Ornith-1.5-35B-A3B-GGUF

## Resumen

Ornith-1.5-35B-A3B-GGUF es una cuantización de la serie IQ de QMint (autor `qmint-ai`) sobre el modelo base `ornith-ai/Ornith-1.5-35B-A3B`, un modelo de mezcla de expertos (MoE) de 34.660.610.688 parámetros totales con 3B activos y arquitectura híbrida de 40 capas (30 Gated DeltaNet, 10 de atención GQA) con 256 expertos. El repositorio publica dos variantes GGUF (IQ2_S e IQ2_XXS) diseñadas para ejecutar el modelo en GPUs de 16 GB y Macs Apple Silicon de 16 GB con `llama.cpp` sin modificaciones.

La relevancia de esta publicación radica en la técnica de cuantización: mantiene las proyecciones activas del "Spine" en Q8_0/Q6_K y las 140 puertas de router/DeltaNet en F32, aislando la compresión de 2-3 bits en los 120 tensores de expertos MoE enrutados. Según el autor, esto permite alcanzar calidad de nivel Q8_0 en 12,53 GiB de pesos, con una reducción de KLD de Wiki entre el 47,8 % y el 55,4 % frente a GGUF comparables de la misma horquilla de tamaño. La licencia MIT facilita su uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de 40 capas: 30 Gated DeltaNet + 10 GQA attention, MoE de 256 expertos (qwen35moe / deltanet) |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | 32K verificado en pruebas del autor (con KV cache Q8_0); límite máximo del modelo base no disponible |
| Tipos de cuantizacion | GGUF IQ2_S (12,53 GiB) e IQ2_XXS (9,54 GiB); tensores activos en Q8_0/Q6_K/Q5_K y puertas en F32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (733 tensores, sin capa MTP `blk.40`) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido con 30 capas de Gated DeltaNet (atención lineal de estado recurrente) intercaladas con 10 capas de atención GQA, más 256 expertos en cada capa MoE con aproximadamente 3B de parámetros activos por token. La cuantización de QMint elimina la capa 40 de draft MTP (no usada en inferencia estándar), conserva 252 proyecciones activas del Spine en Q8_0/Q6_K y 140 puertas de router/DeltaNet en F32, y comprime únicamente los 120 tensores de expertos MoE enrutados a IQ3_S, IQ3_XXS, IQ2_S, IQ2_XXS o IQ1_M según la variante.

En IQ2_S (12,53 GiB) se usan 120 tensores Q8_0, 132 Q6_K y 120 tensores MoE repartidos entre 18 IQ3_S, 28 IQ3_XXS y 74 IQ2_S. En IQ2_XXS (9,54 GiB) se emplean 120 Q8_0, 131 Q6_K, 1 Q5_K (embeddings), y 120 tensores MoE con 108 IQ2_XXS y 12 IQ1_M. La calibración del logit se hace con una sola RTX 5090. No se publican en la información disponible datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO/GRPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento mediante etiquetas think activado por defecto (se puede desactivar con `--reasoning-budget 0`).
- Tool calling / function calling: el autor reporta 100/100 en pruebas de tool-call y 5/5 en prueba NIAH (needle-in-a-haystack) a 64K.
- Integración con clientes OpenAI-compatible (OpenCode, Cline, Roo Code, Aider, Hermes) vía `llama-server` en `http://localhost:8080/v1`.
- Capacidad de razonamiento multi-paso orientada a tareas de código y agentes.
- Comprensión de contexto largo con estado DeltaNet compacto: a 32K, el KV cache Q8_0 más el estado DeltaNet añade ~0,39 GiB.
- No hay evidencia en la información disponible de capacidades de visión, audio u otras modalidades.

## Casos de uso

- Asistente de código local: usar IQ2_S en una RTX 5090 o RTX 4090 con 16 GB efectivos y configuración `-ngl 99 -fa on -c 32768 -ctk q8_0 -ctv q8_0`; replicar la configuración de OpenCode apuntando a `localhost:8080/v1` permite autocompletado, refactor y explicación de código sin salida a la nube.
- Agentes de terminal (CLI coding): con `--jinja` y tool calling verificado, se puede conectar a Cline, Aider o Roo Code con 4K de salida y 32K de contexto dentro de una máquina de 16 GB, cubriendo tareas de edición y ejecución de comandos.
- Asistente conversacional local en un Mac de 16 GB: usar IQ2_XXS con `-fa 1 -ctk q8_0 -ctv q8_0` deja 2,07 GiB libres bajo macOS 26.7.3 a 32K y ofrece 36,3 t/s sostenidos en M4 16 GB, suficiente para chat interactivo.
- Atención al cliente o soporte técnico embebido: la ventana de 32K verificada con 5/5 en NIAH 64K permite mantener el histórico de una conversación extensa o pegar manuales de producto sin perder referencias.
- Procesamiento de documentos largos offline: con contexto de 32K y el estado DeltaNet compacto, el modelo puede resumir o extraer información de contratos, fichas técnicas o documentación extensa en un equipo sin GPU dedicada.
- Prototipado de agentes con tool calling en portátil: IQ2_XXS en un Mac o GPU de 12 GB habilita ciclos de depuración rápida de prompts, muestreo y configuración de herramientas sin aprovisionar servidores.
- Razonamiento con presupuesto ajustado: para tareas creativas aplicar `--temp 1.0` y para tareas de razonamiento `--temp 0.6 --top-p 0.95 --top-k 20 --min-p 0.0`, con opción de desactivar el modo think para respuestas rápidas.

## Benchmarks y rendimiento

Datos publicados por el autor en `llama.cpp` CUDA (RTX 5090) y Metal (M4 16 GB / M5 Pro), con configuración de contexto 32K y KV Q8_0:

| Metrica | QM-IQ2_S (12,53 GiB) | QM-IQ2_XXS (9,54 GiB) |
|---|---:|---:|
| Wiki KLD vs Q8_0 | 0,1313 (85,0 % Top-1) | 0,2465 (78,9 % Top-1) |
| 4-Bench (/1240) | 817 (65,9 %) | 780 (62,9 %) |
| Tool-Call / 64K NIAH | 100/100 · 5/5 | 100/100 · 5/5 |
| Prompt eval (pp512) | 10.803,6 t/s (RTX 5090) | 429,4 t/s (M4 16 GB) · no disponible M5 Pro pp512 |
| Generación (tg128) | 279,6 t/s (RTX 5090) | 36,3 t/s (M4 16 GB) · 80,8 t/s (M5 Pro) |

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/RAM para IQ2_S: 12,53 GiB de pesos; cabe en GPU de 16 GB (RTX 5080/5090, RTX 4080, A4000) y en Mac de 24 GB.
- VRAM/RAM para IQ2_XXS: 9,54 GiB de pesos; en M4 16 GB usa 9,77 GiB Metal / 10,11 GiB RSS a 32K con KV Q8_0.
- Cabe en GPU consumer: sí; el autor lo valida en 16 GB y 12 GB efectivos.
- Opciones de despliegue: `llama.cpp >= b8149`, `llama-server`, LM Studio (búsqueda por `qmint-ai/Ornith-1.5-35B-A3B-GGUF`), Ollama con build compatible con `qwen35moe` (`ollama run hf.co/qmint-ai/Ornith-1.5-35B-A3B-GGUF:IQ2_S`), y cualquier cliente OpenAI-compatible.
- Throughput verificado: 279,6 t/s de generación con IQ2_S en RTX 5090; 36,3 t/s (IQ2_XXS) en Mac mini M4 16 GB y 80,8 t/s en M5 Pro.
- Opción alternativa para Mac de 24 GB+: build MLX 3-bit del mismo autor (`qmint-ai/Ornith-1.5-35B-A3B-MLX-3bit`), 14,37 GiB, 74,3 t/s en M5 Pro.
- Se recomienda `--jinja`, `-fa on`, `-ctk q8_0 -ctv q8_0`, y `add_bos_token=false` ya está incrustado en el GGUF.

## Comparativa con modelos similares

| Modelo | Tamaño | Arquitectura | Precisión efectiva | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B QM-IQ2_S | 12,53 GiB | MoE híbrido (35B/3B activos) | Q8_0-tier KLD 0,1313 | MIT | 733 tensores, Spine en Q8_0/Q6_K |
| Ornith-1.5-35B-A3B QM-IQ2_XXS | 9,54 GiB | MoE híbrido (35B/3B activos) | KLD 0,2465 (78,9 % Top-1) | MIT | Para 16 GB Mac / 12 GB GPU |
| bartowski Ornith-1.5-35B-A3B GGUF (9,5-13 GiB) | 9,5-13 GiB | MoE híbrido | Menor (retiene `blk.40`, comprime Spine a Q2_K/Q3_K/Q4_K) | MIT (hereda del base) | 753 tensores |
| mudler APEX-I-Mini | 12,54 GiB | MoE híbrido | Menor (sin Spine Q8_0; 281 tensores Spine en Q3_K/Q4_K) | MIT (hereda) | 733 tensores, sin `blk.40` |
| QMint Ornith-1.5-35B-A3B MLX-3bit | 14,37 GiB | MoE híbrido (MLX) | 18,8 % menor KLD que MLX-4bit oficial | MIT | 74,3 t/s en M5 Pro |

No se dispone de datos de benchmarks estandarizados para estos modelos en la información disponible, por lo que la comparativa se basa en tamaño, KLD y precisión efectiva reportados por el autor.

## Limitaciones y advertencias

- La variante IQ2_XXS reduce KLD hasta 0,2465, lo que implica pérdida apreciable de calidad frente al BF16 original y frente a Q8_0; para tareas sensibles se recomienda IQ2_S o una cuantización mayor.
- Los benchmarks provienen del autor y se centran en Wiki KLD, 4-Bench y pruebas propias (tool-call, NIAH); no hay evaluación independiente en MMLU, HumanEval ni GSM8K.
- No hay información sobre la composición del dataset del modelo base, lo que dificulta auditar sesgos o cobertura lingüística.
- La model card no especifica idiomas soportados; no asumir multilingüismo sin evaluar.
- El modo thinking está activado por defecto y, si no se ajusta el presupuesto de razonamiento, aumenta la latencia en consultas simples.
- La eliminación de la capa `blk.40` (MTP) implica que no se aprovecha decodificación especulativa nativa; usar un GGUF con esa capa si se requiere.
- Al ser una cuantización de 2-3 bits sobre los expertos, el comportamiento puede degradarse en tareas de razonamiento matemático o generación de código de alta precisión.
- La licencia MIT cubre tanto el modelo base como la cuantización, pero las herramientas de `llama.cpp` y los clientes externos tienen sus propias licencias.
- Para modelos con contexto superior a 32K, el autor no ha verificado calidad ni latencia en esa zona.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qmint-ai/Ornith-1.5-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Cuantización MLX 3-bit del mismo autor: https://huggingface.co/qmint-ai/Ornith-1.5-35B-A3B-MLX-3bit
- `llama.cpp` (run Llama): https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
- OpenCode (cliente CLI compatible): https://opencode.ai
- Configuración JSON de ejemplo en OpenCode: https://opencode.ai/config.json
- Herramienta de descarga: `hf download` (Hugging Face CLI)
