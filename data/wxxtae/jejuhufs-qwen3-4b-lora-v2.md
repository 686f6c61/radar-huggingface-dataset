# wxxtae/jejuhufs-qwen3-4b-lora-v2

## Resumen

JejuHufs Qwen3-4B LoRA v2 es un adaptador LoRA sobre el modelo base Qwen/Qwen3-4B, desarrollado por el usuario wxxtae bajo la iniciativa JejuHufs (denominada "라피끄 · رفيق") para el proyecto JEJU CONNECT. Su tarea concreta es la traducción de dialecto de Jeju (제주어, código `jje`) a coreano estándar (표준어, código `ko`). No es un modelo de propósito general: el adaptador está especializado en una única dirección de traducción y no se distribuye como pesos completos, sino como delta LoRA que debe cargarse sobre el modelo base.

La relevancia del proyecto es de nicho pero muy específica: el dialecto de Jeju es una variante del coreano en riesgo de desaparición, con escasa cobertura en los modelos comerciales y en las herramientas de traducción automática convencionales. El adaptador se entrenó con QLoRA en un entorno de coste cero (Colab T4) y se presenta como la primera propuesta abierta en superar un CER del 6 % en un conjunto de prueba sellado de 200 muestras sin solapamiento de hablantes.

Según la model card, el adaptador se obtuvo mediante un entrenamiento "Stage-2 Data-Centric Continual QLoRA" sobre 30.732 pares, partiendo de una versión anterior del propio autor. El tamaño del repositorio es de 0,3 GB y la licencia declarada es Apache 2.0. Los datos publicados proceden exclusivamente de la model card y del listado de metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen/Qwen3-4B (transformador decoder-only con adaptador de bajo rango) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA es una fracción de esa cifra (valor exacto no disponible) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card; heredada del modelo base Qwen3-4B (no confirmada en la información proporcionada) |
| Tipos de cuantizacion | QLoRA producto del entrenamiento de 4 bits; el adaptador en sí se distribuye en safetensors. No se enumeran cuantizaciones GGUF/AWQ del adaptador |
| Idiomas soportados | `ko` (coreano estándar) y `jje` (dialecto de Jeju) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT; requiere Qwen/Qwen3-4B como base) |
| Tamano del repositorio | 0,3 GB |
| Pipeline | translation (unidireccional: dialecto de Jeju a coreano estándar) |
| Metodo de entrenamiento | Stage-2 Data-Centric Continual QLoRA, tarifa de aprendizaje 5e-5, Unsloth, Colab T4 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B, un transformador causal de 4.000 millones de parámetros. El modelo distribuido en este repositorio no contiene los pesos base: es un delta LoRA que se carga con `PeftModel.from_pretrained` sobre el modelo original en fp16. La model card indica que el entrenamiento se realizó con Unsloth y QLoRA en una GPU T4 de Google Colab, partiendo del adaptador previo `wxxtae/jejuhufs-qwen3-4b-lora` (v1) con una tasa de aprendizaje baja de 5e-5 para evitar el olvido catastrófico durante la continuación.

El conjunto de entrenamiento descrito en la model card consta de 30.732 pares segmentados por hablante, con sobremuestreo triple de hablantes de 60 años o más, refuerzo de ejemplos de dificultad alta e internalización de un léxico de Jeju de 1.044 entradas. El autor afirma un 0 % de solapamiento de hablantes con el conjunto de prueba sellado de 200 muestras. No se especifica el número de tokens procesados, la composición detallada del corpus, la técnica de ajuste de preferencias (RLHF/DPO) ni la estrategia de decodificación empleada en la evaluación. La plantilla de chat utilizada en el ejemplo de uso desactiva explícitamente el modo de razonamiento (`enable_thinking=False`), por lo que la generación se hace en modo no-thinking.

## Capacidades

- Traducción unidireccional de dialecto de Jeju (`jje`) a coreano estándar (`ko`), con instrucciones en el mensaje `system` para preservar la cortesía y el tiempo verbal.
- Instrucción en coreano: el prompt de ejemplo está redactado íntegramente en coreano estándar.
- Generación de texto determinista (`do_sample=False` en el ejemplo), orientada a tareas de traducción.
- Manipulación de la plantilla de chat con `enable_thinking=False` para suprimir el modo de razonamiento del modelo base Qwen3.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso.
- No se declara soporte multilingüe más allá de los dos códigos de idioma `ko` y `jje`; el coreano estándar es el idioma de entrada de instrucción y de salida de la traducción.

