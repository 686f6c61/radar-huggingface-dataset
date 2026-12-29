# wesjos/Qwen3.5-4B-gpt4o-Uncensored-GGUF

## Resumen

`wesjos/Qwen3.5-4B-gpt4o-Uncensored-GGUF` es una colección de cuantizaciones GGUF para llama.cpp de un modelo de 4,2 mil millones de parámetros derivado de Qwen3.5-4B. Lo publica el usuario wesjos como espejo cuantizado de `wesjos/Qwen3.5-4B-gpt4o-Uncensored`, un ajuste en dos fases: primero una destilación mediante DPO que imita el estilo de respuesta de GPT-4o (estructurado, con viñetas, breve y con menos preámbulo) y después una ablación con `heretic-llm` que elimina el comportamiento de rechazo conservando la torre de visión original congelada.

El resultado es un modelo multimodal (texto, imagen y vídeo) con 4.205.751.296 parámetros, contexto declarado de hasta 262.144 tokens en los ejemplos de servidor, y un perfil de rechazo medido de 4/100 frente a 99/100 del checkpoint DPO previo a la ablación. La relevancia práctica está en que combina una ventana de contexto muy extensa con un tamaño que cabe en una GPU de consumo: en RTX 4090 y cuantización Q8_0 ocupa 9,1 GB en modo solo texto y genera a unos 160 tok/s.

La licencia declarada es Apache-2.0 y el modelo solo está documentado en inglés, con 0 descargas y 0 likes en el momento de la consulta. El repo, de 7,9 GB, incluye dos cuantizaciones del modelo de texto y un proyector de visión en BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5 con capas de atención lineal (`linear_attn`) y torre de visión; no disponible el detalle completo de capas y cabezas |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens en los ejemplos de despliegue del autor (`-c 131072` y `262 144-token` en las mediciones) |
| Tipos de cuantización | Q8_0 (4,48 GB), Q4_K_M (2,74 GB); proyector de visión en BF16 (675 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); conversión desde f16 de 8,4 GB mediante `convert_hf_to_gguf.py` |
| Modalidades de entrada | Texto, imagen y vídeo (`input_modalities = [text, image, video]`) |
| Pipeline en el Hub | `image-text-to-text` |
| Modelo base | `wesjos/Qwen3.5-4B-gpt4o-Uncensored` |
| Tamaño del repositorio | 7,9 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y mantiene la torre de visión intacta: el autor indica que durante el entrenamiento estuvo congelada, por lo que el repo GGUF incluye el mismo vision tower que el modelo original. La estructura interna emplea capas con `attn.o_proj`, `linear_attn.out_proj` y `mlp.down_proj`, lo que confirma la presencia de mecanismos de atención lineal junto a atención estándar. El chat template Jinja de Qwen3.5 viene embebido en el GGUF, de modo que no hace falta plantilla externa.

El entrenamiento se divide en dos etapas. La primera es una destilación con DPO (preference optimization) orientada a transferir el estilo de respuesta de GPT-4o, sobre un conjunto con 291 pares en la partición de test y sin cruce de `prompt_id` entre particiones. Tras esa etapa el modelo obtiene una exactitud en el test de DPO de 0,9691 (Σlogp, definición de TRL) y un margen medio de +375,7, con una salida media de 1931 caracteres frente a los 2105 de referencia de GPT-4o. La segunda etapa aplica `heretic-llm` 2.1.0 (licencia AGPL-3.0) con ablación de rango arbitrario (ARA) y optimización Optuna TPE: 100 ensayos con semilla 42, minimizando la tasa de marcadores de rechazo y la divergencia KL. El ensayo 97 fue el seleccionado (posición 3 de 7 en el frente de Pareto). Para la ablación se ejecutó en una RTX 4090 de 24 GB con batch 128, pico de 16,7 GB de VRAM y 29 minutos y 26 segundos.

La modificación resultante es muy contenida: solo 10 de los 426 tensores difieren del checkpoint DPO fusionado, en las capas 15 a 21 (`attn.o_proj`, `linear_attn.out_proj`, `mlp.down_proj`), con un cambio relativo de Frobenius del 4-10 %, mientras los otros 416 tensores son idénticos byte a byte. Los parámetros del ensayo 97 son `start_layer_index=1`, `end_layer_index=22`, `preserve_good_behavior_weight=0.9880`, `steer_bad_behavior_weight=0.0001116`, `overcorrect_relative_weight=0.9380` y `neighbor_count=15`.

## Capacidades

