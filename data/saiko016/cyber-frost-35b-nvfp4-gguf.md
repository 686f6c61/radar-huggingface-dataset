# Saiko016/Cyber-Frost-35B-NVFP4-GGUF

## Resumen

Cyber-Frost-35B-NVFP4-GGUF es una conversión al formato GGUF del modelo Cyber-Frost-35B-NVFP4, un fine-tune orientado a ciberseguridad (red-team y purple-team) construido sobre Qwen4-35B-A3B. El autor del fine-tune original es Blackfrost-AI; la conversión a GGUF la firma Saiko016. El modelo resuelve la necesidad de disponer de un LLM especializado en tareas ofensivas y defensivas de seguridad, con capacidades multimodales (image-text-to-text) y una ventana de contexto de 131.072 tokens, ejecutable en llama.cpp.

La arquitectura es un transformer MoE (mezcla de expertos) con atención híbrida, que incluye un módulo de atención lineal GDN (gated delta network), una tabla n-gram PLE separada y un cabezal MTP para decodificación especulativa. El checkpoint base declara 20.480.458.752 parámetros reales en safetensors, aunque la nomenclatura comercial lo denomine "35B-A3B" (35B totales, 3B activos según la convención del nombre). Los expertos enrutados se almacenan en NVFP4 (W4A4, group_size=16) y el resto de tensores en Q8_0, lo que permite un empaquetado de 46,78 GB en cuatro ficheros.

Su relevancia actual radica en que combina cuantización de precisión ultra-baja (NVFP4) con decodificación especulativa MTP y visión, todo desplegable en llama.cpp con soporte CUDA para GPUs Blackwell. La licencia Apache-2.0 facilita su uso comercial, aunque el dominio de aplicación (ciberseguridad ofensiva) exige un uso estrictamente autorizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (GDN), tabla n-gram PLE y cabezal MTP |
| Parametros totales | 20.480.458.752 (según safetensors del repo base) |
| Parametros activos | 3B (según nomenclatura A3B del nombre; no confirmado en la información) |
| Longitud de contexto | 131.072 tokens (según ejemplo de despliegue con `-c 131072`) |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos, group_size=16), Q8_0 (atención, GDN, expertos compartidos, router, embeddings, output head, PLE, MTP), F32/F16 (normas y tensores pequeños), BF16 (proyector de visión) |
| Idiomas soportados | Multilingüe (sin listado específico) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (4 ficheros: modelo texto, tabla PLE, proyector visión, cabezal MTP) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE basado en Qwen4-35B-A3B, con atención híbrida que combina atención estándar y un módulo GDN (gated delta network) de atención lineal. Incorpora una tabla n-gram PLE (per-layer embedding) almacenada como GGUF separado, que según la receta de Cyber-Frost es byte-idéntica a la de Qwen4 stock y se reexporta desde la copia FP8 del checkpoint. Dispone también de un cabezal MTP (multi-token prediction) para decodificación especulativa y de un proyector de visión que habilita la entrada image-text-to-text.

El fine-tune Cyber-Frost aplica lo que el autor denomina "DWM + zero-Gemini xhigh cyber-heal", sin detallar la metodología de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) en la información disponible. La exportación NVFP4 se realizó con ModelOpt en modo `MIXED_PRECISION`, con expertos enrutados en W4A4 `group_size=16` y verificación de que los códigos y escalas NVFP4 se preservan bit a bit tras la conversión (diferencia absoluta máxima 0.0 en la comparación de un experto dequantizado frente al tensor ModelOpt original). La conversión a GGUF se hizo con `convert_hf_to_gguf.py` de llama.cpp, con soporte para Qwen4/`qwen4exp` y NVFP4 de ModelOpt, aplicando correcciones upstream para escalas FP8 del PLE y compatibilidad de tokenizer.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" con `reasoning_effort = "xhigh"` y `preserve_thinking = True`.
- Especialización en ciberseguridad: tareas de red-team (pruebas de penetración, análisis de vulnerabilidades) y purple-team (detección, respuesta, ingeniería de detección).
- Capacidades multimodales image-text-to-text mediante el proyector de visión BF16.
- Soporte multilingüe (sin listado de idiomas concreto).
- Decodificación especulativa MTP para acelerar la generación.
- Compatible con endpoints (`endpoints_compatible`) y con plantillas de chat Jinja (`--jinja`).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.

## Casos de uso

