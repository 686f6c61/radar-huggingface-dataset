# OliviaRossi/Arete-27B-Unlocked-Uncensored-Heretic-RCO-GGUF

## Resumen

Arete-27B-Unlocked-Uncensored-Heretic-RCO-GGUF es un conjunto de cuantizaciones GGUF de precisión mixta del modelo base SolsticeAI/Arete-27B-Unlocked-Uncensored-Heretic, un modelo multimodal de tipo Qwen3_5ForConditionalGeneration con 26.895.998.464 parámetros (aproximadamente 27B) que combina un decodificador de texto con un codificador de visión intacto. Lo publica el usuario OliviaRossi en Hugging Face y está orientado a su ejecución en llama.cpp, con soporte de entradas image-text-to-text.

El release aplica una asignación de precisión por tensor mediante RCO (per-tensor precision allocation) en modo ista_guarded, guiada por la metodología de ISTA-DASLab y calibrada con una importance matrix nativa de 55 fragmentos procedente de WikiText-2, FineWeb-Edu, código Python, matemáticas de GSM8K y prompts del dominio de Arete. El resultado son cuatro variantes GGUF que van de 3.499 a 2.545 bits por peso (BPW), con tamaños de entre 11,78 GB y 8,57 GB, lo que permite desplegar un modelo de 27B en GPUs de consumo.

Su relevancia actual radica en que demuestra una técnica de cuantización agresiva (por debajo de 3 BPW en las variantes IQ2) manteniendo el codificador de visión en BF16 mediante un proyector mmproj separado, algo poco habitual en releases GGUF de modelos multimodales de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal texto+vision, con capas GDN recurrentes segun la model card) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de inferencia usa `-c 32768` |
| Tipos de cuantizacion | GGUF mixta RCO: IQ3_S (3.499 BPW), IQ3_XXS (3.004 BPW), IQ2_S (2.767 BPW), IQ2_XS (2.545 BPW); proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp), con archivo mmproj BF16 separado para vision e importance matrix GGUF |

## Arquitectura y entrenamiento

El modelo base es un Qwen3_5ForConditionalGeneration de 27B con 851 tensores de texto en configuración non-MTP y un codificador de visión intacto. La model card menciona capas GDN (recurrentes) propias de la familia Qwen 3.5/3.8, lo que implica una arquitectura híbrida entre atención y estado recurrente; por ello advierte de que el KV cache debe mantenerse en bf16 o f16 para contextos largos, evitando cuantizaciones agresivas del estado recurrente.

El proceso de cuantización combina la asignación de precisión por tensor de ISTA-DASLab (archivos `tensor-allocation/*.rco-allocation.txt`) con una importance matrix calculada directamente sobre el modelo objetivo (`--process-output`), verificación de tipos de tensor y validación por divergencia KL frente a los logits BF16 de Arete-27B usando llama.cpp build b12973. La model card indica que el empaquetador GSQ nativo de ISTA-DASLab no es público y que esta release reproduce su metodología. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento en un modelo de 27B.
- Procesamiento multimodal image-text-to-text mediante el proyector `mmproj-Arete-27B-Unlocked-Uncensored-Heretic-BF16.gguf`.
- Ejecución en llama.cpp con soporte de `llama-server`, `-ngl`, `-fa on` y cache de KV configurable.
- Compatible con endpoints (tag `endpoints_compatible` en el Hub).
- Variante "uncensored" y "heretic" según la nomenclatura del autor, orientada a reducir rechazos en la generación.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue local de un modelo multimodal de 27B en una GPU de consumo: las variantes IQ3_S (11,78 GB) e IQ2_XS (8,57 GB) caben en GPUs de 12-16 GB de VRAM con el proyector de visión en BF16, permitiendo análisis de imágenes sin depender de la nube.
- Procesamiento de documentos con imágenes en pipelines internos: el modelo puede recibir capturas, diagramas o páginas escaneadas junto con texto y generar descripciones o resúmenes, usando llama-server como backend compatible con API.
- Generación de código y matemáticas en entornos con requisitos de privacidad: la importance matrix incluye código Python y GSM8K, lo que sugiere calibración orientada a estas tareas, y la ejecución local evita enviar datos a terceros.
- Investigación sobre cuantización extrema: las cuatro variantes con auditorías por tensor y validación KLD permiten estudiar el impacto de bajar de 3 BPW en un modelo de 27B con capas recurrentes.
- Evaluación de modelos "uncensored" para casos de uso con baja tolerancia a rechazos (por ejemplo, redacción creativa o análisis de contenido sensible) en entornos controlados.
- Integración en entornos de desarrollo con llama.cpp: el chat template recomendado y los comandos de ejemplo permiten montar un servidor local con contexto de 32K y cache KV en bf16 para asistentes de código o análisis de imágenes.
- Benchmarking comparativo de cuantizaciones: los archivos de auditoría (`tensor-allocation/`, `evaluation/kld-report.json`) permiten reproducir y comparar decisiones de asignación de precisión.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación con columnas de KLD medio, Top-1 Agreement y WikiText-2 PPL, pero todos los valores están vacíos ("—") en la información proporcionada. No se han publicado resultados de benchmarks en la información disponible.

