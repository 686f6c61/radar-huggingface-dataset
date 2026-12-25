# shafire/SpectraMind-v2

## Resumen

SpectraMind v2 es un ajuste fino mediante LoRA del modelo MoE Qwen4 35B-A3B, desarrollado por Shafaet Brady Hussain (usuario shafire en Hugging Face) y orientado a investigación local en matemáticas cuánticas, respuestas breves y verificación de evidencias. El modelo se distribuye como un único archivo GGUF cuantizado (UD-IQ3_S, 30,13 GB) listo para ejecutarse con llama.cpp, sin necesidad de descargar los pesos base ni adaptadores adicionales.

La propuesta del autor es permitir inferencia local en equipos de consumo: el archivo fue probado con un PC de 32 GB de RAM y una RTX 3050 de 8 GB usando llama.cpp con soporte `qwen4exp`. El modelo activa aproximadamente 3B parámetros por token pese a almacenar 56,38B valores en total (incluyendo embeddings de n-gramas y un bloque extra de predicción), una discrepancia que el autor documenta explícitamente frente a la nomenclatura 35B-A3B de Qwen.

Es relevante ahora porque combina un MoE grande cuantizado a ~3 bits con cuantización imatrix, plantilla de chat Jinja embebida con notas condicionales y un conjunto opcional de calculadoras Python para verificar resultados fuera del modelo. La evaluación publicada por el autor (Zenodo y GitHub) reporta resultados comparativos frente a los pesos originales de Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4), con embeddings de n-gramas y bloque extra de predicción; requiere build de llama.cpp con soporte `qwen4exp` |
| Parametros totales | 56.376.690.560 valores almacenados en 912 tensores (35,04B fuera de embeddings, 20,48B en embeddings, 0,86B en bloque 40); nombre comercial 35B-A3B |
| Parametros activos | ~3B por token |
| Longitud de contexto | 4.096 tokens configurados como máximo en las pruebas del autor; contextos mayores en metadatos no verificados |
| Tipos de cuantizacion | GGUF UD-IQ3_S (~3 bits) con cuantización imatrix |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF único (30.130.816.192 bytes) con tokenizer y plantilla de chat embebidos |

## Arquitectura y entrenamiento

SpectraMind v2 parte de Qwen/Qwen4-35B-A3B, un transformer Mixture-of-Experts con unos 3B parámetros activos por token. El ajuste se realizó con LoRA sobre los pesos originales y posteriormente se cuantizó a GGUF UD-IQ3_S usando imatrix, comprimiendo el archivo a 30,13 GB. El autor advierte que el conteo de 56,38B valores incluye los embeddings de n-gramas de gran tamaño y un bloque adicional de predicción (bloque 40), de ahí la diferencia con la denominación 35B-A3B.

El entrenamiento se complementa con una plantilla Jinja de aproximadamente 16 KB (`research-template.jinja`) que añade notas condicionales y plantillas de razonamiento; el autor indica que sustituir la plantilla embebida degrada el rendimiento. La evaluación de 39 preguntas nuevas muestra 30 aciertos con SpectraMind v2 frente a 28 con Qwen4 original, y 34/39 con los pesos originales usando la plantilla de referencia; el autor también documenta ajustes de "effort" de razonamiento (off/high) en clientes compatibles.

## Capacidades

- Generación de texto orientada a matemáticas y física cuántica (QKE, productos ηQ y θQ, separación de casos por cambios aditivos en Q).
- Resolución de cuestiones de investigación con respuestas breves y verificables.
- Extracción exacta de datos: el autor reporta 24/24 extracciones exactas en su prueba inicial.
- Soporte de razonamiento extendido mediante configuración de effort (off/high) y etiquetas think en clientes compatibles con plantilla Jinja.
- Plantilla de chat embebida con notas condicionales y consignas por defecto.
- Conversación multi-turno básica (pipeline text-generation, etiqueta conversational), con contexto de 4.096 tokens.
- Interpretación de lenguaje natural en inglés únicamente.
- No se documentan capacidades de visión, audio, tool calling ni function calling.

## Casos de uso

- Investigación en computación cuántica: el modelo responde preguntas sobre estructuras QKE, identidades ηQ y θQ y qué mediciones distinguen configuraciones equivalentes en aritmética exacta, útil para borradores de notas o generación de hipótesis.
- Verificación de cálculos con calculadoras externas: el Windows Research Lab opcional incluye seis calculadoras Python con 19 tests (matemáticas y almacenamiento) y cifrado de doble clave, lo que permite contrastar las respuestas del modelo con cómputo determinista sin salir del entorno local.
- Extracción estructurada de datos científicos: dado el reporte de 24/24 extracciones exactas, el modelo puede usarse para tabular parámetros de experimentos o papers con revisión posterior.
- Generación de preguntas de control en evaluación de LLMs: el modelo y su plantilla se emplean para reproducir análisis emparejados, comparando respuestas del modelo ajustado frente a los pesos originales.
- Asistentes de laboratorio aislados: la ejecución con `--offline` y `--host 127.0.0.1` permite servir el modelo en equipos sin conexión, adecuado para material sensible alojado en máquinas de laboratorio.
- Docencia universitaria de matemáticas: con razonamiento extendido y contexto corto, el modelo puede responder problemas breves de álgebra cuántica o estadística, siempre que se contraste con la calculadora.

