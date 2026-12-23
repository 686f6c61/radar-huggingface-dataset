# off-engineering/Qwen4-35B-A3B-shifter-gfx11

## Resumen

Qwen4-35B-A3B-shifter-gfx11 es una cuantización agresiva en formato EXL3 de 3 bits del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario off-engineering. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y 3.000 millones activos, orientado a generación de texto, conversación y flujos de agentes con tool calling. La build incorpora una capa de superposición ("overlay") calibrada y una variante denominada `qwen4-e1-smooth12` que reduce 12 capas MoE a 2,5 bits por peso, manteniendo el resto en 3,0 bits.

El objetivo declarado por el autor no es competir con modelos en precisión completa sobre GPUs discretas, sino hacer viable un agente local de código y tool calling sobre APUs AMD RDNA3/RDNA3.5 (`gfx11`) de bajo coste y memoria unificada, como Radeon 780M (`gfx1103`), 880M/890M (`gfx1150`) o Strix Halo/8060S (`gfx1151`). Está pensado para equipos con 24-32 GB de RAM unificada, y se distribuye bajo licencia Apache 2.0 con soporte de inglés y español.

La relevancia de esta ficha es doble: por un lado documenta una cuantización de 3 bits de un MoE de 35B con mediciones reales de rendimiento en hardware de consumo; por otro, muestra el estado del arte en despliegue local sobre iGPU AMD mediante el runtime `shifter-gfx11`, un fork de `shifter-780m`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen4; detalles internos de capas y atención no disponibles |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según el nombre del modelo; recuento no verificado) |
| Longitud de contexto | Hasta 262.144 posiciones (medido en el runtime shifter-gfx11; el modelo base declara contexto largo, valor exacto no disponible) |
| Tipos de cuantizacion | EXL3 de 3 bits (3,0 bpw) con 12 capas MoE a 2,5 bpw (`qwen4-e1-smooth12`); KV/QSA en Q4 opcional (`ENGINE_KV_Q4=1`) |
| Idiomas soportados | Inglés (en) y español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 cuantizado) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token. Esta release no reentrena el modelo: parte de los pesos originales en BF16 y aplica una cuantización calibrada EXL3 a 3,0 bits por peso, con una capa de superposición (overlay) que corrige el error de cuantización en las capas más sensibles. Adicionalmente, la variante `qwen4-e1-smooth12` identifica las 12 capas MoE menos sensibles y las recuantiza desde los pesos BF16 originales a 2,5 bpw, mientras las 28 restantes permanecen a 3,0 bpw. Según el autor, esto reduce el peso de los arenas a 13,6 GiB y el residente del motor a unos 17,0 GiB incluyendo scratch de runtime y estado.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens vistos ni si se aplicó RLHF o DPO; esos datos corresponden a la model card de Qwen/Qwen4-35B-A3B y no están incluidos en la información proporcionada. La innovación técnica destacable de esta build es la combinación de cuantización EXL3 calibrada con un runtime específico para iGPU AMD (`shifter-gfx11`), que incluye decodificación especulativa con MTP (`K=4`), verificación de sufijos (`HX_LOOKUP=1`) y slabs KV/QSA paginados y perezosos para sostener contexto de 262.144 posiciones en memoria unificada.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y español.
- Razonamiento y matemáticas: el autor reporta 95,0% en GSM8K-100 y 80,67% en MMLU-300 (muestras pequeñas, indicativas).
- Generación y edición de código, con benchmarks propios de decode sobre tareas de código, prosa y copia/edición.
- Tool calling y function calling: la build está etiquetada como `agentic` y el autor reporta un A/B específico de tool calling con formato XML (`agentic_xml`).
- Soporte de agentes y razonamiento multi-paso, con sesiones concurrentes (`B=2..4`) verificadas sin fugas de XML en 12/12 pruebas.
- Modo de decodificación especulativa con MTP (`K=1..4`) para acelerar la generación.
- Capacidades multilingües limitadas a inglés y español según la metadata.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Agente local de código en portátil o mini-PC con APU AMD: el modelo cabe en 24-32 GB de RAM unificada (17,0 GiB residentes más KV/QSA perezosos) y ofrece 67,6 tok/s medios en decode de código a 35 W, suficiente para autocompletado y edición asistida sin GPU discreta.
- Asistente de tool calling en producción doméstica: con etiqueta `agentic` y soporte de `agentic_xml`, puede orquestar llamadas a funciones en flujos de automatización personal o de pequeño equipo, con un A/B medido de 35,2 a 49,2 tok/s tras cambiar el drafter especulativo.
- Atención al cliente multi-turno en español e inglés: el contexto de hasta 262.144 posiciones permite mantener historiales largos de conversación, y el modo concurrente `B=2..4` (46,7-55,2 tok/s agregados en HTTP E2E) soporta varias sesiones simultáneas.
- Procesamiento de documentos largos con copia y edición: el modo copy/edit alcanza 110,7 tok/s medios gracias a la verificación de sufijos (`HX_LOOKUP=1`), útil para reescritura de ficheros, resúmenes con citas y transformaciones de texto extenso.
- Prototipado de agentes multi-paso en investigación: el runtime expone `decode_batch` y `decode_batch_spec_k` con métricas de aceptación (99,1-109,3 tok/s agregados condicionados a la aceptación), lo que permite estudiar el compromiso entre latencia y precisión en hardware de consumo.
- Evaluación de cuantizaciones agresivas: al ser una build EXL3 de 3 bits con capas a 2,5 bpw, sirve como banco de pruebas para medir la degradación de calidad (MMLU-300, GSM8K-100) frente a cuantizaciones de mayor precisión en el mismo hardware.
- Despliegue en consolas y equipos con memoria unificada: el autor cita Radeon 780M, 880M/890M y Strix Halo 8060S como objetivos, lo que habilita agentes locales en dispositivos de bajo consumo (35 W medidos).

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Ryzen AI 9 HX 370 / Radeon 890M, 35 W, 32 GB LPDDR5X-7500:

