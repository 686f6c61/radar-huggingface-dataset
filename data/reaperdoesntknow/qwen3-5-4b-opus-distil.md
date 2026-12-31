# reaperdoesntknow/Qwen3.5-4B-Opus-Distil

## Resumen

Qwen3.5-4B-Opus-Distil es un modelo derivado de Qwen3.5-4B publicado por el usuario reaperdoesntknow en Hugging Face. El autor describe el artefacto como un fine-tuning de un modelo de 4.205.751.296 parámetros convertido a formato GGUF mediante Unsloth, con etiquetas que indican que se trata de un modelo audiovisual (vision-language-model) y compatible con llama.cpp.

El repo ocupa 3,4 GB y contiene dos ficheros GGUF: una cuantización Q4_K_M del modelo y un proyector multimodal en BF16 (`BF16-mmproj.gguf`), lo que confirma que el modelo conserva la torre de visión del modelo base y puede usarse con `llama-mtmd-cli` para entrada de imagen además de texto.

Su relevancia práctica radica en que ofrece un checkpoint de 4.200 millones de parámetros en cuantización Q4_K_M ejecutable localmente con llama.cpp, con un total de 6912 descargas registradas en el Hub y actualización del 30 de diciembre de 2026. Los datos de licencia, idiomas, contexto y benchmarks no están documentados ni por el autor ni en la información disponible, por lo que deben verificarse antes de cualquier uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5; el autor lo etiqueta como vision-language-model, sin detallar la arquitectura interna) |
| Parámetros totales | 4.205.751.296 (≈ 4,21 B) |
| Parámetros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (fichero de modelo) y BF16 para el proyector multimodal (`BF16-mmproj.gguf`) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF |
| Tamaño del repo | 3,4 GB |
| Ficheros publicados | `unsloth_Qwen3.5-4B__project-opus-distil_1783098194.Q4_K_M.gguf`, `unsloth_Qwen3.5-4B__project-opus-distil_1783098194.BF16-mmproj.gguf` |

## Arquitectura y entrenamiento

La model card no aporta detalles sobre la arquitectura interna del modelo base ni del proceso de ajuste. La única información técnica disponible es que el checkpoint fue afinado y convertido a GGUF con Unsloth, y que las etiquetas del repo lo identifican como `vision-language-model` y `qwen3_5`, lo que sugiere que el proyector multimodal del modelo base se ha conservado y se distribuye por separado en `BF16-mmproj.gguf`.

No se documenta el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si hubo fases de RLHF, DPO o destilación del que sugiere el nombre «Opus-Distil». No hay información sobre innovaciones técnicas, decodificación especulativa ni mecanismos de atención. La referencia a Unsloth en la model card apunta únicamente a la herramienta de fine-tuning y conversión, no a una innovación arquitectónica del modelo.

## Capacidades

- Generación de texto conversacional (la etiqueta `conversational` figura en los metadatos del Hub).
- Entrada multimodal de imagen: el repo incluye un proyector `mmproj` en BF16, usado por `llama-mtmd-cli` junto al fichero Q4_K_M.
- Ejecución con llama.cpp: los comandos de uso proporcionados invocan `llama-cli --jinja` para texto y `llama-mtmd-cli --jinja` para multimodal.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que apunta a despliegue mediante la infraestructura de endpoints del Hub.
- Soporte de tool calling, agentes, razonamiento multi-paso, matemáticas, código y capacidades multilingües: no disponible en la información proporcionada.
- No se documenta ningún modo especial (thinking mode, audio, etc.).

## Casos de uso

- Asistente conversacional local en portátil: con una cuantización Q4_K_M de un modelo de 4,21 B, el checkpoint cabe en GPUs de consumo y se puede ejecutar con llama.cpp sin conexión, lo que encaja en aplicaciones de escritorio o entornos con requisitos de privacidad.
- Descripción de imágenes en pipelines de documentación: el proyector `BF16-mmproj.gguf` permite alimentar imágenes con `llama-mtmd-cli` para generar alt-text o descripciones de capturas, siempre que se valide la calidad del modelo base.
- Experimentación en investigación sobre destilación: el nombre «Opus-Distil» indica un experimento de ajuste o destilación de Qwen3.5-4B, útil como punto de partida reproducible en estudios de destilación de modelos pequeños.
- Prototipado de productos con endpoints: la etiqueta `endpoints_compatible` permite desplegar el modelo con la infraestructura gestionada del Hub para validar ideas sin montar servidores propios.
- Integración en herramientas con llama.cpp: los comandos `llama-cli` y `llama-mtmd-cli` con `--jinja` simplifican la incorporación a scripts o aplicaciones de línea de comandos que ya usan el formato GGUF.
- Evaluación comparativa de cuantizaciones: disponer de Q4_K_M y BF16 (del proyector) permite medir la degradación de calidad frente al modelo sin cuantizar en pruebas de perplejidad y evaluación de tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el fichero Q4_K_M: aproximadamente 2,5–2,7 GB de pesos para 4,21 B parámetros a ~4,5 bits por parámetro, más overhead de contexto; el proyector multimodal en BF16 añade cientos de MB.
- GPU recomendadas: el tamaño permite ejecución en GPUs de consumo como RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 o RTX 4090; en GPUs de centro de datos como A100 u H100 el modelo quedaría muy sobredimensionado en VRAM pero permitiría alta concurrencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más, y en CPU con llama.cpp (el autor documenta ejecución con `llama-cli` y `llama-mtmd-cli`).
- Opciones de despliegue: llama.cpp (comandos `llama-cli --jinja` y `llama-mtmd-cli --jinja` documentados), y endpoints gestionados del Hub; no se mencionan vLLM, TGI, Ollama ni LM Studio, aunque al ser GGUF son compatibles con el ecosistema llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Opus-Distil (este) | 4,21 B | No disponible | No disponible | GGUF | Fine-tuning multimodal de Qwen3.5-4B; 6912 descargas; 1 like |
| Qwen3.5-4B (base) | 4,21 B (según este repo) | No disponible | No disponible en la información | No disponible | Modelo de referencia sobre el que se aplica el ajuste |
| Alternativas de ~4 B en GGUF | No disponible | No disponible | No disponible | No disponible | No se han proporcionado datos de modelos comparables |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Licencia no especificada: no consta la licencia del modelo ni la del modelo base, lo que impide confirmar si se permite uso comercial.
- Idiomas no documentados: no se puede asumir multilingüismo sin evaluación previa.
- Sin benchmarks publicados: no hay evidencia objetiva de la calidad del ajuste ni de la degradación respecto al modelo base.
- Etiquetas think: la model card no menciona etiquetas de razonamiento; el adaptador de plantilla debe verificarse en el uso con `--jinja`.
- Riesgo de alucinación y sesgos: inherente a modelos de este tamaño y no evaluado por el autor; sin datos de mitigación.
- Repositorio con 1 like y un único autor: conviene validar el origen y reproducibilidad del ajuste antes de integrarlo en producción.
- Contexto desconocido: al no declararse la longitud de contexto, la gestión de conversaciones largas puede comportarse de forma imprevisible.
- El proyector multimodal va en un fichero separado: omitir `mmproj` desactiva la visión y puede confundirse con un fallo del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Opus-Distil
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Model card del repo: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Opus-Distil/blob/main/README.md
- No se han encontrado papers, blogs, demos ni otros repositorios en la información disponible.
