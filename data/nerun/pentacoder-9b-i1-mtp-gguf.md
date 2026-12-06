# nerun/PentaCoder-9B-i1-MTP-GGUF

## Resumen

PentaCoder-9B-i1-MTP-GGUF es una distribucion en formato GGUF del modelo PentaCoder-9B, un merge basado en Qwen3.5-9B orientado a generacion de codigo y flujos agenticos. La publica el usuario nerun sobre los cuantizados imatrix de mradermacher, con una particularidad tecnica: incorpora un bloque MTP (Multi-Token Prediction) embebido que habilita decodificacion especulativa nativa en llama.cpp mediante `--spec-type draft-mtp`, sin necesidad de cargar un modelo borrador separado.

El modelo resuelve el problema de la latencia en inferencia local de modelos de codigo de ~9B. Al compartir `token_embd` y `output` entre el modelo principal y el bloque MTP, el incremento de tamano es de apenas ~0,2 GiB respecto al cuantizado original, lo que permite acelerar la generacion manteniendo un consumo de VRAM reducido. El bloque MTP se trasplanta sin entrenamiento adicional desde Qwen3.5-9B, con una tasa de aceptacion reportada de ~0,6-0,7 en las pruebas del autor.

La relevancia actual radica en que combina tres piezas: un modelo de codigo competitivo en la clase 8-9B, cuantizaciones imatrix de alta calidad y decodificacion especulativa integrada en un unico fichero. La licencia Apache 2.0 facilita su adopcion comercial. El repositorio ocupa 229,8 GB por la gran cantidad de variantes de cuantizacion publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5-9B, con bloque MTP embebido para decodificacion especulativa |
| Parametros totales | ~9B (el dato de safetensors de 456.010.480 corresponde a un subconjunto, no al modelo completo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 0 -fitc 32768`) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con plantilla de chat embebida en `tokenizer.chat_template`) |

## Arquitectura y entrenamiento

El modelo principal es un transformer denso derivado de Qwen3.5-9B, sometido a un merge (no documentado en detalle en la informacion disponible) que da lugar a PentaCoder-9B. Sobre esa base, mradermacher genero cuantizaciones imatrix (`i1-*`), que son las que se distribuyen aqui sin modificacion tensorial alguna. El bloque MTP (`blk.32.*`) se copia tensor por tensor desde a4lg/Qwen3.5-9B-MTP-ONLY-GGUF, un subconjunto MTP aislado extraido del Qwen3.5-9B original. No hay entrenamiento ni ajuste fino en el trasplante.

La innovacion tecnica central es la decodificacion especulativa integrada: el bloque MTP actua como cabecera borradora dentro del mismo fichero GGUF, compartiendo embeddings de entrada y proyeccion de salida con el modelo principal. Esto reduce el coste de memoria frente a cargar un draft model independiente y permite usar `--spec-type draft-mtp` en llama.cpp. La tasa de aceptacion del borrador es de ~0,6-0,7 segun el autor, pese a que la cabecera MTP fue entrenada sobre Qwen3.5-9B y no sobre PentaCoder. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de pensamiento (etiquetas think) segun los tags del modelo.
- Generacion de codigo y tareas agenticas (tags `code` y `agentic`).
- Vision: se incluyen proyectores multimodales (mmproj) procedentes de Qwen3.5-9B, aunque no fueron entrenados con los pesos de este merge.
- Decodificacion especulativa mediante bloque MTP embebido, con aceleracion de la generacion en llama.cpp.
- Soporte de plantilla de chat corregida (froggeric/Qwen-Fixed-Chat-Templates v22.5) embebida en metadatos.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia de codigo en local: el modelo puede autocompletar y generar funciones en un IDE o CLI integrado con llama.cpp, aprovechando el bloque MTP para reducir la latencia por token en estaciones de trabajo sin GPU de datacenter.
- Servidor de codigo en una sola GPU de consumo: con cuantizaciones Q4_K_M (~5,8 GB) o Q5_K_M (~6,7 GB) cabe en GPUs de 8-12 GB de VRAM, permitiendo desplegar un asistente de programacion privado sin enviar codigo a la nube.
- Pipelines agenticos de refactorizacion: el tag `agentic` y el modo de razonamiento lo hacen adecuado para tareas de varios pasos (leer ficheros, proponer parches, ejecutar tests) orquestadas por un framework externo.
- Generacion de tests y documentacion: su capacidad conversacional y de codigo permite generar suites de pruebas y docstrings a partir de fragmentos de codigo, con la ventaja de la cuantizacion IQ4_XS (~5,4 GB) para entornos con VRAM ajustada.
- Evaluacion comparativa de modelos de codigo: util para investigadores que quieran reproducir el benchmark 3L2Mark del autor o comparar variantes Qwen3.5-9B con decodificacion especulativa activada y desactivada.
- Prototipado de asistentes multimodales: los proyectores mmproj permiten experimentar con descripcion de imagenes y diagramas tecnicos, asumiendo menor precision al no haber sido entrenados con estos pesos.
- Despliegue en CPU o sistemas embebidos: las variantes IQ1_S (~2,9 GB) e IQ2_XXS (~3,3 GB) permiten ejecutar el modelo en hardware modesto, con la perdida de calidad asociada a cuantizaciones tan agresivas.

## Benchmarks y rendimiento

El autor publica resultados en el benchmark 3L2Mark, pero no se incluyen cifras numericas desglosadas por tarea (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos cualitativos reportados son:

| Metrica | Valor reportado |
|---|---|
| 3L2Mark (solo sin bucle ni exceso de contexto) | 56,3 puntos (PentaCoder) vs 48,9 (Qwopus3.5-9B-v3) |
| Diferencia en 3L2Mark | 7,4 puntos, fuera del margen de error (±4) |
| Uso medio de tokens | ~15% menos que Qwopus3.5-9B-v3 en general; 4054 vs 8120 tokens cuando ninguno entra en bucle |
| Tendencia a overthinking | 3x menor que Qwopus3.5-9B-v3 |
| Bucles | 2,54x mas que Qwopus3.5-9B-v3 |
| Tasa de aceptacion del borrador MTP | ~0,6-0,7 |

El autor senala que NVIDIA Nemotron 3.5 Bolt E4B es el codificador mas fuerte de la categoria 8-9B, por delante de PentaCoder.

## Requisitos de hardware

- VRAM estimada: desde ~2,9 GB (IQ1_S) hasta ~7,6 GB (Q6_K); el bloque MTP anade ~0,2 GiB.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB (IQ2-IQ3) hasta 12 GB (Q5_K_M, Q6_K).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones altas; A100/H100 solo si se busca throughput agregado con varios usuarios.
- Opciones de despliegue: llama.cpp (requiere build con soporte `--spec-type draft-mtp`); llama-server con flags `-ngl auto -c 0 -fit on -fitc 32768 -fa on -np 1 -ctk q8_0 -ctv q8_0`. No se documenta soporte en vLLM, TGI u Ollama en la informacion disponible.
- Parametros de muestreo sugeridos por el autor: `--temp 0.6 --top-k 20 --min-p 0.0`.
- Latencia y throughput: no disponibles de forma numerica; la decodificacion especulativa con aceptacion ~0,6-0,7 implica una aceleracion apreciable frente a generacion autoregresiva pura, pero no se publican tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark 3L2Mark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PentaCoder-9B-i1-MTP (este) | ~9B | no disponible | 56,3 (sin bucles) | Apache 2.0 | GGUF en HF |
| Qwopus3.5-9B-v3 | ~9B | no disponible | 48,9 (sin bucles) | no disponible | no disponible en la info |
| NVIDIA Nemotron 3.5 Bolt E4B | ~4B efectivos (MoE) | no disponible | no disponible | no disponible | GGUF via unsloth |
| Qwen3.5-9B base | ~9B | no disponible | no disponible | no disponible | HF (Qwen) |

El autor considera a PentaCoder el mejor de las variantes Qwen3.5-9B en 3L2Mark, aunque reconoce que Nemotron 3.5 Bolt E4B es superior en tareas de codigo. La comparacion con Qwen3.5-9B base no se detalla en la informacion disponible.

## Limitaciones y advertencias

- El bloque MTP fue entrenado sobre Qwen3.5-9B, no sobre PentaCoder; la aceptacion del borrador (~0,6-0,7) es buena pero no optima, y podria degradarse en dominios muy alejados del entrenamiento original.
- Los proyectores de vision (mmproj) provienen de Qwen3.5-9B y nunca se entrenaron con los pesos de este merge, por lo que las descripciones de imagenes pueden ser imprecisas.
- Tendencia a bucles 2,54x superior a Qwopus3.5-9B-v3, lo que puede agotar el contexto en tareas largas si no se controla la generacion.
- Riesgo de alucinacion inherente a modelos de ~9B; no se documentan evaluaciones especificas de factualidad.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponible; el modelo base Qwen3.5 es multilingue, pero no se confirma el alcance en esta distribucion.
- Requiere una build de llama.cpp con soporte MTP (`--spec-type draft-mtp`); versiones estandar no cargaran el bloque borrador.
- Licencia Apache 2.0 permite uso comercial, pero el merge subyacente y los tensores MTP heredan las condiciones de sus respectivos origenes; conviene verificar la cadena de licencias de Qwen3.5-9B y de los cuantizados de mradermacher.
- El dato de parametros totales de safetensors (456 millones) no refleja el modelo completo y no debe usarse para estimar VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nerun/PentaCoder-9B-i1-MTP-GGUF
- Modelo base cuantizado: https://huggingface.co/mradermacher/PentaCoder-9B-i1-GGUF
- Donante del bloque MTP: https://huggingface.co/a4lg/Qwen3.5-9B-MTP-ONLY-GGUF
- Qwen3.5-9B original: https://huggingface.co/Qwen/Qwen3.5-9B
- Plantillas de chat corregidas: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Proyectores de vision: https://huggingface.co/mradermacher/Qwen3.5-9B-GGUF
- Benchmark 3L2Mark: https://nerun.github.io/3L2Mark/leaderboard.html
- NVIDIA Nemotron 3.5 Bolt E4B (referencia comparativa): https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
