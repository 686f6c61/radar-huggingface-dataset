# Omega-Factory/CellGemma-E4B-Turbo-GGUF

## Resumen

CellGemma-E4B-Turbo-GGUF es una compilación cuantizada del modelo google/cellgemma-e4b, un modelo de lenguaje especializado en el dominio de célula única y transcriptómica. Lo publica Omega-Factory, un tercero que no es el autor original del modelo base, y su aportación consiste en generar pesos GGUF comprimidos (Q8_0, Q4_K_M y Q2_K) listos para su uso con llama.cpp y Ollama. El modelo base es un transformer denso de la familia Gemma 4 con 7.235.079.466 parámetros totales y una longitud de contexto declarada de 131.072 tokens.

La relevancia de esta ficha está en que permite ejecutar un modelo de dominio científico en infraestructura local sin necesidad de cargar los 15,48 GB de pesos BF16 originales: la variante recomendada Q4_K_M ocupa 6,80 GB en disco, un 56,1 % menos. No obstante, esa compresión tiene un coste medible en las tareas de dominio: la fidelidad del decodificador y la validez de los genes diferencialmente expresados caen alrededor de 10 puntos porcentuales respecto a la referencia BF16 en la evaluación pareada del propio autor.

Se trata, por tanto, de un artefacto de despliegue y no de un modelo nuevo: no añade capacidades sobre el original, y su utilidad real depende de si el ahorro de memoria compensa la pérdida de precisión en el dominio transcriptómico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 4 E4B densa (PLE), 42 capas con atención deslizante de 512 y patrón 5:1 deslizante/global |
| Parámetros totales | 7.235.079.466 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (según model card) |
| Tipos de cuantización | Q8_0, Q4_K_M (recomendada), Q2_K; referencia BF16 |
| Idiomas soportados | inglés (único idioma declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original en safetensors/BF16 |
| Anchura FFN | 10.240 → 8.704 (alineada a QK_K=256) |
| Vocabulario | 282.240 tokens (extendido con genes) |
| Tamaño del repositorio | 20,6 GB |
| Modelo base | google/cellgemma-e4b (revisión 6212145e0131) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 4, designado E4B, con 42 capas que alternan atención deslizante de ventana 512 y atención global en proporción 5:1. La anchura de la capa feed-forward se reduce de 10.240 a 8.704 para alinearse con el bloque QK_K=256 de llama.cpp, y el vocabulario se amplía hasta 282.240 entradas para cubrir identificadores de genes, lo que explica en parte el tamaño del embedding y la naturaleza especializada del modelo. La model card menciona PLE (probablemente *per-layer embeddings*) como rasgo arquitectónico del base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO; la model card de esta compilación no los detalla y remite al modelo base. La innovación técnica de esta publicación no está en el entrenamiento sino en la compresión: se ofrecen tres escalones de cuantización con verificación SHA-256 por fichero y una evaluación pareada ítem a ítem (test de McNemar) frente a los pesos BF16, con intervalos de confianza al 95 %. El autor advierte explícitamente de que el tamaño del artefacto es uso en disco y no un requisito medido de VRAM, y que la memoria en tiempo de ejecución depende del backend, el batch y la longitud de contexto.

## Capacidades

- Generación de texto en inglés con especialización en biología de célula única y transcriptómica.
- Interpretación y generación de expresiones génicas y análisis de expresión diferencial (DEG), según las métricas de dominio declaradas (`decoder_fidelity`, `deg_validity`).
- Razonamiento general y matemáticas: la matriz de evaluación incluye ARC-MC, GSM8K y MATH-500, aunque sin resultados publicados.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidades multilingües: solo inglés declarado; no hay evidencia de otros idiomas.
- No se documentan modos especiales (thinking, visión, audio) en esta compilación.
- Compatibilidad con endpoints de API compatibles con OpenAI a través de `llama-server`.

## Casos de uso

- Análisis exploratorio de datos de scRNA-seq en local: el modelo puede procesar descripciones de matrices de expresión y generar interpretaciones o resúmenes de genes marcadores, ejecutándose en una estación de trabajo sin GPU de datacenter gracias a los 6,80 GB de la variante Q4_K_M.
- Anotación asistida de tipos celulares: dado un conjunto de genes diferencialmente expresados, el modelo puede proponer interpretaciones biológicas; conviene validar la salida porque la validez DEG cae a ~89,5 % frente al 100 % del BF16.
- Prototipado de pipelines bioinformáticos: integración vía `llama-server` con API compatible con OpenAI para insertar el modelo como paso de resumen o razonamiento en un flujo existente de análisis transcriptómico.
- Despliegue en entornos con restricciones de memoria: la variante Q2_K (6,12 GB) permite ejecutar el modelo en GPUs de consumo de gama alta o incluso en configuraciones con offload parcial a CPU, a costa de mantener la misma pérdida de precisión que Q4_K_M.
- Docencia y experimentación: reproducir análisis de expresión génica en un portátil con GPU consumer usando Ollama (`ollama run hf.co/Omega-Factory/CellGemma-E4B-Turbo-GGUF`), sin depender de servicios en la nube.
- Evaluación comparativa de cuantizaciones: el repositorio incluye los tres escalones con hashes y métricas pareadas, lo que permite medir en el propio hardware el compromiso entre tamaño y fidelidad antes de fijar una variante en producción.
- Generación de borradores de informes biológicos: con contexto de hasta 131.072 tokens, puede resumir documentos largos o múltiples resultados de análisis en una sola pasada, siempre que el contenido esté en inglés.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de dominio del autor sobre una muestra pareada de 200 ítems. No hay resultados de MMLU, HumanEval, GSM8K, MATH-500 ni ARC-MC (las columnas aparecen vacías en la matriz).

| Variante | Tamaño en disco | Compresión | decoder_fidelity | deg_validity | Ítems rotos (Q4_K_M) |
|---|---:|---|---:|---:|---:|
| Base BF16 | 15,48 GB | 1,00x | 100,00 % | 100,00 % | — |
| Q8_0 | 7,73 GB | 2,00x | 90,00 % (-10,00 pp) | 90,00 % (-10,00 pp) | 20 de 200 |
| Q4_K_M | 6,80 GB | 2,28x | 89,50 % (-10,50 pp) | 89,50 % (-10,50 pp) | 21 de 200 |
| Q2_K | 6,12 GB | 2,53x | 90,00 % (-10,00 pp) | 90,00 % (-10,00 pp) | 20 de 200 |

El intervalo de confianza al 95 % de la caída en Q4_K_M es [-14,76, -6,24] puntos porcentuales, lo que excluye el cero: la pérdida es estadísticamente significativa a ese tamaño de muestra. No se registraron ítems corregidos (`Fixed = 0`) en ninguna variante, solo ítems rotos. No se han publicado resultados de benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no medida por el autor; el tamaño en disco (6,80 GB para Q4_K_M) es una cota inferior. Con KV cache para contexto largo, la VRAM real será superior y debe perfilarse.
- El autor declara que la compilación se evaluó en una NVIDIA H100 80 GB HBM3, pero no implica que sea el mínimo necesario.
- GPU recomendadas: no especificadas. Por tamaño, una RTX 4090 (24 GB) o RTX 3090 deberían acomodar Q4_K_M con contexto moderado; para 131.072 tokens de contexto habrá que dimensionar el KV cache y probablemente usar GPUs de 40-80 GB.
- Cabe en GPU consumer: probablemente sí en gamas de 16-24 GB con Q4_K_M y contexto reducido; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama; no se mencionan vLLM ni TGI.
- Offload recomendado: `-ngl 99 -fa on` (flash attention activada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---:|---|---|---|---|
| CellGemma-E4B-Turbo-GGUF (este) | 7,24 B | 131.072 | Célula única / transcriptómica | Apache 2.0 | GGUF |
| google/cellgemma-e4b (base) | 7,24 B | 131.072 | Célula única / transcriptómica | Apache 2.0 | safetensors BF16 |
| Gemma 4 E4B (sin especializar) | ~7 B | no disponible | Generalista | Apache 2.0 | safetensors |

La comparación relevante es contra el propio modelo base: misma arquitectura y contexto, pero este build ocupa un 56,1 % menos y pierde entre 10 y 10,5 puntos porcentuales en las dos métricas de dominio publicadas. Frente a un Gemma 4 E4B generalista, la ventaja es el vocabulario extendido con genes y el ajuste al dominio; la desventaja, que solo cubre inglés y no se han publicado benchmarks generales que permitan situarlo. No se dispone de datos de otros modelos especializados en transcriptómica en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión medible y estadísticamente significativa en tareas de dominio: ~10,5 pp en Q4_K_M, con 21 de 200 ítems que pasan de correctos a incorrectos y ninguno que se corrija.
- La compresión no añade capacidades; cualquier limitación del modelo base se hereda íntegramente.
- Solo inglés declarado; no apto para producción en castellano sin evaluación adicional.
- Riesgo de alucinación en interpretaciones biológicas: la validez DEG baja al ~89,5 %, por lo que las salidas deben validarse con herramientas bioinformáticas antes de usarse en investigación o clínica.
- No se documentan sesgos conocidos; al ser un modelo de dominio, los sesgos del corpus de entrenamiento (no descrito) son desconocidos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base google/cellgemma-e4b, ya que esta compilación es un derivado de terceros (Omega-Factory) y no está avalada por Google.
- El tamaño en disco no equivale a VRAM: el KV cache para 131.072 tokens puede exceder con creces la memoria del modelo, especialmente en GPUs consumer.
- La model card no documenta tool calling ni agentes; no asumir su disponibilidad.
- El repositorio tiene 0 likes y 2.675 descargas en la fecha de consulta; es un artefacto reciente (diciembre de 2026) con poca validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/CellGemma-E4B-Turbo-GGUF
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Página de release y benchmarks: https://omega-factory.ai/models/cellgemma-e4b-turbo-gguf-v1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
