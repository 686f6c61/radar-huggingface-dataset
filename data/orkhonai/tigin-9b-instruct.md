# OrkhonAI/Tigin-9B-Instruct

## Resumen

Tigin-9B-Instruct es un modelo de lenguaje conversacional de 9.031.693.312 parámetros, desarrollado por OrkhonAI como un ajuste fino de instrucciones de parámetros completos sobre Bilge-9B-base, el modelo base de TÜBİTAK BİLGEM. Está orientado a turco como idioma principal (turco primero), con soporte secundario de inglés, y se distribuye bajo la licencia comunitaria bilge-community-1.0. La arquitectura subyacente es de tipo Qwen3 (según las etiquetas del Hub), un transformer decoder-only denso, sin mezcla de expertos.

El modelo resuelve el problema de disponer de un asistente conversacional nativo en turco con plantilla ChatML y tokens de control propios, entrenado sobre un corpus de conversaciones turcas e inglesas curado y auditado. Su relevancia actual reside en la trazabilidad del entrenamiento: el autor documenta la procedencia de los datos, la eliminación de solapamientos con conjuntos de evaluación y las mediciones de calidad por configuración de decodificación, algo poco habitual en ajustes finos de esta escala.

La model card es inusualmente explícita sobre el comportamiento en producción: recomienda decodificación greedy, penalización de repetición 1.0 y un máximo de 512 tokens nuevos, y documenta con tablas comparativas cómo la penalización 1.1 degrada la calidad de forma medible. El repositorio ocupa 36,1 GB en el Hub y acumula 376 descargas y 4 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, familia Qwen3 (según etiquetas del Hub) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona una afirmacion del modelo de "2048" en una respuesta, pero no es una especificacion oficial) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 documentados en la model card; BF16 en Transformers |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (license: other, con enlace a LICENSE) |
| Formato de pesos | safetensors (Transformers); GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parámetros completos (v1) sobre Bilge-9B-base, un transformer decoder-only denso de aproximadamente 9.000 millones de parámetros. No se documentan innovaciones arquitectónicas propias: la contribución del autor es el ajuste de instrucciones, la plantilla de chat y la auditoría del corpus. La plantilla es ChatML con los tokens de inicio y fin originales, y el token nativo de fin de turno del asistente es el ID 1 (`<|im_end|>`).

El entrenamiento consistió en una época sobre 64.149 conversaciones en turco e inglés, de las cuales se retuvieron 63.495 conversaciones ordinarias, 622 de identidad y 32 de saludo. Se añadieron mensajes de sistema a 9.524 conversaciones ordinarias (15,0 %) preservando las respuestas del asistente. El archivo original contenía 63.807 chats; 40 coincidían con material de evaluación y se excluyeron, y una auditoría de identidad eliminó una fila con el nombre de otro asistente. El corpus incluye 26.000 completaciones generadas localmente por modelos Qwen3.6 y Qwen4 con licencia Apache-2.0, un segmento de 3.841 filas de valores y franqueza generado con un modelo comercial y revisado, además de 19.973 filas de Marul-SFT-TR y 2.000 de Turkish Chat SFT v4. Sobre 271 conversaciones reservadas, la NLL de tokens del asistente fue 1,14693 para v1 y 1,14612 para v0.

## Capacidades

- Generación de texto conversacional multi-turno en turco e inglés, con plantilla ChatML y paso de mensajes de sistema sin transformación.
- Razonamiento aritmético básico verificado en pruebas del autor (por ejemplo, cálculo correcto de un problema de precio por kilo).
- Respuestas de identidad controladas: el modelo identifica correctamente su nombre y desarrollador en las pruebas documentadas (21/21 respuestas de identidad correctas en roles de modelo y desarrollador).
- Manejo de saludos simples con respuestas ordinarias (5/5 en la revisión fija).
- Soporte de tool calling / function calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de pensamiento explícito (etiquetas think): no documentado.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo está entrenado con conversaciones multi-turno en turco y una plantilla ChatML estable, lo que permite integrarlo en flujos de chat con historial y mensajes de sistema para definir el rol del asistente.
- Generación de respuestas controladas por identidad corporativa: las 622 conversaciones de identidad del corpus y las pruebas documentadas (21/21 respuestas correctas de modelo y desarrollador) lo hacen adecuado para despliegues donde el asistente debe declarar su naturaleza y fabricante sin confundirse con otros modelos.
- Procesamiento de texto en inglés y turco en pipelines bilingües: al soportar ambos idiomas, puede emplearse en tareas de traducción asistida o resumen entre turco e inglés, aunque la model card advierte de comentarios en inglés no solicitados tras traducciones al turco en configuraciones con penalización 1.1.
- Despliegue en hardware de consumo mediante GGUF: los pesos Q4_K_M y Q8_0 documentados permiten ejecución en llama.cpp con ventanas de repetición acotadas, útil para prototipos locales y estaciones de trabajo sin GPU de datacenter.
- Evaluación y auditoría de ajustes finos: la documentación de procedencia, las mediciones de NLL y las tablas de calidad por penalización convierten al modelo en un caso de estudio para investigadores que analizan el impacto de la decodificación en la calidad.
- Sustitución de modelos generalistas en entornos con requisitos de licencia comunitaria: la licencia bilge-community-1.0 permite evaluar su integración en productos donde las licencias permisivas estándar no encajan, sujeto a revisión legal de los términos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí documenta evaluaciones internas de calidad de respuesta y estabilidad de fin de turno:

