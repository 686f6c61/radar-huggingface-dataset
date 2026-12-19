# NiCr42/elephant-1-decision-GGUF

## Resumen

`NiCr42/elephant-1-decision-GGUF` es una conversión no oficial a formato GGUF de `baselabs/elephant-1`, un modelo de decisión de 9B parámetros desarrollado por Base Labs (Baseten) y afinado a partir de Qwen3.5-9B. El modelo original está diseñado para responder preguntas de clasificación y decisión sobre un estado textual (por ejemplo, una frase de usuario) mediante una API específica (`/v1/systemone`), con un modo de funcionamiento denominado "system-one": una única pasada de inferencia no causal que devuelve probabilidades calibradas sobre opciones predefinidas.

La relevancia de esta conversión radica en que permite ejecutar el modelo en llama.cpp con cuantizaciones de 4 a 8 bits, incluyendo soporte para la torre de visión (proyecto multimodal `mmproj`), lo que facilita su despliegue en hardware de consumo y en entornos sin GPU dedicada. El repositorio añade metadatos específicos (`qwen35.decision.type = openjev`, atención no causal, plantilla `systemone`) y corrige la plantilla de prompt para cerrar correctamente el bloque de razonamiento (etiquetas think), lo que según el autor mejora la precisión en la selección de opciones.

El modelo tiene 8.953.803.264 parámetros y una ventana de contexto operativa de 16.384 tokens según el ejemplo de uso proporcionado. Está orientado a inglés (aunque el autor reporta pruebas también en francés) y se distribuye bajo licencia MIT y Apache 2.0 combinada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B, con atención no causal (bidireccional por bloques en el modelo original; bidireccional completa en llama.cpp) y modo de decisión "system-one" |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (según ejemplo de uso con `--ctx-size 16384`); el prompt debe caber en un único `--ubatch-size` |
| Tipos de cuantizacion | BF16 (17,92 GB), Q8_0 (9,53 GB), Q6_K (7,36 GB), Q4_K_M (5,68 GB), Q4_K_S (5,36 GB), IQ4_XS (5,29 GB); torre de visión en Q8_0 (0,62 GB) |
| Idiomas soportados | Inglés (etiqueta `en`); el autor reporta pruebas adicionales en francés |
| Licencia | MIT y Apache 2.0 (`mit-and-apache-2.0`, etiqueta `other`) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base `baselabs/elephant-1` es un fine-tuning de Qwen3.5-9B (Copyright 2026 Alibaba Cloud, Apache 2.0) realizado por Base Labs (Baseten). La arquitectura es un transformer de 9B parámetros con una modificación clave: el modelo original emplea una máscara de atención *block-bidirectional*, en la que el estado (la frase o contexto de entrada) nunca atiende a la pregunta. Esta configuración permite calcular una representación del estado una sola vez y evaluar múltiples preguntas contra ella, lo que da nombre al modo "system-one" (una pasada, sin generación autoregresiva).

