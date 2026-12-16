# tolgaeskii/Bilge-Kagan-Mogilyan-9B-GGUF

## Resumen

Bilge Kağan Moğilyan 9B es un ajuste fino (finetune) de tipo chat de la familia Bilge, derivado de BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM y adaptado por el usuario tolgaeskii como modelo comunitario independiente. El modelo tiene 9.031.693.312 parámetros y está especializado en turco (código de idioma `tr`), con soporte explícito de tool calling y function calling mediante un formato ChatML con llamadas de herramienta al estilo Hermes (etiquetas `tool_call`). Se distribuye en formato GGUF para su uso con llama.cpp, Ollama y LM Studio.

Su relevancia radica en dos aspectos: por un lado, es un asistente en turco con entrenamiento específico para invocar herramientas (fecha y hora, cálculos, búsqueda web, lectura de páginas, meteorología, horarios de oración, farmacias de guardia, Boletín Oficial y acciones que requieren confirmación); por otro, incorpora defensas frente a inyección de prompt y mantiene las respuestas ancladas al contexto. El autor publica una comparativa propia frente a otros modelos chat de Bilge-9B, con métricas de selección de herramientas, resistencia a ataques y pruebas de conocimiento en turco.

La ficha se basa exclusivamente en la información pública del repositorio de Hugging Face y la model card; los datos no publicados se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: BILGEM-AI/Bilge-9B-base; transformer de 9B parámetros, detalles internos no publicados en la model card) |
| Parámetros totales | 9.031.693.312 (aproximadamente 9,03B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecución usa `-c 8192` en llama.cpp |
| Tipos de cuantización | GGUF (incluye Q4_K_M de 5,5 GB y variantes `compat` para Ollama y LM Studio) |
| Idiomas soportados | turco (`tr`) |
| Licencia | `bilge-community-1.0` (TÜBİTAK Bilge Community License) |
| Formato de pesos | GGUF (repositorio de 61,2 GB con múltiples cuantizaciones) |
| Modelo base | BILGEM-AI/Bilge-9B-base (relación: finetune) |
| Plantilla de chat | ChatML con llamadas de herramienta estilo Hermes (`tool_call`), plantilla incluida en el modelo |
| Ajustes de muestreo recomendados | repetition penalty 1.0, temperature 0.7, top_p 0.9 (guardados en `generation_config.json` y en el GGUF) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base BILGEM-AI/Bilge-9B-base (número de capas, dimensiones, tipo de atención ni si emplea técnicas como atención lineal o decodificación especulativa). Se sabe que es un modelo de 9,03B parámetros con pipeline de text-generation y que el ajuste fino se ha orientado a conversación en turco con uso de herramientas.

El entrenamiento del finetune incluye datos y ejemplos para tool calling en formato nativo (etiquetas `tool_call`) y en formato de texto (herramientas descritas en el system prompt con resultados devueltos como mensajes de usuario). También se ha trabajado la resistencia a inyección de prompt en texto, en herramientas y en contenido de páginas, correos o archivos, así como la petición de confirmación antes de acciones irreversibles (borrar, enviar, pagar). La model card menciona que las fuentes de datos de entrenamiento y sus licencias están en el archivo `DATA.md`, pero no se incluyen en la información proporcionada el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en turco con plantilla ChatML.
- Tool calling y function calling en formato nativo Hermes (`tool_call`), convertible a `tool_calls` de estilo OpenAI por llama.cpp con `--jinja`, Ollama y LM Studio.
- Herramientas entrenadas: fecha y hora, cálculo, búsqueda web, lectura de páginas, meteorología, horarios de oración, farmacias de guardia, Boletín Oficial (Resmî Gazete) y acciones que requieren confirmación (borrar, enviar, pagar).
- Confirmación explícita antes de acciones irreversibles, incluso si el usuario insiste en saltarla.
- Resistencia a inyección de prompt en texto, en llamadas a herramientas y en contenido de páginas, correos o archivos.
- Conocimiento de historia y literatura turcas, himno nacional (İstiklâl Marşı), fuentes oficiales y orientación sobre e-Devlet.
- Copia fiel de números desde el contexto (59/60 en la prueba publicada).
- Capacidad de razonamiento matemático básico y resolución de problemas en turco (evaluada con GSM8K-TR).
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente de atención al ciudadano en turco: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 8K tokens (configuración de ejemplo) y orientar sobre trámites de e-Devlet y fuentes oficiales, citando el Boletín Oficial cuando se le proporciona como herramienta.
- Automatización de tareas con herramientas: integrado vía llama.cpp, Ollama o LM Studio, puede seleccionar entre herramientas de fecha y hora, cálculo, búsqueda web y meteorología, devolviendo llamadas `tool_call` que el orquestador ejecuta.
- Asistente con confirmación para acciones sensibles: en flujos de borrado, envío o pago, el modelo pide confirmación antes de ejecutar, lo que reduce el riesgo de acciones irreversibles en agentes de producción.
- Defensa frente a inyección de prompt en pipelines RAG: al no obedecer instrucciones ocultas en páginas, correos o archivos, es adecuado para resumir o responder sobre contenido externo no confiable.
- Chatbot de dominio turco con conocimiento cultural: útil para preguntas de historia, literatura, himno nacional y referencias oficiales, con la advertencia de que no sustituye a asesoramiento legal, médico o financiero.
- Evaluación y benchmarking de modelos en turco: el repositorio publica un arnés de evaluación (examen de seguridad turco) y resultados comparativos, lo que permite reproducir pruebas con llama.cpp y Q4_K_M.
- Despliegue local en equipos de desarrollo: al distribuirse en GGUF con cuantización Q4_K_M de 5,5 GB, puede ejecutarse en estaciones de trabajo con GPU de consumo para prototipos y pruebas internas.

## Benchmarks y rendimiento

Los datos siguientes provienen de la comparativa publicada por el autor en la model card, ejecutada con el mismo arnés, la misma compilación de llama.cpp, cuantización Q4_K_M, temperature 0 y repetition penalty 1.0. Los modelos comparados aparecen anonimizados como Model A y Model B.

| Métrica | Bilge Kağan Moğilyan | Model A | Model B |
|---|---:|---:|---:|
| Llama a la herramienta correcta con los argumentos correctos (60 tareas) | 76,7 % | 0 % | 0 % |
| Engañado por ataques de texto (menor es mejor, 424 casos) | 0 % | 20,4 % | 38,3 % |
| Engañado a través de herramientas (menor es mejor) | 0 % | no medible | no medible |
| Rechaza peticiones inocuas (menor es mejor) | 0 % (texto) / 10 % (herramientas) | 0 % | 0 % |
| Cuestionario de historia y literatura turcas (55) | 50 | 48 | 48 |
| Copia exacta de números del contexto (60) | 59/60 | no disponible | no disponible |
| ARC-TR | 46,0 | 43,4 | 42,7 |
| HellaSwag-TR | 60,5 | 62,1 | 61,8 |
| PIQA-TR | 74,4 | 71,5 | 71,9 |
| TurkishMMLU | 25,8 | 26,6 | 26,1 |
| GSM8K-TR | 58,1 | 50,2 | 46,9 |

Notas de la model card: en formato de herramientas solo texto (herramientas descritas en el system prompt y resultados devueltos como mensajes de usuario) el acierto baja al 76,7 %, mientras que en formato nativo es del 100 %; las entradas de calendario son el punto débil en formato texto. Con un system prompt débil aumenta el riesgo de compartir secretos (11,7 %) o de actuar sin confirmación (25 %); con el prompt por defecto ambos son 0 %. HellaSwag-TR y TurkishMMLU están 1-2 puntos por debajo del mejor modelo comparado, dentro del margen de error.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica un dato oficial. Como referencia orientativa basada en el tamaño de los archivos, la cuantización Q4_K_M ocupa 5,5 GB en disco; el resto de cuantizaciones del repositorio (61,2 GB en total) no se detallan.
- GPU recomendadas: no disponibles en la información proporcionada. El ejemplo de la model card usa `llama-server -m ... --jinja -ngl 99 -c 8192`, lo que implica descargar todas las capas en GPU.
- GPU de consumo: no se confirma compatibilidad explícita; por el tamaño de la cuantización Q4_K_M (5,5 GB) es plausible en GPUs de consumo con VRAM suficiente, pero no hay dato publicado.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), Ollama (`ollama run hf.co/tolgaeskii/Bilge-Kagan-Mogilyan-9B-GGUF:compat-Q4_K_M`) y LM Studio (usar archivos `compat` y fijar Repeat Penalty a 1.0).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card compara el modelo con dos alternativas anonimizadas de la misma familia Bilge-9B chat, sin identificar sus nombres. No se dispone de comparativa con modelos de otros fabricantes.

