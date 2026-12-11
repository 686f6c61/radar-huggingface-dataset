# OrkhonAI/Tigin-9B-Instruct

## Resumen

Tigin-9B-Instruct es un ajuste fino de instrucciones (SFT) del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM, y publicado por OrkhonAI. Se trata de un modelo de lenguaje de 9.031.693.312 parámetros (9B) orientado a conversación, con enfoque principal en turco y soporte secundario de inglés. Su arquitectura deriva de la familia Qwen3, según las etiquetas del repositorio, y se distribuye en formato safetensors bajo licencia comunitaria bilge-community-1.0.

El modelo se ha entrenado mediante un epoch de SFT de parámetros completos sobre 63.496 conversaciones de entrenamiento (de un total de 63.807, con 40 eliminadas por solapamiento con evaluación y 271 reservadas para validación). La plantilla de chat es ChatML con los tokens nativos del modelo base, terminando el turno del asistente en el token de fin de turno (ID 1). El repositorio incluye documentación de procedencia de datos, comprobaciones de identidad y muestras verbatim de conversaciones.

Su relevancia radica en ser un ejemplo de ajuste comunitario sobre un modelo base institucional turco, con un esfuerzo explícito de trazabilidad sobre los datos sintéticos utilizados y con una evaluación honesta de limitaciones (errores gramaticales, confusión de identidad sin la línea de identidad en la plantilla, y repeticiones). No obstante, el modelo presenta debilidades notables en razonamiento, gramática y coherencia de identidad que condicionan su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (según tags del repo); no se detalla configuración interna |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE según los datos) |
| Longitud de contexto | no disponible (la evaluación usa un tope de generación de 512 tokens, no la ventana de contexto) |
| Tipos de cuantizacion | no disponible (el repo distribuye safetensors; se menciona compatibilidad con llama.cpp en las comprobaciones) |
| Idiomas soportados | tr (turco), en (inglés) |
| Licencia | bilge-community-1.0 (license_name: bilge-community-1.0) |
| Formato de pesos | safetensors (repo de 18,1 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parámetros completos de Bilge-9B-base, un modelo de 9B parámetros desarrollado por TÜBİTAK BİLGEM. Las etiquetas del repositorio lo asocian a la familia Qwen3, lo que sugiere una arquitectura transformer decoder-only con los componentes habituales de atención y FFN de dicha familia, aunque la model card no detalla la configuración interna (número de capas, dimensión oculta, cabezas de atención ni mecanismos específicos como atención lineal o decodificación especulativa).

El entrenamiento consistió en un epoch de SFT de parámetros completos sobre 63.496 conversaciones (turco e inglés), tras eliminar 40 filas por solapamiento con material de evaluación. El archivo de entrenamiento incluye 26.000 completions generadas localmente con modelos Apache-2.0 Qwen3.6 y Qwen4, además de una porción separada de 3.841 filas sobre valores y candor generada con un modelo comercial y revisada, deduplicada y filtrada contra conjuntos de evaluación. Otras fuentes incluyen Marul-SFT-TR de Ahmet Karakuş (19.973 filas), Turkish Chat SFT v4 de Serhat Kağan Şahin (2.000 filas), Aya, Dolly, OASST2, QA derivado de Wikipedia y datasets de instrucciones y código de NVIDIA. La plantilla ChatML usa los tokens nativos de inicio y fin de turno, con `<|im_end|>` (ID 1) como terminador del asistente. No se menciona RLHF ni DPO; el ajuste es exclusivamente supervisado.

## Capacidades

- Generación de texto conversacional multi-turno en turco e inglés, con plantilla ChatML.
- Finalización de turno fiable bajo decodificación greedy: 126 de 128 generaciones terminaron con el token nativo de fin de turno antes del límite de 512 tokens.
- Ausencia de contaminación por caracteres CJK: 0 de 128 salidas contenían caracteres chinos, japoneses o coreanos.
- Traducción inglés-turco y turco-inglés con rendimiento parcial: 8 de 10 solicitudes inglés-turco y 4 de 5 turco-inglés produjeron traducciones en el idioma solicitado con la redacción revisada.
- Respuestas de rechazo ante solicitudes problemáticas: la muestra de release incluye tres prompts de rechazo sobre privacidad personal, credencial falsa y confirmación de pago falsa.
- Identidad controlada mediante línea de identidad en la plantilla: 18 de 21 respuestas de identidad fueron correctas con la línea publicada.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (thinking). El razonamiento y las explicaciones gramaticales se describen como débiles.

## Casos de uso

- Asistente conversacional en turco para dominio público: el modelo puede mantener diálogos multi-turno en turco con plantilla ChatML y terminación fiable de turno, adecuado para prototipos de atención ciudadana o FAQ institucional, siempre con revisión humana por sus debilidades gramaticales.
- Traducción asistida inglés-turco en borradores: útil para pre-traducir textos y revisión posterior, dado que acierta en 8 de 10 solicitudes con la redacción revisada, pero no es apto para traducción automática sin supervisión.
- Generación de respuestas de rechazo y moderación básica: los tres prompts de rechazo documentados sugieren uso como capa de respuesta ante solicitudes sensibles, combinado con un clasificador externo.
- Experimentación académica sobre ajuste comunitario de modelos institucionales: el repositorio documenta procedencia de datos, comprobaciones de identidad y muestras verbatim, lo que lo hace útil como caso de estudio de trazabilidad en SFT.
- Chatbot de demostración en Spaces: existe un Space de demostración en turco, adecuado para evaluación cualitativa por parte de investigadores antes de integrar el modelo en pipelines propios.
- Evaluación comparativa de modelos turcos de 9B: sirve como referencia para medir el efecto del SFT comunitario frente al modelo base Bilge-9B-base en tareas de conversación, identidad y gramática.
- Integración en llama.cpp para prototipos locales: la model card menciona que el collator de entrenamiento, Transformers y llama.cpp coincidieron en todos los IDs de la plantilla, lo que facilita despliegues locales de prueba con cuantización (aunque no se publican pesos GGUF en el repo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta comprobaciones cualitativas y de fiabilidad:

| Comprobacion | Resultado |
|---|---|
| Terminacion EOS antes de 512 tokens (128 prompts turcos, greedy) | 126 / 128 |
| Salidas con caracteres CJK | 0 / 128 |
| Respuestas de identidad correctas con linea de identidad | 18 / 21 |
| Traduccion correcta al idioma solicitado (EN→TR, redaccion revisada) | 8 / 10 |
| Traduccion correcta al idioma solicitado (TR→EN, redaccion revisada) | 4 / 5 |
| Revision de 30 chats | 5 respuestas con errores |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (safetensors, ~18,1 GB de pesos): aproximadamente 20-24 GB para cargar el modelo en bf16/fp16, más overhead de activaciones y KV cache.
- GPU recomendadas para precisión completa: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede alojar el modelo en bf16 con margen ajustado.
- En consumer GPU de 16 GB (RTX 4080, 4070 Ti Super) sería necesario cuantizar a 8 bits o 4 bits; no se publican pesos GGUF en el repositorio, por lo que habría que generarlos.
- Opciones de despliegue: Transformers (con `apply_chat_template` y `add_special_tokens=False` si se renderiza a string), llama.cpp (verificado en las comprobaciones de IDs de plantilla) y text-generation-inference (etiqueta `text-generation-inference` en el repo). No se menciona vLLM ni Ollama explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Tigin-9B-Instruct | 9,03B | no disponible | tr, en | bilge-community-1.0 | SFT comunitario sobre Bilge-9B-base; razonamiento y gramática débiles según el autor |
| Bilge-9B-base (BILGEM-AI) | 9B | no disponible | tr, en | bilge-community-1.0 | Modelo base institucional de TÜBİTAK BİLGEM; sin ajuste de instrucciones |
| Qwen3 (familia, referencia de arquitectura) | variable (incluye 8B/14B) | no disponible en esta ficha | multilingüe amplio | Apache-2.0 en muchas variantes | Familia de la que deriva la arquitectura según tags; no es comparable directamente por licencia y datos |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Razonamiento y explicaciones gramaticales débiles: el autor lo declara explícitamente; en la revisión de 30 chats, 5 respuestas contuvieron errores (ordenación incorrecta de personas, explicación numérica errónea, afirmación falsa sobre identidad de enteros en CPython, eco de una frase en inglés en lugar de traducirla, y etiquetado erróneo de un sufijo como conjunción).
- Confusión de identidad sin la línea de identidad de la plantilla: el modelo puede decir que es DeepSeek-V3.0 en turco, Qwen en inglés o que lo desarrolló OpenAI. La plantilla publicada siempre inyecta la línea de identidad, incluso con system message del llamador; un runtime que ignore la plantilla puede mostrar el comportamiento antiguo.
- Atribución incorrecta: el modelo afirma ser de TÜBİTAK BİLGEM, pero TÜBİTAK no ha probado ni respaldado este fine-tune; solo construyó el modelo base.
- Riesgo de repetición y de alcanzar el límite de tokens: el autor advierte que las respuestas pueden repetir frases o llegar al tope.
- Alucinación de hechos y atribuciones de fuentes: documentado por el autor.
- Idiomas limitados a turco e inglés; no se documenta soporte de otros idiomas.
- Datos sintéticos con términos de servicio no resueltos: los generadores de Marul-SFT-TR y Turkish Chat SFT v4 no se identifican y sus permisos de salida quedan sin resolver, lo que añade incertidumbre legal sobre la procedencia.
- Licencia bilge-community-1.0: es una licencia "other" con términos propios (LICENSE, NOTICE, TRADEMARK.md); es imprescindible revisar las condiciones de uso comercial y de marca antes de desplegar en producción.
- Ventana de contexto no documentada: no debe asumirse un contexto largo; la evaluación se limita a 512 tokens de generación.

## Enlaces

- Hugging Face: https://huggingface.co/OrkhonAI/Tigin-9B-Instruct
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Términos de uso: https://bilge.gov.tr/terms-of-use/
- Demo en turco (Space): https://huggingface.co/spaces/uzay-eth/Tigin-9B-Instruct
- Descripción de datos de entrenamiento (referencia al modelo predecesor Tonyukuk-1): https://huggingface.co/OrkhonAI/Tonyukuk-1#training-and-provenance
- Muestras de chats (SAMPLES.md): https://huggingface.co/OrkhonAI/Tigin-9B-Instruct/blob/main/SAMPLES.md
- Comprobaciones de identidad (IDENTITY.md): https://huggingface.co/OrkhonAI/Tigin-9B-Instruct/blob/main/IDENTITY.md
- Ejemplos de traducción (TRANSLATIONS.md): https://huggingface.co/OrkhonAI/Tigin-9B-Instruct/blob/main/TRANSLATIONS.md
