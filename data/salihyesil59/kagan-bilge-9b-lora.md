# salihyesil59/Kagan-Bilge-9B-LoRA

## Resumen

Kagan-Bilge-9B-LoRA es un adaptador LoRA (PEFT) sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por el usuario salihyesil59. El adaptador convierte el modelo base en un asistente conversacional que razona siempre en turco antes de responder, aunque la respuesta final se emite en el idioma del usuario (turco o inglés). El entrenamiento se realizó en cuatro fases encadenadas sobre el mismo adaptador: SFT, RFT, DPO y DPO dirigido, con un total de 25 887 conversaciones en la fase de SFT.

La relevancia del modelo reside en su orientación específica al ecosistema turco: razonamiento interno en turco, soporte de tool calling en formato Hermes/OpenAI, y una licencia comunitaria propia (bilge-community-license-1.0). La versión actual es v2.1, que corrige comportamientos débiles de v2 en la solicitud de información obligatoria ausente durante el uso de herramientas (del 30 % al 56 % en el conjunto de evaluación `arac`) y mejora en +7,8 puntos el conjunto `hedef2`.

El adaptador tiene rango 64 y alpha 64, se aplica a todas las capas lineales y requiere cargarse junto al modelo base de 9B parámetros. El repositorio ocupa 9,4 GB e incluye el tokenizador con la plantilla de chat embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre BILGEM-AI/Bilge-9B-base) |
| Parametros totales | 9B (modelo base); adaptador LoRA con r=64, alpha=64 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (Kagan-Bilge-9B-GGUF); bf16 en el modelo fusionado |
| Idiomas soportados | tr, en |
| Licencia | bilge-community-license-1.0 |
| Formato de pesos | safetensors (PEFT adapter_model.safetensors); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 64 aplicado sobre todas las capas lineales del modelo base BILGEM-AI/Bilge-9B-base. Todas las fases de entrenamiento (SFT, RFT, DPO y DPO dirigido) se aplicaron secuencialmente sobre el mismo adaptador, por lo que un único adaptador reproduce el modelo publicado. La arquitectura subyacente es un transformer de 9B parámetros; no se proporcionan detalles adicionales sobre la arquitectura interna del base (tipo de atención, número de capas, etc.).

La fase de SFT utilizó 25 887 conversaciones durante 1 epoch, procedentes de múltiples fuentes: tudum_ifeval (6000), wiro_dolphin (3000), atasoglu_cagri (2000), tudum_webinstruct (1500), tudum_fen (1500), alican_cot (1500), selimc_openthoughts (1200), tudum_matematik (1200), wiro_en (1052), tudum_kod (1000), uretim_arac (934), itu_fonksiyon (803), uretim_kisa (614), bilal_cagri (600), itu_jupyter (600), tudum_systemchat (540), uretim_bilmiyorum (358), uretim_skill (301), uretim_skill_yok (234), aracsiz_cevap (210), bilal_sor (150), itu_ret (150), uretim_cok_turlu (128), kimlik (126), bilal_arac_yok (100), skill (48), kisa_dusunme (22), bilmiyorum (12) y cok_turlu (5). Aproximadamente una cuarta parte de las conversaciones son preguntas en idioma extranjero. El dataset asociado es salihyesil59/Qwen4-Turkce-Sentetik.

La innovación técnica destacable es el formato de razonamiento obligatorio en turco: el modelo genera etiquetas think en turco antes de cada respuesta, independientemente del idioma del usuario. El formato de chat utiliza marcadores de rol en texto plano (`<|user|>`, `<|assistant|>`) sin tokens especiales nuevos, y el prompt de generación termina con `<|assistant|>\n` seguido de la etiqueta think de apertura. Se recomienda `presence_penalty 1.0` para evitar bucles en el razonamiento y `repetition_penalty 1.0` (no usar penalización de repetición, ya que suprime el token de cierre de la etiqueta think).

## Capacidades