| Configuracion | Muestra | Resultado |
|---|---|---|
| Plantilla P, BF16, Transformers, penalización 1.0 | 128 prompts turcos fijos | 125/128 terminan en EOS antes del límite; 0 respuestas con caracteres CJK |
| Plantilla P, BF16, Transformers, penalización 1.1 | 128 prompts turcos fijos | 15/128 terminan en EOS; 4 respuestas con caracteres CJK |
| Plantilla de identidad D, Transformers, penalización 1.1 | 128 prompts | 13/128 terminan en EOS; 7 respuestas con caracteres CJK |
| llama.cpp Q4_K_M, repeat-last-n 64, penalización 1.1 | 128 prompts, límite 512 tokens | 127/128 terminan en EOS; 0 respuestas CJK |
| llama.cpp Q8_0, repeat-last-n 64, penalización 1.1 | 128 prompts, límite 512 tokens | 126/128 terminan en EOS; 0 respuestas CJK |
| Calidad emparejada, Q4, penalización 1.0 | 30 conversaciones, límite 320 tokens | 23/30 aprobados en contenido; 30/30 EOS; 0/30 CJK |
| Calidad emparejada, Q4, penalización 1.1 | 30 conversaciones, límite 320 tokens | 12/30 aprobados en contenido; 30/30 EOS; 0/30 CJK |
| Revisión fija de chat, ChatML plano | 30 conversaciones | 24/30 |
| Revisión fija de chat, v1 con plantilla de identidad abreviada | 30 conversaciones | 23/30 |

## Requisitos de hardware

- VRAM estimada: en BF16, los 9.031 millones de parámetros requieren aproximadamente 18 GB solo para pesos, más caché KV y activaciones; en Q8_0, alrededor de 9-10 GB; en Q4_K_M, alrededor de 5-6 GB.
- GPU recomendadas: A100 40 GB u H100 para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 ajustado o Q8_0; RTX 3090/4080 (16-24 GB) para Q8_0.
- GPU de consumo: sí cabe en tarjetas de 8 GB o más con cuantización Q4_K_M, y en 12-16 GB con Q8_0.
- Opciones de despliegue: Transformers (recomendado por el autor con `apply_chat_template`), llama.cpp y llama-server (verificado con Q4_K_M y Q8_0), text-generation-inference (etiqueta del Hub) y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada. El autor documenta ejecuciones en CPU (BF16) y en Metal (Q4_K_M) sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Tigin-9B-Instruct | 9,03 B | No disponible | tr, en | bilge-community-1.0 | Ajuste fino de Bilge-9B-base; auditoría de datos documentada |
| Bilge-9B-base (BILGEM-AI) | ~9 B | No disponible | tr, en | bilge-community-1.0 (presumiblemente) | Modelo base del que deriva; sin ajuste de instrucciones |
| Tonyukuk-1 (OrkhonAI) | No disponible | No disponible | tr, en | No disponible | Origen de los datos de instrucción usados en el ajuste |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La penalización de repetición distinta de 1.0 degrada gravemente la calidad: en la prueba emparejada de 30 conversaciones, la tasa de aprobación cae de 23/30 a 12/30 al pasar de 1.0 a 1.1, con errores aritméticos y capacidades inventadas documentados.
- Riesgo de respuestas con caracteres chinos, japoneses o coreanos (CJK) en configuraciones no recomendadas: hasta 7 de 128 respuestas en la plantilla D con penalización 1.1.
- El modelo puede atribuirse capacidades inexistentes en configuraciones degradadas, como una ventana de contexto de 2048 tokens o carga de archivos PDF o Word, según las observaciones citadas en la model card.
- La longitud de contexto no está especificada oficialmente; no debe asumirse un valor concreto en producción.
- Cobertura lingüística limitada a turco e inglés; no se documenta soporte de otros idiomas.
- La licencia bilge-community-1.0 es de tipo "other" y requiere revisión de los términos antes de uso comercial; el enlace a la licencia se incluye en el repositorio.
- El corpus incluye datos generados por modelos de terceros (Qwen3.6, Qwen4, un modelo comercial no identificado, Marul-SFT-TR y Turkish Chat SFT v4) cuyos generadores no siempre se divulgan, lo que limita la trazabilidad completa.
- El origen de los nombres extranjeros observados en la versión v0 no está establecido según el autor.
- No se documentan capacidades de tool calling, agentes ni multimodalidad, por lo que no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrkhonAI/Tigin-9B-Instruct
- Versión v0 (tag): https://huggingface.co/OrkhonAI/Tigin-9B-Instruct/tree/v0
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Datos y procedencia de Tonyukuk-1: https://huggingface.co/OrkhonAI/Tonyukuk-1#training-and-provenance
