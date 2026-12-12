# Xylolabs/GLM-4.6V-Flash-Tensix-BFP4-GateUp8

## Resumen

GLM-4.6V-Flash-Tensix-BFP4-GateUp8 es una cuantización del modelo multimodal GLM-4.6V-Flash de zai-org, publicada por Xylolabs y optimizada específicamente para NPUs Tenstorrent Tensix (arquitectura Blackhole). No es un modelo nuevo, sino una conversión de pesos que aplica block floating point (bfloat4_b y bfloat8_b) mediante la herramienta tensix-bfp-gptq, con el objetivo de ejecutar un modelo de visión-lenguaje de aproximadamente 10.290 millones de parámetros en hardware de inferencia de Tenstorrent.

El modelo base resuelve tareas de image-text-to-text: recibe imágenes y texto y genera respuestas en lenguaje natural. La cuantización reduce el peso empaquetado hasta unos 9,3 GB (frente a los aproximadamente 20 GB en BF16), con una divergencia media de KL de 0,023789 respecto a BF16 sobre 16.248 posiciones de texto en inglés y coreano. La variante `bfp4-mix-packed` mejora esa cifra hasta 0,021668 con 8,03 bits por peso.

Es relevante ahora porque permite desplegar un VLM de 10B en aceleradores Tensix con pérdida de calidad medible y documentada, algo poco habitual en el ecosistema de cuantización, dominado por GGUF y formatos para GPU. La licencia MIT y el soporte en transformers facilitan su evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del modelo base GLM-4.6V-Flash; decodificador de texto cuantizado en block floating point para Tensix |
| Parametros totales | 10.292.777.472 (10,29 B); decodificador de texto y LM head: 9,40 B |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (atención y MLP down), bfloat8_b (MLP gate y up), resto en bf16; variante mixta con q/k/v y MLP down en bfloat8_b en capas 0-2 |
| Idiomas soportados | zh, en (la evaluación de KL incluye coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors con empaquetado Tensix (ttnn TILE_LAYOUT); carpeta `bfp4/` y `bfp4-mix-packed/` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia GLM-4.6V, con un codificador visual y un decodificador de texto de 9,40 B parámetros más LM head. Esta publicación no entrena el modelo: aplica cuantización post-entrenamiento con block floating point mediante GPTQ sobre los pesos del decodificador de texto, dejando el codificador visual y otras partes en bf16. La carpeta `bfp4/` usa bfloat4_b en atención y en la proyección down del MLP, bfloat8_b en gate y up del MLP, y bf16 en el resto; la carpeta `bfp4-mix-packed/` eleva a bfloat8_b q/k/v y MLP down en las capas 0-2 y empaqueta los tiles para Tensix.

La innovación técnica principal es el formato block floating point nativo de Tensix y el pipeline de empaquetado: los pesos se reordenan en tiles de 32x32 y las matrices q_proj y k_proj requieren una permutación específica de las cabezas de 128 filas (slots 0-31 toman filas 0, 2, ..., 62; slots 32-63 toman filas 64-95; slots 64-95 toman filas 1, 3, ..., 63; slots 96-127 toman filas 96-127), con las parejas rotatorias colocadas de forma consistente. No se documentan datos de entrenamiento, número de tokens ni etapas de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto e image-text-to-text: responde a preguntas sobre imágenes y texto combinados.
- Razonamiento multimodal: el pipeline declarado es image-text-to-text, con codificador visual intacto en bf16.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Soporte bilingüe chino-inglés declarado; la evaluación de KL incluye coreano, lo que sugiere cierta cobertura adicional no oficial.
- Ejecución en transformers con `AutoModelForImageTextToText` y en runtime Tensix (`tensix-runner`).
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Descripción y análisis de imágenes en inglés o chino: el modelo recibe una imagen y una pregunta y genera una respuesta; adecuado para catalogación automática de contenido visual en entornos con NPUs Tensix.
- Preguntas y respuestas sobre documentos escaneados: al ser image-text-to-text, puede procesar capturas o páginas renderizadas y extraer información textual.
- Asistencia conversacional multi-turno: la plantilla de chat permite mantener diálogos con historial, útil para prototipos de atención al cliente en inglés y chino.
- Evaluación de hardware Tenstorrent: sirve como banco de pruebas de un VLM de 10B en Blackhole, con métricas de KL documentadas frente a BF16.
- Investigación en cuantización: la carpeta `bfp4-mix-packed` y los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir y comparar estrategias de block floating point.
- Despliegue con restricciones de memoria: los 9,3 GB empaquetados frente a los ~20 GB en BF16 permiten ejecutar el decodificador en aceleradores con DRAM limitada.
- Integración en pipelines de transformers: la carga con `device_map="auto"` y dtype bfloat16 facilita pruebas en GPU antes de portar a Tensix.

## Benchmarks y rendimiento

| Metrica | bfp4/ | bfp4-mix-packed/ | Referencia |
|---|---|---|---|
| Tamano empaquetado (GB) | 9,317 | 9,430 (8,03 bits por peso) | no disponible |
| KL media a BF16 | 0,023789 | 0,021668 (top-1 92,8%) | no disponible |
| KL en ejecucion 2026-12-12 (16.256 posiciones) | 0,024770 | no disponible | llama.cpp Q4_K_M: 0,023830 |

La evaluación de KL cubre 16.248 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: unos 9,3 GB empaquetados para `bfp4/`; en BF16 el modelo completo ronda los 20 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix, familia Blackhole; el runner lista el decodificador de texto GLM-4.6V-Flash en BFP8 y BFP4 para Blackhole, con modelo completo en BFP8 sobre `ttsim`.
- GPU consumer: no se documenta soporte; la carga en transformers con dtype bfloat16 requiere al menos ~20 GB, por lo que encaja en RTX 4090 (24 GB) o A100/H100, pero sin el empaquetado Tensix.
- Despliegue: `tensix-runner` (commit 9f98058 o posterior) para `bfp4-mix-packed/`; transformers con `AutoModelForImageTextToText` para `bfp4/`; herramientas `tensix-bfp-gptq` para desempaquetar y verificar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tensix-BFP4-GateUp8 | 10,29 B | no disponible | safetensors Tensix BFP4/BFP8 | MIT | Tenstorrent Blackhole |
| GLM-4.6V-Flash (base) | no disponible | no disponible | safetensors BF16 | no disponible | GPU |
| Cuantizacion Q4_K_M (llama.cpp) | no disponible | no disponible | GGUF | no disponible | CPU/GPU |

La comparativa se limita al modelo base y a la referencia Q4_K_M citada en la model card; no se dispone de datos de otros VLM comparables en la información proporcionada.

## Limitaciones y advertencias

- Cuantización agresiva: bfloat4_b en atención y MLP down introduce una KL media de 0,023789 frente a BF16; en la variante mixta baja a 0,021668, pero sigue siendo una pérdida no despreciable para tareas sensibles.
- El empaquetado Tensix exige una permutación específica de cabezas en q_proj y k_proj; un error en la disposición de las parejas rotatorias degrada la calidad sin aviso.
- La carpeta `bfp4-mix-packed/` requiere `tensix-runner` en el commit 9f98058 o posterior; versiones anteriores no son compatibles.
- Idiomas oficiales limitados a chino e inglés; el resto de idiomas no está garantizado.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- Sesgos del modelo base no documentados en esta publicación.
- No se documentan resultados de benchmarks de tareas, por lo que la calidad en uso real debe validarse empíricamente.
- Aunque la licencia es MIT, conviene verificar la licencia y condiciones del modelo base zai-org/GLM-4.6V-Flash para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tensix-BFP4-GateUp8
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tensix-BFP4-GateUp8/blob/main/BENCHMARKS.md
- Paper de referencia: https://arxiv.org/abs/2507.01006