## Casos de uso

- Normalización de transcripciones de dialecto de Jeju en corpus orales: el modelo convierte transcripciones en dialecto a coreano estándar para facilitar el etiquetado, la indexación y el análisis posterior en un corpus. Es adecuado porque su entrenamiento se centró en pares de hablantes mayores y ejemplos de dificultad alta.
- Subtitulado y traducción de archivo para material audiovisual en dialecto de Jeju: el adaptador puede procesar segmentos cortos de diálogo y devolver texto estándar, lo que permite posteriormente traducciones a otros idiomas desde el coreano estándar.
- Digitalización de documentación administrativa o patrimonial en dialecto: el modelo sirve como paso intermedio para convertir testimonios o actas redactadas en dialecto a una forma estándar comparable con el resto del archivo.
- Chatbot de asistencia a turistas con contexto local de Jeju: combinando el adaptador con una capa de aplicación sobre Qwen3-4B, se puede atender consultas que el usuario formule en dialecto (la model card reporta la mejor métrica del propio modelo en la categoría de turismo, con chrF++ 91,39 y CER 3,79 % en su prueba sellada).
- Investigación en dialectología computacional: el adaptador sirve como punto de partida para estudiar el impacto de la normalización de dialecto en tareas posteriores (clasificación de hablante, análisis de fenómenos de cambio de código, etc.).
- Aplicaciones móviles de bajo coste: aunque este adaptador es de 4B y no es el móvil, el proyecto publica también un adaptador de 0.6B de la misma familia; este 4B puede usarse en servidores self-hosted para prototipado de producto antes de reducir a la variante móvil.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados sobre un conjunto de prueba sellado de 200 muestras sin solapamiento de hablantes (0 % de fuga, según el autor). Los datos proceden literalmente de la model card; no se ha podido verificar la evaluación de forma independiente.

| Puesto | Modelo | chrF++ | sacreBLEU | CER (%) | Exact Match (%) | Hard chrF++ | 60대+ chrF++ |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | JejuHufs Qwen3-4B LoRA v2 (este modelo) | 87,93 | 84,10 | 5,60 | 54,5 | 79,91 | 80,27 |
| 2 | JejuHufs Qwen3-0.6B LoRA v2 (Mobile) | 87,10 | 83,24 | 6,11 | 50,0 | 77,86 | 76,75 |
| 3 | JejuHufs Qwen3-4B LoRA v1 (ckpt-2000) | 86,81 | 82,21 | 6,04 | 49,0 | 77,67 | No disponible |
| 4 | JejuHufs Qwen3-0.6B LoRA v1 (fp16) | 85,79 | 82,08 | 6,66 | 47,0 | 73,56 | 73,23 |
| 5 | postcn/Jeju-Standard_Korean_Translator (88M) | 85,15 | 78,18 | 6,68 | 47,0 | 74,58 | 73,47 |
| 6 | sbaru/jeju-satoru (KoBART 124M) | 83,02 | 70,91 | 8,92 | 21,5 | No disponible | No disponible |
| 7 | Qwen3-0.6B-4bit Zero-shot | 34,78 | 13,45 | 123,86 | 0,0 | No disponible | No disponible |