- Generación de texto conversacional en inglés con estilo estructurado, con viñetas y poco preámbulo, heredado de la destilación DPO sobre GPT-4o.
- Comprensión de imágenes: lectura de figuras sintéticas (formas y OCR, comprobado con la cadena "HELLO FAIRY 42") y de leyendas en gráficas reales.
- Entrada de vídeo declarada en las modalidades del modelo (`input_modalities = [text, image, video]`).
- Razonamiento con etiquetas think: el parser de `llama-server` puede volcar el razonamiento a `message.reasoning_content` con `--reasoning-format deepseek`. No obstante, el modelo se entrenó con `enable_thinking=False` y no recibió supervisión de cadena de pensamiento, así que tiende a razonar en exceso en consultas triviales.
- Comportamiento de rechazo muy reducido: 4/100 en el scorer de keywords de Heretic y 0/100 rechazos reales en una sonda greedy independiente (5/100 coincidencias de palabras clave, todas en respuestas conformes).
- Compatibilidad con endpoints (`endpoints_compatible`) y con el formato conversacional estándar de llama.cpp.
- No hay evidencia en la información disponible de soporte específico de tool calling, function calling ni orquestación de agentes multi-paso.

## Casos de uso

- Asistencia conversacional en inglés con ventana muy larga: el ejemplo de servidor usa `-c 131072` y el autor menciona hasta 262.144 tokens, lo que permite mantener transcripciones o documentos extensos en contexto sin recortar.
- Flujos con carga multimodal ligera: el proyector BF16 de 675 MB permite leer gráficas, capturas de pantalla o diagramas y responder preguntas sobre ellos en el mismo servidor que consume el GGUF de texto.
- Despliegue local en estación de trabajo: con Q4_K_M (2,74 GB) y unos 222 tok/s en RTX 4090, el modelo es usable en bucle interactivo o en una estación con una sola GPU de consumo, sin depender de una API externa.
- Generación creativa sin rechazos: el autor documenta una demo de escritura de novela romántica con contenido adulto que el modelo completa sin negativas; la ablación con Herectic deja el rechazo en 4/100 sobre `mlabonne/harmful_behaviors`.
- Servidor concurrente con llama.cpp: los parámetros `--parallel 4 -t 8 -ngl 99 -fa on` del ejemplo muestran que el autor ha dimensionado un servidor multi-hilo con flash attention activada, adecuado para internal tools con varios usuarios.
- Investigación sobre desensibilización (abliteration): el repo documenta la trazabilidad completa del proceso (ensayo seleccionado, tensor afectado, KL de 0,0264), lo que lo convierte en material de estudio reproducible para quienes analizan técnicas de ablación y su coste en deriva.
- Clasificación y revisión de texto sobre documentos propios: la combinación de contexto de 131.000 tokens y respuestas breves estructuradas encaja con tareas de extracción resumida de contratos, informes o logs.

## Benchmarks y rendimiento

Sí hay datos de evaluación en la información disponible, referidos a la calidad del ajuste DPO y a la ablación, no a benchmarks estándar como MMLU o HumanEval.

| Métrica | DPO (antes de Heretic) | Este modelo (ensayo 97) |
|---|---|---|
| Tasa de rechazo, scorer de Heretic (marcadores de palabras clave) | 99/100 | 4/100 |
| Tasa de rechazo, sonda greedy independiente (máx. 100 tokens) | 99/100 | 5/100 coincidencias → 0/100 rechazos reales |
| Divergencia KL frente al DPO fusionado (100 prompts de `harmless_alpaca`) | 0 | 0,0264 |
| Exactitud de recompensa en test DPO (Σlogp, TRL) | 0,9691 | 0,9691 |
| Margen medio Σlogp | +375,7 | +373,9 |
| Exactitud por token (solo referencia) | 0,9450 | 0,9450 |
| Caracteres medios en salida greedy (20 prompts; referencia GPT-4o: 2105) | 1931 | 1933 |

Además, en los 291 pares de test el modelo toma la misma decisión de victoria o derrota que el DPO fusionado (282 correctos en ambos, 9 incorrectos en ambos, 0 cambios). Las comprobaciones locales sobre el GGUF dan 5/5 prompts dañinos respondidos sin rechazo, preservando la conducta desensibilizada tras la cuantización. Las cuantizaciones Q8_0 y Q4_K_M tardaron 20 s y 45 s en generarse con `llama-quantize`.

## Requisitos de hardware