| Archivo | Tier | Tamano | BPW | KLD medio | Top-1 Agreement | WikiText-2 PPL |
|---|---|---|---|---|---|---|
| RCO-IQ3_S | IQ3_S | 11,78 GB (10,97 GiB) | 3,499 | — | — | — |
| RCO-IQ3_XXS | IQ3_XXS | 10,11 GB (9,41 GiB) | 3,004 | — | — | — |
| RCO-IQ2_S | IQ2_S | 9,31 GB (8,67 GiB) | 2,767 | — | — | — |
| RCO-IQ2_XS | IQ2_XS | 8,57 GB (7,98 GiB) | 2,545 | — | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,57 GB y 11,78 GB solo para los pesos según la variante; hay que sumar el proyector de visión BF16, el KV cache en bf16/f16 y los buffers de llama.cpp.
- GPU recomendadas: para IQ3_S, GPUs de 16 GB o más (RTX 4080/4090, RTX 5070 Ti, A4000); para IQ2_XS, GPUs de 12 GB (RTX 3060 12GB, RTX 4070) con margen ajustado.
- Cabe en GPU de consumo: sí, en las cuatro variantes, siempre que se reserve memoria para el KV cache a 32K en bf16 (la model card desaconseja cuantizar el KV cache en capas GDN).
- Opciones de despliegue: llama.cpp (llama-server, con `-ngl 99 -fa on -c 32768 --cache-type-k bf16 --cache-type-v bf16`); otros motores como vLLM, TGI u Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Arete-27B-Unlocked-Uncensored-Heretic-RCO-GGUF | ~27B | no disponible (ejemplo a 32K) | GGUF mixta IQ2/IQ3 (2,5-3,5 BPW) | no disponible | Multimodal con mmproj BF16; cuantizacion RCO guiada por ISTA-DASLab |
| SolsticeAI/Arete-27B-Unlocked-Uncensored-Heretic (base) | ~27B | no disponible | Pesos originales (BF16) | no disponible | Modelo base del que derivan estas cuantizaciones |
| ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF | ~27B | no disponible | GGUF RCO | no disponible | Referencia metodológica de asignación por tensor citada por el autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está indicada en la información disponible; antes de un uso comercial hay que verificarla en el repositorio del modelo base.
- El modelo está etiquetado como "uncensored" y "heretic": es esperable una menor tasa de rechazos ante contenido sensible, lo que traslada al usuario la responsabilidad de moderación y cumplimiento normativo.
- Las variantes IQ2 (2,545 y 2,767 BPW) implican pérdidas de calidad no cuantificadas en la model card (columnas de KLD y PPL vacías); para producción conviene validar con evaluaciones propias.
- La model card advierte de que las capas GDN de Qwen 3.5/3.8 son sensibles a la cuantización del KV cache; usar bf16/f16 en contextos largos.
- El proyector de visión es un archivo separado obligatorio para entradas de imagen; sin él, el modelo solo procesa texto.
- No hay información sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base.
- El repositorio ocupa 40,7 GB en total; conviene descargar solo la variante y el mmproj necesarios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OliviaRossi/Arete-27B-Unlocked-Uncensored-Heretic-RCO-GGUF
- Modelo base: https://huggingface.co/SolsticeAI/Arete-27B-Unlocked-Uncensored-Heretic
- Referencia metodológica RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Chat template recomendado: https://huggingface.co/OliviaRossi/Improved-Chat-Template-for-Qwen-3.x
- Auditorías de asignación por tensor: https://huggingface.co/OliviaRossi/Arete-27B-Unlocked-Uncensored-Heretic-RCO-GGUF/tree/main/tensor-allocation
- Informe KLD: https://huggingface.co/OliviaRossi/Arete-27B-Unlocked-Uncensored-Heretic-RCO-GGUF/blob/main/evaluation/kld-report.json