Ganancias declaradas frente a la versión v1 descritas en la model card: chrF++ +1,12, sacreBLEU +1,89, CER de 6,04 % a 5,60 %, Exact Match de 49,0 % a 54,5 %, dificultad alta de 77,67 a 79,91 y chrF++ de hablantes de 60 años o más de 80,27 (CER 9,70 %). El modelo reporta también 91,39 chrF++ (CER 3,79 %) en la categoría de turismo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: el modelo base Qwen3-4B en fp16 ronda los 8-9 GB de pesos, más overhead de activaciones y KV-cache; con `device_map="auto"` puede repartirse entre GPU y CPU. No se proporciona medición de VRAM exacta en la información disponible.
- En 4 bits (QLoRA/cuantización del base), la inferencia suele situarse en el rango de 3-4 GB de VRAM para el modelo base, aunque la model card no aporta cifra concreta.
- GPU recomendadas: cualquier GPU consumer con 12-16 GB (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) para fp16 con cuantización; A100/H100 solo si se sirven varias peticiones en paralelo.
- Cabe en GPU consumer: sí, con cuantización, en tarjetas de 8-12 GB; en fp16 puro puede requerir 12 GB o bien reparto CPU/GPU.
- Opciones de despliegue: el adaptador se carga con la librería `peft` sobre Transformers (`PeftModel.from_pretrained`) y se puede servir con vLLM o TGI si estos soportan LoRA dinámico sobre Qwen3-4B; también es posible fusionar el adaptador en el modelo base y convertir a GGUF para llama.cpp/Ollama, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles.
- Entrenamiento original: Colab T4 (16 GB), coste declarado 0 dólares; la inferencia no se ha medido en el repositorio.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | chrF++ (test sellado) | sacreBLEU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| JejuHufs Qwen3-4B LoRA v2 (este) | Qwen/Qwen3-4B | 4B + LoRA | No disponible | 87,93 | 84,10 | Apache 2.0 | Hugging Face (wxxtae) |
| JejuHufs Qwen3-0.6B LoRA v2 | Qwen/Qwen3-0.6B | 0,6B + LoRA | No disponible | 87,10 | 83,24 | Apache 2.0 (según familia) | Hugging Face (wxxtae) |
| postcn/Jeju-Standard_Korean_Translator | Arquitectura propia (88M) | 88M | No disponible | 85,15 | 78,18 | No disponible | Hugging Face |
| sbaru/jeju-satoru | KoBART | 124M | No disponible | 83,02 | 70,91 | No disponible | Hugging Face |
| Qwen3-0.6B-4bit zero-shot | Qwen/Qwen3-0.6B | 0,6B | No disponible | 34,78 | 13,45 | Apache 2.0 | Hugging Face (Qwen) |

La comparativa muestra que la mejora de este adaptador frente a los modelos específicos previos (postcn, sbaru) se concentra en sacreBLEU (84,10 frente a 78,18 y 70,91) y en Exact Match (54,5 % frente a 47,0 % y 21,5 %). Frente a su propia versión móvil (0.6B), la ganancia en chrF++ es de +0,83 puntos, lo que indica un retorno decreciente de escalar de 0.6B a 4B en esta tarea. El modelo base zero-shot de 0.6B rinde muy por debajo, lo que respalda la necesidad del ajuste.

## Limitaciones y advertencias

- Es un adaptador LoRA: no funciona de forma aislada. Requiere cargar Qwen/Qwen3-4B como base; no se distribuyen pesos completos.
- La evaluación se basa en un conjunto sellado de solo 200 muestras y ha sido producida por el propio autor del modelo. No hay verificación independiente y las métricas pueden no generalizar a otros dominios del dialecto.
- CER en hablantes de 60 años o más es de 9,70 %, claramente peor que el 5,60 % global; el rendimiento cae en el subconjunto de mayor edad, a pesar del sobremuestreo triple de esos hablantes en entrenamiento.
- Traducción unidireccional: la model card no documenta capacidad de traducir de coreano estándar a dialecto de Jeju, ni de normalización inversa.
- No se documentan capacidades de tool calling, agentes ni razonamiento; la generación se hace con `enable_thinking=False`, por lo que no debe esperarse un modo de razonamiento del modelo base.
- No se documenta la longitud de contexto soportada tras el ajuste; no debe asumirse la ventana nativa de Qwen3-4B sin comprobación empírica.
- Licencia Apache 2.0 en el adaptador; el uso comercial del adaptador está permitido, pero el modelo base Qwen3-4B está sujeto a su propia licencia (Apache 2.0 según la información disponible), que conviene verificar por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo día, lo que indica que no ha sido validado por la comunidad.
- El idioma del prompt de sistema en el ejemplo está en coreano estándar; el uso en otros idiomas o con formatos de chat distintos de `apply_chat_template` no está garantizado.
- Riesgo de alucinación y de "normalización excesiva": el modelo puede alterar matices dialectales, nombres propios o expresiones culturales al convertirlos a coreano estándar.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/wxxtae/jejuhufs-qwen3-4b-lora-v2
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Adaptador previo v1 (referenciado en la model card): https://huggingface.co/wxxtae/jejuhufs-qwen3-4b-lora
- Modelo comparativo postcn/Jeju-Standard_Korean_Translator: https://huggingface.co/postcn/Jeju-Standard_Korean_Translator
- Modelo comparativo sbaru/jeju-satoru: https://huggingface.co/sbaru/jeju-satoru
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código, demos ni al proyecto JEJU CONNECT.
