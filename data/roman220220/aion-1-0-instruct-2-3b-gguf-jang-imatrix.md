# roman220220/Aion-1.0-Instruct-2.3B-GGUF-jang-imatrix

## Resumen

Aion-1.0-Instruct-2.3B-GGUF-jang-imatrix es una conversión cuantizada en formato GGUF del modelo instructivo Aion 1.0 de Microsoft, orientado a tareas locales en dispositivo: resúmenes, reescritura, conversación y llamadas a herramientas. Lo publica el usuario roman220220 (vinculado al proyecto IPSupport/LLMTray) sobre el modelo base microsoft/Aion-1.0-Instruct-2.3B, y su relevancia reside en que reduce un modelo de 2,29 mil millones de parámetros y 32 000 tokens de contexto a ficheros de entre 1,46 GB y 2,44 GB ejecutables en hardware de consumo.

La cuantización emplea una estrategia de "importance matrix" (imatrix) más un esquema propietario denominado JANG: mantiene atención y embeddings (que actúan también como matriz de salida) en Q8_0 y degrada únicamente las capas MLP, lo que preserva la calidad en contextos largos y en tool calling. Se publican métricas explícitas de degradación (variación de perplejidad y divergencia KL frente a BF16) para texto, código y ocho idiomas.

El paquete incluye además la matriz de importancia (`imatrix-Aion-1.0-Instruct-2.3B.gguf`) para generar cuantizaciones propias, y variantes equivalentes en formato MLX para Apple Silicon. Todo se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | transformer (deducida de los componentes mencionados: atención y capas MLP; arquitectura interna del modelo base no detallada) |
| Parámetros totales | 2 288 831 488 (≈2,29 B) |
| Parámetros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | 32 768 tokens |
| Tipos de cuantización | Q8_0, Q6_K-jang, Q5_K-jang, Q4_K-jang, Q4_K-small (GGUF); MLX en 2,1 GB y 1,5 GB; referencia BF16 en GGUF de 4,59 GB |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); MLX en repositorios separados |

Tamaños y métricas de cuantización publicados por el autor:

| Fichero | Tamaño | Cambio de PPL texto / código / idiomas | Divergencia KL texto / código / idiomas |
|---|---|---|---|
| Q8_0 | 2,44 GB | 0,0 % / +0,2 % / +0,1 % | 0,0019 / 0,0015 / 0,0019 |
| Q6_K-jang | 2,10 GB | −0,2 % / −0,7 % / −0,2 % | 0,0033 / 0,0033 / 0,0036 |
| Q5_K-jang | 1,91 GB | +0,1 % / +0,3 % / +0,3 % | 0,0041 / 0,0031 / 0,0040 |
| Q4_K-jang | 1,79 GB | +0,4 % / +0,4 % / +0,8 % | 0,0087 / 0,0060 / 0,0085 |
| Q4_K-small | 1,46 GB | +1,2 % / +0,5 % / +1,1 % | 0,0130 / 0,0094 / 0,0127 |

## Arquitectura y entrenamiento

El modelo base es un transformer de 2,29 B de parámetros, solo texto, con 32K tokens de contexto y capacidades de chat y tool calling. La model card de la conversión no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si el modelo base empleó RLHF o DPO; esa información corresponde a la ficha de Microsoft y no se reproduce en la información disponible.

Lo específico de esta publicación es el proceso de cuantización. La matriz de importancia se calculó sobre el modelo en BF16 con una mezcla de texto (un cuarto de wikitext-2), código (un cuarto de la biblioteca estándar de Python) y un cuarto... más concretamente, la mitad restante son prompts y respuestas de textos humanos en los ocho idiomas del modelo, tomados de Aya (CohereLabs) y formateados con la plantilla de chat del propio modelo. Las variantes `jang` fijan atención y embeddings en Q8_0 y cuantizan solo las capas MLP; `Q4_K-small` usa embeddings en Q6_K y atención en Q5_K para bajar de 1,8 GB a 1,46 GB.