| Metrica | Valor | Notas |
|---|---:|---|
| Asignación residente del motor | 17,03 GiB | 13,60 GiB pesos + ~3,4 GiB scratch; KV/QSA perezosos |
| KV + QSA a 262.144 posiciones | hasta 2.464 MiB (2,4 GiB) | `ENGINE_KV_Q4=1`, comprometido bajo demanda |
| Prefill en frío (4K-32K) | 1.034-1.104 tok/s | 4K: 1.034; 8K: 1.093; 16K: 1.098; 32K: 1.094-1.104 |
| Decode código | 67,6 tok/s medios (61,4-79,0) | 2 pasadas × 6 prompts, ~2,7K prompt, 128 out, greedy, MTP K=4 |
| Decode prosa | 59,1 tok/s medios (51,6-67,5) | Mismo protocolo |
| Decode copia/edición | 110,7 tok/s medios (102,7-114,9) | Con `HX_LOOKUP=1` |
| Multi-slot B=2 HTTP E2E | 46,7-48,4 tok/s agregados | Incluye prefill y tareas mixtas |
| Multi-slot B=4 HTTP E2E | 54,5-55,2 tok/s agregados | Incluye prefill y tareas mixtas |
| Multi-slot steady (`decode_batch`) | B=2: 66,6; B=3: 79,2; B=4: 88,7 tok/s agregados | Mediana de 12 rondas, 35 W |
| Multi-slot especulativo (`decode_batch_spec_k`) | 99,1-109,3 tok/s agregados | Condicionado a aceptación, `MaxVerify=8` |
| Tool-calling A/B (`agentic_xml`) | 35,2 → 49,2 tok/s (+39,8%) | Muestra corta de 56 tokens, smoke test |
| MMLU-300 | 242/300 (80,67%) | +3,34 pp frente al baseline previo (77,33%); muestra pequeña |
| GSM8K-100 | 95/100 (95,0%) | Puntuación combinada 337/400 (84,25%) |
| Estabilidad concurrente B=3 (5,4K-12,5K) | 0 fugas XML | 12/12 paridad exacta en `qwen4_decode_batch` |

