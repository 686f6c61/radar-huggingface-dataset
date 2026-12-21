# PeterPetir/Qwen3.5-2B-DeepSeek-Distill-DPO-NKC-Q6K-GGUF

## Resumen

Qwen3.5-2B-DeepSeek-Distill-DPO-NKC-Q6K-GGUF es una cuantización GGUF en formato Q6_K de un ajuste fino derivado de Qwen/Qwen3.5-2B, publicado por el usuario PeterPetir. El modelo parte del checkpoint base estándar de Qwen3.5-2B (no una versión uncensored ni abliterated) y sobre él se aplica un pipeline de tres etapas: SFT con enfoque "reasoning-first" sobre 6.000 filas seleccionadas, DPO con TRL DPOTrainer y un refinamiento disperso en espacio de pesos denominado por el autor "Safe NKC-Style", que afecta a menos del 0,2% de los pesos de las proyecciones `down_proj` y `o_proj` con puertas de validación y rollback automático.

El objetivo declarado es ofrecer un asistente conversacional ligero que funcione íntegramente en CPU (0 GPU) en equipos con 8 GB de RAM, con una velocidad medida de 17-18 tokens por segundo en un Intel Core i5-1135G7. El repositorio incluye además un binario CLI en Rust llamado `rusdi` para Linux x86_64 con herramientas de búsqueda web, lectura de ficheros y ejecución de Python, junto con un `Modelfile` para Ollama y un ejemplo de configuración de `llama-server`.