La validación de la cuantización se hizo con `llama-perplexity --kl-divergence` sobre 20 muestras de 1024 tokens en cada uno de los tres dominios (wikitext-2 test, código de la biblioteca estándar de Python y noticias/voz de WMT24++ en los ocho idiomas), comparando contra el GGUF BF16 de 4,59 GB. Además se realizó una prueba de humo de siete prompts a temperatura 0 (aritmética, alemán, español, japonés, una función pequeña, un resumen y una llamada a herramienta), que el propio autor califica explícitamente como prueba de humo y no como benchmark.

## Capacidades

- Generación de texto en ocho idiomas (en, de, es, pt, it, fr, zh, ja).
- Conversación multi-turno con plantilla de chat integrada (requiere `--jinja` en llama-server).
- Llamada a herramientas (tool calling), dependiente de la plantilla de chat del modelo; la plantilla inyecta la fecha actual en el system prompt.
- Resúmenes y reescritura de texto.
- Generación de código básico (validada en el smoke test con una función pequeña).
- Aritmética elemental (validada en el smoke test).
- Razonamiento de alcance limitado, coherente con un modelo de 2,3 B.
- Modelo solo texto: sin visión ni audio.

## Casos de uso

- Asistente local de escritorio con API compatible con OpenAI: el modelo se sirve con `llama-server` y la plantilla de chat de un LLMTray u equivalente, exponiendo `/v1/chat/completions` en localhost; los 32 768 tokens de contexto permiten mantener hilos largos sin salir del equipo.
- Resumen y reescritura sobre documentos de longitud media: con 32K de contexto caben artículos, informes o notas extensas en una sola pasada; el coste de cuantización de Q5_K-jang (+0,1 % de PPL en texto) es despreciable para esta tarea.
- Agentes con tool calling en entornos embebidos: el modelo emite llamadas a herramientas mediante su plantilla de chat; al pesar 1,9 GB en Q5_K-jang puede ejecutarse en la misma máquina que el orquestador sin GPU dedicada.
- Corrección y generación de código en un pipeline de CI: Q6_K-jang apenas pierde calidad en código (−0,7 % de PPL), por lo que es la variante preferible en tareas de programación; se integraría como paso de verificación de parches mediante la herramienta de agente del ecosistema IPSupport Code.
- Traducción y atención al usuario multilingüe: cubre los ocho idiomas con degradación de perplejidad inferior al 1 % en Q4_K-small; útil para responder consultas en alemán, italiano, portugués, chino o japonés desde una única instancia.
- Procesamiento por lotes nocturno en servidor sin GPU: con `-ngl 0` y cuantización Q4_K-small (1,46 GB) el modelo cabe en RAM de una máquina de bajo coste y procesa colas de resúmenes o clasificaciones.
- Prototipado y evaluación rápida de prompts: las pruebas de humo describen cómo verificar en segundos si una cuantización preserva el formato de tool call antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El autor indica que las puntuaciones oficiales de Microsoft corresponden a BF16 y no a estas cuantizaciones, y que la prueba de siete prompts a temperatura 0 es una prueba de humo, no un benchmark.

