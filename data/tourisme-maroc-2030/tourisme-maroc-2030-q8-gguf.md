# tourisme-maroc-2030/tourisme-maroc-2030-q8-gguf

## Resumen

El modelo `tourisme-maroc-2030-q8-gguf` es un ajuste fino de Qwen2.5-3B-Instruct orientado a asistencia turística multilingüe (francés, inglés y español) para el contexto del Mundial de 2030 en Marruecos (Rabat, Casablanca y Marrakech). Lo desarrolla el equipo del proyecto de máster IGOV-TAM (FSR Rabat) bajo el identificador `tourisme-maroc-2030`, y se distribuye como un GGUF Q8_0 fusionado y listo para usar con Ollama, llama.cpp o LM Studio.

El modelo no pretende memorizar hechos: el ajuste fino con QLoRA enseña la *forma* de la respuesta (responder a partir de pasajes RAG, citar la fuente y rechazar cuando la información no está en el contexto). Los hechos provienen de un sistema RAG externo basado en ChromaDB y el modelo de embeddings `paraphrase-multilingual-MiniLM-L12-v2`. Por tanto, es relevante como pieza de una arquitectura RAG, no como generador de conocimiento turístico autónomo.

Con 3.085.938.688 parámetros (3B), una ventana de contexto operativa de 4096 tokens en la configuración del proyecto y un tamaño de repositorio de 3,3 GB, es un modelo ligero pensado para despliegue en hardware modesto. Su licencia es la Qwen Research License, lo que restringe el uso a investigación y evaluación, sin explotación comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-3B-Instruct) |
| Parámetros totales | 3.085.938.688 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuración Ollama del proyecto (`num_ctx 4096`); contexto nativo del modelo base no indicado en la información disponible |
| Tipos de cuantización | GGUF Q8_0 (única cuantización publicada en este repositorio) |
| Idiomas soportados | fr, en, es (la darija no está soportada) |
| Licencia | qwen-research (Qwen Research License Agreement) |
| Formato de pesos | GGUF (`qwen25-3b-tourisme-q8_0.gguf`); adaptador LoRA en repo separado |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Método de ajuste | QLoRA (r=16, alpha=32, 3 épocas, lr 2e-4) |
| Tamaño del repositorio | 3,3 GB |
| Temperatura recomendada | 0,3 |
| SHA-256 del GGUF | `09b6fe776d402a09db12607ab5f24f93072ef7837bb41eb221a13d0c63ee5694` |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de 3B parámetros, y se ajusta mediante QLoRA sobre una GPU T4 de Colab con rango 16, alpha 32, tres épocas y tasa de aprendizaje 2e-4. El conjunto de datos es muy reducido: 179 ejemplos (160 de entrenamiento y 19 de validación) en francés, inglés y español, cada uno con los pasajes RAG insertados en el prompt y con ejemplos explícitos de rechazo. La pérdida de validación final fue de 0,467.

Tras el ajuste, el adaptador se fusiona en fp16 con `merge_and_unload` y se convierte directamente a GGUF Q8_0 mediante `convert_hf_to_gguf.py --outtype q8_0` de llama.cpp. No se aplicaron etapas de RLHF o DPO adicionales sobre el ajuste; el alineamiento conversacional proviene del modelo base. La innovación principal no es arquitectónica sino de comportamiento: el modelo aprende a condicionar su respuesta a la evidencia aportada en el contexto y a abstenerse cuando esta falta.

## Capacidades

- Generación de texto conversacional multilingüe en francés, inglés y español.
- Respuesta fundamentada en pasajes RAG suministrados en el prompt, con citación de la fuente.
- Comportamiento de rechazo cuando la información solicitada no aparece en los pasajes aportados.
- Formato de plantilla Qwen (chat template) compatible con Ollama y llama.cpp.
- Integración en pipelines RAG con ChromaDB y embeddings multilingües.
- No dispone de tool calling ni function calling documentado.
- No dispone de modo de razonamiento extendido ni etiquetas think documentadas.
- No soporta visión, audio ni otras modalidades.
- No soporta darija; ante consultas en ese idioma responde en francés.

## Casos de uso

