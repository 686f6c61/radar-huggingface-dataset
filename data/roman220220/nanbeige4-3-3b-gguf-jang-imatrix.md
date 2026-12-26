# roman220220/Nanbeige4.3-3B-GGUF-jang-imatrix

## Resumen

Nanbeige4.3-3B-GGUF-jang-imatrix es una conversión cuantizada a GGUF del modelo base Nanbeige4.3-3B, publicada por el usuario roman220220 (IPSupport LLC) el 25 de diciembre de 2026. El modelo base es un LLM de 4,17 mil millones de parámetros de pesos completos, orientado a uso agéntico con soporte opcional de modo de pensamiento (etiquetas think) y llamadas a herramientas. La cuantización emplea el esquema propio "jang" junto con una matriz de importancia (imatrix) para reducir el error en los tensores más sensibles.

El interés de esta ficha reside en que el modelo base usa una arquitectura de transformer "en bucle" (looped-transformer) en la que sus 22 capas se ejecutan dos veces por token, lo que explica tanto el tamaño relativamente grande de la caché KV como la mayor sensibilidad de la cuantización al error acumulado. La conversión ofrece cuatro niveles de cuantización (Q8_0, Q6_K-jang, Q5_K-jang y Q4_K-jang) con métricas de deriva publicadas (PPL y KL), lo que permite elegir el compromiso entre tamaño y fidelidad con datos medidos.

Es relevante ahora porque permite ejecutar un modelo de 3B con capacidades de agente y razonamiento en GPU de consumo mediante llama.cpp, con contexto de hasta 32K con caché KV de 8 bits, y porque documenta de forma inusualmente rigurosa los efectos de la cuantización en arquitecturas en bucle. Licencia Apache 2.0, con soporte declarado de inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con 22 capas ejecutadas dos veces por token) |
| Parámetros totales | 4.169.800.704 (4,17B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens (contexto probado en la configuración de llama-server) |
| Tipos de cuantización | Q8_0, Q6_K-jang, Q5_K-jang, Q4_K-jang |
| Idiomas soportados | Inglés (en) y chino (zh) declarados; la imatrix se calculó con datos en inglés, ruso, chino, japonés y cinco idiomas europeos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado para llama.cpp) |

Detalles de los archivos de cuantización:

| Archivo | Tamaño | Cambio de PPL (texto / código / idiomas) | KL (texto / código / idiomas) |
|---|---|---|---|
| Q8_0 | 4,43 GB | +2,0 % / +0,6 % / -1,8 % | 0,025 / 0,038 / 0,069 |
| Q6_K-jang | 3,91 GB | +3,6 % / +1,3 % / -2,0 % | 0,031 / 0,057 / 0,088 |
| Q5_K-jang | 3,62 GB | +1,9 % / +0,2 % / -1,4 % | 0,048 / 0,080 / 0,079 |
| Q4_K-jang | 3,44 GB | +1,5 % / -2,9 % / -2,2 % | 0,078 / 0,125 / 0,182 |

Medido con `llama-perplexity --kl-divergence`, 20 × 1024 tokens de wikitext-2 test, código de la biblioteca estándar de Python y WMT24++ en ruso, chino, alemán, español, francés y japonés, comparado contra el GGUF BF16 (8,34 GB).

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer de 22 capas con ejecución en bucle: cada capa se aplica dos veces por token. Esta arquitectura reduce el número de capas únicas a cambio de una segunda pasada de cómputo, y tiene dos consecuencias prácticas que la documentación de la cuantización destaca explícitamente: cada error de capa cuenta dos veces, por lo que la cuantización es más sensible que en un transformer convencional del mismo tamaño; y la caché KV es más grande de lo habitual para un modelo de 3B, porque cada una de las dos pasadas mantiene su propia caché.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento, ni el uso de RLHF o DPO en el modelo base. La matriz de importancia (`imatrix-Nanbeige4.3-3B.gguf`) se calculó sobre el modelo en BF16 con un cuarto de wikitext-2, un cuarto de código Python y la mitad de prompts y respuestas escritas por humanos (dataset Aya de CohereLabs) en inglés, ruso, chino, japonés y cinco idiomas europeos, con el formato de chat del modelo. El pipeline de cuantización empleado es quant-ternary (github.com/rromenskyi/quant-ternary).

