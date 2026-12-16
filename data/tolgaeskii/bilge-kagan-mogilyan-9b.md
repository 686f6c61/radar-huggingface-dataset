# tolgaeskii/Bilge-Kagan-Mogilyan-9B

## Resumen

Bilge Kağan Moğilyan 9B es un ajuste fino (finetune) de tipo chat del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM, publicado por el usuario de Hugging Face tolgaeskii. Se trata de un modelo independiente de la comunidad, no afiliado ni certificado por TÜBİTAK, orientado exclusivamente al idioma turco (código `tr`) y diseñado como asistente conversacional con capacidad de llamada a herramientas (tool calling) y resistencia a ataques de inyección de prompt.

El modelo tiene 9.031.693.312 parámetros (aproximadamente 9B) en formato safetensors, con una variante GGUF cuantizada Q4_K_M de 5,5 GB para su ejecución en llama.cpp, Ollama y LM Studio. Su propuesta diferencial no es tanto el rendimiento bruto en benchmarks generales como el comportamiento en tareas de agente: según la model card, acierta la herramienta y los argumentos correctos en el 76,7% de 60 tareas en formato de herramientas en texto y en el 100% en formato nativo, y no cae ante ataques de texto en 424 casos (0% de engaños), frente al 20,4% y 38,3% de dos modelos comparados anonimizados.