- Asistente turístico RAG para el Mundial 2030: desplegado con Ollama (`ollama run hf.co/tourisme-maroc-2030/tourisme-maroc-2030-q8-gguf`), responde consultas de visitantes a partir de pasajes recuperados de una base documental turística, citando la fuente y absteniéndose cuando el dato no está en el contexto.
- Punto de información en oficinas de turismo: con una interfaz conversacional y un backend ChromaDB, gestiona preguntas sobre alojamiento, transporte y eventos en Rabat, Casablanca y Marrakech, con la ventaja de que el modelo es lo bastante pequeño para ejecutarse en local sin GPU dedicada.
- Prototipado académico de sistemas RAG: sirve como referencia reproducible (adaptador LoRA, script de conversión, Modelfile y evaluación incluidos) para proyectos de máster o investigación que necesiten un pipeline completo de ajuste fino con QLoRA.
- Evaluación de fiabilidad en dominios acotados: su comportamiento de rechazo explícito y citación permite medir la tasa de errores afirmados frente a errores por omisión en un dominio controlado, útil para estudiar el trade-off entre cobertura y precisión.
- Demostración multilingüe de bajo coste: al cubrir fr/en/es con un solo modelo de 3B, permite montar una demo trilingüe en un portátil o en una instancia pequeña sin infraestructura GPU de datacenter.
- Base para experimentos de destilación o ajuste adicional: al estar disponible también el adaptador LoRA en un repositorio separado, se puede reutilizar la receta de QLoRA sobre Qwen2.5-3B para otros dominios con conjuntos de datos pequeños.

## Benchmarks y rendimiento

La model card reporta una evaluación propia sobre 30 preguntas, con notas de 0 a 2 en tres criterios (exactitud, fuente citada y lengua), sobre un total de 6 puntos por pregunta:

| Métrica | Este modelo (Q8_0) | Qwen2.5-3B base (Q4_K_M) |
|---|---|---|
| Puntuación total (30 preguntas, máx. 180) | 105/180 | 103/180 |
| Errores afirmados | 4 | 8 |
| Rechazos a torto | 11 | 8 |

El propio autor advierte de que se trata de una única ejecución con un solo evaluador y de que la comparación no es estrictamente equivalente, ya que el modelo base se evaluó en Q4_K_M y este en Q8_0. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 3,5-4 GB para el GGUF Q8_0 (3,3 GB de pesos más overhead de contexto y caché KV para 4096 tokens).
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM; una RTX 3060 de 12 GB o superior ofrece margen holgado. En A100 o H100 el modelo está sobredimensionado en infraestructura y no aprovecha el hardware.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070 y superiores; también en Apple Silicon con memoria unificada suficiente.
- Despliegue: Ollama (vía `hf.co/tourisme-maroc-2030/tourisme-maroc-2030-q8-gguf` o con el `Modelfile` incluido), llama.cpp y LM Studio. No se documenta compatibilidad con vLLM o TGI para este GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Ajuste de dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tourisme-maroc-2030-q8-gguf | 3,09B | 4096 (config. del proyecto) | Sí (QLoRA, 179 ejemplos) | qwen-research (no comercial) | GGUF en HF |
| Qwen2.5-3B-Instruct | 3,09B | no indicado en la información disponible | No | qwen-research | Pesos completos en HF |
| Adaptador tourisme-maroc-2030-lora | 3,09B (base) | no indicado | Sí (mismo ajuste) | qwen-research | LoRA en HF, requiere transformers + peft |

Frente a su modelo base, la diferencia medible es pequeña en puntuación total (105 frente a 103 sobre 180) pero apreciable en errores afirmados (4 frente a 8), a costa de más rechazos a torto (11 frente a 8). No se dispone de datos para comparar con otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El ajuste fino enseña la forma de la respuesta, no hechos: sin pasajes RAG en el prompt el modelo puede inventar contenido.
- La darija no está soportada; el modelo responde en francés ante consultas en ese idioma.
- Rechaza en ocasiones información que sí existe (11 rechazos a torto frente a 8 del modelo base en la evaluación del autor).
- Los horarios de tren no son fiables según la propia model card.
- El conjunto de entrenamiento es muy reducido (179 ejemplos), lo que limita la generalización del comportamiento aprendido.
- La evaluación se basa en una única ejecución con un solo evaluador y con cuantizaciones distintas entre modelos comparados, por lo que los resultados deben tomarse como indicativos.
- Licencia qwen-research: uso restringido a investigación y evaluación, sin explotación comercial.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio.
- La ventana de contexto operativa documentada es de 4096 tokens, suficiente para RAG ligero pero limitada para conversaciones muy largas o documentos extensos.
- No se han publicado benchmarks estándar, por lo que no es posible comparar su rendimiento con modelos de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tourisme-maroc-2030/tourisme-maroc-2030-q8-gguf
- Adaptador LoRA: https://huggingface.co/tourisme-maroc-2030/tourisme-maroc-2030-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
