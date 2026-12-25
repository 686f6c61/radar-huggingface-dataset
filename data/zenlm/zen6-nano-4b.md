# zenlm/zen6-nano-4b

## Resumen

Zen 6 Nano (4B) es un modelo de lenguaje multimodal y orientado a agentes desarrollado por Hanzo AI y Zen LM en colaboración con Zoo Labs Foundation. Su rasgo distintivo es el uso de pesos ternarios de 1,58 bits (valores en {-d, 0, +d}) obtenidos mediante entrenamiento con reconocimiento de cuantización (QAT) en el espacio de pesos ternario, lo que reduce el almacenamiento a menos de 1 MB por cada billón de parámetros y permite ejecutar un modelo de 4B en un único fichero GGUF de entre 950 MB y 1,21 GB.

El modelo parte de Qwen3.5-4B y de un modelo ternario previo (prism-ml/Ternary-Bonsai-2-4B-mlx-2bit), y se post-entrena específicamente para tool calling multipaso con MCP (Model Context Protocol) de Hanzo, recuperación de errores y abstención calibrada de herramientas. Incluye un proyector de visión (mmproj) para entradas imagen-texto, y soporta decodificación especulativa mediante Multi-Token Prediction (MTP) y un borrador por difusión de bloques (DFlash2).

Su relevancia actual radica en que combina un formato de pesos extremadamente compacto con capacidades agenticas y multimodales bajo licencia Apache 2.0, lo que lo hace apto para CI/CD en CPU sin coste por token y para despliegues en hardware muy limitado (runners de CI, Apple Silicon, GPUs de gama baja). No obstante, el propio autor lo marca como pre-release pendiente de certificación completa, por lo que la fiabilidad en producción aún no está validada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone híbrido: bloques lineales de atención Gated-DeltaNet (3x) intercalados con bloques de atención completa Grouped-Query (1x), MLPs SwiGLU y proyector de visión |
| Parametros totales | 4B nominales (782.004.736 según metadatos de pesos del Hub; ver advertencias) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | PQ2_0 (2,13 bpw), PTQ1_0 (1,75 bpw), Q2_0 (2,25 bpw), MTP Q8_0, DFlash2 BF16, proyector mmproj Q8_0 y BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos 42, 142 y 143 de GGML); packs MLX 2-bit |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido en el que tres de cada cuatro bloques utilizan atención lineal Gated-DeltaNet (GDN) y el restante usa atención completa Grouped-Query Attention, con MLPs SwiGLU. Esta mezcla reduce el coste computacional del mecanismo de atención manteniendo capacidad de recuperación de contexto. Los pesos lineales y los embeddings de tokens se almacenan en una base ortonormal de Sylvester-Walsh-Hadamard (H_B[r,c] = (-1)^popcount(r & c) / sqrt(B)), con vectores de signo ±1 por canal guardados en los metadatos KV de GGUF (`prism.hadamard.*`). Esta rotación elimina los valores atípicos de activación, lo que permite que pesos ternarios {-d, 0, +d} con grupo de 128 conserven la precisión de un modelo denso.

El post-entrenamiento se realiza directamente sobre el espacio de pesos ternario mediante QAT con Straight-Through Estimator (STE) y un esquema híbrido de optimizadores Muon + AdamW. Los runs de alineación principales se hacen sobre maestros BF16 (`zen6-*-aligned-bf16`), seguidos de exportaciones Q8_0/Q4_0 y MLX 4-bit, y de recuperación QAT con profesor BF16 para los formatos ternarios extremos. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO explícitos. Como innovación técnica destacable, la model card menciona soporte de MTP, DFlash2 (borrador especulativo por difusión de bloques), SA_SPEC para búsqueda con autómata de sufijos y GuardedDraft en el runtime hanzo-engine.

## Capacidades

- Generación de texto y conversación multirrol, con identidad nativa `zen6-nano` sin sobrecarga de system prompt.
- Tool calling / function calling y ejecución de herramientas MCP de Hanzo (`fs`, `exec`, `code`, `git`, `test`, `hanzo`, herramientas de director de motor de juego).
- Razonamiento agentico multipaso: emisión de etiqueta tool_call, síntesis de tool_response, recuperación de errores y abstención calibrada cuando una herramienta no es necesaria.
- Capacidad multimodal imagen-texto mediante proyector de visión (`mmproj` en Q8_0 o BF16).
- Capacidades multilingües limitadas a inglés y chino.
- Compatibilidad con personalidades de desarrollador (personajes NPC, extractores JSON) respetando system prompts personalizados.
- Decodificación especulativa integrada (MTP) y externa (DFlash2) para acelerar la inferencia.
- Compatibilidad con la API de `/v1/chat/completions` de estilo OpenAI en hanzo-engine.
- No se menciona soporte explícito de modo thinking, audio ni generación de imágenes.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con uso de herramientas internas (consulta de pedidos, búsqueda en base de conocimiento) a través de MCP, con abstención calibrada cuando la consulta no requiere herramientas y ejecución en hardware mínimo.
- Agentes de código en pipelines CI/CD: el modelo puede leer Cargo.toml, ejecutar tests y encadenar pasos de tool calling; el pack PTQ1_0 de menos de 1 GB permite levantar el modelo en un runner CPU de GitHub Actions sin claves de API ni coste por token.
- Integración de LLM en backend de motor de juego: uso de las herramientas de director de motor de juego y respeto de system prompts con personajes NPC, con inferencia local sobre Apple Silicon o GPU de gama baja.
- Extracción estructurada de datos de documentos e imágenes: el proyector multimodal permite procesar capturas y formularios y devolver JSON con system prompts personalizados de extracción.
- Asistente de repositorio en local: consulta de ficheros, búsqueda en el workspace, generación de parches y ejecución de tests mediante las herramientas fs, git y test de Hanzo.
- Evaluación comparativa de modelos ternarios: uso como referencia reproducible en experimentos de QAT ternario y de cuantización extrema, con formatos PQ2_0, PTQ1_0 y Q2_0 alineados para comparar calidad frente a bpw.
- NLP embebido en dispositivos con memoria muy limitada: despliegue de chat o clasificación ligera con un consumo de RAM inferior a 1,5 GB en cuantización PTQ1_0 o Q2_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los recibos de evaluación (`eval_receipts/*.json`) y `SHA256SUMS` se publicarán al completar la certificación `hanzo-gate`, actualmente pendiente.