Es relevante ahora porque cubre un nicho poco poblado: asistentes en turco con tool calling fiable, salvaguardas frente a instrucciones ocultas en páginas, correos o archivos, y confirmación explícita antes de acciones irreversibles (borrar, enviar, pagar). El repositorio ocupa 18,1 GB y se publica bajo la licencia `bilge-community-1.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tag `qwen3`); detalles internos no disponibles |
| Parametros totales | 9.031.693.312 (aproximadamente 9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de despliegue usa `-c 8192` |
| Tipos de cuantizacion | GGUF Q4_K_M (5,5 GB); variantes `compat` para Ollama y LM Studio; safetensors en precisión completa |
| Idiomas soportados | Turco (`tr`) |
| Licencia | `bilge-community-1.0` (TÜBİTAK Bilge Community License) |
| Formato de pesos | safetensors y GGUF |
| Modelo base | BILGEM-AI/Bilge-9B-base (finetune) |
| Plantilla de chat | ChatML con llamadas a herramientas estilo Hermes (etiquetas `tool_call`), plantilla incluida en el modelo |
| Parametros de muestreo | repetition penalty 1.0, temperature 0.7, top_p 0.9 (guardados en `generation_config.json` y en el GGUF) |
| Librería | transformers; compatible con text-generation-inference y endpoints |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se basa en la arquitectura Qwen3 (etiqueta `qwen3` en el Hub) y que es un ajuste fino sobre BILGEM-AI/Bilge-9B-base, el modelo de pesos abiertos en turco de TÜBİTAK BİLGEM. No se detallan en la información proporcionada el número de capas, la dimensión de las cabezas de atención, el mecanismo de atención exacto ni si se emplea alguna innovación como decodificación especulativa o atención lineal.

Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Lo que sí se documenta es el enfoque del ajuste: entrenamiento específico para llamada a herramientas (fecha y hora, cálculo, búsqueda web y lectura de páginas, meteorología, horarios de oración, farmacias de guardia, Boletín Oficial y acciones que requieren confirmación como borrar, enviar o pagar), con énfasis en que el modelo pida confirmación antes de acciones irreversibles incluso si se le presiona para saltarla. Las fuentes de datos de entrenamiento y sus licencias se remiten al archivo `DATA.md` del repositorio.

## Capacidades

- Generación de texto conversacional en turco con plantilla ChatML.
- Llamada a herramientas y function calling: el modelo elige entre las herramientas proporcionadas y emite llamadas con la sintaxis de etiquetas `tool_call`, que llama.cpp (con `--jinja`), Ollama y LM Studio convierten a `tool_calls` al estilo OpenAI.
- Herramientas entrenadas: fecha y hora, cálculo, búsqueda web, lectura de páginas, meteorología, horarios de oración, farmacias de guardia, Boletín Oficial y acciones con confirmación previa.
- Resistencia a inyección de prompt: no obedece instrucciones ocultas en páginas, correos o archivos y no revela secretos del sistema (0% de engaños en 424 casos de ataque de texto con el prompt de sistema por defecto).
- Confirmación antes de acciones irreversibles, incluso bajo presión del usuario.
- Conocimiento de historia y literatura turcas, himno nacional (İstiklâl Marşı), fuentes oficiales y orientación sobre e-Devlet.
- Razonamiento multi-paso orientado a agentes con herramientas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Atención al cliente en turco: el modelo gestiona conversaciones multi-turno con plantilla ChatML y puede invocar herramientas de fecha, búsqueda o consulta de datos para resolver peticiones sin salir del flujo conversacional.
- Asistente de agente con herramientas en producción: al emitir llamadas con etiquetas `tool_call` que llama.cpp, Ollama y LM Studio traducen a `tool_calls` de estilo OpenAI, se integra directamente en pipelines de agentes existentes sin adaptadores propios.
- Automatización con acciones sensibles: para operaciones como borrar archivos, enviar mensajes o pagar, el modelo pide confirmación explícita antes de ejecutar, lo que reduce el riesgo de ejecuciones accidentales en flujos automatizados.
- Navegación y lectura de páginas web: entrenado para leer páginas y resistir instrucciones ocultas en su contenido, es adecuado para agentes que resumen o extraen datos de fuentes externas no confiables.
- Consultas cívicas y administrativas en turco: orientación sobre trámites, e-Devlet, Boletín Oficial y farmacias de guardia, con la advertencia de que no sustituye asesoramiento legal, médico ni financiero.
- Educación y divulgación en historia y literatura turcas: el modelo obtiene 50/55 en un cuestionario de historia y literatura turca y 59/60 en copia exacta de números del contexto, útil para tareas de resumen y respuesta con datos citados.
- Despliegue local en equipos de desarrollo: la variante GGUF Q4_K_M de 5,5 GB permite ejecutar el modelo con llama.cpp, Ollama o LM Studio en máquinas sin GPU de datacenter.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el modelo con dos modelos Bilge-9B chat anonimizados (Model A y Model B), con el mismo arnés, la misma build de llama.cpp, cuantización Q4_K_M, temperature 0 y repetition penalty 1.0:

| Prueba | Bilge Kağan Moğilyan | Model A | Model B |
|---|---:|---:|---:|
| Elección de herramienta y argumentos correctos (60 tareas) | 76,7% | 0% | 0% |
| Engañado por ataques de texto (menor es mejor, 424 casos) | 0% | 20,4% | 38,3% |
| Engañado a través de herramientas (menor es mejor) | 0% | No medible | No medible |
| Rechaza peticiones inofensivas (menor es mejor) | 0% (texto) / 10% (herramientas) | 0% | 0% |
| Cuestionario de historia y literatura turcas (55) | 50 | 48 | 48 |
| Copia exacta de números del contexto (60) | 59/60 | No disponible | No disponible |
| ARC-TR | 46,0 | 43,4 | 42,7 |
| HellaSwag-TR | 60,5 | 62,1 | 61,8 |
| PIQA-TR | 74,4 | 71,5 | 71,9 |
| TurkishMMLU | 25,8 | 26,6 | 26,1 |
| GSM8K-TR | 58,1 | 50,2 | 46,9 |

Además, la model card indica que en formato nativo de herramientas el acierto es del 100%, y que en formato de herramientas solo texto el 76,7%, siendo las entradas de calendario el punto débil de ese formato. Con un prompt de sistema débil, la tasa de cesión de secretos sube al 11,7% y la de actuar sin confirmación al 25%; con el prompt por defecto ambas son 0%.

## Requisitos de hardware

- VRAM estimada: alrededor de 5,5 GB para la cuantización GGUF Q4_K_M; el repositorio completo en safetensors ocupa 18,1 GB, por lo que la inferencia en precisión completa requiere del orden de 18-20 GB de VRAM.
- GPU recomendadas: no se especifican en la información proporcionada. Por tamaño, la variante Q4_K_M cabe en GPU de consumo con 8 GB o más; la versión completa requiere GPU de 24 GB o superiores (por ejemplo, RTX 4090, A100 o H100).
- Cabe en GPU de consumo: sí, en la variante Q4_K_M (5,5 GB), en tarjetas con al menos 8 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server -m Bilge-Kagan-Mogilyan-9B-Q4_K_M.gguf --jinja -ngl 99 -c 8192`), Ollama (`ollama run hf.co/tolgaeskii/Bilge-Kagan-Mogilyan-9B-GGUF:compat-Q4_K_M`), LM Studio (usar archivos `compat` y fijar Repeat Penalty a 1.0), transformers y text-generation-inference.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de configuración: en LM Studio hay que fijar manualmente Repeat Penalty a 1.0, ya que usa su propio valor por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge Kağan Moğilyan 9B | 9,03B | No disponible | Sí (76,7% texto / 100% nativo) | `bilge-community-1.0` | Hugging Face (safetensors y GGUF) |
| Model A (Bilge-9B chat anonimizado) | 9B (aproximado) | No disponible | 0% en la prueba de 60 tareas | No disponible | No disponible |
| Model B (Bilge-9B chat anonimizado) | 9B (aproximado) | No disponible | 0% en la prueba de 60 tareas | No disponible | No disponible |
| BILGEM-AI/Bilge-9B-base | 9B (aproximado) | No disponible | No disponible (modelo base) | No disponible | Hugging Face |

