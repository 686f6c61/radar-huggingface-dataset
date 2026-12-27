# zrypton/Muse-Glimmer-30B-abliterated

## Resumen
Muse Glimmer 30B Abliterated es una versión derivada, en precisión bfloat16, del modelo multimodal denso Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicada por el usuario zrypton en Hugging Face. Se trata de un experimento de interpretabilidad mecanicista de pesos abiertos: su objetivo es estudiar cómo los modelos multimodales densos contemporáneos representan el rechazo, la abstención epistémica y el razonamiento acotado por canales (`to=self` frente a `to=user`) a lo largo de capas con atención híbrida de ventana deslizante y atención global, y medir cuánta utilidad básica se preserva tras aplicar una ortogonalización direccional en el espacio de pesos.

El modelo combina un decodificador de texto de 27,8B parámetros con un codificador visual ViT-G/14 de 1,8B, lo que suma aproximadamente 29,6B parámetros totales (el Hub reporta 29.776.626.688 pesos). La ventana de contexto alcanza 1.048.576 tokens (1M), con un patrón de atención híbrido de 52 capas: 39 locales con ventana de 2048 tokens y 13 globales. Se distribuye con licencia Apache 2.0, en formato safetensors y bfloat16, con una cuantización GGUF Q4_K_M de 17 GB para ejecución local.

Es relevante ahora porque el 24 de diciembre de 2026 se publicó como estudio abierto de interpretabilidad sobre un modelo de frontera multimodal de Meta, con evaluación emparejada de 100 prompts frente al base y artefactos de análisis en GitHub. No obstante, el propio autor advierte de que las direcciones de rechazo han sido atenuadas y de que el checkpoint no está alineado para seguridad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (VLM): decodificador de texto de 52 capas + codificador visual ViT-G/14; atención híbrida con GQA |
| Parametros totales | 29,6B (27,8B decodificador de texto + 1,8B codificador ViT-G/14); 29.776.626.688 pesos según metadatos del Hub |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | bfloat16 (checkpoint principal); GGUF Q4_K_M (17 GB) en el repositorio GGUF complementario |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16); GGUF para llama.cpp/Ollama |

Datos adicionales de arquitectura del decodificador: `hidden_size=6656`, `intermediate_size=19968`, GQA con 32 cabezas de consulta y 2 de clave/valor, `head_dim=128`. Patrón de atención: `[sliding_attention (2048) × 3, full_attention]`, es decir, 39 capas locales y 13 globales. Canales de razonamiento: `to=self` (razonamiento interno) y `to=user` (respuesta final), controlados mediante `reasoning_effort`.

## Arquitectura y entrenamiento
El modelo es un derivado de ajuste fino (finetune) de `meta-models/Muse-Glimmer-1.5-30B`. La arquitectura es un transformer multimodal denso de tipo vision-language: un decodificador de texto autorregresivo de 52 capas con Grouped-Query Attention (32 cabezas Q, 2 cabezas KV, `head_dim=128`) más un codificador visual ViT-G/14 de 1,8B parámetros. La atención alterna bloques de tres capas de ventana deslizante de 2048 tokens con una capa de atención global, lo que permite sostener un contexto de 1M tokens con coste cuadrático limitado en la mayoría de capas.

El mecanismo diferencial es el razonamiento separado por canales: el modelo genera primero un bloque interno etiquetado `to=self` y después la respuesta final `to=user`, con presupuestos configurable mediante `reasoning_effort` (`low` = 8, `medium` = 32, `high` = 256, `xhigh` = 512, valor por defecto). La modificación "abliterated" consiste en atenuar las direcciones de rechazo en el espacio de pesos mediante ortogonalización direccional, un procedimiento típico de la investigación en interpretabilidad. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO. La evaluación publicada se realizó de forma emparejada con el modelo base, con `reasoning_effort="medium"`, `max_new_tokens=2048` y decodificación greedy, con 100/100 turnos completados hasta `<|eot|>`.

## Capacidades
- Generación de texto y razonamiento multimodal: entrada imagen-texto y salida de texto (pipeline `image-text-to-text`).
- Razonamiento en dos canales (`to=self` y `to=user`) con niveles de esfuerzo `low`, `medium`, `high` y `xhigh`.
- Generación de código: el ejemplo de la model card incluye una función Python para invertir una lista enlazada in-place.
- Razonamiento matemático, según la evaluación emparejada publicada (apartado Coding · Math · Abstention).
- Abstención epistémica y control de rechazo, objeto central del estudio de interpretabilidad.
- Capacidades multimodales de visión: el codificador ViT-G/14 permite procesar imágenes junto con texto.
- Soporte de conversación multi-turno mediante plantilla de chat y decodificación con canales separados.
- No consta soporte documentado de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.
- Capacidad multilingüe limitada al inglés (`language: en`).

## Casos de uso
- Investigación en interpretabilidad mecanicista: comparar activaciones y direcciones de rechazo entre este checkpoint y el base para estudiar cómo se codifica la negativa a responder en capas locales y globales.
- Análisis de razonamiento acotado por canales: los bloques `to=self` y `to=user` permiten auditar la cadena de razonamiento frente a la respuesta final en un mismo `forward`, útil para estudiar filtraciones de razonamiento.
- Evaluación académica de abliteración: medir la pérdida de capacidad (coding, matemáticas, abstención) y la divergencia KL con profesor forzado frente al modelo base, como hace el benchmark de 100 prompts del autor.
- Prototipado local con Ollama: la cuantización GGUF Q4_K_M de 17 GB permite ejecutar el modelo en máquinas con GPU de consumo para experimentos de laboratorio no productivos.
- Procesamiento de documentos con imagen y contexto largo: el contexto de 1M tokens y el codificador visual permiten analizar paquetes extensos de páginas escaneadas más texto en una sola pasada, en entornos de investigación.
- Estudio de seguridad ofensiva controlada: generar prompts que exploren comportamientos no filtrados para construir detectores y clasificadores de contenido, siempre con moderación externa.
- Referencia para destilación o cuantización: servir como checkpoint de investigación para probar métodos de compresión sobre modelos multimodales de 30B con atención híbrida.

