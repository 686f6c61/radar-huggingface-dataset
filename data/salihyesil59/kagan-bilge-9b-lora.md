# salihyesil59/Kagan-Bilge-9B-LoRA

## Resumen

Kagan-Bilge-9B es un adaptador LoRA para el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por el usuario independiente salihyesil59. Se trata de un modelo conversacional de 9.000 millones de parámetros afinado para razonar siempre en turco antes de responder, manteniendo el idioma de la pregunta en la respuesta final (turco para preguntas en turco, inglés para preguntas en inglés). El modelo está orientado a razonamiento, llamada a herramientas y flujos de agente.

La relevancia del modelo radica en su enfoque bilingüe asimétrico: el bloque de razonamiento (etiquetas think) se genera íntegramente en turco independientemente del idioma de entrada, mientras que la respuesta se emite en el idioma del usuario. Incorpora soporte de tool calling compatible con OpenAI mediante el formato Hermes, lo que permite integrarlo en agentes y clientes estándar. El repositorio contiene únicamente el adaptador PEFT (r=64, alpha=64) sobre todas las capas lineales; las cuantizaciones GGUF se distribuyen en un repositorio separado.

El autor declara explícitamente que se trata de un modelo derivado independiente y que no es un modelo oficial de TÜBİTAK BİLGEM. La licencia es la bilge-community-license-1.0, una licencia comunitaria propia cuyo texto completo no está disponible en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Bilge-9B); adaptador LoRA sobre todas las capas lineales |
| Parámetros totales | 9B (modelo base); adaptador LoRA r=64, alpha=64 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (9,6 GB), Q4_K_M (5,5 GB), IQ4_XS (5,0 GB), IQ3_XXS (3,7 GB); imatrix calculada con texto de razonamiento en turco |
| Idiomas soportados | tr, en |
| Licencia | bilge-community-license-1.0 (license: other) |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (bf16, r=64, alpha=64) aplicado sobre todas las capas lineales del modelo base BILGEM-AI/Bilge-9B-base, entrenado durante 1 época. El conjunto de entrenamiento consta de 7.466 conversaciones, con la siguiente composición: wiro_dolphin (1.500), itu_fonksiyon (1.500), selimc_openthoughts (1.100), itu_jupyter (900), alican_cot (800), wiro_en (700), bilal_cagri (600), bilal_sor (150), bilal_arac_yok (150), kimlik (42), kisa_dusunme (18), cok_turlu (5) y skill (1). Aproximadamente una cuarta parte de las conversaciones plantea la pregunta en un idioma extranjero, manteniendo la pregunta y la respuesta en el idioma original y el razonamiento en turco.

La pérdida se calcula únicamente sobre la parte del asistente (razonamiento, respuesta y token de fin de texto). El formato de chat emplea marcadores de texto plano de rol y el token de fin de texto propio del modelo, sin tokens especiales nuevos; el prompt de generación termina en la secuencia `<|assistant|>` seguida de la etiqueta think de apertura. El template está embebido en el tokenizer y en los ficheros GGUF (flag `--jinja`). Las cuantizaciones GGUF se generaron con una matriz de importancia (imatrix) calculada a partir de texto de razonamiento en turco extraído de los datos de entrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno en turco e inglés.
- Razonamiento explícito con etiquetas think, siempre redactado en turco, con independencia del idioma de la pregunta.
- Razonamiento matemático (evaluado en GSM8K-TR) y seguimiento de instrucciones en turco (ifeval_tr).
- Llamada a herramientas compatible con OpenAI en formato Hermes: definiciones en `<tools>` dentro del turno de sistema, salida en `<tool_call>{"name": ..., "arguments": {...}}</tool_call>` y resultados en `<tool_response>` dentro del turno `<|tool|>`.
- Decisión de herramienta: selección del instrumento y argumentos correctos, solicitud de información cuando falta y abstención cuando no hay herramienta adecuada.
- Integración en agentes y razonamiento multi-paso mediante el bucle de tool calling.
- Capacidad multilingüe limitada a turco e inglés.
- Soporte parcial de Agent Skills (SKILL.md): el autor indica que no existe entrenamiento específico, solo unos pocos ejemplos, y que la habilidad se apoya en la capacidad general de llamada a herramientas.

## Casos de uso

- Asistentes conversacionales en turco para atención al cliente: el modelo mantiene el razonamiento interno en turco y responde en el idioma del usuario, lo que facilita conversaciones multi-turno con clientes turcohablantes y con clientes que escriben en inglés.
- Agentes con herramientas en producción: al emitir tool calls en formato compatible con OpenAI, puede conectarse a APIs externas (consultas de bases de datos, gestión de tickets, pasarelas de pago) a través de `llama-server --jinja` o de cualquier cliente compatible, que traduce los bloques `<tool_call>` al campo `tool_calls`.
- Automatización de tareas de oficina y análisis de datos: los datos de entrenamiento incluyen conversaciones de tipo Jupyter (itu_jupyter) y de función (itu_fonksiyon), lo que lo hace adecuado para asistentes que generan y explican código de análisis en notebooks.
- Tutoría y resolución de problemas matemáticos en turco: con un 62,0 % de acierto en GSM8K-TR, puede emplearse como asistente educativo que muestra el razonamiento paso a paso antes de la respuesta final.
- Enrutamiento y orquestación de agentes: la capacidad de decidir si llamar a una herramienta, pedir información faltante o no llamar a ninguna (evaluada en el conjunto `arac` con un 52,7 % de acierto) permite usarlo como planificador en pipelines de agentes donde la abstención correcta es crítica.
- Generación de contenido bilingüe turco-inglés: redacción de documentación, correos o respuestas donde se requiere coherencia terminológica entre ambos idiomas, aprovechando que el razonamiento se mantiene en turco y la salida se adapta al idioma solicitado.
- Despliegue en local con cuantización agresiva: la variante IQ3_XXS (3,7 GB) permite ejecutar el modelo en equipos con recursos limitados para prototipado y pruebas de agentes sin depender de infraestructura en la nube.