Es relevante porque ejemplifica una tendencia de ajustes finos pequeños y desplegables en local sin acelerador, con documentación transparente de resultados y fallos. La ficha debe leerse con cautela: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, la información técnica proviene casi exclusivamente de la model card del autor y no hay benchmarks estandarizados publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | 2B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 8192 tokens (valor usado en la configuración de ejemplo de `llama-server`; no confirmado como máximo del modelo) |
| Tipos de cuantizacion | Q6_K (única versión publicada en este repositorio) |
| Idiomas soportados | indonesio (id), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Qwen3.5-2B-DeepSeek-Distill-DPO-NKC-v3-Q6_K.gguf`, 1,5 GiB) |

Otros datos del repositorio: tamaño total 1,6 GB; incluye binario `bin/rusdi-linux-x86_64` (2,3 MB), `Modelfile` para Ollama y `config/models.ini.example` para `llama-server`. Fecha de creación: 2026-12-21.

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parámetros. La model card no detalla la arquitectura interna (número de capas, dimensiones, mecanismo de atención), por lo que esos datos figuran como no disponibles.

El pipeline de ajuste consta de cuatro etapas documentadas por el autor:

1. **Selección y expansión del conjunto SFT a 6.000 filas.** Se descartan filas consideradas inútiles del dataset anterior (llamadas a herramientas vacías, etiquetas think filtradas, respuestas de más de 2.600 caracteres, duplicados) y se añaden ejemplos de seis áreas generados por un profesor denominado `deepseek-v4.1-flash`: problemas matemáticos narrados, conceptos de física, deducción lógica, depuración de código breve, extracción estructurada y disciplina anti-alucinación.
2. **SFT con QLoRA en modo reasoning-first** (r=16, α=32). Se entrena al modelo para emitir 2-3 líneas breves de razonamiento antes de una línea `Respuesta:` cuando `enable_thinking=False`.
3. **DPO con TRL DPOTrainer** (LoRA r=8, β=0,1). Se busca reducir adivinaciones espontáneas incorrectas, bucles de etiquetas think, eco del system prompt, comportamiento complaciente (yes-man), alucinación de ficheros no leídos y LaTeX sin procesar.
4. **Refinamiento disperso en espacio de pesos "NKC-Style"** sobre menos del 0,2% de los pesos de `down_proj`/`o_proj`, con tasa de aprendizaje 1e-4, puertas de pérdida y de generación, y rollback automático.

Finalmente se cuantiza a Q6_K para conservar la precisión de los pesos de un modelo de 2B manteniendo un tamaño manejable en 8 GB de RAM. El autor aclara explícitamente que la etapa NKC no es una compilación completa de donantes entre arquitecturas, sino una edición dispersa sobre el mismo modelo.

## Capacidades

- Generación de texto conversacional en inglés e indonesio.
- Razonamiento breve en modo "reasoning-first": el modelo emite 2-3 líneas de pasos antes de la respuesta cuando se desactiva el modo thinking.
- Resolución de problemas matemáticos narrados y conceptos de física (según los pilares de entrenamiento declarados).
- Deducción lógica y extracción de información estructurada.
- Depuración de código breve (el autor recomienda usar el modelo de 4B o `run_python` para depuración multi-función compleja).
- Llamada a herramientas (tool calling) mediante el CLI `rusdi`, que expone `web_search`, `fetch_url`, `read_file`, `list_dir` y `run_python`.
- Uso como agente local en un bucle multi-paso con herramientas, orientado a entornos sin GPU.
- Comportamiento anti-alucinación entrenado explícitamente para no inventar ficheros que no ha leído.
- No se declaran capacidades de visión, audio ni modo thinking completo con etiquetas think visibles.

## Casos de uso

- **Asistente conversacional local en portátil sin GPU.** El modelo está pensado para ejecutarse 100% en CPU con 8 GB de RAM a 17-18 tokens por segundo, lo que permite mantener una conversación interactiva fluida en equipos de gama media sin acelerador gráfico.
- **Agente ligero con búsqueda web.** A través del CLI `rusdi`, el modelo puede invocar `web_search` y `fetch_url` para responder preguntas que requieran información actualizada; la model card documenta una demo funcional de `web_search` en CLI.
- **Automatización de tareas de sistema de archivos.** Las herramientas `read_file` y `list_dir` permiten al modelo inspeccionar directorios y leer ficheros antes de responder, con entrenamiento específico para evitar alucinar contenido de ficheros no leídos.
- **Cálculo asistido con ejecución de Python.** La herramienta `run_python` permite delegar cálculos numéricos y comprobaciones en un intérprete real, reduciendo errores aritméticos en problemas de varios pasos.
- **Extracción estructurada de información.** El pilar `structured_extraction` del SFT lo hace adecuado para convertir texto libre en campos estructurados (formularios, fichas, registros) en inglés o indonesio.
- **Tutoría breve de matemáticas y física.** El modo reasoning-first emite pasos intermedios cortos antes de la respuesta, útil para explicaciones didácticas de problemas narrados y conceptos de física.
- **Base para ajustes finos adicionales.** Al estar bajo licencia Apache 2.0 y en formato GGUF, puede servir como punto de partida para experimentos de cuantización o ajuste en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí documenta pruebas propias en CPU (Intel Core i5-1135G7, 7,6 GiB de RAM, 0 GPU):

| Prueba | Resultado | Nota del autor |
|---|---|---|
| Velocidad de generación (`tg`) | 17,1-18,0 t/s | 2,5-3 veces más rápido que su modelo 4B-Distill (~5,8 t/s) |
| Saludo ("Halo!") | PASS (4,3 s, 18,0 t/s) | Sin bucles, sin etiquetas think filtradas, sin eco |
| Holdout nuevo (descuento 20% + 20%) | PASS (36%) (6,3 s, 17,1 t/s) | No se queda atascado en 40%; razona en pasos breves |
| Demo de `web_search` vía `rusdi` | PASS | Llamada a herramienta de búsqueda web desde el CLI |
| Problema ambiguo (120 km a 60 km/h, vuelta a 30 km/h) | FAIL (responde 60 km/h) | Interpreta mal la frase "vuelta a 30 km/h" como distancia de 30 km |

Estos datos son pruebas informales del autor, no benchmarks reproducibles de la comunidad.

## Requisitos de hardware

- **VRAM estimada:** no disponible como requisito de GPU; el modelo está diseñado para ejecutarse en CPU.
- **RAM:** 8 GB recomendados según el autor (el fichero GGUF Q6_K ocupa 1,5 GiB).
- **GPU recomendadas:** no aplica; el autor lo posiciona explícitamente como "100% CPU-only". Puede ejecutarse en GPU si se dispone de ella mediante `llama.cpp` o `llama-server`, pero no hay datos de rendimiento en GPU.
- **Cabe en GPU de consumo:** sí, por tamaño (1,5 GiB en Q6_K), aunque no hay mediciones publicadas.
- **Opciones de despliegue:** `llama-server` (con `--ctx-size 8192 --threads 4 --flash-attn on --cache-type-k q8_0 --cache-type-v q8_0` como ejemplo), Ollama (mediante `Modelfile`), CLI `rusdi` para Linux x86_64. Compatible con endpoints según los tags del repositorio.
- **Latencia y throughput:** 17,1-18,0 tokens por segundo en Intel Core i5-1135G7 con 4 hilos; latencias de 4,3 s para un saludo y 6,3 s para un problema de descuentos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-DeepSeek-Distill-DPO-NKC-Q6K-GGUF (este) | 2B | 8192 (config. de ejemplo) | Apache 2.0 | Hugging Face, GGUF Q6_K | 0 descargas, 0 likes; ajuste DPO + refinamiento NKC |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Apache 2.0 | Hugging Face | Modelo base sin ajuste DPO ni refinamiento |
| PeterPetir/Qwen3.5-4B-DeepSeek-Distill-Uncensored-Q4KM-GGUF | 4B | No disponible | No disponible en la información | Hugging Face, GGUF Q4_K_M | Versión 4B del mismo autor, ~5,8 t/s en CPU; recomendada para depuración compleja |

No hay datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- **Idiomas:** solo se declaran indonesio e inglés; el rendimiento en castellano no está documentado y probablemente sea inferior.
- **Razonamiento matemático frágil en enunciados ambiguos:** el propio autor documenta un fallo en un problema de velocidad media con fraseo ambiguo.
- **Alucinación:** aunque el entrenamiento incluye un pilar anti-alucinación y DPO contra invención de ficheros, sigue siendo un modelo de 2B y puede alucinar en tareas abiertas.
- **Contexto limitado:** la configuración de ejemplo usa 8192 tokens; no se confirma un máximo mayor.
- **Tamaño pequeño:** 2B parámetros implica menor capacidad de razonamiento multi-paso y depuración de código complejo; el autor recomienda el modelo de 4B o `run_python` para esos casos.
- **Licencia Apache 2.0:** permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-2B.
- **Madurez del proyecto:** 0 descargas y 0 likes en el momento de la consulta; documentación en indonesio; sin benchmarks estandarizados ni validación independiente.
- **Binario `rusdi`:** solo se distribuye para Linux x86_64; no hay builds para otras plataformas en la información disponible.
- **Recuento de parámetros sin verificar:** el tamaño de 2B proviene del nombre del modelo base, no de un recuento confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/PeterPetir/Qwen3.5-2B-DeepSeek-Distill-DPO-NKC-Q6K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio GitHub del CLI `rusdi` y notebook Colab: https://github.com/peterpetir123/qwen3.5-2b-deepseek-distill-dpo-nkc
- Modelo 4B del mismo autor: https://huggingface.co/PeterPetir/Qwen3.5-4B-DeepSeek-Distill-Uncensored-Q4KM-GGUF
