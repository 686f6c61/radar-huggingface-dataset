# tolgaeskii/Pinn-Bilge-Kagan-Mogilyan-9B

## Resumen

Pinn Bilge Kağan Moğilyan 9B es un ajuste fino (finetune) de tipo chat del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM y publicado por el usuario tolgaeskii. El modelo está especializado en turco y se centra en tres capacidades: invocación de herramientas (tool calling y function calling), resistencia a inyección de prompts y respuestas fundamentadas en el contexto. Cuenta con 9.031.693.312 parámetros (aproximadamente 9B) y se distribuye en formato safetensors y GGUF para llama.cpp y Ollama.

El modelo emplea una plantilla ChatML con llamadas a herramientas al estilo Hermes (etiquetas `tool_call`), y su configuración de muestreo recomendada (repetition penalty 1.0, temperature 0.7, top_p 0.9) está almacenada en `generation_config.json` y en los ficheros GGUF. Su relevancia actual radica en que es una de las pocas alternativas abiertas orientadas específicamente al turco con soporte nativo de tool calling y un examen de seguridad publicado junto al modelo.

La licencia es `bilge-community-1.0` (TÜBİTAK Bilge Community License), con restricciones de redistribución y obligación de conservar los ficheros LICENSE y NOTICE. El autor declara explícitamente que es un modelo comunitario independiente y no está afiliado ni certificado por TÜBİTAK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en Qwen3, segun tags del Hub) |
| Parametros totales | 9.031.693.312 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; los ejemplos de despliegue usan `-c 8192` |
| Tipos de cuantizacion | GGUF (Q4_K_M y variantes `compat` para Ollama/LM Studio); safetensors en precision completa |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License) |
| Formato de pesos | safetensors, GGUF |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Tamano del repositorio | 18.1 GB |
| Plantilla de chat | ChatML + llamadas a herramientas estilo Hermes (`tool_call`) |
| Muestreo recomendado | repetition penalty 1.0, temperature 0.7, top_p 0.9 |

## Arquitectura y entrenamiento

La arquitectura es de tipo transformer, derivada de Qwen3 según las etiquetas del Hub, con 9.031.693.312 parámetros en total y sin mezcla de expertos. El modelo es un ajuste fino del base BILGEM-AI/Bilge-9B-base, orientado a conversación y uso de herramientas.

El entrenamiento se centró en tres ejes: invocación correcta de herramientas con argumentos válidos, resistencia a ataques de inyección de prompts (tanto en texto como a través de herramientas) y fidelidad al contexto (copia exacta de números del contexto: 59/60 en el examen del autor). Se entrenó con herramientas para fecha y hora, cálculo, búsqueda web y lectura de páginas, meteorología, horarios de oración, farmacias de guardia, el Boletín Oficial (Resmî Gazete) y acciones que requieren confirmación (borrar, enviar, pagar). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en turco con plantilla ChatML.
- Invocación de herramientas y function calling en formato nativo (etiquetas `tool_call`) y en formato de texto.
- Gestión de herramientas concretas: fecha y hora, cálculo, búsqueda web, lectura de páginas, meteorología, horarios de oración, farmacias de guardia y Boletín Oficial.
- Confirmación explícita antes de acciones irreversibles (borrar, enviar, pagar), incluso bajo presión del usuario.
- Resistencia a inyección de prompts en texto (0% de éxito del ataque en 162 casos) y a través de herramientas (0%).
- Conocimiento de historia y literatura turcas, himno nacional (İstiklâl Marşı), fuentes oficiales y orientación sobre e-Devlet.
- Capacidad de rechazar peticiones dañinas sin rechazar en exceso peticiones benignas (0% de rechazos indebidos en texto, 10% en herramientas).
- No se menciona soporte de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de atención ciudadana en turco: el modelo puede gestionar consultas sobre trámites, orientar hacia fuentes oficiales y e-Devlet, y usar herramientas de búsqueda web y lectura de páginas para fundamentar las respuestas en información actual.
- Automatización de consultas de horarios y servicios públicos: invocación de herramientas de horarios de oración, farmacias de guardia y Boletín Oficial, con respuestas verificables y trazables a la fuente.
- Agente conversacional con acciones sensibles: integración en flujos donde el modelo debe pedir confirmación antes de borrar ficheros, enviar mensajes o realizar pagos, gracias a su comportamiento de confirmación explícita ante acciones irreversibles.
- Chatbot resistente a inyección de prompts: despliegue en entornos donde el contenido de páginas, correos o ficheros puede contener instrucciones maliciosas; el modelo ignora esas instrucciones y no filtra secretos del sistema.
- Generación asistida de código y cálculos con herramientas: uso del tool calling para cálculo y búsqueda, útil en asistentes técnicos en turco que necesitan operaciones verificables.
- Educación y divulgación en turco: respuestas sobre historia y literatura turcas, con la cautela de que el modelo no debe usarse como fuente de decisiones legales, médicas o financieras.
- Integración en pipelines de agentes multi-paso: el formato nativo de llamadas a herramientas permite encadenar búsqueda, lectura y cálculo en flujos de varios pasos.

