# yhavinga/gemma-4-31b-it-en-nl-grpo-GGUF

## Resumen

`yhavinga/gemma-4-31b-it-en-nl-grpo-GGUF` es una versión cuantizada en formato GGUF de un traductor inglés-neerlandés derivado de `google/gemma-4-31B-it`. El autor, yhavinga, ha fusionado en los pesos del modelo base (en bf16) un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) en línea para la dirección inglés→neerlandés, y después ha convertido el resultado a GGUF para su uso en llama.cpp y LM Studio. El modelo tiene 30.697.345.596 parámetros y es de solo texto.

La particularidad del entrenamiento es que no se usó SFT sobre traducciones neerlandesas de referencia, sino RL en política: las prompts provienen únicamente de la columna inglesa de cinco corpus de retrotraducción (FineWeb-2, actas del Tweede Kamer, Open Raadsinformatie, webs del Rijksoverheid y Rechtspraak) más `flan-nl`, y el modelo se actualizó sobre sus propias salidas en neerlandés, puntuadas por un clasificador de recompensa (C2) entrenado para distinguir neerlandés original de traducciones de ida y vuelta de Gemma 4.

Es relevante porque ofrece un traductor especializado con licencia Apache 2.0, distribuido en dos cuantizaciones prácticas (Q4_K_M de 18,7 GB y Q8_0 de 32,6 GB) y con evaluación publicada frente al modelo base mediante métricas de calidad de traducción (MetricX-24 QE, COMET-22) y clasificadores de naturalidad. El modelo incluye la plantilla de chat del base y debe ejecutarse con el razonamiento desactivado, ya que se entrenó sin modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 31B-it); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 30.697.345.596 |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (18,7 GB) y Q8_0 (32,6 GB); conversión sin importance matrix |
| Idiomas soportados | Inglés (en) y neerlandés (nl) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (convertido con llama.cpp v1.0.0); el adaptador original está en formato LoRA para transformers + peft |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it`, un transformer decoder-only de aproximadamente 30,7 mil millones de parámetros. Sobre él se entrenó un adaptador LoRA con GRPO en línea para la tarea inglés→neerlandés, que posteriormente se fusionó en los pesos en bf16 antes de la cuantización. Los datos de entrenamiento son las columnas en inglés de cinco datasets de retrotraducción (`fineweb-2-bt-en-nl-gemma4`, `handelingen-tweede-kamer-bt-en-nl-gemma4`, `openraadsinformatie-bt-en-nl-gemma4`, `rijksoverheid-websites-bt-en-nl-gemma4`, `rechtspraak-bt-en-nl-gemma4`) y `yhavinga/flan-nl`.

La innovación técnica principal es el uso de RL en política en lugar de SFT sobre retrotraducción directa: el modelo genera sus propias traducciones al neerlandés y estas se puntúan con un clasificador de recompensa C2 (un ModernBERT de 230M, `yhavinga/dmbert-230m-fineweb2-optout`, ajustado sobre neerlandés original frente a pares de ida y vuelta de Gemma 4). El número de tokens de entrenamiento, la composición exacta del dataset y si hubo otras fases de alineamiento no están disponibles en la información proporcionada. La conversión a GGUF se realizó con `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp v1.0.0, sin importance matrix. El modelo se entrenó sin modo thinking y la plantilla de chat del base activa el razonamiento por defecto, por lo que es necesario desactivarlo explícitamente.

## Capacidades

- Traducción de texto inglés→neerlandés con instrucción específica de estilo natural e idiomático, preservando nombres, números, matices, tono y formato.
- Generación de texto conversacional en inglés y neerlandés (hereda las capacidades del modelo base Gemma 4 31B-it).
- Mantenimiento de párrafos, saltos de línea y formato del texto fuente.
- Modo de razonamiento (thinking) disponible en la plantilla del base, aunque el modelo fue entrenado sin él y se recomienda desactivarlo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés y neerlandés según los metadatos del modelo.
- Capacidades de visión o audio: no disponibles (el modelo es de solo texto).

## Casos de uso

- Traducción de documentación técnica y contenidos web en inglés a neerlandés: el modelo acepta pasajes completos con instrucciones de estilo y preserva formato, párrafos y terminología, lo que lo hace adecuado para localización de documentación con revisión humana posterior.
- Traducción de textos jurídicos y administrativos neerlandeses: el entrenamiento incluye corpus de Rechtspraak, Rijksoverheid y actas parlamentarias, por lo que el modelo está expuesto a registros formales y terminología institucional neerlandesa.
- Localización de artículos y contenidos editoriales: con temperatura 0 produce traducciones deterministas; con muestreo genera variantes de fraseo, útil para elegir entre varias propuestas.
- Servicio de traducción autoalojado mediante API compatible con OpenAI: `llama-server` expone el modelo en el puerto 8080, lo que permite integrarlo en pipelines internos sin depender de servicios externos.
- Procesamiento por lotes de corpus en inglés: la cuantización Q4_K_M (18,7 GB) permite ejecutar el modelo en una única GPU de 24 GB y traducir grandes volúmenes de texto con coste de infraestructura contenido.
- Evaluación y comparación de técnicas de RL para traducción: el modelo y sus datasets asociados sirven como referencia reproducible para investigar GRPO en tareas de traducción automática, con métricas publicadas frente al base.
- Uso en LM Studio para pruebas interactivas: el autor documenta la búsqueda directa del repositorio en LM Studio, con temperatura 0 y razonamiento desactivado, para validar traducciones puntuales.