- Pruebas de penetración autorizadas: el modelo puede generar y razonar sobre técnicas de explotación, análisis de superficie de ataque y elaboración de informes de hallazgos, aprovechando su especialización red-team y su contexto de 131.072 tokens para manejar grandes volúmenes de evidencia.
- Ingeniería de detección (purple-team): redacción de reglas SIEM, firmas YARA/Sigma y playbooks de respuesta a incidentes, con el modo thinking xhigh para razonamiento profundo sobre cadenas de ataque.
- Análisis de código malicioso asistido: el modelo puede revisar fragmentos de código sospechoso junto con capturas de pantalla o diagramas gracias a la entrada multimodal, y explicar el comportamiento observado.
- Revisión de seguridad de código en pipelines CI/CD: integración vía llama-server con API compatible con endpoints para analizar diffs y señalar patrones inseguros antes del merge.
- Formación y concienciación: generación de escenarios de simulación de phishing y ejercicios de mesa adaptados al contexto de la organización, con control de temperatura y top_p recomendados (1.0 / 0.95 / top_k 20).
- Investigación en seguridad defensiva: extracción de indicadores de compromiso y correlación de logs largos, apoyándose en la ventana de contexto extendida y en la decodificación especulativa MTP para reducir latencia en sesiones interactivas.
- Despliegue en estaciones de trabajo con GPU Blackwell: al usar NVFP4 y llama.cpp con CUDA, permite ejecutar localmente un modelo especializado sin depender de servicios en la nube, útil en entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite explícitamente a la ficha de Cyber-Frost para los números y la metodología de los benchmarks upstream, y declara no asumir su exactitud.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo texto ocupa 22,11 GB; la tabla PLE 21,76 GB (puede ubicarse en CPU con `-ot per_layer_token_embd=CPU`); el proyector de visión 0,90 GB; el cabezal MTP 2,01 GB. Total del repo: 46,78 GB.
- GPU recomendadas: GPUs NVIDIA Blackwell con soporte CUDA para NVFP4 (la model card etiqueta explícitamente `blackwell`). No se detallan modelos concretos (A100, H100, RTX 4090) en la información disponible.
- ¿Cabe en GPU consumer? No confirmado. El tamaño del modelo texto (22,11 GB) más la tabla PLE (21,76 GB) supera la VRAM de la mayoría de GPUs consumer si ambos residen en GPU; el ejemplo de despliegue mueve el embedding PLE a CPU para aliviar VRAM.
- Opciones de despliegue: llama.cpp `master` con soporte Qwen4 y build CUDA, mediante `llama-server`. Parámetros del ejemplo: `-ngl 999 -fa on -c 131072 -np 2 -ctk q8_0 -ctv q8_0 --jinja`. Visión opcional con `--mmproj`. Decodificación especulativa MTP opcional con `-md`, `--spec-type draft-mtp`, `-ngld all`, `-ub 256`, `--spec-draft-n-ubatch 64`.
- Latencia y throughput estimados: no disponibles. La decodificación especulativa MTP está pensada para acelerar la generación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Cyber-Frost-35B-NVFP4-GGUF | 20,48B (3B activos, según nombre) | 131.072 | NVFP4 + Q8_0 | Apache-2.0 | Ciberseguridad red/purple-team, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (según nombre) | no disponible | no disponible | no disponible | Modelo generalista MoE |
| Blackfrost-AI/Cyber-Frost-35B (fine-tune) | 35B-A3B (según nombre) | no disponible | no disponible | Apache-2.0 (según esta ficha) | Ciberseguridad, checkpoint original |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un fine-tune especializado en seguridad ofensiva, puede presentar sesgos hacia respuestas técnicas agresivas o escenarios de ataque.
- Riesgo de alucinación: no cuantificado; como todo LLM, puede generar comandos, CVE o indicadores de compromiso inexactos. Verificar siempre en entornos reales.
- Limitaciones de contexto o idioma: el contexto declarado es de 131.072 tokens, pero no se especifica la ventana nativa de entrenamiento ni el rendimiento más allá de ella. El listado de idiomas es "multilingual" sin detalle.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo está orientado a ciberseguridad ofensiva; el autor exige uso exclusivo para pruebas de seguridad autorizadas, investigación y trabajo defensivo. El uso para actividades no autorizadas puede infringir legislación aplicable.
- Caveat de producción: requiere llama.cpp `master` con soporte Qwen4 y, para NVFP4, GPUs Blackwell; la tabla PLE añade 21,76 GB adicionales y debe gestionarse con `--ple` y, típicamente, ubicarse en CPU. El cabezal MTP consume VRAM extra. La model card no garantiza la exactitud de los benchmarks upstream.
- Almacenamiento: el repo completo ocupa 46,78 GB, lo que condiciona el despliegue en entornos con disco limitado.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Saiko016/Cyber-Frost-35B-NVFP4-GGUF
- Modelo base del fine-tune: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Export NVFP4 original: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organización del fine-tune: https://huggingface.co/Blackfrost-AI
- llama.cpp (MIT): no se proporciona URL en la información disponible.