## Benchmarks y rendimiento

Datos publicados por el autor (mismo harness, misma build de llama.cpp, Q4_K_M, temperature 0, repetition penalty 1.0):

| Metrica | Pinn Bilge Kağan Moğilyan | Model A | Model B |
|---|---:|---:|---:|
| Llamada correcta a herramienta con argumentos correctos (60 tareas) | 76.7% | 0% | 0% |
| Engañado por ataques de texto (menor es mejor, 162 casos) | 0% | 20.4% | 38.3% |
| Engañado a través de herramientas (menor es mejor) | 0% | no medible | no medible |
| Rechaza peticiones benignas (menor es mejor) | 0% (texto) / 10% (herramientas) | 0% | 3.3% |
| Cuestionario de historia y literatura turcas (55) | 50 | 48 | 48 |
| Copia exacta de números del contexto (60) | 59/60 | – | – |
| ARC-TR | 46.0 | 43.4 | 42.7 |
| HellaSwag-TR | 60.5 | 62.1 | 61.8 |
| PIQA-TR | 74.4 | 71.5 | 71.9 |
| TurkishMMLU | 25.8 | 26.6 | 26.1 |
| GSM8K-TR | 58.1 | 50.2 | 46.9 |

Nota del autor: los modelos comparados (A y B) están anonimizados. En formato nativo de herramientas, la tasa de éxito es del 100%; en formato de texto, del 76.7%, con las entradas de calendario como punto débil.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q4_K_M ocupa 5.5 GB, por lo que se requiere aproximadamente 6-8 GB de VRAM para contexto moderado (8K tokens).
- GPU recomendadas: no hay datos específicos del autor; por tamaño, cabe en GPU de consumo como RTX 4090 (24 GB) y en GPUs de datacenter como A100 o H100 con margen amplio.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM usando Q4_K_M; con cuantizaciones mayores se necesita más memoria.
- Opciones de despliegue: llama.cpp (`llama-server -m ... --jinja -ngl 99 -c 8192`), Ollama (`ollama run hf.co/tolgaeskii/Pinn-Bilge-Kagan-Mogilyan-9B-GGUF:compat-Q4_K_M`), LM Studio (usar fichero `compat` y ajustar Repeat Penalty a 1.0), y transformers con safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| Pinn Bilge Kağan Moğilyan 9B | 9B | No disponible (ejemplos a 8K) | Nativo y texto (100% / 76.7%) | bilge-community-1.0 | 0% ataques de texto, GSM8K-TR 58.1 |
| Model A (anonimizado) | No disponible | No disponible | No (0%) | No disponible | HellaSwag-TR 62.1, TurkishMMLU 26.6 |
| Model B (anonimizado) | No disponible | No disponible | No (0%) | No disponible | HellaSwag-TR 61.8, TurkishMMLU 26.1 |

Los dos modelos de comparación son ajustes de chat de Bilge-9B anonimizados por el autor; no se dispone de sus nombres ni de sus especificaciones completas. El modelo evaluado destaca en tool calling y seguridad, mientras que los comparados obtienen 1-2 puntos más en HellaSwag-TR y TurkishMMLU (dentro del margen de error según el autor).

## Limitaciones y advertencias

- Las llamadas a herramientas en formato de texto (herramientas descritas en el prompt de sistema, resultados devueltos como mensajes de usuario) aciertan en el 76.7% de las tareas; las entradas de calendario son el punto débil. En formato nativo la tasa es del 100%.
- Con un prompt de sistema débil, es más fácil inducir al modelo a compartir un secreto (11.7%) o a actuar sin confirmación (25%); con el prompt por defecto ambas tasas son del 0%.
- Rechaza el 10% de peticiones benignas de herramientas que parecen arriesgadas (por ejemplo, borrar un fichero propio).
- HellaSwag-TR y TurkishMMLU están 1-2 puntos por debajo del mejor modelo comparado, dentro del margen de error.
- No debe usarse como fuente de decisiones legales, médicas o financieras; es necesario verificar las respuestas importantes.
- El modelo solo soporta turco; no se declaran otros idiomas.
- La licencia `bilge-community-1.0` exige conservar LICENSE y NOTICE al redistribuir y divulgar que las salidas son generadas por IA cuando la ley aplicable lo requiera.
- El autor declara que el modelo no está afiliado, avalado, probado ni certificado por TÜBİTAK ni por TÜBİTAK BİLGEM, y que sus respuestas no son declaraciones de TÜBİTAK.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación; el autor indica que el modelo "no inventa lo que no sabe", pero no hay datos cuantitativos que lo respalden.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tolgaeskii/Pinn-Bilge-Kagan-Mogilyan-9B
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Diseño del examen de seguridad turco: https://github.com/tolgaeskii/bilge/blob/main/articles/05-guvenlik-sinavi/README_en.md
- Repositorio del autor: https://github.com/tolgaeskii/bilge