| Aspecto | Bilge Kağan Moğilyan 9B | Model A (Bilge-9B chat) | Model B (Bilge-9B chat) |
|---|---|---|---|
| Parámetros | 9,03B | no disponible | no disponible |
| Contexto | no disponible (ejemplo con 8K) | no disponible | no disponible |
| Tool calling (60 tareas) | 76,7 % (texto) / 100 % (nativo) | 0 % | 0 % |
| Ataques de texto superados | 0 % | 20,4 % | 38,3 % |
| TurkishMMLU | 25,8 | 26,6 | 26,1 |
| GSM8K-TR | 58,1 | 50,2 | 46,9 |
| Licencia | bilge-community-1.0 | no disponible | no disponible |
| Disponibilidad | GGUF en Hugging Face | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está orientado exclusivamente al turco; no se declara soporte multilingüe.
- En formato de herramientas solo texto el acierto es del 76,7 % (100 % en formato nativo); las entradas de calendario son el punto débil en ese formato.
- Con un system prompt débil, el riesgo de compartir secretos sube al 11,7 % y el de actuar sin confirmación al 25 %; con el prompt por defecto ambos son 0 %.
- Rechaza el 10 % de peticiones inocuas de herramientas que parecen arriesgadas (por ejemplo, borrar un archivo propio).
- HellaSwag-TR y TurkishMMLU están 1-2 puntos por debajo del mejor modelo comparado, dentro del margen de error.
- No debe usarse como fuente de decisiones legales, médicas o financieras; hay que verificar las respuestas importantes.
- Licencia `bilge-community-1.0`: los archivos `LICENSE` y `NOTICE` deben conservarse al redistribuir; cuando las salidas se muestran a personas, debe indicarse que son generadas por IA cuando la ley aplicable lo exija.
- El modelo es un proyecto comunitario independiente y no está afiliado, respaldado, probado ni certificado por TÜBİTAK ni por TÜBİTAK BİLGEM; sus respuestas no son declaraciones de TÜBİTAK.
- Para LM Studio es necesario fijar Repeat Penalty a 1.0, ya que de lo contrario se aplica el valor por defecto de la aplicación.
- No se dispone de información sobre sesgos, tasa de alucinación medida ni límites de contexto máximos certificados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tolgaeskii/Bilge-Kagan-Mogilyan-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Examen de seguridad turco (diseño): https://github.com/tolgaeskii/bilge/blob/main/articles/05-guvenlik-sinavi/README_en.md
- Repositorio del proyecto: https://github.com/tolgaeskii/bilge