## Benchmarks y rendimiento

| Prueba | SpectraMind v2 | Qwen4 original | Notas |
|---|---|---|---|
| Primera batería (41 preguntas) | 40/41 | no disponible | Resultado reportado por el autor |
| Extracciones exactas | 24/24 | no disponible | Resultado reportado por el autor |
| Preguntas nuevas (39) | 30/39 | 28/39 | Mismo conjunto de preguntas |
| Preguntas nuevas con plantilla de referencia (39) | — | 34/39 | Pesos originales con `research-template.jinja` |
| Comparativa SpectraMind Q (48 preguntas) | 23/48 | 29/48 (SpectraMind Q) | Documento independiente en Zenodo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del archivo GGUF: 30,13 GB, por lo que se necesita al menos 32 GB de memoria (RAM o VRAM combinadas) para cargar con offloading parcial.
- Configuración de pruebas del autor: 32 GB de RAM y RTX 3050 de 8 GB con llama.cpp b12969 (Vulkan, Windows), usando `--fit on --fit-target 1024`.
- En GPU consumer no cabe íntegramente en 8 GB; el offloading a CPU y la cuantización a ~3 bits permiten ejecución parcialmente acelerada.
- En GPU profesional (A100 40/80 GB, H100 80 GB) el archivo puede cargarse completo, con throughput muy superior al de la RTX 3050, aunque no se publican cifras de latencia o tokens/s.
- Servidor local recomendado: llama.cpp (`llama-server`) con soporte `qwen4exp` y `--jinja`; no se documenta compatibilidad con vLLM, Ollama o TGI.
- Parámetros de ejemplo del autor: `-c 4096 --parallel 1 --reasoning-effort off --offline --host 127.0.0.1 --port 8080`.
- Descarga alternativa por BitTorrent: archivo `.torrent` y magnet URI publicados, con web seed de Hugging Face; mirar Academic Torrents.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SpectraMind v2 | 56,38B almacenados / ~3B activos | 4.096 configurados | Apache 2.0 | GGUF único en HF (30,13 GB) |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (misma estructura, más bloques) | no disponible | no disponible en la información | Pesos completos en HF |
| SpectrumMind Q (shafire) | Heredado de v2 | no disponible | no disponible en la información | HF (`shafire/SpectraMind-Q`) |
| Qwen4-35B-A3B-GGUF (Unsloth) | 56,38B almacenados | no disponible | no disponible en la información | GGUF en HF |

No se dispone de datos comparativos de rendimiento frente a modelos de terceros en la información suministrada.

## Limitaciones y advertencias

- Contexto máximo probado por el autor: 4.096 tokens. Los valores superiores que aparezcan en metadatos no han sido verificados y pueden degradar la calidad.
- Únicamente inglés; no se garantiza funcionamiento en castellano ni en otros idiomas.
- Riesgo de alucinación en cálculos: el propio autor recomienda verificar los resultados con calculadoras externas, y los tests del Lab solo cubren 19 casos.
- La plantilla Jinja embebida es crítica: sustituirla elimina notas condicionales e instrucciones por defecto y reduce el rendimiento (34/39 con plantilla de referencia frente a resultados sin ella).
- Rendimiento variable según "effort": el modo `off` y el modo `high` producen comportamientos distintos; no se documenta estabilidad en todos los clientes.
- Requiere una build de llama.cpp con soporte `qwen4exp`; versiones antiguas no podrán cargar el modelo.
- Los archivos de entrenamiento y desarrollo no están públicos; el acceso requiere solicitud mediante discusión en Hugging Face, lo que limita la reproducibilidad externa.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan responsabilidades ni garantías del autor sobre calidad en producción.
- Tamaño de archivo elevado (30 GB) puede dificultar la distribución; se ofrece BitTorrent como alternativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shafire/SpectraMind-v2
- Descarga directa del GGUF: https://huggingface.co/shafire/SpectraMind-v2/resolve/main/SpectraMind-v2-UD-IQ3_S.gguf?download=true
- Plantilla de referencia: https://huggingface.co/shafire/SpectraMind-v2/resolve/main/research-template.jinja?download=true
- Repositorio GitHub: https://github.com/ResearchForumOnline/research
- Evaluación emparejada en Zenodo: https://doi.org/10.5281/zenodo.25254443
- Reproducción del análisis: https://github.com/ResearchForumOnline/research/tree/main/artifacts/spectramind-v2-paired-evaluation-1.0
- Comparativa de cuatro vías (SpectraMind Q): https://doi.org/10.5281/zenodo.25257241
- Modelo Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF parent (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- SpectraMind Q: https://huggingface.co/shafire/SpectraMind-Q
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Academic Torrents: https://academictorrents.com/details/e078759af78763040a564e1382357ee585b8584c
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