## Benchmarks y rendimiento

Los resultados publicados por el autor se midieron con vLLM, 2 muestras por pregunta, temperature 0.8, presence_penalty 1.0 y un máximo de 8.192 tokens; las respuestas que superan el límite se contabilizan como incorrectas.

| Modelo | Conjunto | Muestras | Acierto % | Razonamiento en turco % | Idioma de respuesta correcto % |
|---|---|---:|---:|---:|---:|
| Kagan-Bilge-9B | arac | 600 | 52,7 | 97,8 | 73,4 |
| Kagan-Bilge-9B | dil | 40 | 80,0 | 90,0 | 89,7 |
| Kagan-Bilge-9B | gsm8k_tr | 400 | 62,0 | 85,5 | 98,7 |
| Kagan-Bilge-9B | ifeval_tr | 60 | 46,7 | 96,7 | 97,7 |

El autor indica que la comparación con TurkishMMLU y con el modelo base sin entrenar está pendiente y que la tabla se actualizará cuando esté completa. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18-20 GB en bf16 para el modelo base completo; unos 9,6 GB para Q8_0; unos 5,5 GB para Q4_K_M; unos 5,0 GB para IQ4_XS; unos 3,7 GB para IQ3_XXS, más el overhead de contexto y de la caché KV.
- GPU recomendadas: A100 o H100 para bf16 y contextos largos; RTX 4090 (24 GB) para Q8_0 o Q4_K_M con margen; RTX 3090, RTX 4080 o RTX 4070 Ti para cuantizaciones Q4 y Q3.
- Cabe en GPU de consumo: sí, con las cuantizaciones Q4_K_M, IQ4_XS e IQ3_XXS en tarjetas de 8-12 GB, y con Q8_0 en tarjetas de 16 GB o más.
- Opciones de despliegue: llama.cpp (`llama-server --jinja`), vLLM (recomendado por el autor para aplicar presence_penalty durante la generación), Transformers + PEFT (con la limitación de que `generate` no soporta presence_penalty), Ollama y LM Studio (requieren una versión con soporte para la regla de pre-tokenizer de Bilge).
- Nota de compatibilidad: los GGUF usan `tokenizer.ggml.pre = bilge`, que se añade a llama.cpp mediante el PR #34397; hasta que se fusione, es necesario compilar llama.cpp con ese PR, y Ollama y LM Studio necesitan una versión que incluya dicho soporte.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. A continuación se indican únicamente los datos estructurales conocidos frente a alternativas de la misma categoría (modelos de ~9B con soporte de tool calling y razonamiento), marcando como no disponible todo aquello que no se ha publicado.

| Modelo | Parámetros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| Kagan-Bilge-9B | 9B (adaptador LoRA sobre Bilge-9B-base) | no disponible | bilge-community-license-1.0 | safetensors (PEFT), GGUF | arac 52,7 %; dil 80,0 %; gsm8k_tr 62,0 %; ifeval_tr 46,7 % |
| Alternativas de ~9B con tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio contiene únicamente el adaptador LoRA; para su uso es imprescindible descargar también el modelo base BILGEM-AI/Bilge-9B-base.
- No es un modelo oficial de TÜBİTAK BİLGEM; el autor lo declara como modelo derivado independiente.
- La licencia bilge-community-license-1.0 es una licencia comunitaria propia cuyo texto completo no está disponible en la información proporcionada; es necesario revisar sus términos antes de cualquier uso comercial.
- Riesgo de bucles en el razonamiento con preguntas difíciles si no se aplica presence_penalty: el autor recomienda 1.0 y documenta que, sin ella, las respuestas truncadas en GSM8K-TR bajan del 65 % al 10 %.
- No debe usarse repetition_penalty distinto de 1.0: suprime el token `think` del cierre de la etiqueta think y el modelo no puede cerrar el razonamiento. Ollama y LM Studio pueden aplicar 1.1 por defecto y hay que corregirlo manualmente.
- Transformers `generate` no soporta presence_penalty; para razonamientos largos se recomienda vLLM o llama.cpp.
- Idiomas limitados a turco e inglés; no hay soporte declarado para otras lenguas.
- El soporte de Agent Skills (SKILL.md) es incipiente: solo hay un ejemplo de entrenamiento y el autor lo reconoce como pendiente para una versión futura.
- El acierto en decisión de herramienta (52,7 %) y en seguimiento de instrucciones en turco (46,7 %) es moderado, lo que exige validación y posiblemente capas de verificación en producción.
- El acierto en GSM8K-TR (62,0 %) indica que no es fiable para cálculo matemático de alta precisión sin verificación externa.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo generativo, requiere salvaguardas en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La longitud de contexto no está especificada; planificar el despliegue con un valor conservador hasta confirmarla.
- Los GGUF requieren una compilación de llama.cpp con el PR #34397 o una versión posterior que lo incluya; Ollama y LM Studio necesitan soporte equivalente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salihyesil59/Kagan-Bilge-9B-LoRA
- Repositorio GGUF: https://huggingface.co/salihyesil59/Kagan-Bilge-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- PR de llama.cpp con la regla de pre-tokenizer de Bilge: https://github.com/ggml-org/llama.cpp/pull/34397