- Generación de texto conversacional con razonamiento interno en turco (etiquetas think) y respuesta en el idioma del usuario (turco o inglés).
- Razonamiento multi-paso con cadena de pensamiento en turco.
- Soporte de tool calling en formato Hermes/OpenAI: las definiciones de herramientas se pasan en el turno de sistema dentro de `<tools>`, el modelo emite `<tool_call>{"name": ..., "arguments": {...}}</tool_call>` y recibe resultados en `<|tool|>` dentro de `<tool_response>`.
- Compatibilidad con agentes y clientes OpenAI mediante `llama-server --jinja`, que convierte los bloques de tool call al campo `tool_calls` de la API.
- Capacidades multilingües limitadas a turco e inglés.
- Modo de razonamiento explícito (etiquetas think) con cierre obligatorio antes de la respuesta.
- Soporte de conversaciones multi-turno.
- Agent Skills (SKILL.md): no hay entrenamiento específico todavía (solo unos pocos ejemplos); el uso de skills depende de la capacidad general de tool calling.
- Matemáticas, código y conocimiento general (según los conjuntos de entrenamiento SFT: tudum_matematik, tudum_kod, tudum_fen, tudum_webinstruct).

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo razona en turco y responde en el idioma del usuario, con soporte multi-turno y tool calling para consultar APIs o bases de datos internas mediante el formato Hermes.
- Agentes automatizados con herramientas: integración en clientes OpenAI-compatible mediante `llama-server --jinja`, donde el modelo decide cuándo llamar a una herramienta, solicita información obligatoria ausente (mejorado al 56 % en v2.1) y procesa la respuesta en el turno `<|tool|>`.
- Asistente de escritorio en turco: el proyecto Bilge Kağan (aplicación Windows 10/11) usa la versión GGUF del modelo fusionado para buscar en documentos y web mostrando la fuente.
- Generación de código y resolución de problemas matemáticos en turco: el SFT incluye conjuntos de código (tudum_kod, 1000 conversaciones) y matemáticas (tudum_matematik, 1200), con razonamiento previo en turco.
- Evaluación de instrucciones y seguimiento de formato: el conjunto tudum_ifeval (6000 conversaciones) entrena el seguimiento de instrucciones complejas, útil para tareas de extracción estructurada o generación con restricciones.
- Fine-tuning adicional sobre dominio turco: al ser un adaptador LoRA (r=64) sobre un base de 9B, se puede continuar el ajuste o fusionar con el base para despliegue en producción con cuantización GGUF.
- Razonamiento con trazas auditables: las etiquetas think en turco permiten inspeccionar el razonamiento intermedio del modelo antes de la respuesta final, útil en entornos donde se requiere trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas internas de evaluación entre versiones: en v2.1, la solicitud de información obligatoria ausente en tool calling sube del 30 % al 56 % en el conjunto `arac`, y el conjunto `hedef2` mejora +7,8 puntos; en el conjunto `arac` la mejora es de +3,8 puntos. También se indica que con `presence_penalty 1.0` las respuestas truncadas en preguntas difíciles de gsm8k-tr bajan del 65 % al 10 % y las respuestas correctas más que se duplican. No se proporcionan valores absolutos de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 9B en bf16 se requiere aproximadamente 18-20 GB de VRAM; en cuantización GGUF (4-8 bits) el requisito baja a aproximadamente 5-10 GB según el nivel de cuantización.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño (9B), cabría en GPUs consumer de gama alta (RTX 4090, 24 GB) en bf16 y en GPUs consumer de gama media con cuantización GGUF.
- Cabe en GPU consumer: sí, especialmente con las cuantizaciones GGUF del repositorio Kagan-Bilge-9B-GGUF (llama.cpp, Ollama, LM Studio).
- Opciones de despliegue: vLLM, llama.cpp (`llama-server --jinja`), Ollama, LM Studio, Transformers + PEFT. La model card recomienda vLLM o llama.cpp para razonamientos largos porque Transformers `generate` no soporta `presence_penalty`.
- Latencia y throughput estimados: no disponible.
- Nota de configuración: en Ollama y LM Studio el `repetition_penalty` por defecto puede ser 1.1; debe ajustarse manualmente a 1.0 para no suprimir el token de cierre de la etiqueta think.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas con modelos alternativos en la información disponible. Como referencia estructural, el modelo comparte base (BILGEM-AI/Bilge-9B-base) con el propio modelo base, del que se diferencia por el adaptador LoRA de chat, razonamiento y tool calling. No hay datos suficientes para comparar parámetros, contexto, rendimiento o licencia con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no cuantificado; el modelo está entrenado con conjuntos que incluyen respuestas de "no lo sé" (uretim_bilmiyorum, bilmiyorum), pero no hay evaluación publicada de tasas de alucinación.
- Limitaciones de contexto o idioma: solo turco e inglés; el razonamiento siempre se genera en turco, lo que puede ser una limitación si se requiere razonamiento en otro idioma. La longitud de contexto no está documentada.
- Restricciones de licencia: licencia bilge-community-license-1.0 (https://bilge.gov.tr/license); es una licencia "other" con términos comunitarios que deben revisarse antes de uso comercial. El modelo es un derivado independiente y no es un modelo oficial de TÜBİTAK BİLGEM.
- Caveat de producción: usar `repetition_penalty 1.0` (no 1.1) para evitar que se suprima el token de cierre de la etiqueta think; usar `presence_penalty 1.0` para evitar bucles de razonamiento en preguntas difíciles; Transformers `generate` no soporta `presence_penalty`, por lo que se recomienda vLLM o llama.cpp.
- Agent Skills (SKILL.md): sin entrenamiento específico (solo unos pocos ejemplos); el uso de skills depende de la capacidad general de tool calling y puede ser poco fiable.
- El adaptador requiere cargar el modelo base BILGEM-AI/Bilge-9B-base; no es un modelo autónomo en este repositorio (la versión fusionada está en salihyesil59/Kagan-Bilge-9B).
- El repositorio tiene 72 descargas y 1 like en el momento de la consulta; el ecosistema de usuarios y validación externa es reducido.

## Enlaces

- Repositorio Hugging Face (adaptador LoRA): https://huggingface.co/salihyesil59/Kagan-Bilge-9B-LoRA
- Modelo fusionado (safetensors, bf16): https://huggingface.co/salihyesil59/Kagan-Bilge-9B
- Cuantizaciones GGUF: https://huggingface.co/salihyesil59/Kagan-Bilge-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- Aplicación de escritorio Bilge Kağan: https://github.com/salihyesil59/bilge-kagan-app
- Última release de la aplicación: https://github.com/salihyesil59/bilge-kagan-app/releases/latest
- Dataset de entrenamiento: salihyesil59/Qwen4-Turkce-Sentetik (referenciado en la model card; no se proporciona URL directa)