El esquema "jang" mantiene la atención, el embedding y la matriz de salida en Q8_0 y reduce únicamente el MLP; en Q4_K-jang, el tensor `ffn_down` del MLP se mantiene en Q5_K. Además, el modelo soporta una plantilla de chat con modo de pensamiento opcional y llamadas a herramientas, activable con `--jinja` en llama-server; el pensamiento se desactiva con `"chat_template_kwargs": {"enable_thinking": false}`.

## Capacidades

- Generación de texto en inglés y chino con plantilla de chat propia (conversacional).
- Razonamiento con modo de pensamiento opcional (etiquetas think), que puede extenderse hasta unos 5.900 tokens según la documentación del autor.
- Llamadas a herramientas (tool calls) mediante la plantilla de chat del modelo, que requiere `--jinja`.
- Uso agéntico con razonamiento multi-paso.
- Escritura y depuración de código (verificado con prompts de código, SQL y JSON).
- Aritmética y resolución de puzzles lógicos (con resultados mixtos en Q4_K-jang).
- Resumen de textos y diagnóstico de logs.
- Capacidad de seguir instrucciones en el formato de chat del modelo.
- No se ha documentado soporte de visión, audio ni modalidades adicionales.

## Casos de uso

- Atención al cliente automatizada en inglés o chino: el modelo mantiene conversaciones multi-turno con una ventana de hasta 32K tokens y una caché KV reducida a 8 bits, lo que permite sesiones largas en hardware modesto (6,43 GB de VRAM con Q5_K-jang a 32K).
- Agentes locales de automatización: las llamadas a herramientas nativas con `--jinja` permiten integrar el modelo en flujos que consultan APIs o ejecutan acciones encadenadas desde una máquina de escritorio.
- Asistente de código en entornos con GPU de consumo: el modelo responde a prompts de código y SQL, y su tamaño (3,62 GB en Q5_K-jang) permite alojarlo junto a otras herramientas de desarrollo en una GPU de 8-12 GB.
- Diagnóstico de logs y resumen operativo: la documentación del autor verifica un prompt de diagnóstico de logs y otro de resumen; el contexto largo de 32K permite pasar archivos de log completos.
- Generación de JSON y SQL estructurado: verificado en la batería de pruebas del autor; útil para tareas de extracción de datos y conversión de formatos en pipelines locales.
- Despliegue de API compatible con OpenAI en local: con llama-server y `--jinja` se expone una API compatible que puede sustituir a endpoints en la nube para cargas de trabajo ligeras y sensibles en privacidad.
- Evaluación de cuantizaciones en investigación: los archivos con métricas PPL y KL publicadas y la imatrix incluida permiten reproducir y estudiar el efecto de la cuantización en arquitecturas en bucle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo declara una prueba cualitativa con 18 prompts (código, aritmética, SQL, JSON, resumen, datos, diagnóstico de logs y llamadas a herramientas), en la que Q5_K-jang respondió correctamente a todos y Q4_K-jang falló un puzzle lógico. Las métricas cuantitativas disponibles son las de deriva de cuantización (PPL y KL) recogidas en la sección de especificaciones técnicas.

## Requisitos de hardware

- VRAM para inferencia (según la model card, buffers de llama-server con todas las capas en GPU y caché KV de 8 bits):
  - Q5_K-jang a 32K de contexto: 6,43 GB (GPU sola), 7,04 GB (GPU + CPU).
  - Q4_K-jang a 32K de contexto: 6,25 GB (GPU sola), 6,86 GB (GPU + CPU).
  - Q4_K-jang a 8K de contexto: 3,78 GB (GPU sola), 4,36 GB (GPU + CPU).
  - El driver de la GPU necesita memoria adicional.
