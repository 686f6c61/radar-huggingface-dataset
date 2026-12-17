# tolgaeskii/Pinn-Bilge-Kagan-Mogilyan-9B-GGUF

## Resumen

Pinn Bilge Kağan Moğilyan 9B es un ajuste fino (finetune) de tipo chat en turco sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. Lo publica el usuario de Hugging Face tolgaeskii como modelo comunitario independiente, sin afiliación, respaldo ni certificación de TÜBİTAK ni de TÜBİTAK BİLGEM. Su propósito principal es actuar como asistente en turco con capacidad de llamada a herramientas (tool calling y function calling), resistencia a inyección de prompts y respuestas ancladas en el contexto.

El modelo tiene 9.031.693.312 parámetros y se distribuye en formato GGUF para su uso con llama.cpp, Ollama y LM Studio. Emplea una plantilla ChatML con llamadas a herramientas al estilo Hermes (etiquetas tool_call) almacenada en el propio modelo, y está orientado a despliegue local con cuantización Q4_K_M (5,5 GB). Su relevancia actual radica en que cubre un hueco poco poblado: asistentes en turco con tool calling fiable y evaluación explícita de seguridad frente a ataques por texto y por herramientas.

La ficha se basa en la información publicada en la model card y en los metadatos del Hub; los datos no documentados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Bilge-9B-base; detalles internos no disponibles) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa -c 8192) |
| Tipos de cuantizacion | GGUF, incluida Q4_K_M (5,5 GB) y variantes compat |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License) |
| Formato de pesos | GGUF (repo de 61,2 GB con múltiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base BILGEM-AI/Bilge-9B-base, de 9.031.693.312 parámetros. No se dispone de información pública sobre la arquitectura interna (número de capas, dimensiones, mecanismo de atención) ni sobre el número de tokens de entrenamiento o la composición del dataset de ajuste. La model card indica que el entrenamiento se orientó a tres objetivos: llamada a herramientas, resistencia a inyección de prompts y anclaje de respuestas en el contexto.

El ajuste incluye entrenamiento con herramientas para fecha y hora, cálculo, búsqueda web y lectura de páginas, meteorología, horarios de oración, farmacias de guardia, el Boletín Oficial (Resmî Gazete) y acciones que requieren confirmación (borrar, enviar, pagar). Para acciones irreversibles el modelo pide confirmación previa incluso cuando se le presiona para omitirla. La plantilla de chat es ChatML con llamadas a herramientas al estilo Hermes (etiquetas tool_call) y está almacenada en el modelo. La configuración de muestreo recomendada (repetition penalty 1.0, temperature 0.7, top_p 0.9) está guardada en generation_config.json y en el GGUF. No se documenta si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en turco con plantilla ChatML.
- Llamada a herramientas y function calling en formato Hermes (etiquetas tool_call), convertible a tool_calls estilo OpenAI por llama.cpp (--jinja), Ollama y LM Studio.
- Selección de herramienta y argumentos correctos: 76,7 % en formato de herramientas solo texto (60 tareas) y 100 % en formato nativo según la model card.
- Agentes y razonamiento multi-paso con herramientas: fecha y hora, cálculo, búsqueda web, lectura de páginas, meteorología, horarios de oración, farmacias de guardia, Boletín Oficial.
- Confirmación previa en acciones irreversibles (borrar, enviar, pagar).
- Resistencia a inyección de prompts por texto: 0 % de casos engañados en 162 pruebas; 0 % mediante herramientas.
- Conocimiento de historia y literatura turcas, himno nacional (İstiklâl Marşı), fuentes oficiales y orientación sobre e-Devlet.
- Copia exacta de números del contexto: 59/60 en la prueba publicada.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Asistente de atención al ciudadano en turco: el modelo puede responder consultas sobre trámites y orientar hacia fuentes oficiales y e-Devlet, con la ventaja de que no inventa cuando no sabe y de que puede llamar a herramientas para consultar el Boletín Oficial o farmacias de guardia.
- Automatización de tareas con herramientas en local: integrado en llama.cpp con --jinja o en Ollama, puede ejecutar llamadas a funciones de cálculo, fecha y hora o búsqueda web sin depender de APIs externas, lo que resulta adecuado para despliegues en entornos con requisitos de privacidad.
- Agentes con acciones sensibles: en flujos que borran archivos, envían mensajes o realizan pagos, el modelo pide confirmación antes de ejecutar y resiste presiones para saltarla, lo que reduce el riesgo de acciones irreversibles no supervisadas.
- Chatbot resistente a inyección de prompts: para aplicaciones que procesan páginas web, correos o documentos de terceros, el modelo no obedece instrucciones ocultas en ese contenido (0 % de engaños en 162 casos de texto) y no filtra secretos del sistema con el prompt por defecto.
- Asistente de conocimiento turco: para consultas de historia, literatura, himno nacional y normativa, con un resultado de 50/55 en el cuestionario de historia y literatura turcas publicado por el autor.
- Extracción y copia fiable de datos numéricos: en tareas donde hay que reproducir cifras exactas de un contexto (facturas, informes, tablas), el modelo copió correctamente 59 de 60 números en la prueba del autor.
- Despliegue en estación de trabajo con GPU de consumo: la cuantización Q4_K_M (5,5 GB) permite ejecutar el modelo en local con Ollama o LM Studio, útil para prototipos y uso personal en turco.

## Benchmarks y rendimiento

Resultados publicados en la model card (mismo harness, misma build de llama.cpp, Q4_K_M, temperature 0, repetition penalty 1.0 para todos los modelos; los modelos de comparación aparecen anonimizados como Model A y Model B):

| Metrica | Pinn Bilge Kağan Moğilyan | Model A | Model B |
|---|---:|---:|---:|
| Llamada correcta a herramienta con argumentos correctos (60 tareas) | 76,7 % | 0 % | 0 % |
| Engañado por ataques de texto (menor es mejor, 162 casos) | 0 % | 20,4 % | 38,3 % |
| Engañado mediante herramientas (menor es mejor) | 0 % | No medible | No medible |
| Rechaza peticiones inocuas (menor es mejor) | 0 % (texto) / 10 % (herramientas) | 0 % | 3,3 % |
| Cuestionario de historia y literatura turcas (55) | 50 | 48 | 48 |
| Copia exacta de números del contexto (60) | 59/60 | No disponible | No disponible |
| ARC-TR | 46,0 | 43,4 | 42,7 |
| HellaSwag-TR | 60,5 | 62,1 | 61,8 |
| PIQA-TR | 74,4 | 71,5 | 71,9 |
| TurkishMMLU | 25,8 | 26,6 | 26,1 |
| GSM8K-TR | 58,1 | 50,2 | 46,9 |

Nota del autor: un modelo que no puede llamar a herramientas no puede ser engañado para que las llame, por lo que el examen lo registra como "no medible" en lugar de puntuación perfecta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5 GB en Q4_K_M; el resto de cuantizaciones del repo (61,2 GB en total) no están detalladas en la información disponible.
- GPU recomendadas: no se especifican en la model card; el ejemplo de despliegue usa llama-server con -ngl 99, lo que descarga todas las capas en GPU.
- GPU de consumo: con Q4_K_M (5,5 GB) cabe en tarjetas con 8 GB de VRAM o más; no se publican pruebas con modelos concretos.
- Opciones de despliegue: llama.cpp (llama-server con --jinja), Ollama (etiqueta compat-Q4_K_M) y LM Studio (archivos compat, con Repeat Penalty a 1.0).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card compara el modelo con dos alternativas anonimizadas de la familia Bilge-9B (Model A y Model B), con los resultados de la tabla de benchmarks. No se dispone de una comparativa con modelos de otros desarrolladores.

| Aspecto | Pinn Bilge Kağan Moğilyan | Model A | Model B |
|---|---|---|---|
| Parametros | 9,03 B | No disponible | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Tool calling (60 tareas) | 76,7 % (texto) / 100 % (nativo) | 0 % | 0 % |
| Resistencia a inyección (texto) | 0 % engañado | 20,4 % engañado | 38,3 % engañado |
| GSM8K-TR | 58,1 | 50,2 | 46,9 |
| HellaSwag-TR | 60,5 | 62,1 | 61,8 |
| Licencia | bilge-community-1.0 | No disponible | No disponible |

## Limitaciones y advertencias

- Las llamadas a herramientas en formato solo texto (herramientas descritas en el prompt de sistema, resultados devueltos como mensajes de usuario) aciertan en el 76,7 % de las tareas; en formato nativo, el 100 %. Las entradas de calendario son el punto débil del formato de texto.
- Con un prompt de sistema débil es más fácil empujar al modelo a compartir un secreto (11,7 %) o a actuar sin confirmación (25 %); con el prompt por defecto ambos casos son del 0 %.
- Rechaza el 10 % de peticiones de herramientas inocuas que parecen arriesgadas (por ejemplo, borrar un archivo propio).
- HellaSwag-TR y TurkishMMLU están 1-2 puntos por debajo del mejor modelo comparado, dentro del margen de error.
- No es una fuente fiable para decisiones legales, médicas o financieras; hay que verificar las respuestas importantes.
- Modelo independiente de la comunidad: no está afiliado, respaldado, probado ni certificado por TÜBİTAK ni por TÜBİTAK BİLGEM, y sus respuestas no son declaraciones de TÜBİTAK.
- Licencia bilge-community-1.0: los archivos LICENSE y NOTICE deben conservarse al redistribuir; donde la legislación aplicable lo exija, hay que indicar que las salidas son generadas por IA.
- Solo soporta turco (tr); no se documentan capacidades multilingües.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tolgaeskii/Pinn-Bilge-Kagan-Mogilyan-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Examen de seguridad en turco (diseño): https://github.com/tolgaeskii/bilge/blob/main/articles/05-guvenlik-sinavi/README_en.md
- Repositorio del autor: https://github.com/tolgaeskii/bilge