Las únicas métricas cuantitativas publicadas son las de degradación de cuantización (variación de perplejidad y divergencia KL frente a BF16), recogidas en la tabla de la sección de especificaciones técnicas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ≈1,46 GB (Q4_K-small), ≈1,79 GB (Q4_K-jang), ≈1,91 GB (Q5_K-jang), ≈2,10 GB (Q6_K-jang), ≈2,44 GB (Q8_0), más la caché KV para el contexto configurado (hasta 32 768 tokens).
- Cabe con holgura en GPU de consumo: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4090, así como en Apple Silicon (M1 en adelante con las builds MLX de 2,1 GB y 1,5 GB).
- GPU de centro de datos (A100, H100) innecesarias; el modelo es de clase dispositivo.
- Opciones de despliegue: llama.cpp/llama-server (requiere compilación del 17 de diciembre de 2026 o posterior; probado con b13642), Ollama y otros frontales compatibles con GGUF, y MLX en macOS.
- Comando de referencia: `llama-server -m Aion-1.0-Instruct-2.3B-Q5_K-jang.gguf -ngl 99 -c 32768 -fa on --jinja`.
- Nota de memoria: `-fa on` activa atención con memoria eficiente, imprescindible para sostener 32K de contexto en GPU pequeñas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Criterio | Aion 1.0 Instruct 2.3B GGUF-jang-imatrix | Modelo base BF16 (microsoft/Aion-1.0-Instruct-2.3B) | Variantes MLX del mismo modelo |
|---|---|---|---|
| Parámetros | 2,29 B | 2,29 B | 2,29 B |
| Contexto | 32 768 tokens | 32 768 tokens | 32 768 tokens |
| Peso en disco | 1,46–2,44 GB | 4,59 GB (GGUF BF16) | 1,5–2,1 GB |
| Calidad | Pérdida medida: +0,4 % PPL (Q4_K-jang) a −0,2 % (Q6_K-jang) en texto | Referencia | no disponible |
| Licencia | MIT | MIT | MIT |
| Soporte de tool calling | Sí (requiere `--jinja`) | Sí | Sí |
| Plataforma | llama.cpp, CPUs y GPU de consumo | GPUs de mayor tamaño | Apple Silicon (macOS) |

## Limitaciones y advertencias

- Sesgos: no se ha publicado análisis de sesgos en la información disponible; el modelo base es de Microsoft y la conversión no altera los sesgos del original.
- Alucinación: al tratarse de un modelo de 2,3 B, la tasa de alucinación esperable es alta en tareas de conocimiento factual; conviene restringir su uso a tareas verficables (resumen, reescritura, formato, código corto).
- Requisito de versión: necesita llama.cpp del 17 de diciembre de 2026 o posterior (b13642 verificado); versiones anteriores pueden no cargar el formato JANG o no interpretar correctamente la plantilla.
- El tool calling depende de `--jinja`; sin esa opción la plantilla de chat del modelo no se aplica y las llamadas a herramientas fallan.
- La plantilla de chat inyecta la fecha actual en el system prompt, lo que puede afectar la reproducibilidad de pruebas deterministas.
- La prueba de calidad publicada es una prueba de humo de siete prompts a temperatura 0, no una evaluación exhaustiva; no hay scores de MMLU, HumanEval ni similares para estas cuantizaciones.
- Licencia MIT: sin restricciones de uso comercial, pero el aviso legal delega en el usuario la conformidad con la licencia y los términos del modelo base.
- Descargo de responsabilidad explícito: el modelo se entrega "tal cual", sin garantías; el autor de la conversión no entrenó el modelo ni asume responsabilidad por daños derivados de su uso.
- Descargas y likes en cero en el momento de la consulta (2026-12-25): el repositorio es reciente y carece de validación por parte de terceros.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/roman220220/Aion-1.0-Instruct-2.3B-GGUF-jang-imatrix
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Variantes MLX: https://huggingface.co/roman220220/Aion-1.0-Instruct-2.3B-gptq-mlx-jang y https://huggingface.co/roman220220/Aion-1.0-Instruct-2.3B-gptq-mlx-jang-small
- Pipeline de cuantización: https://github.com/rromenskyi/quant-ternary/tree/main/aion-quant
- LLMTray (stack local de IA): https://www.ipsupport.us/llmtray/
- IPSupport Code (agente de código): https://ipsupport-llc.github.io/ipsupport-code/
- Dataset Aya usado en la matriz de importancia: https://huggingface.co/datasets/CohereLabs/aya_dataset