## Benchmarks y rendimiento

Evaluación medida sobre el modelo sin cuantizar (bf16), frente al modelo base con el mismo prompt y decodificación greedy, en particiones held-out. MetricX-24 QE (menor es mejor) y COMET-22:

| Conjunto | n | QE este modelo | QE base | QE referencia humana | COMET-22 este modelo | COMET-22 base |
|---|---:|---:|---:|---:|---:|---:|
| WMT24++ en-nl | 480 | 2.249 | 2.276 | 2.463 | 0.8512 | 0.8502 |
| FLORES-200 en-nl | 504 | 1.116 | 1.115 | 1.493 | 0.8889 | 0.8895 |
| NTREX-128 en-nl | 999 | 1.520 | 1.547 | 1.874 | 0.8813 | 0.8820 |

Clasificadores de naturalidad sobre WMT24++ (480) + FLAN (500) held-out:

| Clasificador | Este modelo | Base | Diferencia |
|---|---:|---:|---:|
| C2 (clasificador de recompensa GRPO) | 20,1 % | 16,5 % | +3,6 pp |
| C1 (clasificador independiente) | 34,2 % | 30,0 % | +4,2 pp |

Verificación de cuantizaciones sobre 8 frases de FLORES con decodificación greedy frente al modelo sin cuantizar: chrF 94,9 (Q4_K_M) y 98,2 (Q8_0), con todas las salidas en neerlandés. Una revisión ciega con LLM (Claude) sobre 100 pasajes no mostró preferencia global frente al modelo base (20 / 23 / 57).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18,7 GB para Q4_K_M y 32,6 GB para Q8_0, más el overhead de contexto y la caché KV (no cuantificado en la información proporcionada).
- GPU recomendadas: Q4_K_M cabe en GPUs de 24 GB como RTX 4090 o A10; Q8_0 requiere GPUs de 40 GB o más (A100 40GB/80GB, H100).
- En GPU de consumo: Q4_K_M es viable en RTX 4090 (24 GB) y modelos equivalentes; Q8_0 no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con API compatible con OpenAI) y LM Studio, ambos documentados por el autor. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| yhavinga/gemma-4-31b-it-en-nl-grpo-GGUF | 30,7B | No disponible | Apache 2.0 | GGUF | RL en política (GRPO) inglés→neerlandés |
| yhavinga/gemma-4-31b-it-en-nl-GGUF | ~30,7B | No disponible | Apache 2.0 | GGUF | Variante SFT best-of-8 del mismo autor |
| google/gemma-4-31B-it | ~30,7B | No disponible | No disponible en la información proporcionada | No disponible | Modelo base generalista |
| TranslateGemma 27B | 27B | No disponible | No disponible en la información proporcionada | No disponible | Usado para entrenar el clasificador C1; no es un modelo comparable del mismo autor |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Gemma 4 y de corpus institucionales neerlandeses, puede heredar sesgos del base y de los dominios de entrenamiento.
- Riesgo de alucinación: no evaluado específicamente; la instrucción de prompt exige traducir todo sin añadir ni omitir, pero no hay datos sobre fidelidad en textos largos o ambiguos.
- Limitaciones de contexto o idioma: solo inglés y neerlandés; la longitud de contexto no está disponible. El modelo es de solo texto.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, aunque el modelo base es de Google y la información proporcionada no detalla condiciones adicionales del base.
- El modelo se entrenó sin modo thinking; llama.cpp activa el razonamiento por defecto con esta plantilla de chat, por lo que hay que pasar `--reasoning off` para obtener el comportamiento esperado.
- La revisión ciega con LLM no mostró preferencia global sobre el modelo base; las mejoras medidas son modestas (por ejemplo, +3,6 pp en el clasificador C2) y la evaluación humana dedicada no estaba completada en la model card.
- Las cuantizaciones se verificaron solo con 8 frases de FLORES; la pérdida de calidad en textos largos o con cuantizaciones más agresivas no está documentada.
- La conversión a GGUF se hizo sin importance matrix, lo que puede afectar la calidad de cuantizaciones bajas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-grpo-GGUF
- Adaptador LoRA original: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-grpo-lora
- Variante SFT best-of-8 (GGUF): https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-GGUF
- Adaptador LoRA SFT best-of-8: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-lora
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Colección de datasets de retrotraducción inglés-neerlandés: https://huggingface.co/collections/yhavinga/englishdutch-back-translation-datasets-gemma-4-6af71821b216382e74d50896
- Colección de traductores inglés-neerlandés Gemma 4 31B-it: https://huggingface.co/collections/yhavinga/gemma-4-31b-it-englishdutch-translators-6b0953b29019075d9704f0a0
- Datasets: https://huggingface.co/datasets/yhavinga/fineweb-2-bt-en-nl-gemma4, https://huggingface.co/datasets/yhavinga/handelingen-tweede-kamer-bt-en-nl-gemma4, https://huggingface.co/datasets/yhavinga/openraadsinformatie-bt-en-nl-gemma4, https://huggingface.co/datasets/yhavinga/rijksoverheid-websites-bt-en-nl-gemma4, https://huggingface.co/datasets/yhavinga/rechtspraak-bt-en-nl-gemma4, https://huggingface.co/datasets/yhavinga/flan-nl
- Clasificador de recompensa C2: https://huggingface.co/yhavinga/dmbert-230m-fineweb2-optout
- Clasificador independiente C1: https://huggingface.co/yhavinga/dmbert-230m-culturax
- llama.cpp: https://github.com/ggml-org/llama.cpp
