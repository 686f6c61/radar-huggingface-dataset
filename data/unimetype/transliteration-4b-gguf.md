# UnimeType/Transliteration-4B-GGUF

## Resumen

UnimeType Transliteration-4B es un modelo de 4B parámetros especializado en transliteración: convierte texto escrito en sistemas romanizados (pinyin, romaji, hindi romanizado, hinglish, arabizi) al sistema de escritura nativo correspondiente (chino, japonés, devanagari, árabe). Lo desarrolla UnimeType, empresa centrada en herramientas de entrada de texto, y se distribuye como fine-tune del modelo base Qwen3.5-4B de Alibaba. El objetivo no es la traducción, sino la conversión de sistema de escritura preservando intactos los elementos que no deben tocarse: palabras inglesas, URLs, código, números y puntuación.

La ficha corresponde a la versión GGUF del modelo, publicada en cuantización Q8_0 y pensada para inferencia local con llama.cpp. El modelo tiene 4.205.751.296 parámetros y está orientado a un uso de baja latencia en un entorno de escritura interactiva, no a razonamiento general. La licencia Apache 2.0 facilita su integración en productos comerciales.

Es relevante ahora porque la transliteración es una tarea con requisitos muy distintos a los de un LLM conversacional: exige determinismo, preservación literal de fragmentos y salida limpia sin explicaciones. UnimeType ha publicado resultados de su propio pipeline de evaluación, aunque advierte que no constituyen un benchmark ciego e independiente. La model card señala además que existe una generación posterior (2.0 v2.1) con mejores métricas declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-4B, ajustado con LoRA sobre base cuantizada a 4 bits) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en la configuracion de llama.cpp documentada (`-c 16384`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF publicado); safetensors en BF16/flotante; MLX 6-bit en repo separado |
| Idiomas soportados | en, zh, ja, hi, ar (origen romanizado y destino nativo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0), safetensors, MLX 6-bit |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer decoder-only de 4B parámetros, y se ajusta mediante LoRA sobre una base cuantizada a 4 bits. El checkpoint de safetensors se exportó a partir de la fusión en punto flotante retenida del ajuste, y el GGUF Q8_0 se deriva de ese checkpoint. La model card advierte explícitamente de que el almacenamiento en punto flotante no restaura la precisión previa a la cuantización del modelo base, por lo que el punto de partida efectivo del fine-tune es una base de 4 bits.

No se detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO. La especialización se orienta a una tarea de conversión con instrucciones de sistema estrictas: un único idioma destino, salida solo con el texto convertido y preservación de literales protegidos. El modelo base incorpora modo de razonamiento (thinking), que la configuración recomendada desactiva mediante `--reasoning off` y `enable_thinking: false`.

## Capacidades

- Conversión de pinyin a chino simplificado y de romaji a japonés (hiragana/katakana/kanji según contexto).
- Conversión de hindi romanizado y hinglish a devanagari.
- Conversión de arabizi a escritura árabe.
- Preservación de palabras inglesas claras dentro de mensajes mixtos.
- Preservación de URLs, direcciones de correo, spans de código, números y secuencias de puntuación.
- Mantenimiento de estructura de líneas y saltos de línea en el texto de salida.
- Funcionamiento en modo conversacional multi-turno con contexto (la suite de evaluación incluye casos con contexto).
- Compatibilidad con la API OpenAI (`/v1/chat/completions`) a través de llama-server.
- No realiza traducción, pulido de estilo ni explicaciones: está diseñado exclusivamente para conversión de sistema de escritura.

## Casos de uso

- Teclados y métodos de entrada en móvil: el modelo convierte lo que el usuario teclea en caracteres latinos al sistema nativo en tiempo real, con latencia baja gracias al tamaño de 4B y a la cuantización Q8_0 ejecutable en hardware de consumo.
- Procesamiento de mensajes mixtos en aplicaciones de mensajería: al preservar URLs, código y palabras inglesas, puede aplicarse sobre mensajes reales sin romper enlaces ni fragmentos técnicos.
- Normalización de datos de entrada multilingües: conversión de corpus de pinyin, romaji o arabizi a escritura nativa antes de indexación o análisis, manteniendo intactos los literales numéricos y de puntuación.
- Preprocesado para pipelines de NLP en chino, japonés, hindi o árabe: transformar entradas romanizadas a la escritura estándar antes de pasarlas a modelos de análisis de sentimiento, búsqueda o clasificación.
- Herramientas de conversión online sin instalación: el modelo encaja en servicios web de conversión puntual (pinyin a chino, romaji a japonés), con temperatura 0 para salidas deterministas.
- Asistentes de escritura integrados en editores: conversión de borradores romanizados a escritura nativa conservando bloques de código y enlaces dentro de documentación técnica.
- Evaluación de preservación de literales en producción: los chequeos de conteo y orden de literales protegidos permiten montar tests automáticos de regresión sobre el comportamiento del modelo.

## Benchmarks y rendimiento

Resultados observados por el autor con Q8_0, prompts de producción de UnimeType y evaluador propio, ejecutados el 6 de septiembre de 2026 en Apple M5 Pro con 48 GB. No son un benchmark ciego e independiente.