La conversión a GGUF se realizó con `llama.cpp v1.0.0` mediante `convert_hf_to_gguf.py --no-nextn --outtype bf16` (el checkpoint no contiene tensores MTP aunque su configuración anuncia una capa) y se cuantizó con `llama-quantize` sin matriz de importancia. Posteriormente se añadieron metadatos de decisión: `qwen35.decision.type = openjev`, `qwen35.attention.causal = false`, temperaturas de 1.0 y una plantilla de prompt `systemone`. La plantilla procede de `waseigo/elephant-1-decision-GGUF` y cierra explícitamente el bloque de razonamiento (etiquetas think) que el motor de referencia renderiza con `enable_thinking=False`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Clasificación de texto y toma de decisiones: responde preguntas de tipo sí/no, selección entre múltiples opciones (hasta 26 etiquetas A-Z con calidad verificada) y clasificación de N vías sobre un estado textual.
- Modo "system-one": evaluación no causal en una sola pasada, con probabilidades calibradas por opción.
- Soporte multimodal: incluye torre de visión (`mmproj-elephant-1-Q8_0.gguf`) para preguntas sobre páginas o imágenes.
- Integración con llama.cpp mediante el endpoint `POST /v1/systemone`.
- Soporte de múltiples preguntas por petición contra un mismo estado.
- Capacidad conversacional (etiqueta `conversational` en el Hub).
- Idiomas: inglés principal; pruebas reportadas en francés.
- No se documenta soporte de tool calling, agentes multi-paso ni modo de razonamiento extendido más allá de la plantilla de decisión.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo evalúa un mensaje de usuario contra preguntas como "¿pide un reembolso?" o "¿es una queja?", devolviendo probabilidades calibradas que permiten decidir la cola o el agente adecuado en una sola pasada.
- Moderación de contenido: clasificación de textos contra categorías predefinidas (hasta 26 opciones verificadas) con umbrales de probabilidad ajustables, adecuado para filtrar en tiempo real gracias a la inferencia no causal.
- Extracción de intención en asistentes conversacionales: dado un turno del usuario, determinar la intención entre un conjunto cerrado de acciones antes de invocar el flujo correspondiente.
- Verificación de documentos con visión: usando la torre `mmproj`, responder preguntas sí/no sobre páginas escaneadas (por ejemplo, "¿aparece una firma en esta página?"), con AUC reportado de 0,949 y 0,818 en dos tareas del autor.
- Clasificación de N vías en pipelines de datos: etiquetado automático de registros (hasta 52 opciones, aunque la calidad solo está verificada hasta 26) para enriquecer datasets o dirigir flujos ETL.
- Despliegue en CPU o hardware de consumo: con la cuantización Q4_K_M (5,68 GB) el modelo cabe en equipos sin GPU dedicada, útil para entornos edge o pruebas locales con llama.cpp.
- Evaluación de políticas y reglas de negocio: formular preguntas condicionales sobre un estado (por ejemplo, "¿el cliente cumple los requisitos de devolución?") y usar las probabilidades como señal para sistemas de decisión automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor proporciona métricas propias de fidelidad de cuantización y de la corrección de plantilla:

| Metrica | Resultado |
|---|---|
| Diferencia media de probabilidad Q8_0 vs BF16 (120 preguntas, FR/EN) | 0,008 (CPU) / 0,007 (GPU) / 0,008 (GPU Vulkan) |
| Diferencia máxima Q8_0 | 0,051 / 0,040 / 0,051 |
| Respuestas idénticas Q8_0 (de 120) | 119 / 119 / 119 |
| Diferencia media Q6_K | 0,020 / 0,014 / 0,014 |
| Respuestas idénticas Q6_K | 118 / 119 / 119 |
| Diferencia media Q4_K_M | 0,043 / 0,041 / 0,041 |
| Respuestas idénticas Q4_K_M | 115 / – / 115 |
| Diferencia media Q4_K_S | 0,045 / 0,042 / 0,041 |
| Respuestas idénticas Q4_K_S | 114 / – / 112 |
| Diferencia media IQ4_XS | 0,044 / 0,039 / 0,039 |
| Respuestas idénticas IQ4_XS | 115 / – / 117 |
| Corrección de plantilla (1.208 preguntas privadas): elección correcta a ≥0,85 | de 65/144 a 100/144 (errores de 0 a 2) |
| Corrección de plantilla: clasificación de 18 vías | de 78/98 a 83/98 |
| AUC sí/no en páginas (dos tareas) | 0,949 sin cambio; 0,818 y 0,814 |

