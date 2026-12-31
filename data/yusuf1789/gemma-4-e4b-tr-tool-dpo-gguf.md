# yusuf1789/gemma-4-E4B-tr-tool-dpo-GGUF

## Resumen

Gemma 4 E4B TR-Tool DPO GGUF es la distribucion en formato GGUF del ajuste fino `yusuf1789/gemma-4-E4B-tr-tool-dpo`, un refinamiento orientado a turco de `google/gemma-4-E4B-it` realizado mediante DPO regularizado con KL y mezcla de pesos LoRA. El objetivo es mejorar el seguimiento de instrucciones y, sobre todo, el uso de herramientas (tool calling y function calling) en turco, manteniendo un rendimiento razonable en ingles. Lo publica el usuario yusuf1789 en Hugging Face.

El repositorio contiene cuatro cuantizaciones GGUF (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas desde los pesos BF16 fusionados con `llama.cpp`, con tamanos que van de 5,30 GB a 7,97 GB, lo que permite ejecutarlo en GPUs de consumo de 8 a 12 GB de VRAM. La ventana de contexto nativa es de 128K tokens, aunque el autor recomienda rangos de 16K a 32K en tarjetas de 12 GB con cache KV cuantizada.

Su relevancia actual reside en que cubre un nicho poco atendido: agentes y llamadas a funciones en turco con modelos de ~4B-7,4B parametros, con mejoras medidas frente al modelo base de Google en Global-MMLU (tr), IFEval y BFCL v3, y una suite propia de tool calling en turco donde pasa de 5/10 a 10/10. El modelo no tiene descargas ni likes registrados en el momento de la consulta y fue creado el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) nativos |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Turco (tr) y ingles (en), con enfoque turco |
| Licencia | Gemma License (`gemma`) |
| Formato de pesos | GGUF (generados con llama.cpp desde BF16 fusionado) |

Tabla de ficheros disponibles:

| Fichero | Cuantizacion | Tamano | Hardware recomendado (16K-32K de contexto) |
|---|---|---:|---|
| `gemma4-e4b-tr-tool-v3-Q8_0.gguf` | Q8_0 | 7,97 GB | 12 GB VRAM (maxima calidad) |
| `gemma4-e4b-tr-tool-v3-Q6_K.gguf` | Q6_K | 6,17 GB | 8-12 GB VRAM, casi sin perdida y contexto mas largo |
| `gemma4-e4b-tr-tool-v3-Q5_K_M.gguf` | Q5_K_M | 5,72 GB | 8 GB VRAM; 12 GB con 64K-128K de contexto |
| `gemma4-e4b-tr-tool-v3-Q4_K_M.gguf` | Q4_K_M | 5,30 GB | 8 GB VRAM o despliegue en borde |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del checkpoint GGUF mas alla de su pertenencia a la familia Gemma 4 E4B. El proceso de construccion se apoya en el modelo base `google/gemma-4-E4B-it` y aplica un ajuste fino con DPO regularizado por divergencia KL junto con mezcla de pesos LoRA, lo que indica una alineacion de preferencias sobre un modelo ya instruido en lugar de un entrenamiento desde cero. No se publican datos sobre el dataset de preferencias, el numero de tokens vistos, la composicion del corpus ni hiperparametros de entrenamiento (beta del DPO, rango LoRA, tasa de aprendizaje, epocas).