- GPU recomendadas: no especificadas por el autor; por consumo de VRAM, cabe en GPU de consumo de 8 GB (RTX 3070, RTX 4060 Ti 8GB) a 8K con Q4_K-jang, y en GPU de 12-16 GB (RTX 4070, RTX 4080, RTX 4090) a 32K con Q5_K-jang. No hay requisitos documentados para A100 ni H100.
- Despliegue: llama.cpp (versión probada: b13642) mediante `llama-server`; existe una app de macOS y Windows del autor (LLMTray) que sirve una API compatible con OpenAI. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.
- Comando de referencia documentado: `llama-server -m Nanbeige4.3-3B-Q5_K-jang.gguf -ngl 99 -c 32768 -fa on -ctk q8_0 -ctv q8_0 --jinja --temp 0.6 --top-p 0.95`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-GGUF-jang-imatrix (este) | 4,17B | 32K | Q8_0, Q6_K, Q5_K, Q4_K (jang) | Apache 2.0 | GGUF en este repo; base en HF |
| Nanbeige4.3-3B (base, BF16) | 4,17B | No disponible | BF16 (GGUF, 8,34 GB) | Apache 2.0 | Hugging Face |
| Alternativas de 3B con tool calling | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el modelo solo declara inglés y chino, por lo que su cobertura en otros idiomas (incluido el español, aunque aparece en la imatrix) no está garantizada.
- Riesgo de alucinación: no evaluado con benchmarks; la model card solo reporta una prueba cualitativa con 18 prompts.
- Longitud de contexto: 32K es el contexto configurado y probado, pero también implica una caché KV más grande que en modelos de 3B convencionales por la doble pasada de capas.
- Coste del modo de pensamiento: las respuestas con etiquetas think pueden alcanzar hasta 5.900 tokens, lo que incrementa la latencia y el consumo de tokens de salida.
- Cuantización: la sensibilidad de esta arquitectura hace que Q4_K-jang tenga un KL 1,6 a 2,3 veces mayor que Q5_K-jang; el autor recomienda Q5_K-jang como compromiso. Las métricas de deriva (PPL y KL) deben interpretarse con cautela, ya que la PPL varía un 1-2 % solo por efectos numéricos (BF16 contra sí mismo con flash attention desactivado da +1,8 % / +0,8 % / +2,0 %).
- Requisito de plantilla: las llamadas a herramientas exigen `--jinja`; sin ella, las llamadas a funciones no funcionan.
- Licencia: Apache 2.0, igual que el modelo base, sin restricciones adicionales documentadas para uso comercial.
- Descargo del autor: el repositorio es una conversión de terceros proporcionada "tal cual", sin garantía; el autor no entrenó el modelo y no se responsabiliza de sus salidas ni del cumplimiento legal por parte del usuario.
- Repositorio sin descargas ni valoraciones en el momento de la ficha (0 descargas, 0 likes), por lo que no hay validación comunitaria independiente.
- No se documentan datos de preentrenamiento, RLHF/DPO ni benchmarks oficiales; los datos de evaluación del modelo base no están incluidos en la fuente.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/roman220220/Nanbeige4.3-3B-GGUF-jang-imatrix
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Pipeline de cuantización (quant-ternary): https://github.com/rromenskyi/quant-ternary
- Dataset Aya (usado para la imatrix): https://huggingface.co/datasets/CohereLabs/aya_dataset
- LLMTray (stack de IA local del autor): https://www.ipsupport.us/llmtray/
- IPSupport Code (agente de código del autor): https://ipsupport-llc.github.io/ipsupport-code/
- Licencia: https://huggingface.co/roman220220/Nanbeige4.3-3B-GGUF-jang-imatrix/blob/main/LICENSE