Los ficheros no se compararon con el motor de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,5 GB con Q8_0 (el valor por defecto recomendado), 7,4 GB con Q6_K, 5,7 GB con Q4_K_M, 5,4 GB con Q4_K_S y 5,3 GB con IQ4_XS; añadir 0,62 GB si se usa la torre de visión Q8_0. BF16 requiere unos 17,9 GB.
- GPU recomendadas: no se especifican en la documentación; por tamaño de pesos, caben en GPUs consumer de 8-12 GB con cuantizaciones de 4 bits y en GPUs de 16-24 GB con Q8_0.
- Cabe en GPU consumer: sí, con cuantizaciones Q4 y Q6 en tarjetas de 8 GB o más; Q8_0 requiere al menos 12 GB.
- Opciones de despliegue: `llama-server` de llama.cpp (probado con v1.0.0, build 12359) con `--mmproj` para visión; el repositorio no menciona soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que IQ4_XS es más lento en CPU y que el prompt debe caber en un único `--ubatch-size` (ejemplo con 8192).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NiCr42/elephant-1-decision-GGUF | 8,95B | 16.384 | Decisión no causal (system-one), multimodal | MIT + Apache 2.0 | GGUF en Hugging Face |
| mradermacher/elephant-1-GGUF | 8,95B | no disponible | Conversión GGUF estándar del mismo base | no disponible | GGUF en Hugging Face |
| waseigo/elephant-1-decision-GGUF | 8,95B | no disponible | Conversión con metadatos de decisión (origen de la plantilla) | no disponible | GGUF en Hugging Face |
| baselabs/elephant-1 | 8,95B | no disponible | Modelo original de decisión | MIT + Apache 2.0 | Safetensors en Hugging Face |

No se dispone de datos comparativos de rendimiento frente a modelos de clasificación dedicados (por ejemplo, encoders tipo DeBERTa) ni frente a LLMs generalistas del mismo tamaño.

## Limitaciones y advertencias

- Máscara de atención: el modelo original usa una máscara *block-bidirectional* (el estado no atiende a la pregunta), mientras que llama.cpp ejecuta todo el prompt como un único bloque bidireccional; las probabilidades difieren ligeramente del motor de referencia.
- Orden de las preguntas: con varias preguntas por petición, llama.cpp v1.0.0 evalúa el estado por separado solo para la primera pregunta de cada grupo de `--parallel` (4 por defecto); la misma pregunta puede obtener hasta 0,05 de diferencia en primera posición. Usar `--parallel 1` elimina la dependencia del orden.
- Número de opciones: hasta 26 opciones las etiquetas coinciden con el motor de referencia (A-Z); entre 27 y 52 llama.cpp usa a-z en lugar de AA, AB…, con calidad no verificada; por encima de 52 devuelve HTTP 400 (la referencia acepta 256).
- Cuantización: con ficheros de 4 bits algunas respuestas cambian, no solo cuando dos opciones están próximas (115/120 respuestas idénticas con Q4_K_M).
- El prompt debe caber en un único `--ubatch-size` debido a la atención no causal.
- Conversión no oficial: no está afiliada a Baseten, Alibaba Cloud ni Qwen.
- Idiomas: soporte principal en inglés; el resto de idiomas no está garantizado.
- Riesgo de alucinación: no evaluado en la documentación; al ser un modelo de decisión con opciones cerradas, el riesgo se manifiesta como asignación errónea de probabilidad más que como texto inventado.
- Licencia: MIT y Apache 2.0 combinadas; el uso comercial está permitido siempre que se respeten las condiciones de ambas licencias (ver LICENSE y NOTICE del repositorio).
- Sesgos conocidos: no documentados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/NiCr42/elephant-1-decision-GGUF
- Modelo base: https://huggingface.co/baselabs/elephant-1
- Conversión GGUF alternativa: https://huggingface.co/mradermacher/elephant-1-GGUF
- Conversión con metadatos de decisión (origen de la plantilla): https://huggingface.co/waseigo/elephant-1-decision-GGUF
- Licencia del repositorio: https://huggingface.co/NiCr42/elephant-1-decision-GGUF/blob/main/LICENSE
- Aviso legal del repositorio: https://huggingface.co/NiCr42/elephant-1-decision-GGUF/blob/main/NOTICE
