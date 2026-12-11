# OrkhonAI/Tigin-9B-Instruct-GGUF

## Resumen

Tigin-9B-Instruct-GGUF es la versión cuantizada en formato GGUF del modelo Tigin-9B-Instruct, un ajuste fino conversacional en turco desarrollado por OrkhonAI a partir del modelo base Bilge-9B-base de TÜBİTAK BİLGEM. Con 9.031.693.312 parámetros, está diseñado como un modelo de chat "Turkish-first" orientado a conversación multi-turno, con soporte secundario de inglés. La versión GGUF está pensada para su despliegue en llama.cpp y entornos compatibles con endpoints.

El modelo se entrena mediante un epoch de supervisión completa (full-parameter SFT) sobre 63.496 conversaciones en turco e inglés, con una plantilla ChatML que incluye una línea de identidad explícita. La relevancia actual radica en que cubre el hueco de modelos conversacionales abiertos para turco con pesos publicados en GGUF, aunque con limitaciones documentadas por el propio autor en razonamiento, gramática y traducción.

La ficha se basa exclusivamente en la información de la model card y los metadatos del repositorio; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Bilge-9B-base); detalles de atención y capas no disponibles |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (publicadas en el repo) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (license_name: bilge-community-1.0, license: other) |
| Formato de pesos | GGUF (librería llama.cpp); pesos originales v0 en safetensors en el repo base |
| Modelo base | BILGEM-AI/Bilge-9B-base (finetune) |
| Plantilla de chat | ChatML con tokens originales; fin de turno en `<|im_end|>` (ID 1) |
| Tamaño del repo | 30.3 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Bilge-9B-base de TÜBİTAK BİLGEM, un transformer decoder-only de 9.031 millones de parámetros. La model card no detalla el número de capas, el tipo de atención ni la longitud de contexto nativa, por lo que estos datos se consideran no disponibles. El ajuste fino realizado por OrkhonAI es de parámetros completos (full-parameter supervised fine-tuning) durante un único epoch.

El conjunto de entrenamiento parte de 63.807 conversaciones en turco e inglés; se eliminaron 40 que coincidían con material de evaluación, quedando 63.496 conversaciones de entrenamiento y 271 de validación. El archivo de entrenamiento incluye 26.000 completaciones generadas localmente con modelos Qwen3.6 y Qwen4 (Apache-2.0). Se añadió una porción separada de 3.841 filas sobre valores y franqueza, generada con un modelo comercial, revisada, deduplicada y filtrada contra los conjuntos de evaluación. Otras fuentes incluyen Marul-SFT-TR (19.973 filas), Turkish Chat SFT v4 de Serhat Kağan Şahin (2.000 filas), Aya, Dolly, OASST2, QA derivado de Wikipedia y datasets de instrucciones y código de NVIDIA. No se menciona RLHF ni DPO; el entrenamiento es exclusivamente SFT. La plantilla ChatML incorpora una línea de identidad que se suministra siempre, incluso cuando el llamador pasa un mensaje de sistema.

## Capacidades

- Generación de texto conversacional multi-turno en turco e inglés con plantilla ChatML.
- Conversación con identidad controlada mediante línea de identidad en la plantilla (evita atribuciones erróneas a otros desarrolladores cuando la plantilla se respeta).
- Traducción bidireccional turco-inglés, con rendimiento documentado de 8/10 en inglés→turco y 4/5 en turco→inglés sobre 15 peticiones.
- Respuestas de rechazo ante peticiones sobre privacidad personal, credenciales falsas y confirmaciones de pago falsas (tres prompts de muestra).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor califica el razonamiento como débil.
- Capacidades multilingües limitadas a turco e inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo gestiona diálogos multi-turno con plantilla ChatML y terminación controlada en `<|im_end|>` (ID 1), adecuado para flujos de soporte donde se requiere respuesta en turco nativo.
- Traducción turco-inglés en pipelines de contenido: útil para traducción de frases y documentos cortos, con la advertencia de que el autor documenta fallos en frases concretas (por ejemplo, no traducir una oración y devolverla en inglés).
- Generación de texto asistida en aplicaciones de escritorio o móviles con llama.cpp: los GGUF Q4_K_M y Q8_0 permiten despliegue local sin GPU dedicada en entornos con recursos limitados.
- Prototipado de chatbots con identidad de marca controlada: la línea de identidad de la plantilla permite fijar el nombre y la atribución del asistente, útil para demos y productos internos.
- Filtrado y rechazo de peticiones sensibles: los rechazos documentados sobre privacidad, credenciales y pagos permiten usar el modelo como primera capa en flujos con requisitos de compliance básicos.
- Evaluación comparativa de modelos turcos: sirve como referencia abierta en GGUF para comparar con otros modelos conversacionales en turco en tareas de chat e identidad.
- Generación de respuestas en entornos sin conectividad: al ser un modelo de 9B en GGUF, puede ejecutarse en local para asistentes offline en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente comprobaciones de release:

| Prueba | Resultado |
|---|---|
| 128 prompts turcos fijos, greedy, tope 512 tokens | 126/128 terminan en EOS con repetition penalty 1.0; 0/128 con 1.1 |
| Caracteres CJK en respuestas | 0 respuestas con caracteres chinos, japoneses o coreanos |
| Autopresentación (4 chats por ajuste) | Q4_K_M con penalty 1.0: 4/4 terminan; Q4_K_M con 1.1: 3/4; Q8_0 con 1.0: 4/4; Q8_0 con 1.1: 4/4 |
| Identidad (21 respuestas) | Todas evitan identidad extranjera o atribución incorrecta con la plantilla revisada |
| Traducción (15 peticiones) | 8/10 inglés→turco y 4/5 turco→inglés en el idioma solicitado |
| Revisión de 30 chats | 5 respuestas con errores (razonamiento, gramática, conteo de frases, traducción) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 9B, Q4_K_M requiere aproximadamente 6-7 GB y Q8_0 alrededor de 10 GB, aunque estas cifras son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamaño, un modelo de 9B en Q4_K_M es viable en GPUs de consumo con 8 GB o más, pero no hay validación publicada.
- Opciones de despliegue: llama.cpp (librería declarada), servidor llama.cpp con endpoints compatibles; otras opciones como vLLM, Ollama o TGI no están confirmadas.
- Latencia y throughput: no disponibles.
- Ajustes de generación recomendados: decodificación greedy (`temperature: 0`, `--temp 0`), `repeat_penalty: 1.0`, máximo 512 tokens nuevos, terminación en token ID 1. Los headers GGUF fijan `general.sampling.temp=0` y `general.sampling.penalty_repeat=1`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. La siguiente tabla recoge únicamente datos verificables de la información disponible:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tigin-9B-Instruct-GGUF | 9.031.693.312 | no disponible | bilge-community-1.0 | GGUF | Ajuste turco de Bilge-9B-base |
| Bilge-9B-base (BILGEM-AI) | 9B (base) | no disponible | no disponible | safetensors (repo base) | Modelo base sin ajuste conversacional |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- Razonamiento y explicaciones gramaticales débiles según el propio autor; en la revisión de 30 chats, 5 respuestas contuvieron errores (ordenación incorrecta, explicación errónea de un número, afirmación incorrecta sobre identidad de enteros en CPython, eco de una frase en inglés en lugar de traducirla, etiquetado erróneo de sufijo en *Evde*).
- Puede repetir frases o alcanzar el límite de 512 tokens; el autor documenta esta posibilidad.
- Puede inventar hechos y atribuciones de fuentes.
- Riesgo de fuga de identidad: sin la línea de identidad de la plantilla, el modelo se identificó como DeepSeek-V3.0 en turco, Qwen en inglés y atribuyó su desarrollo a OpenAI. La plantilla publicada siempre incluye la línea de identidad, pero la completación en bruto o runtimes que ignoren la plantilla pueden mostrar el comportamiento antiguo.
- Traducción inconsistente: en las pruebas documentadas, una petición inglés→turco devolvió la frase sin traducir y otra turco→inglés produjo una traducción incorrecta ("Anahtarlarını evde unuttun" en lugar de la forma correcta).
- Licencia bilge-community-1.0: es una licencia "other" con nombre propio; deben revisarse los términos en el enlace de licencia antes de uso comercial. No se confirma permiso de uso comercial en la información disponible.
- Restricciones de idioma: solo turco e inglés; no se garantiza calidad en otros idiomas.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin verificación.
- Datos de entrenamiento con origen sintético parcial: los datasets de Marul-SFT-TR y Turkish Chat SFT v4 no revelan la identidad de sus generadores y sus términos de servicio y permisos de salida están sin resolver, según el autor.
- Independencia: TÜBİTAK BİLGEM solo construyó el modelo base y no ha probado ni respaldado este ajuste fino.
- Los ajustes de generación son críticos: con repetition penalty 1.1 el modelo falla en terminar correctamente (0/128 terminan en EOS en la prueba de 128 prompts), por lo que debe usarse 1.0 explícitamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OrkhonAI/Tigin-9B-Instruct-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Plantilla revisada (SHORT-NAME.md): https://huggingface.co/OrkhonAI/Tigin-9B-Instruct-GGUF/blob/main/SHORT-NAME.md
- Chats verbatim (SAMPLES.md): https://huggingface.co/OrkhonAI/Tigin-9B-Instruct-GGUF/blob/main/SAMPLES.md
- Traducciones (TRANSLATIONS.md): https://huggingface.co/OrkhonAI/Tigin-9B-Instruct-GGUF/blob/main/TRANSLATIONS.md
- Comprobaciones de identidad (IDENTITY.md): https://huggingface.co/OrkhonAI/Tigin-9B-Instruct-GGUF/blob/main/IDENTITY.md
- Revisión original v0: https://huggingface.co/OrkhonAI/Tigin-9B-Instruct/tree/e0567b3cb18b54f03d35e35dfa5ca9fbf82638b6
- Descripción de datos de entrenamiento: https://huggingface.co/OrkhonAI/Tonyukuk-1#training-and-provenance
