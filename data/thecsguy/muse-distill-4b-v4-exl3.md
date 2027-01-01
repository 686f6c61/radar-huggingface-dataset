# thecsguy/Muse-Distill-4B-V4-EXL3

## Resumen
Muse-Distill-4B-V4-EXL3 es una cuantización nativa en formato EXL3 del modelo de razonamiento Muse 4B V4, derivado a su vez de `Qwen/Qwen3-4B-Thinking-2507` mediante destilación y ajuste fino del autor `thecsguy`. Su objetivo es ejecutar razonamiento en cadena (chain-of-thought) y conocimiento especializado directamente en dispositivos con memoria limitada, en concreto Apple Silicon e iOS mediante Metal 4 NAX y el runtime Loopy.

El paquete ocupa 1,888 GiB en pesos atados con cuantización EXL3 K4 a 4,000 bits por peso y se acompaña de un borrador especulativo DFlash-2 de 3 capas en GGUF Q3_K-MIX de 112,55 MiB. El author reporta entre 100 y 130 tok/s de generación en Apple Silicon, con picos de 190,6 tok/s, consumiendo 2,09 a 2,21 GiB de memoria GPU.

Su relevancia actual radica en demostrar que un modelo de 4B destilado y cuantizado agresivamente puede mantener rendimiento competitivo en matemáticas, código Python y Rust, y preguntas de especialidad médica/científica, todo ello con un tamaño de descarga de 2,1 GB y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 con embeddings atados (`tie_word_embeddings: true`), cuantizado en EXL3 K4 |
| Parametros totales | 248.918.784 (metadatos del Hub); modelo base de 4B declarado por el autor |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 K4 (4,000 bpw, 253/253 capas K4, sin K1.5 ni HAD128_IQ2_XXS); drafter DFlash-2 en GGUF Q3_K-MIX |
| Idiomas soportados | No disponibles en los metadatos del Hub |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3) y GGUF (borrador especulativo) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen3-4B-Thinking-2507` con embeddings atados para reducir el recuento de pesos y optimizar la memoria. La distribución EXL3 K4 emplea un esquema de cuantización de bloques a 4,000 bits por peso con todas las capas (253 sobre 253) en configuración K4, sin capas K1.5 ni formatos HAD128_IQ2_XXS, lo que según el autor permite mantener precisión en razonamiento y código. La cuantización se calibró con datos de chain-of-thought de seis dominios con ventana de 512 tokens y contexto de 2048 tokens.

El entrenamiento descrito en la model card incluye destilación con GKD de logits dispersos Top-64, calibración R-Tuning on-policy de autoconocimiento, RLVR con Dr.GRPO alineado con evaluaciones en seis dominios (matemáticas, Python, Rust verificado con `rustc`, instrucciones, preguntas de especialidad y hechos fríos), entrenamiento de identidad Muse con pérdida de entropía cruzada pura, y soup de pesos guiado por Pareto. Se acompaña de un borrador especulativo DFlash-2 de 3 capas entrenado con KL on-policy, que habilita decodificación especulativa dentro del runtime Loopy.

## Capacidades
- Generación de texto con razonamiento en cadena (cadena de pensamiento, etiquetas think) y modo de respuesta directa.
- Resolución de problemas matemáticos cuantitativos (GSM8K, MATH-500).
- Generación y ejecución de código Python validado en ejecución (`exec`).
- Generación de código Rust validado con `rustc --test`.
- Respuesta a preguntas de especialidad médica y científica (MedQA, ARC-C, SciQ).
- Razonamiento de opción múltiple tipo MMLU-Pro.
- Recuperación de hechos sin contexto (trivia, NQ, SimpleQA), con capacidad declarada de abstención (13%).
- Identidad consistente del modelo (Muse) verificada en 8 sondas con 4 prompts de sistema según el autor.
- Decodificación especulativa mediante borrador DFlash-2 para aceleración en runtime Loopy.
- Despliegue orientado a Apple Silicon y iOS (Metal 4 NAX).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso
- Asistente de razonamiento offline en iPhone y iPad: el tamaño de 1,888 GiB en EXL3 y el runtime Loopy permiten ejecutar el modelo íntegramente en Metal 4 NAX dentro de 2,1 a 2,2 GiB de VRAM, útil para aplicaciones de notas, resolución de dudas o tutoría sin conexión a red.
- Tutor de matemáticas de bachillerato: el 90% en GSM8K y 76% en MATH-500 reportados por el autor permiten integraciones de apoyo a ejercicios escolares, especialmente si se desea cadena de pensamiento visible y un consumo mínimo de memoria.
- Generación de código Python en entornos locales: un 80% en tareas Python evaluadas con ejecución, con 97,4% anti-repetición global reportado, permite usarlo como autocompletado o generador de fragmentos en IDE para Apple Silicon.
- Generación asistida de código Rust: el 70% reportado en tareas Rust verificadas con `rustc` lo hace viable para borradores de funciones, pruebas unitarias y refactorizaciones menores en proyectos Rust con pruebas automáticas antes de fusionar.
- Detección o cribado de preguntas médicas y científicas (MedQA, ARC-C, SciQ): el 80% reportado en QA de especialidad lo hace útil para prototipos de asistentes de formación sanitaria, con revisión humana obligatoria antes de cualquier uso clínico.
- Clasificación y respuesta a cuestionarios de opción múltiple tipo MMLU-Pro: el 51% reportado permite su uso como componente en pipelines de evaluación interna, generación de conjuntos de práctica o categorización de preguntas de test.
- Anonimización y hechos sin contexto: la capacidad de abstención del 13% y un fragmento medio de 32,9 tokens en pruebas de hechos fríos lo orienta a tareas de respuesta breve y rechazo controlado cuando no se dispone de contexto.

## Benchmarks y rendimiento
Datos reportados por el autor en la model card, sobre una suite de 540 prompts sin contaminación declarada y con pesos de 1,888 GiB EXL3 K4:

| Suite / Metrica | Muse 4B V2 EXL3 | Muse 4B V3 EXL3 | **Muse 4B V4 EXL3** |
|---|---:|---:|---:|
| Compuesto razonamiento y codigo (290 prompts) | 62,1% | 73,2% | **81,0%** |
| GSM8K | 78,0% | 87,0% | **90,0%** |
| MATH-500 | 65,0% | 74,0% | **76,0%** |
| Python (exec) | 64,0% | 74,0% | **80,0%** (40/50) |
| Rust (rustc --test) | 10,0% | 30,0% | **70,0%** (7/10) |
| Instruction | 80,0% | 90,0% | 86,7% |
| QA de especialidad (MedQA / ARC-C / SciQ) | — | 72,0% | **80,0%** (40/50) |
| MMLU-Pro (10 opciones) | — | 49,0% | **51,0%** |
| Cold Facts (sin contexto) | — | 23,0% | 18,0% (13% abstencion) |
| Compuesto global (540 prompts) | — | 58,2% | **62,3%** |
| CoT limpio global / anti-repeticion / tokens medios | 91,4% / 87,9% | 73,6% / 89,6% / 383,5 | **93,9% / 97,4% / 269,2** |
| Identidad Muse (8 sondas, 4 prompts sistema) | — | 0/4 | **8/8** |

No se han publicado resultados de benchmarks adicionales, como MMLU completo, HumanEval o comparativas numéricas frente a modelos externos, en la información disponible.

## Requisitos de hardware
- VRAM de inferencia: 2,09 a 2,21 GiB de memoria GPU para el modelo EXL3 con el borrador DFlash-2, según el autor.
- Almacenamiento: repositorio de 2,1 GB (pesos EXL3 en 1.888 GiB más el borrador GGUF de 112,55 MiB).
- GPU objetivo: Apple Silicon e iPhone con Metal 4 NAX mediante el runtime Loopy.
- Compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) o AMD: no disponible en la información proporcionada.
- Inclusión en GPU de consumo: sí, con cuantización EXL3 de 4,000 bpw cabe en GPUs de consumo con 4 GB o más de VRAM solo si el runtime soporta EXL3; Loopy es el runtime declarado soportado.
- Opciones de despliegue: runtime Loopy (en Apple Silicon y iOS). Se mencionan formatos safetensors y GGUF, pero no se documentan vLLM, llama.cpp, Ollama, TGI ni endpoints compatibles en la información disponible, aunque los tags del Hub incluyen `endpoints_compatible`.
- Latencia y throughput: 100 a 130 tok/s declarados en Apple Silicon, con pico de 190,6 tok/s mediante decodificación especulativa con DFlash-2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Distill-4B-V4-EXL3 | Metadatos del Hub: 248,9 M; base de 4B declarada | No disponible | 90% GSM8K, 80% Python, 70% Rust, 80% QA especialidad | Apache-2.0 | Hugging Face (0 descargas en la información) |
| Qwen/Qwen3-4B-Thinking-2507 | 4B (modelo base) | No disponible en la informacion | No disponible en esta ficha; es la base de Muse | Apache-2.0 | Hugging Face |
| Muse 4B V3 EXL3 | ~4B (misma familia) | No disponible | 87% GSM8K, 74% Python, 30% Rust | Apache-2.0 | No disponible |
| Muse 4B V2 EXL3 | ~4B (misma familia) | No disponible | 78% GSM8K, 64% Python, 10% Rust | Apache-2.0 | No disponible |

Otras alternativas cuantizadas a 4 bits como Qwen3-4B GGUF no se detallan en la información proporcionada.

## Limitaciones y advertencias
- Rendimiento bajo en hechos sin contexto: 18% en Cold Facts frente a 23% en la versión V3, por lo que no es fiable como fuente factual sin recuperación.
- MMLU-Pro en 51% y QA de especialidad en 80% indican alta tasa de error en conocimiento experto; cualquier uso sanitario o legal requiere revisión humana.
- La cuantización EXL3 K4 a 4,000 bpw reduce fidelidad numérica respecto a los pesos originales en BF16/FP16; efectos sobre contextos largos y tareas no evaluadas no están medidos.
- La longitud de contexto no está especificada en la model card, por lo que no debe asumirse soporte más allá de los 2048 tokens de calibración.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-4B-Thinking-2507 y el runtime Loopy pueden imponer sus propios términos; no se detallan en la información proporcionada.
- El borrador especulativo DFlash-2 solo se ha entrenado para el runtime Loopy y puede no ofrecer aceleración en otros motores.
- No se han publicado datos sobre sesgos, toxicidad ni evaluación multilingüe; los idiomas soportados no están declarados.
- El repositorio registra 0 descargas y 0 likes en la fecha de creación (2027-01-01), lo que indica ausencia de validación independiente.
- El pipeline no está declarado en los metadatos y el modelo se etiqueta como `feature-extraction`, lo cual puede obligar a configurar manualmente la generación en algunas herramientas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/thecsguy/Muse-Distill-4B-V4-EXL3
- Runtime Loopy: https://github.com/itsthecsguy/loopy
- Modelo base Qwen/Qwen3-4B-Thinking-2507: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507 (referenciado en los metadatos del Hub)
- No se han encontrado en la búsqueda otros enlaces a papers, blogs o demos asociados a este modelo.