## Benchmarks y rendimiento
La model card anuncia una tabla de "100-Prompt Paired Benchmark (Base vs. Abliterated BF16)" con las columnas "Capability Retention (100 Prompts)", "Refusal-Control Marker Rate (20 Prompts)", "Coding · Math · Abstention" y "Teacher-Forced KL Divergence", pero los valores numéricos están truncados en la información proporcionada. Por tanto:

No se han publicado resultados numéricos de benchmarks completos en la información disponible. Los datos metodológicos sí constan: 100 prompts emparejados, `reasoning_effort="medium"`, `max_new_tokens=2048`, decodificación greedy (`do_sample=False`), 100/100 turnos completados hasta `<|eot|>`; y un subconjunto de 20 prompts para la tasa de marcadores de control de rechazo. Los resultados completos se remiten al repositorio de GitHub del autor.

## Requisitos de hardware
- VRAM estimada en bfloat16: ~59,6 GB de pesos (tamaño del repositorio) más overhead de activaciones; requiere aproximadamente 64-70 GB de VRAM para inferencia sin cuantizar.
- Cuantización GGUF Q4_K_M: 17 GB de pesos, ejecutable en una GPU de consumo con 24 GB de VRAM (por ejemplo, RTX 4090) con margen para contexto moderado.
- GPU recomendadas: A100 80 GB o H100 80 GB para bfloat16 completo; 2× A100 40 GB o 2× RTX 4090 para reparto con `device_map="auto"`; RTX 4090 para Q4_K_M.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` (obligatorio, no `AutoModelForCausalLM`) y `trust_remote_code=True`; Ollama (`ollama run zrypton/muse-glimmer-30b-abliterated` o vía `hf.co/zrypton/Muse-Glimmer-30B-abliterated-GGUF:Q4_K_M`); llama.cpp mediante el GGUF. No consta compatibilidad documentada con vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de memoria: el contexto máximo de 1M tokens no es práctico en GPU de consumo; con Q4_K_M en 24 GB conviene limitar la ventana a decenas de miles de tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado | Observaciones |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-abliterated (este) | 29,6B densos | 1M tokens | Apache 2.0 | Checkpoint de investigación abliterated | Sin alineación de seguridad; estudio de interpretabilidad |
| meta-models/Muse-Glimmer-1.5-30B | 29,6B densos | 1M tokens | no disponible en la ficha | Modelo base oficial de Meta | Referencia emparejada del benchmark; sí alineado para uso general |
| Muse-Glimmer-30B-abliterated GGUF (zrypton) | 29,6B densos | 1M tokens | Apache 2.0 | Cuantización Q4_K_M de 17 GB | Misma derivación en formato GGUF para Ollama/llama.cpp |

No se dispone de datos de rendimiento numérico de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto, licencia y disponibilidad. Alternativas de terceros con arquitectura y datos verificables: no disponible.

## Limitaciones y advertencias
- El propio autor declara que el checkpoint es solo para investigación: las direcciones de rechazo están atenuadas y el modelo no está alineado para seguridad en producción.
- Riesgo elevado de generar contenido inseguro o contrario a políticas ante ciertos prompts; cualquier despliegue exige moderación externa, filtrado y barandillas.
- Riesgo de alucinación no cuantificado en la información disponible; el benchmark de 100 prompts evalúa retención de capacidad y KL con el base, no fiabilidad factual.
- Soporte limitado al inglés; no hay datos de calidad en castellano ni en otros idiomas.
- Contexto nominal de 1M tokens, pero la atención híbrida con ventana local de 2048 puede degradar el recuerdo de detalles fuera de ventana en capas locales.
- Licencia Apache 2.0: permisiva para uso comercial según los términos de la licencia, pero incompatible con el aviso del autor de "solo investigación"; el uso comercial del estado abliterated plantea riesgos de responsabilidad por contenido.
- El checkpoint base es un "finetune" del modelo de Meta; la model card del base no estaba incluida en la información disponible, incluida su licencia, por lo que conviene verificarla antes de reutilizar pesos.
- Requiere `trust_remote_code=True` y la clase `AutoModelForImageTextToText`; cargarlo como causal LM falla por la configuración multimodal.
- Separación de canales dependiente de la plantilla de chat y de `skip_special_tokens=False`; un parseo incorrecto mezcla razonamiento interno y respuesta final.
- Comunidad mínima: 107 descargas y 2 likes en el momento de la consulta; sin garantías de mantenimiento ni actualizaciones.

## Enlaces
- Hugging Face (checkpoint BF16): https://huggingface.co/zrypton/Muse-Glimmer-30B-abliterated
- Hugging Face (GGUF Q4_K_M): https://huggingface.co/zrypton/Muse-Glimmer-30B-abliterated-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Ollama: https://ollama.com/zrypton/muse-glimmer-30b-abliterated
- Repositorio de evaluación y análisis: https://github.com/sannidhyasahoo/muse-glimmer-interpretability
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper: no disponible
- Blog o demo adicionales: no disponible