La conversion a GGUF se realiza directamente desde los pesos BF16 fusionados mediante `llama.cpp`. Gemma 4 incorpora un canal de razonamiento (etiquetas think) que la model card advierte explicitamente de no truncar con `--reasoning-budget 0`, ya que provoca la fuga del texto "Thinking Process:" en el campo `content`; se recomienda `--jinja` para mantener separados `reasoning_content` y `content`. Esta advertencia indica que el modelo expone un modo de razonamiento separado como parte de su plantilla de chat.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con enfoque turco en la alineacion de instrucciones.
- Tool calling y function calling con esquema JSON, con validacion especifica en BFCL v3 y una suite propia de tool calling en turco.
- Rechazo ante parametros faltantes en llamadas a funciones (evaluado en la suite turca de 10 casos, con resultado 10/10).
- Defensa frente a inyeccion de prompt (inclusion explicita en la suite turca de 10 casos).
- Razonamiento con canal separado (etiquetas think) gestionado por la plantilla Jinja; recomendacion de usar `--jinja` en llama.cpp.
- Generacion de codigo y resolucion de problemas basicos de programacion (evaluado con HumanEval).
- Seguimiento de instrucciones estrictas (evaluado con IFEval, tanto prompt-level como instruction-level).
- Capacidades multilinguales limitadas a turco e ingles; no se declaran otros idiomas.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).

## Casos de uso

- Agentes de atencion al cliente en turco: el modelo gestiona conversaciones multi-turno y decide cuando invocar funciones (por ejemplo, consultar pedidos o abrir incidencias) con validacion JSON; el resultado de 10/10 en la suite turca de tool calling y 84,33% en BFCL v3 lo hace adecuado para este patron.
- Asistentes internos con llamadas a API: integracion en backends que exponen herramientas mediante JSON Schema, aprovechando `llama-server` de llama.cpp con `--jinja` para separar el razonamiento del resultado.
- Generacion de codigo asistida en IDE o pipelines: HumanEval de 84,8% y HumanEval+ de 80,5% permiten usar el modelo en tareas de autocompletado, explicacion y generacion de pruebas, siempre con revision humana.
- Automatizacion de procesos RPA con LLM: tareas que combinan instrucciones en turco con llamadas a funciones (busqueda en CRM, creacion de tickets) se benefician de la defensa frente a inyeccion de prompt y del rechazo ante parametros faltantes.
- Despliegue en borde o dispositivo con GPU de 8 GB (RTX 3060, RTX 4060, etc.): con cuantizacion Q4_K_M (5,30 GB) el modelo cabe en memoria y conserva un contexto operativo de 16K-32K.
- Chatbot de soporte en plataformas turcas: el tamano compacto (7,46B parametros totales) permite servir varias instancias por GPU con llama.cpp y contexto moderado, reduciendo coste frente a modelos de mayor tamano.
- Evaluacion y filtrado de instrucciones generadas en turco: IFEval con 78,74% (prompt strict) y 84,29% (instruction strict) es suficiente para pipelines internos de revisio­n, con verificacion posterior.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la model card del modelo base DPO y se obtuvieron con el mismo harness de `llama-server` en una NVIDIA A100, con Q8_0 y `temperature=0.0`, usando los evaluadores oficiales. Se reproducen aqui como datos aportados por el autor.

| Benchmark | Gemma 4 E4B TR-Tool DPO | Gemma 4 E4B-it (base) | Qwen3.5-4B (non-thinking) | NVIDIA-Nemotron-3-Nano-4B |
|---|---:|---:|---:|---:|
| Global-MMLU (tr, 300) | 75,33% (+2,66) | 72,67% | 55,33% | 44,67% |
| BFCL v3 `live_simple` (100) | 79,00% | 79,00% | 64,00% | N/A* |
| BFCL v3 `live_multiple` (100) | 83,00% (+2,00) | 81,00% | 80,00% | N/A* |
| BFCL v3 `irrelevance` (100) | 91,00% | 93,00% | 93,00% | N/A* |
| BFCL v3 media (300) | 84,33% | 84,33% | 79,00% | N/A* |
| IFEval prompt strict (541) | 78,74% (+1,11) | 77,63% | 80,59% | 72,09% |
| IFEval instruction strict (834) | 84,29% (+0,72) | 83,57% | 86,09% | 71,82% |
| HumanEval (164) | 84,8% (+0,7) | 84,1% | 87,8% | 91,5% |
| HumanEval+ (164) | 80,5% | 82,3% | 84,1% | 86,6% |
| Suite de tool calling en turco (10) | 10/10 | 5/10 | no disponible | no disponible |

