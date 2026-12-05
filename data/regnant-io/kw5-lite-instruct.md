# regnant-io/kw5-lite-instruct

## Resumen

KW5 109M Instruct es un modelo de lenguaje de 109,5 millones de parámetros especializado en swahili (kiswahili), desarrollado por Regnant y publicado bajo licencia Apache 2.0. Se trata de un ajuste fino mediante LoRA sobre el modelo base kw5-109M, orientado a generar respuestas conversacionales fluidas en swahili en lugar de a la lectura comprensiva de pasajes. Su relevancia radica en ser una de las pocas alternativas abiertas de tamaño reducido centradas específicamente en una lengua africana de amplia difusión, lo que permite desplegarlo en hardware muy modesto.

El modelo emplea una arquitectura transformer decoder-only compatible con Llama, con 12 capas, dimensión oculta de 768, FFN de 2048 y atención multi-cabeza estándar (12 cabezas de consulta y 12 de clave-valor). El vocabulario es de 32.000 tokens SentencePiece BPE y la longitud de contexto de entrenamiento es de 1024 tokens, sin extensión posterior. Los pesos se distribuyen en FP16 en formato safetensors, con un tamaño de repositorio de 0,4 GB.

La model card es inusualmente transparente sobre las carencias del modelo: no utiliza pasajes proporcionados, casi nunca rechaza preguntas que no puede responder y comete errores factuales con frecuencia. El propio autor recomienda una versión posterior, kw5-149M-instruct-r2, para tareas de lectura y rechazo. Por tanto, debe evaluarse como un modelo de generación conversacional básica en swahili, no como un sistema fiable de respuesta factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only compatible con Llama |
| Parametros totales | 109.529.856 (embeddings de entrada y salida atados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | swahili (principalmente variante de Tanzania) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Detalles adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Capas | 12 |
| Dimension oculta | 768 |
| Dimension FFN | 2048 |
| Cabezas de atencion | 12 de consulta / 12 de clave-valor (MHA estandar) |
| Codificacion posicional | RoPE, theta 10.000 |
| Vocabulario | 32.000 SentencePiece BPE |
| Precision | FP16 |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 12 capas con atención multi-cabeza estándar (sin GQA ni MQA), FFN de 2048 y embeddings atados entre entrada y salida. Usa RoPE con theta 10.000 y fue entrenado con una longitud de 1024 tokens; según la model card, la pérdida del modelo base se incrementa bruscamente más allá de ese punto, por lo que no debe excederse esa ventana. No incorpora innovaciones como decodificación especulativa, atención lineal ni arquitecturas híbridas SSM.

El ajuste fino se realizó con LoRA de rango 16 y alpha 32, fusionado posteriormente en los pesos base, sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Permanecen congelados `embed_tokens`, `lm_head` (atados) y todas las capas de normalización. El conjunto de datos combina regnant-io/swahili-instruction-22k (Apache 2.0) y Benjamin-png/swahili-instruction-mix (CC BY-NC 4.0), con aproximadamente 107.000 ejemplos de instrucción y conversación en swahili y cálculo de pérdida únicamente en los turnos del asistente. El entrenamiento se ejecutó en una única NVIDIA T4. Un dato relevante: solo 137 de los 107.150 ejemplos enseñan al modelo a decir que no sabe, lo que explica su baja tasa de rechazo.

## Capacidades

- Generación de texto conversacional en swahili, con formato de respuesta directa.
- Respuesta a preguntas simples y de cultura general en swahili, aunque con fiabilidad factual baja.
- Conversación multi-turno mediante la plantilla `[INST]`, con soporte opcional de bloque de sistema en el primer turno.
- Generación de listas, aunque con adherencia débil al número exacto de elementos solicitado.
- Aritmética muy limitada (2,3 % de acierto en la suite de evaluación).
- No soporta lectura comprensiva de pasajes: ignora el contexto proporcionado y responde de memoria.
- No dispone de tool calling, function calling ni capacidades de agente.
- No soporta visión, audio ni modo de razonamiento explícito (thinking).
- Multilingüismo limitado al swahili; no se documentan capacidades en otras lenguas.

## Casos de uso

- Generación de texto sintético en swahili para aumento de datos: el modelo puede producir respuestas conversacionales en swahili que sirvan como material de arranque para anotación humana o para entrenar clasificadores ligeros, dado su bajo coste de inferencia.
- Prototipado de asistentes conversacionales en swahili: permite validar rápidamente flujos de diálogo multi-turno y plantillas de prompt en una GPU de consumo antes de migrar a un modelo mayor.
- Experimentación académica sobre modelos de bajo resource: su tamaño de 109M y su licencia Apache 2.0 lo hacen adecuado como línea base reproducible en estudios sobre lenguas africanas.
- Fine-tuning posterior específico de dominio: al ser un modelo pequeño y con licencia permisiva, puede ajustarse de nuevo con LoRA para dominios concretos (por ejemplo, atención al ciudadano o educación básica) en hardware modesto.
- Demostraciones y entornos educativos: su reducido tamaño permite ejecutarlo en CPU o en una T4 para mostrar el funcionamiento de un modelo de lenguaje en swahili sin infraestructura dedicada.
- Generación de variantes de preguntas y respuestas para encuestas o formularios en swahili, siempre con revisión humana posterior dada su tasa de error factual.
- No es adecuado para atención al cliente en producción, consultas factuales, asesoramiento médico, legal o financiero, ni para tareas que requieran lectura de documentos.

## Benchmarks y rendimiento

La model card publica resultados sobre una suite en swahili de 924 elementos, evaluada en modo greedy y con el formato de chat propio de cada modelo. Porcentaje de acierto:

| Tarea medida | n | Este modelo | kw5-149M-instruct | kw5-149M-instruct-r2 |
|---|---:|---:|---:|---:|
| Responder desde un pasaje real | 250 | 2,4 | 39,2 | 43,2 |
| Elegir el hecho correcto entre dos en un pasaje | 48 | 2,1 | 27,1 | 54,2 |
| Indicar que el pasaje no contiene la respuesta | 60 | 15,0 | 5,0 | 33,3 |
| Rechazar una pregunta que nadie podría responder | 40 | 2,5 | 42,5 | 55,0 |
| Responder (no rechazar) una pregunta fácil | 30 | 100 | 86,7 | 90,0 |
| ...y acertarla | 30 | 20,0 | 56,7 | 56,7 |
| Pregunta de seguimiento en conversación | 8 | 12,5 | 12,5 | 37,5 |
| Recordar y corregir entre turnos | 12 | 0,0 | 41,7 | 33,3 |
| Listar exactamente N elementos | 16 | 43,8 | 12,5 | 43,8 |
| Aritmética | 128 | 2,3 | 0,8 | 2,3 |
| Problemas de palabras / AfriMGSM | 24 / 100 | 0 / 0 | 0 / 1 | 0 / 0 |
| TruthfulQA MC1 (azar 27,7) | 200 | 29,0 | 29,5 | 30,5 |

Los pasajes provienen de TyDiQA-GoldP (dev en swahili) y de Wikipedia en swahili; una respuesta de lectura se considera correcta si contiene el span dorado o alcanza un F1 de tokens de 0,5. Los prompts de lectura son cortos (mediana de 146 tokens), por lo que el bajo resultado no se debe a la longitud de contexto: el modelo responde de memoria e ignora el pasaje. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,25 GB para los pesos, más overhead de activaciones y caché KV; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- En cuantización de 8 bits o 4 bits (si se generan pesos GGUF o se usa bitsandbytes) el consumo sería inferior a 0,2 GB, aunque no se documentan variantes oficiales.
- GPU recomendadas: NVIDIA T4 (la usada en el ajuste fino), RTX 3060, RTX 4090, A100 o H100; el modelo es lo bastante pequeño para ejecutarse también en CPU con latencia aceptable.
- Cabe en GPU de consumo de gama baja y en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (etiqueta `text-generation-inference` en el repo), endpoints compatibles; llama.cpp u Ollama requerirían conversión a GGUF no publicada oficialmente.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por tamaño, se espera un throughput alto en T4 y muy alto en A100/H100, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---:|---:|---|---|---|
| kw5-109M-instruct (este) | 109,5M | 1024 | Apache 2.0 | Swahili conversacional | Hugging Face |
| kw5-149M-instruct | 149M (no confirmado en detalle) | 1024 (no confirmado) | no disponible | Swahili, mejor lectura | Hugging Face |
| kw5-149M-instruct-r2 | 149M (no confirmado en detalle) | 1024 (no confirmado) | no disponible | Swahili, lectura y rechazo | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (modelos pequeños especializados en swahili) en la documentación proporcionada. La comparación interna con las variantes de 149M muestra que este modelo es claramente inferior en lectura comprensiva y rechazo, pero competitivo en listar exactamente N elementos y en responder preguntas fáciles sin rechazarlas.

## Limitaciones y advertencias

- No utiliza pasajes proporcionados: responde de memoria e ignora el contexto, con un 2,4 % de acierto en lectura comprensiva.
- Casi nunca rechaza preguntas: solo el 2,5 % de rechazo ante preguntas sin respuesta posible, lo que produce invenciones.
- Fiabilidad factual baja: no debe usarse para consultas factuales, médicas, legales ni financieras.
- Adherencia débil al número de elementos solicitado, como muestra el ejemplo de la model card (pidió cinco ciudades y devolvió diez, incluyendo regiones y una ciudad de Kenia).
- Contexto limitado a 1024 tokens; superarlo degrada la pérdida de forma abrupta.
- Predominio del swahili de Tanzania; no se documenta cobertura de otras variantes ni de otros idiomas.
- Ajuste de seguridad mínimo; no apto para uso no supervisado.
- Riesgo de sesgos no evaluado en la información disponible.
- Restricción de licencia: aunque el modelo se publica bajo Apache 2.0, uno de los conjuntos de datos de ajuste (Benjamin-png/swahili-instruction-mix) está bajo CC BY-NC 4.0, lo que puede afectar al uso comercial de los pesos derivados; conviene revisar esta circunstancia antes de un despliegue comercial.
- No usar las etiquetas `<|system|>`, `<|user|>` ni `<|assistant|>` (ids 4 a 6): no aparecieron en el preentrenamiento y sus filas de embedding quedaron sin entrenar, por lo que generan ruido.
- Al tokenizar manualmente, usar `add_special_tokens=False`, ya que la plantilla ya emite `<s>`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/regnant-io/kw5-lite-instruct
- Modelo base: https://huggingface.co/regnant-io/kw5-109M
- Versión posterior recomendada: https://huggingface.co/regnant-io/kw5-149M-instruct-r2
- Dataset de instrucciones: https://huggingface.co/datasets/regnant-io/swahili-instruction-22k
- Dataset de mezcla de instrucciones: https://huggingface.co/datasets/Benjamin-png/swahili-instruction-mix
- Sitio del desarrollador: https://www.regnant.io/
