# Vortexal2/kera-songwriter-e4b

## Resumen

Kera Songwriter E4B es un modelo de lenguaje especializado en la composición de canciones, desarrollado por Vortexal2 como un ajuste fino (fine-tune) del modelo Google Gemma 4 E4B it. Su función es transformar una petición breve en lenguaje natural (por ejemplo, "synth-pop onírico sobre conducir a casa a las 3 de la madrugada") en un paquete completo de planificación musical: etiquetas de estilo, tipo de voz, tempo, tonalidad, compás, duración, un plan sección por sección con niveles de energía y una letra original. Está pensado como capa de preproducción para generadores de música por IA.

El modelo parte de una arquitectura transformer de Gemma 4 con aproximadamente 8.000 millones de parámetros totales (7.996.156.490 según los pesos en safetensors), y se distribuye tanto en formato transformers (safetensors) como en GGUF cuantizado para inferencia local con llama.cpp. El ajuste se realizó mediante LoRA (rank 16, alpha 32) durante 7.000 pasos y posteriormente se fusionó en los pesos finales.

Su relevancia actual radica en que resuelve un problema concreto de los flujos de generación musical: la traducción de una idea vaga del usuario en parámetros técnicos estructurados y letras originales, evitando el uso de letras reales o nombres de artistas. La licencia Apache 2.0 y la disponibilidad de cuantizaciones ligeras (5,3 GB en Q4_K_M) lo hacen desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4 E4B it) |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (configuracion recomendada en llama.cpp con `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16 (GGUF); bfloat16 en safetensors |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, LoRA (adaptador de 77 MB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Gemma 4 E4B it de Google DeepMind, un transformer de aproximadamente 8.000 millones de parámetros. El ajuste se realizó con LoRA de rango 16 y alpha 32 durante 7.000 pasos sobre una única NVIDIA DGX Spark, y posteriormente el adaptador se fusionó en los pesos publicados. El repositorio incluye además el adaptador LoRA por separado (77 MB), lo que permite reutilizarlo sobre el modelo base.

Los datos de entrenamiento se construyeron a partir de hechos musicales extraídos de Wikipedia (CC BY-SA 4.0) y de MusicBrainz/AcousticBrainz (CC0). Claude Sonnet 5.5 transformó esos hechos en 7.134 lecciones, cada una de las cuales planifica una canción nueva en el estilo correspondiente. No se utilizaron letras reales en el entrenamiento, lo que reduce el riesgo de reproducción literal de material con derechos de autor. No se detalla en la información disponible si hubo fases adicionales de RLHF o DPO más allá del ajuste supervisado sobre las lecciones generadas.

## Capacidades

- Generación de planes de canción estructurados con los campos `TAGS`, `VOCAL`, `BPM · KEY · TIME · LENGTH`, `PLAN`, `BRIEF` y `LYRICS`.
- Producción de letras originales en inglés ajustadas al estilo, tempo y estructura solicitados.
- Planificación sección por sección con niveles de energía de 1 a 10.
- Conversión de una petición en lenguaje natural en parámetros técnicos utilizables por un generador de música.
- Generación de texto conversacional y seguimiento de instrucciones de sistema (system prompt).
- Modo thinking configurable mediante etiquetas think, desactivable con `enable_thinking: false` (recomendado por el autor para esta tarea).
- Capacidad de procesamiento de imagen y texto heredada del modelo base (tag `image-text-to-text`), aunque no se documenta su uso para la tarea de songwriting.
- Escritura exclusivamente en inglés.

## Casos de uso

- Preproducción musical automatizada: el modelo recibe una idea breve del usuario y devuelve un brief completo (tags, tempo, tonalidad, estructura) que alimenta directamente un generador de música por IA como Suno o Udio.
- Generación de letras originales para maquetas: útil para compositores que necesitan borradores de letra en inglés ajustados a un estilo y una estructura definidos, sin riesgo de plagio de letras existentes.
- Herramientas de creación musical para no músicos: una interfaz puede enviar la descripción del usuario al modelo y presentar el plan y la letra como resultado editable antes de la síntesis.
- Prototipado rápido de catálogos musicales: permite generar decenas de briefs de canciones en distintos estilos y tempos para evaluar direcciones creativas antes de producir audio.
- Integración en pipelines de generación musical por API: el endpoint compatible con OpenAI (`/v1/chat/completions`) facilita su incorporación en servicios backend que orquestan generación de letra y audio.
- Asistencia a productores en bloqueos creativos: dado un estilo y una emoción, el modelo propone estructura, energía por sección y letra, sirviendo como punto de partida para el trabajo humano.
- Despliegue local en estaciones de trabajo: con la cuantización Q4_K_M (5,3 GB) puede ejecutarse en un portátil o equipo de escritorio con GPU de consumo para generar canciones en unos 18 segundos por petición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta un dato de rendimiento práctico: aproximadamente 18 segundos por canción con la cuantización Q4_K_M en una NVIDIA DGX Spark usando llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 5,3 GB con Q4_K_M, unos 8 GB con Q8_0 y unos 15-16 GB con BF16.
- GPU recomendadas: NVIDIA DGX Spark (referencia del autor), A100 o H100 para despliegues de alta concurrencia en BF16; RTX 4090 o RTX 3090 para Q8_0 y BF16.
- Cabe en GPU de consumo: sí, la cuantización Q4_K_M funciona en tarjetas con 6-8 GB de VRAM; Q8_0 requiere alrededor de 8-10 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), transformers con `AutoModelForCausalLM`, y cualquier runtime compatible con GGUF u OpenAI-compatible endpoints.
- Latencia y throughput: aproximadamente 18 segundos por canción en Q4_K_M sobre DGX Spark con llama.cpp; no se dispone de datos de throughput para otros hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kera Songwriter E4B | ~8B | 16.384 | Songwriting y planificacion musical | Apache 2.0 | Hugging Face (safetensors, GGUF, LoRA) |
| Google Gemma 4 E4B it (base) | ~8B | no disponible | Proposito general, multimodal | Gemma license | Hugging Face |
| Modelos genericos de ~7-8B (p. ej. familias Llama o Mistral) | 7-8B | variable | Proposito general | variable | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas especializadas en songwriting, ya que no se han publicado resultados en la información disponible.

## Limitaciones y advertencias

- El modelo escribe exclusivamente en inglés; no soporta otros idiomas.
- Riesgo de alucinación en hechos musicales o referencias a estilos; el autor recomienda revisar las letras antes de publicar una canción.
- Aunque el entrenamiento evitó letras reales, no se garantiza que las salidas no puedan reproducir fragmentos de material existente; conviene una revisión manual.
- El modelo está diseñado para planificación y letra, no para síntesis de audio; requiere un generador de música externo para producir sonido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene su propia licencia de Google DeepMind que debe respetarse en la distribución y el uso.
- El modo thinking debe desactivarse para la tarea recomendada; dejarlo activado puede degradar la calidad o el formato de la salida.
- No se han publicado evaluaciones formales de calidad musical ni de fidelidad estilística, por lo que el rendimiento en producción debe validarse empíricamente.
- El repositorio tiene pocas descargas (821) y un único like en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vortexal2/kera-songwriter-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Wikipedia (fuente de datos, CC BY-SA 4.0): https://www.wikipedia.org
- MusicBrainz (fuente de datos, CC0): https://musicbrainz.org
- AcousticBrainz (fuente de datos, CC0): https://acousticbrainz.org
- llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