\* `NVIDIA-Nemotron-3-Nano-4B` usa llamadas a herramientas en XML (<function=...>) en lugar de JSON (tool_call), por lo que el autor lo marca como N/A en el parser JSON de BFCL.

## Requisitos de hardware

- VRAM estimada para inferencia: de 5,30 GB (Q4_K_M) a 7,97 GB (Q8_0) solo para pesos; a ello se suman los tensores de cache KV, que el autor recomienda cuantizar a q8_0.
- GPU recomendadas: A100 como entorno de referencia de los benchmarks; en consumer, RTX 3060 12 GB para Q8_0 con 16K-32K de contexto.
- Cabe en GPU de consumo: si, con 8 GB para Q4_K_M/Q5_K_M y 12 GB para Q6_K/Q8_0.
- Opciones de despliegue: `llama.cpp` (el autor incluye un comando `llama-server` con `-c 16384 -ngl 99 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja`); no se documentan otras opciones como vLLM u Ollama, aunque el formato GGUF es compatible con herramientas de llama.cpp.
- Latencia y throughput: no publicados en la informacion disponible. El autor advierte que no se debe usar `--reasoning-budget 0` porque trunca el canal de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Tool calling BFCL v3 (media) | IFEval prompt strict | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Gemma 4 E4B TR-Tool DPO (este) | 7.463.013.674 | 128K | 84,33% | 78,74% | Gemma | Hugging Face, GGUF |
| Gemma 4 E4B-it (base) | no disponible | 128K (segun modelo base) | 84,33% | 77,63% | Gemma | Hugging Face |
| Qwen3.5-4B (non-thinking) | no disponible | no disponible | 79,00% | 80,59% | no disponible | no disponible |
| NVIDIA-Nemotron-3-Nano-4B | no disponible | no disponible | N/A (XML) | 72,09% | no disponible | no disponible |

La ventaja diferencial del modelo es el tool calling en turco (10/10 frente a 5/10 del base), mientras que Qwen3.5-4B supera en IFEval y HumanEval en los datos del autor. `actualizado` no se dispone del resto de datos de las alternativas.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgos en la model card; al estar alineado con preferencias turcas, puede mostrar sesgos linguisticos y culturales propios del dataset de preferencias (no publicado).
- Riesgo de alucinacion: no se reportan mediciones de tasa de alucinacion; el uso de tool calling reduce el riesgo cuando hay herramientas disponibles, pero no lo elimina.
- Contexto e idioma: cobertura declarada solo en turco e ingles; otros idiomas no estan evaluados. El contexto real util se reduce a 16K-32K en 12 GB de VRAM con Q8_0.
- Licencia: Gemma License; es necesario revisar las condiciones para uso comercial y las obligaciones de atribucion de Google antes de produccion.
- Caveat operativo: la plantilla usa canal de razonamiento; sin `--jinja` o con `--reasoning-budget 0` el texto de razonamiento puede filtrarse al contenido visible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario reducidos; conviene verificar la reproducibilidad antes de adoptarlo.
- No se publican los datos de entrenamiento (corpus de preferencias, hiperparametros DPO/LoRA), lo que limita la auditoria del ajuste.

## Enlaces

- Repositorio GGUF: https://huggingface.co/yusuf1789/gemma-4-E4B-tr-tool-dpo-GGUF
- Modelo base DPO: https://huggingface.co/yusuf1789/gemma-4-E4B-tr-tool-dpo
- Modelo original de Google: `google/gemma-4-E4B-it` (referenciado en la model card, sin enlace explicito en el repositorio)
- Herramienta de conversion e inferencia: `llama.cpp` (referenciado en la model card, sin enlace explicito)