| Comprobacion del pipeline | Resultado |
|---|---:|
| Suite fija de conversión, salida exacta aceptada | 101 / 127 |
| Suite con contexto conversacional, coincidencia exacta con referencia válida | 14 / 71 |
| Comprobaciones de estructura de contexto y conteo de literales protegidos | 74 / 76 |
| Conteo y orden de literales protegidos, casos elegibles | 31 / 32 |
| Preservación de palabras latinas, casos elegibles de suite fija | 47 / 48 |
| Preservación de URLs, casos con contexto | 16 / 16 |
| Preservación de spans de código, casos con contexto | 16 / 16 |
| Preservación de literales numéricos, casos con contexto | 16 / 16 |
| Preservación de secuencias de puntuación, casos con contexto | 15 / 16 |

La suite fija incluye 20 casos enrutados localmente, por lo que los resultados reflejan el pipeline y no la precisión cruda del modelo. Cinco referencias inválidas se excluyeron de la coincidencia con contexto, pero los 76 casos permanecen en las comprobaciones de estructura. Las referencias de contexto son generadas por modelo y no revisadas por hablantes nativos. El autor indica además que la generación 2.0 v2.1 declara un 88,4 % de precisión estricta en cuatro idiomas y un 93,2 % de precisión por carácter en frases largas multi-cláusula, con +32,8 % sobre v1.0; no se aportan resultados comparables de MMLU, HumanEval o GSM8K porque el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 de 4B ocupa aproximadamente 4,5 GB de pesos; con contexto de 16.384 tokens y overhead de KV cache, el consumo práctico se sitúa en torno a 6-8 GB (estimación, no declarada por el autor).
- GPU recomendadas: el autor solo ha verificado Apple Silicon (M5 Pro, Metal, 48 GB de memoria unificada). CUDA (NVIDIA), ROCm (AMD), iOS, Android y LM Studio están explícitamente no verificados para este archivo.
- GPU de consumo: por tamaño, debería caber en GPUs con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores), aunque sin validación oficial.
- Despliegue: llama.cpp mediante `llama-server` con endpoint compatible con OpenAI; revisión probada `9e0e220594af405a62835dc3a27495729fd8506b`. Alternativas no verificadas: Ollama, vLLM, TGI, LM Studio.
- Configuración probada: `-ngl 99 -c 16384 -np 1 --reasoning off --chat-template-kwargs '{"enable_thinking":false}'`, temperatura 0.
- Latencia y throughput: el autor no hace ninguna afirmación de velocidad ni de memoria mínima.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration-4B | 4,2B | 16.384 (config. probada) | Transliteración especializada | Apache 2.0 | GGUF, safetensors, MLX |
| UnimeType Transliteration-2.0-4B | no disponible | no disponible | Transliteración, generación posterior | no disponible | GGUF |
| UnimeType Transliteration-2.0-0.8B | no disponible | no disponible | Transliteración ultraligera | no disponible | GGUF |
| Qwen3.5-4B (base) | ~4B | no disponible | LLM generalista | no disponible | safetensors y derivados |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada; las cifras de la generación 2.0 son declaraciones del autor sin tabla de comparación directa.

## Limitaciones y advertencias

- La transliteración no es traducción: el modelo no debe usarse para traducir, pulir estilo ni explicar contenido.
- Fragmentos cortos en inglés pueden convertirse en lugar de preservarse.
- Nombres ambiguos, elecciones de dialecto y fragmentos breves pueden producir conversiones incorrectas.
- Un caso de contexto en árabe generó un salto de línea final extra y falló la comprobación de formato de producción; un export BF16 local reprodujo el fallo.
- Un caso de contexto en japonés perdió puntuación y un emoji.
- La preservación de literales protegidos no está garantizada: hay que revisar el texto protegido y los saltos de línea antes de aceptar un reemplazo.
- Los resultados publicados proceden de suites propias usadas en desarrollo, no de un benchmark ciego; además, el orden de alias no se fijó entre procesos, por lo que no permiten establecer una mejora controlada frente a MLX.
- El fine-tune partió de una base cuantizada a 4 bits; el almacenamiento en punto flotante no recupera la precisión original del modelo base.
- Inferencia en CUDA, ROCm, iOS, Android y LM Studio no verificada.
- Existe una generación posterior (2.0 v2.1) que el autor recomienda; esta versión queda como legado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-4B-GGUF
- Checkpoint safetensors: https://huggingface.co/UnimeType/Transliteration-4B-Safetensors
- Versión MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-4B
- Generación 2.0 v2.1 (4B): https://huggingface.co/UnimeType/Transliteration-2.0-4B-GGUF
- Generación 2.0 ultraligera (0.8B): https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado: https://unimetype.com/download
- Conversor pinyin a chino: https://unimetype.com/tools/pinyin-to-chinese
- Conversor romaji a japonés: https://unimetype.com/tools/romaji-to-hiragana
- Conversor hinglish a hindi: https://unimetype.com/tools/english-to-hindi
- Conversor translit ruso a cirílico: https://unimetype.com/tools/translit-to-cyrillic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