## Requisitos de hardware

- VRAM/RAM estimada para el conjunto de pesos: 950 MB (PTQ1_0), 1,15 GB (PQ2_0) o 1,21 GB (Q2_0); el borrador MTP Q8_0 añade 1,27 GB y el de DFlash2 1,58 GB; el proyector de visión suma 367 MB (Q8_0) o 676 MB (BF16). Conviene presupuestar adicionalmente KV cache y buffers de runtime, por lo que se recomienda al menos 2-3 GB de memoria total en configuraciones multimodales.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB de VRAM o superiores (RTX 3050/4060, RTX 4090 sobrada). También está pensado para Apple Silicon mediante MLX 2-bit.
- GPU profesionales: cualquier A100, H100 o similar es compatible, aunque el modelo está claramente optimizado para entornos con muy poca memoria; su rendimiento en estas GPU estará limitado por el tamaño pequeño y no por la memoria.
- Opciones de despliegue: hanzo-engine (CUDA, Metal, ROCm, Vulkan y CPU) con MTP, DFlash2 y SA_SPEC; llama.cpp (Q2_0 en b11556 o posterior) mediante `llama-server`; MLX para packs MLX 2-bit en `mlx-lm`; exposición compatible con OpenAI en `http://127.0.0.1:36900/v1`.
- Latencia y throughput: no disponibles de forma numérica. La model card cita que PQ2_0 está optimizado para SIMD, `dp4a` en CUDA y Metal, y que el pack PTQ1_0 de ~429 MB (variante 2B) está pensado para servir en CPU para tests de integración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Multimodal | Tool calling / agentico | Licencia |
|---|---|---|---|---|---|---|
| zen6-nano-4b | 4B nominales (782.004.736 en pesos) | No disponible | Ternaria 1,58-bit (PQ2_0, PTQ1_0, Q2_0), MLX 2-bit | Sí (mmproj) | Sí (MCP) | Apache 2.0 |
| Qwen3.5-4B (modelo base) | 4B | No disponible | Estándar BF16/INT | No consta en esta ficha | Limitado | No disponible en esta ficha |
| Ternary-Bonsai-2-4B-mlx-2bit (base ternaria) | 4B | No disponible | Ternaria / MLX 2-bit | No consta | No consta | No disponible en esta ficha |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparativa se limita a características de formato y licencia.

## Limitaciones y advertencias

- Estado pre-release: el propio autor indica que el modelo está pendiente de completar la certificación `hanzo-gate` 12/12 y que los recibos de evaluación no se han publicado, por lo que no hay evidencia pública de calidad en tareas estándar (MMLU, HumanEval, GSM8K, etc.).
- Discrepancia de parámetros: el nombre y la model card hablan de 4B, mientras que los metadatos del Hub reportan 782.004.736 parámetros de pesos completos. Conviene verificar este dato antes de dimensionar despliegues.
- La cuantización ternaria de 1,58 bits introduce pérdida de precisión frente a maestros BF16; no hay métricas públicas que cuantifiquen esa degradación.
- Idiomas: solo inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Longitud de contexto: no disponible, lo que impide garantizar ventanas largas sin pruebas propias.
- La capa multimodal depende del fichero `mmproj`; sin él, las entradas de imagen no se procesan.
- Riesgo de alucinación inherente a modelos pequeños y cuantizados; la abstención calibrada de herramientas reduce pero no elimina el problema.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución, siempre que se conserven avisos de copyright y atribuciones (ficheros `LICENSE` y `NOTICE`); verificar las atribuciones de los modelos base (Qwen3.5-4B y Ternary-Bonsai) antes de redistribuir.
- Dependencia de ecosistema propietario: algunas capacidades avanzadas (MTP, DFlash2, SA_SPEC, GuardedDraft) solo están disponibles en hanzo-engine; en llama.cpp solo Q2_0 está soportado desde b11556.
- No se mencionan mecanismos de filtrado de seguridad ni evaluación de contenido dañino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen6-nano-4b
- Zen LM: https://zenlm.org
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Repositorio hanzo-engine: https://github.com/hanzoai/engine
- Perfil del CEO (Antje Worring): https://www.linkedin.com/in/antje-worring/
- Perfil del CTO fundador (Zach Kelling): https://www.linkedin.com/in/zeekay/
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-mlx-2bit
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