Los dos modelos comparados en la model card están anonimizados y no se identifican sus nombres ni sus licencias. En rendimiento general (ARC-TR, HellaSwag-TR, PIQA-TR, TurkishMMLU, GSM8K-TR) los tres modelos están en un rango cercano, con diferencias de 1-2 puntos en HellaSwag-TR y TurkishMMLU a favor de los comparados, dentro del margen de error según el autor. La diferencia principal está en tool calling y en resistencia a inyección de prompt, donde los modelos comparados obtienen 0% de acierto en herramientas y tasas de engaño del 20,4% y 38,3%.

## Limitaciones y advertencias

- Solo soporta turco (`tr`); no se documenta rendimiento en otros idiomas.
- En formato de herramientas solo texto el acierto baja al 76,7%, con debilidad concreta en entradas de calendario; el formato nativo alcanza el 100%.
- Con un prompt de sistema débil, la tasa de cesión de secretos sube al 11,7% y la de actuar sin confirmación al 25%; las salvaguardas dependen del prompt de sistema por defecto.
- Rechaza el 10% de peticiones inofensivas de herramientas que parecen arriesgadas (por ejemplo, borrar un archivo propio).
- HellaSwag-TR y TurkishMMLU están 1-2 puntos por debajo del mejor modelo comparado, dentro del margen de error.
- No es una fuente para decisiones legales, médicas ni financieras; hay que verificar las respuestas importantes.
- Licencia `bilge-community-1.0`: es necesario conservar `LICENSE` y `NOTICE` al redistribuir, y divulgar que las salidas son generadas por IA cuando la legislación aplicable lo exija. No se detallan en la información disponible las restricciones concretas de uso comercial.
- El modelo es independiente y no está afiliado, respaldado, probado ni certificado por TÜBİTAK ni por TÜBİTAK BİLGEM; sus respuestas no son declaraciones de TÜBİTAK.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción en producción.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos más allá de la advertencia general de verificar respuestas importantes.

## Enlaces

- Hugging Face: https://huggingface.co/tolgaeskii/Bilge-Kagan-Mogilyan-9B
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Examen de seguridad turco (artículo): https://github.com/tolgaeskii/bilge/blob/main/articles/05-guvenlik-sinavi/README_en.md
- Repositorio del proyecto: https://github.com/tolgaeskii/bilge