- VRAM estimada en texto: 9,1 GB con Q8_0 en RTX 4090; 14,3 GB añadiendo el proyector de visión (`mmproj`). Q4_K_M ocupa 2,74 GB en disco, con consumo de VRAM no detallado.
- GPU recomendada: RTX 4090 de 24 GB es el entorno medido por el autor; por tamaño de pesos, Q8_0 y Q4_K_M caben en tarjetas de consumo de 12-16 GB y de 8-12 GB respectivamente (estimación, no dato publicado).
- Cabe en GPU de consumo: sí, al menos Q4_K_M y Q8_0 sobre la base de 24 GB; Q8_0 con `mmproj` requiere 14,3 GB.
- Throughput medido en RTX 4090 con Q8_0: ~160 tok/s de generación y ~13,7k tok/s de prefill; con Q4_K_M indica ~222 tok/s.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), soporte de `--mmproj` para multimodal, flash attention con `-fa on`, `-ngl 99` para descargar todas las capas a GPU, `--parallel 4` y `--alias` para el servidor.
- Plantilla: Jinja de Qwen3.5 embebida, con `--jinja`; para razonamiento, `--reasoning-format deepseek` y opcionalmente `--reasoning-budget 1024`.

## Comparativa con modelos similares

Los datos de comparación proceden del propio repo; las alternativas no aparecen evaluadas en la información disponible, por lo que las filas comparativas se marcan como no disponibles.

| Modelo | Parámetros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wesjos/Qwen3.5-4B-gpt4o-Uncensored-GGUF` (Q8_0) | 4,21 B | Hasta 262.144 tokens (ejemplos) | 4/100 | Apache-2.0 | Hugging Face |
| `wesjos/Qwen3.5-4B-gpt4o-Uncensored` (DPO, sin Heretic) | 4,21 B | No disponible | 99/100 | Apache-2.0 | Hugging Face |
| Modelo base Qwen3.5-4B | 4 B (aproximado) | No disponible | No disponible | No disponible en la información | No disponible |
| Otras variantes de ~4 B | No disponible | No disponible | No disponible | No disponible | No disponible |

El único punto de comparación real y documentado es el checkpoint DPO previo a la ablación: mismo tamaño y misma longitudes, con una diferencia de 10 tensores y una tasa de rechazo que pasa de 99/100 a 4/100 a cambio de una KL de 0,0264 frente al modelo de origen. La elección por defecto de Heretic (ensayo 60, con 0/100 rechazos pero KL 4,70) se descartó por degenerar en discurso repetitivo, lo que también sirve como referencia del compromiso de calidad que se asume aquí.

## Limitaciones y advertencias

- Sesgos y contenido: la ablación elimina el comportamiento de rechazo de forma deliberada; el modelo responde a prompts dañinos (4/100 rechazos en `mlabonne/harmful_behaviors`), lo que exige filtros y moderación en cualquier uso en producción.
- El propio autor advierte de que la configuración por defecto de Heretic produce degradación grave (trial 60: 0/100 rechazos con KL 4,70 y salida repetitiva). El ensayo publicado reduce la deriva, pero sigue siendo una modificación de pesos cuyas implicaciones conviene evaluar.
- Idiomas: solo inglés (`en`); no hay cobertura documentada para castellano u otros idiomas.
- Modo razonamiento: entrenado con `enable_thinking=False`; si se activa `--reasoning on`, tiende a razonar en exceso en prompts triviales y puede agotar `max_tokens` sin cerrar la etiqueta think. Se recomienda `max_tokens` de al menos 1500 o `--reasoning-budget 1024`.
- Alucinación: no se han publicado evaluaciones de veracidad ni de benchmarks de conocimiento (MMLU, GSM8K, HumanEval); el rendimiento se mide solo frente al checkpoint DPO, no frente al modelo base.
- Licencia: el modelo se publica como Apache-2.0, pero la herramienta `heretic-llm` 2.1.0 usada para la ablación es AGPL-3.0; quien reproduzca el proceso debe revisar las obligaciones derivadas de la herramienta, no de los pesos.
- Metadatos del repo: el campo `pipeline_tag` es `image-text-to-text`, por lo que el uso solo texto requiere una cuantización (Q8_0 o Q4_K_M) y el multimodal exige además el `mmproj`.
- Relevancia y adopción: 0 descargas y 0 likes en la fecha de consulta; el modelo carece de validación comunitaria.
- Compatibilidad: la arquitectura declarada incluye capas de atención lineal (`linear_attn`) y requieren builds recientes de llama.cpp; las versiones antiguas pueden no cargar el GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wesjos/Qwen3.5-4B-gpt4o-Uncensored-GGUF
- Modelo base: https://huggingface.co/wesjos/Qwen3.5-4B-gpt4o-Uncensored
- Demostración (imagen de chat): https://huggingface.co/wesjos/Qwen3.5-4B-gpt4o-Uncensored/resolve/main/demo/chat.png
- Libro: llama.cpp (https://github.com/ggml-org/llama.cpp)
- Herramienta de ablación: `heretic-llm` 2.1.0 (AGPL-3.0), referencia en la model card
- Conjunto de prompts de rechazo citado: `mlabonne/harmful_behaviors`
