# Theunixroot/franken-qwen05b-hybrid-10f9e1eb-30L

## Resumen

`Theunixroot/franken-qwen05b-hybrid-10f9e1eb-30L` es un modelo derivado por fusión evolutiva (*frankenmerge*) de dos modelos base de 0,5 mil millones de parámetros: `Qwen/Qwen2.5-0.5B-Instruct` y `Qwen/Qwen2.5-Coder-0.5B-Instruct`. Lo publica el usuario Theunixroot bajo licencia Apache 2.0 y combina una arquitectura Qwen2 de 30 capas, resultante de mezclar y recortar capas de ambos progenitores sin ningún paso de gradiente.

El problema que aborda es la incompatibilidad entre las dos variantes de 0,5B de Qwen2.5: la versión Instruct genera JSON estricto de forma fiable pero falla casi por completo en autocompletado FIM, mientras que la Coder domina FIM y código formal pero no produce JSON puro sin vallas Markdown. La fusión busca conservar ambas capacidades en un único modelo de bolsillo apto para *edge AI* y GPUs de gama baja.

Es relevante porque demuestra que una búsqueda evolutiva sin entrenamiento puede superar a ambos progenitores en una suite de evaluación ciega (21/44 = 47,7 % frente a 38,6 % de Instruct y 36,4 % de Coder) partiendo de recursos mínimos: una GTX 1050 de 2 GB. Se distribuye en safetensors BF16 y en GGUF (BF16, Q8_0, Q4_K_M) para `llama.cpp`. El contexto no está declarado en la información disponible; el ejemplo de uso emplea `-c 4096`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 densa, 30 capas (fusión evolutiva con bloques recurrentes y mezclas lineales Instruct/Coder) |
| Parametros totales | 583.507.072 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de `llama-server` usa `-c 4096`) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF); BF16 en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (BF16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es una fusión evolutiva de capas (*frankenmerge*) sin entrenamiento por gradiente: 0 EUR, 0 tokens de API y 0 gradientes. Se partió de un esqueleto de Qwen2.5-Coder-0.5B-Instruct y se eliminó por completo la capa `Coder:L18` (paso 24 salta de `Coder:L17` a `Coder:L19`), resultando en 30 capas: 27 capas puras de Coder, 0 capas puras de Instruct y 3 mezclas lineales `LINEAR(Instruct, Coder)` ubicadas en un microcircuito recurrente `L4-L5` con 7 pasos de bucle (`loop_1`, `loop_2`, `loop_4`, `loop_6`). Ese microcircuito mezcla aproximadamente 66-70 % Instruct y 30-34 % Coder, lo que permite recuperar la puntuación de JSON estricto del progenitor Instruct (9/12 = 75,0 %) mientras se mantiene FIM nativo (7/18 = 38,9 %).

Las subcapas podadas se pliegan a cero exacto: `step[7].alpha_mlp=0.0` sobre `down_proj` y `step[8].alpha_attn=0.0` sobre `o_proj`. Los bloques de bucle se inicializan a cero y los escalares residuales `alpha` se pliegan en `o_proj`/`down_proj`; la paridad FP32 frente a `VirtualFrankenModel` se verificó con `max_abs_diff = 0.0`. La secuencia de pasos protegidos es `[0, 1, 23]`. El genoma declarativo reproducible (`genome_id: 10f9e1eb174d3038`) se incluye como `genome.json` en el repositorio. No se documentan datos de entrenamiento, composición de dataset ni etapas de RLHF/DPO porque no hubo entrenamiento convencional.

## Capacidades

- Generación de texto conversacional con plantilla de chat tipo Qwen2.5 (`apply_chat_template`).
- Generación de JSON estricto sin vallas Markdown: 9/12 (75,0 %) en la suite ciega G3, igualando a Qwen2.5-0.5B-Instruct.
- Autocompletado nativo tipo FIM con formato `<|fim_prefix|>{prefix}<|fim_suffix|>{suffix}<|fim_middle|>`: 7/18 (38,9 %) en G3.
- Generación de código formal: 5/14 (35,7 %) en G3 y 6/22 (27,3 %) en la suite de evolución.
- Compatibilidad con `llama.cpp`, LM Studio, Ollama y Continue.dev mediante GGUF, y con la API de `transformers` en BF16.
- Compatible con endpoints y *text-generation-inference* según las etiquetas del Hub.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio, modo de razonamiento ni etiquetas think; tampoco se declaran idiomas soportados distintos del de la plantilla base.

## Casos de uso

- Generación de JSON para integración de APIs: el modelo mantiene 9/12 en JSON estricto sin vallas Markdown, por lo que puede pedirse directamente un objeto JSON a partir de datos estructurados sencillos (nombre, edad, booleanos) en endpoints que validan la salida con un parser estricto.
- Autocompletado de código en el editor: con el formato FIM nativo (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`) y 7/18 en la suite G3, sirve para sugerencias de línea o bloque cortas integradas en Continue.dev o `llama-server` en local.
- Asistente ofimático en portátil con GPU de 2 GB: las cuantizaciones Q8_0 (597 MiB) y Q4_K_M (437 MiB) caben en una GTX 1050 `sm_61`, con velocidades de 71,5 tok/s y 90,3 tok/s en `tg128` respectivamente, aptas para respuestas conversacionales cortas sin conexión.
- Soporte en nodos *edge* o Raspberry Pi con llama.cpp: el peso Q4_K_M de 437 MiB permite desplegar generación de texto en dispositivos con poca memoria para tareas de extracción de campos o etiquetado de texto.
- Prototipado de evaluaciones y *benchmarking* de fusiones: el genoma reproducible (`genome_id: 10f9e1eb174d3038`) y los scripts del repositorio `franken-evo` permiten reproducir experimentos de búsqueda evolutiva sin coste de entrenamiento.
- Generación de plantillas JSON en pipelines de CI: como alternativa rápida a modelos más grandes en tareas de validación de salida, siempre con verificación sintáctica posterior.

## Benchmarks y rendimiento

Los resultados proceden de la model card (decodificación voraz, `temp=0`, suite de evolución N=84 y suite ciega G3 N=44 con 1 caso = 2,27 puntos).

| Modelo | Capas | Evo (84) | Evo FIM (36) | Evo JSON (26) | Evo Formal (22) | G3 Blind (44) | G3 FIM (18) | G3 JSON (12) | G3 Formal (14) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct | 24 | 30/84 (35,7 %) | 0/36 (0,0 %) | 19/26 (73,1 %) | 11/22 (50,0 %) | 17/44 (38,6 %) | 2/18 (11,1 %) | 9/12 (75,0 %) | 6/14 (42,9 %) |
| Qwen2.5-Coder-0.5B-Instruct | 24 | 33/84 (39,3 %) | 23/36 (63,9 %) | 0/26 (0,0 %) | 10/22 (45,5 %) | 16/44 (36,4 %) | 8/18 (44,4 %) | 0/12 (0,0 %) | 8/14 (57,1 %) |
| Este modelo (10f9e1eb) | 30 | 42/84 (50,0 %) | 18/36 (50,0 %) | 18/26 (69,2 %) | 6/22 (27,3 %) | 21/44 (47,7 %) | 7/18 (38,9 %) | 9/12 (75,0 %) | 5/14 (35,7 %) |

Rendimiento en `llama.cpp b13723` con CUDA 12.4 y `-ngl 99` sobre GTX 1050 (`sm_61`):

| Cuantización | Tamano (MiB) | pp512 (tok/s) | tg128 (tok/s) | Smoke FIM "fibonacci" | Smoke JSON estricto |
|---|---:|---:|---:|---|---|
| BF16 | 1118,80 | No ejecutado | No ejecutado | No ejecutado en Pascal | No ejecutado en Pascal |
| Q8_0 | 597,19 | 2395,72 ± 2,32 | 71,48 ± 0,33 | FAIL (AssertionError, `range(2, n)`) | PASS |
| Q4_K_M | 437,22 | 2170,45 ± 13,61 | 90,34 ± 0,24 | FAIL (AssertionError, `range(2, n)`) | PASS |

## Requisitos de hardware

- VRAM estimada: ~1,1 GB para BF16 (1113 MiB); ~597 MiB para Q8_0; ~437 MiB para Q4_K_M, más la caché KV del contexto configurado.
- GPUs recomendadas: cualquier GPU con al menos 2 GB de VRAM; BF16 requiere Ampere o superior (el autor indica que BF16 es para Ampere+ y para re-cuantización con `imatrix`); en Pascal `sm_61` usar Q8_0 o Q4_K_M.
- Cabe en GPU de consumo: sí, se ejecutó en una GTX 1050 de 2 GB (Pascal) y cabe en RTX 3060, RTX 4060, RTX 4090 y similares con holgura.
- Opciones de despliegue: `llama.cpp` (`llama-server`), LM Studio, Ollama, Continue.dev (compatible con API OpenAI), `transformers` en BF16 y `text-generation-inference`.
- Latencia y throughput medidos en GTX 1050 `sm_61` con `-ngl 99`: a Q8_0, 2395,72 ± 2,32 tok/s en *prompt processing* (`pp512`) y 71,48 ± 0,33 tok/s en generación (`tg128`); a Q4_K_M, 2170,45 ± 13,61 tok/s y 90,34 ± 0,24 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Capas | G3 Blind (44) | G3 FIM (18) | G3 JSON (12) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| Este modelo (10f9e1eb) | 583,5 M | 30 | 21/44 (47,7 %) | 7/18 (38,9 %) | 9/12 (75,0 %) | Apache 2.0 | safetensors + GGUF en Hugging Face |
| Qwen2.5-0.5B-Instruct | No indicado en la información | 24 | 17/44 (38,6 %) | 2/18 (11,1 %) | 9/12 (75,0 %) | Apache 2.0 (progenitor) | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct | No indicado en la información | 24 | 16/44 (36,4 %) | 8/18 (44,4 %) | 0/12 (0,0 %) | Apache 2.0 (progenitor) | Hugging Face |
| Qwen2.5-0.5B-FrankenEvo-FastFIM-25L | No disponible | 25 | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo hermano del mismo autor) |

## Limitaciones y advertencias

- Riesgo de alucinación: el modelo se ejecuta con decodificación voraz y evalúa tareas muy acotadas; en generación abierta las capacidades de razonamiento de un 0,5B son limitadas y pueden producir contenido incoherente.
- Puntuación baja en código formal: 6/22 en la suite de evolución y 5/14 en G3, inferior a ambos progenitores, por lo que no es recomendable como generador de código no trivial.
- FIM degradado frente a Coder: 7/18 frente a 8/18 de Qwen2.5-Coder-0.5B-Instruct; el autocompletado es aceptable pero ligeramente inferior al progenitor.
- La prueba de humo FIM "fibonacci" falló con `AssertionError` (`range(2, n)`) en Q8_0 y Q4_K_M, por lo que conviene validar las salidas de código antes de usarlas en producción.
- No se declaran idiomas soportados; la información no detalla el rendimiento multilingüe del modelo fused.
- Longitud de contexto no declarada: el ejemplo de despliegue usa `-c 4096`; no hay confirmación de soporte de 32K u otro valor distinto.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero al derivar de Qwen2.5 conviene conservar los avisos de copyright de los progenitores.
- Sin pasos de gradiente ni ajuste de alineación posterior: no hay datos de RLHF/DPO propios, y las advertencias de sesgo de los progenitores Qwen2.5 se heredan.
- Requiere `bfloat16` para cargar safetensors; en GPUs Pascal el autor recomienda usar GGUF Q8_0 o Q4_K_M.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Theunixroot/franken-qwen05b-hybrid-10f9e1eb-30L
- Código y genoma reproducible: https://github.com/TheUnixRoot/franken-evo
- Modelo hermano FastFIM: https://huggingface.co/Theunixroot/Qwen2.5-0.5B-FrankenEvo-FastFIM-25L
- Progenitor Instruct: Qwen/Qwen2.5-0.5B-Instruct (no se indica URL en la información)
- Progenitor Coder: Qwen/Qwen2.5-Coder-0.5B-Instruct (no se indica URL en la información)