No se han publicado resultados de benchmarks estándar adicionales (HumanEval, MMLU completo, etc.) en la información disponible. Las cifras de MMLU-300 y GSM8K-100 son de muestras reducidas y el propio autor las califica de indicativas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 17,03 GiB residentes del motor (13,60 GiB de pesos + ~3,4 GiB de scratch y estado) más hasta 2,4 GiB de KV/QSA a 262.144 posiciones; el total observado con un prompt vivo de ~120K fue de 18,59 GiB entre VRAM y GTT.
- Memoria recomendada: 24-32 GB de RAM unificada; el autor indica que con 16 GB y offloading a NVMe es una proyección de investigación no implementada en esta release.
- GPU/APU objetivo: AMD RDNA3/RDNA3.5 (`gfx11`), concretamente Radeon 780M (`gfx1103`), 880M/890M (`gfx1150`) y Strix Halo/Radeon 8060S (`gfx1151`). No está pensado para GPUs discretas NVIDIA o AMD de gama alta.
- Cabe en GPU de consumo: sí, en iGPU AMD con memoria unificada de 24-32 GB; no se reportan pruebas en RTX 4090, A100 ni H100, y el formato EXL3 con el runtime `shifter-gfx11` es específico de `gfx11`.
- Opciones de despliegue: runtime `shifter-gfx11` (fork de `busterwood/shifter-780m`), con servidor HTTP (`hx/http_bench.py`), `decode_batch` y `decode_batch_spec_k`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build; el autor compara contra `llama.cpp` b13327 en su documento de benchmarks, pero no indica que esta cuantización EXL3 sea compatible con él.
- Latencia y throughput estimados: prefill en frío de 1.034-1.104 tok/s entre 4K y 32K; decode single-slot de 67,6 tok/s (código), 59,1 tok/s (prosa) y 110,7 tok/s (copia/edición) a 35 W; agregado multi-slot de 46,7-88,7 tok/s según batch y modo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-shifter-gfx11 (esta build) | 35B totales / 3B activos, EXL3 3 bits | Hasta 262.144 posiciones | MMLU-300 80,67%; GSM8K-100 95,0%; decode 59,1-110,7 tok/s en Radeon 890M a 35 W | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| Qwen/Qwen4-35B-A3B (base, BF16) | 35B totales / 3B activos | No disponible en la información proporcionada | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| shifter-780m (runtime base, sin esta cuantización) | No aplica (runtime) | Hasta 262.144 posiciones probadas | Comparativa head-to-head en `docs/BENCHMARKS.md` del repositorio; valores concretos no disponibles | No disponible | GitHub (`busterwood/shifter-780m`) |
| llama.cpp b13327 (runtime alternativo) | No aplica (runtime) | No disponible | Comparativa head-to-head en `docs/BENCHMARKS.md`; valores concretos no disponibles | No disponible | GitHub |

No se dispone de datos suficientes para comparar esta build con otras cuantizaciones de Qwen4-35B-A3B (por ejemplo, GGUF Q4 o EXL2 de mayor precisión), ya que la información proporcionada no incluye sus métricas.

## Limitaciones y advertencias

- Cuantización muy agresiva: 3,0 bpw con 12 capas MoE a 2,5 bpw. El propio autor advierte que modelos en precisión completa sobre GPUs discretas son más rápidos y producen mejores salidas, y que esta build no pretende superarlos.
- Riesgo de alucinación y degradación de calidad no cuantificada fuera de MMLU-300 y GSM8K-100, ambas con muestras pequeñas (300 y 100 preguntas) y calificadas como indicativas por el autor.
- Contexto: aunque el runtime soporta hasta 262.144 posiciones, los prompts de más de 32K tokens se serializan y los tokens activos concurrentes están acotados por el guard de memoria del runtime; el rendimiento en contextos muy largos no está medido en la información disponible.
- Idiomas: solo inglés y español según la metadata; no hay evaluación de calidad en español más allá de una prueba de prosa (`prose_es`) en el A/B de tool calling.
- Licencia Apache 2.0: permite uso comercial, pero la build depende de un runtime específico (`shifter-gfx11`) cuya licencia no está indicada en la información proporcionada; conviene verificarla antes de producción.
- Hardware: exclusiva de APUs AMD `gfx11` con el runtime shifter-gfx11; no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI, ni pruebas en GPUs NVIDIA.
- Memoria: 16 GB con offloading a NVMe es una proyección de investigación no implementada; no debe asumirse que funcione.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y el autor describe algunas métricas (tool-calling A/B) como smoke tests de 56 tokens.
- El recuento de parámetros (35B/3B) procede del nombre del modelo y está marcado como no verificado en la metadata; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/off-engineering/Qwen4-35B-A3B-shifter-gfx11
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime shifter-gfx11: https://github.com/noguerol/shifter-gfx11
- Runtime base shifter-780m: https://github.com/busterwood/shifter-780m
- Benchmarks del runtime: https://github.com/noguerol/shifter-gfx11/blob/hx370/docs/BENCHMARKS.md
