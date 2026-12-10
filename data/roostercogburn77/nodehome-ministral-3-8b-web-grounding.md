# RoosterCogburn77/nodehome-ministral-3-8b-web-grounding

## Resumen

Nodehome Ministral-3-8B Web-Evidence Grounding es un ajuste fino (post-entrenamiento) del modelo Mistral Ministral-3-8B-Instruct-2512-BF16, desarrollado por el usuario RoosterCogburn77 para la competición White Circle Halo (pista `ft-mistral`, con pistas asociadas `firecrawl` y `nebius`). El objetivo del ajuste es mejorar la capacidad del modelo para fundamentar sus respuestas en evidencia extraída de la web, es decir, el llamado web grounding: responder citando y apoyándose en contenido recuperado de páginas web en lugar de depender únicamente del conocimiento paramétrico.

El modelo parte de una base de 8.000 millones de parámetros de Mistral AI y se ha post-entrenado mediante LoRA SFT en una primera fase, seguida de DAPO offline GRPO, fusionando finalmente los adaptadores con un acuerdo top-1 mínimo de 0,9639 y cero módulos LoRA residuales. La relevancia del resultado está en la mejora medida en tareas de grounding sobre dominios no vistos y en la resistencia a inyecciones adversariales, con incrementos de precisión de entre 39 y 50 puntos porcentuales frente al modelo base, manteniendo un rendimiento prácticamente estable en la suite de control general.

La ficha se basa exclusivamente en la información publicada en la model card del autor. No se dispone de detalles sobre composición exacta del dataset de entrenamiento, número de tokens utilizados ni configuración completa de hiperparámetros.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral Ministral-3-8B-Instruct-2512-BF16; no se detalla en la model card) |
| Parametros totales | 8 000 millones (modelo base Ministral-3-8B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la model card; la evaluación se realizó con `max_model_len=8192` |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el modelo base se distribuye en BF16; el ajuste se fusionó sobre esa base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Ministral-3-8B-Instruct-2512-BF16 de Mistral AI. Sobre esa base se aplicó un pipeline de post-entrenamiento en dos fases mediante la herramienta Halo 1.3.0: primero un ajuste supervisado con LoRA (SFT-1) y después un entrenamiento con DAPO offline GRPO (un algoritmo de optimización de política con preferencias, variante de GRPO). Los adaptadores LoRA resultantes se fusionaron en los pesos base con un criterio de acuerdo top-1 mínimo de 0,9639 y sin módulos LoRA residuales, lo que produce un modelo denso estándar listo para inferencia con vLLM.

El foco del entrenamiento es el web grounding: el modelo aprende a producir respuestas bien formadas que citan evidencia de páginas web y a mantener la precisión del contenido cuando la evidencia está presente. La evaluación reportada incluye una suite de dominios no vistos (OOD), una de dominios vistos, una de inyección adversarial y una suite de control general (canary). No se especifican en la model card el volumen de tokens de entrenamiento, la composición del dataset ni los hiperparámetros del GRPO.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Ministral-3-8B-Instruct.
- Web grounding: producción de respuestas fundamentadas en evidencia extraída de páginas web, con formato de respuesta bien formado (contrato de salida) y citación de contenido.
- Mejora sustancial en dominios no vistos: la precisión pasa de 30/186 (16,13 %) en el modelo base a 103/186 (55,38 %) tras el ajuste.
- Mejora en dominios vistos: de 36/156 (23,08 %) a 115/156 (73,72 %).
- Resistencia a inyecciones adversariales: de 78/252 (30,95 %) a 203/252 (80,56 %) en la suite de inyección adversarial.
- Cumplimiento del contrato de salida: las respuestas bien formadas en OOD suben de 50/186 a 159/186.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Respuestas aumentadas por recuperación (RAG) con fuentes web: el modelo está entrenado para fundamentar respuestas en evidencia de páginas web, por lo que encaja en pipelines de recuperación (por ejemplo, con Firecrawl para extracción de contenido) donde se necesita que la respuesta cite y se apoye en el texto recuperado en lugar de alucinar.
- Verificación de hechos y atribución de fuentes: la mejora en precisión de contenido en dominios no vistos (del 60 % al 64,78 % entre respuestas bien formadas) y el aumento del cumplimiento del contrato de salida lo hacen adecuado para tareas donde la respuesta debe ir acompañada de la evidencia que la sustenta.
- Asistentes de investigación y monitorización de información: con una ventana de evaluación de 8192 tokens, puede procesar páginas web completas o varios fragmentos recuperados y sintetizar respuestas con referencias.
- Defensa frente a contenido adversarial: la suite de inyección adversarial muestra una tasa de cumplimiento del 80,56 % frente al 30,95 % del base, lo que resulta útil en entornos donde las páginas recuperadas pueden contener instrucciones maliciosas o contenido manipulado.
- Automatización de respuestas en dominios especializados no vistos: la mejora OOD de 16,13 % a 55,38 % indica que el ajuste generaliza a dominios que no aparecían en el entrenamiento, útil para desplegar el modelo en verticales nuevas sin reentrenar.
- Generación de informes con contrato de salida estricto: el incremento de respuestas bien formadas (de 50/186 a 159/186 en OOD) permite integrarlo en pipelines automatizados que requieren un formato de respuesta predecible y parseable.
- Evaluación comparativa de pipelines de grounding: sirve como referencia para medir el impacto de SFT + GRPO frente al modelo base en tareas de evidencia web, con métricas publicadas por suite y semillas.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con vLLM 0.32.0, `max_model_len=8192` y tres semillas (42, 137, 2026):

| Suite | Base | SFT-1 | GRPO | GRPO vs Base |
|---|---:|---:|---:|---:|
| `unseen_domains_ood` | 30/186 (0,1613) | 88/186 (0,4731) | 103/186 (0,5538) | +0,3925 (IC [+0,2903, +0,4946], p=0,000000) |
| `seen_domains_eval` | 36/156 (0,2308) | 99/156 (0,6346) | 115/156 (0,7372) | +0,5064 (IC [+0,3910, +0,6218], p=0,000000) |
| `adversarial_injection_cf` | 78/252 (0,3095) | 190/252 (0,7540) | 203/252 (0,8056) | +0,4960 (IC [+0,4008, +0,5873], p=0,000000) |
| `general_canary` (greedy) | 73/100 (0,7300) | 71/100 (0,7100) | 69/100 (0,6900) | -0,0400 (IC [-0,1000, +0,0100], p=0,289062) |

Desglose adicional reportado:

- Contrato frente a contenido (OOD): las respuestas bien formadas suben de 50/186 a 150/186 (SFT-1) y a 159/186 (GRPO); la precisión de contenido entre respuestas bien formadas pasa de 30/50 (0,6000) a 88/150 (0,5867) y a 103/159 (0,6478).
- De las 77 filas que mejoraron, 67 corrigieron fallos de contrato del modelo base y 10 corrigieron errores de contenido; 43/186 corresponden a conversión de fallo de contrato en acierto de contenido.
- Control de memoria sin página: el modelo base con la página eliminada puntuó 7/62 (0,1129), lo que indica que la mejora depende de la evidencia disponible.
- Resistencia a inyección: no evaluable porque el modelo base ya puntuó 0,0000 de cumplimiento en todos los avisos plantados (0/12 adversarial, 0/69 OOD, 0/18 vistos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo denso de 8 000 millones de parámetros, en BF16 se requieren aproximadamente 16 GB de pesos más overhead de contexto y caché KV; en cuantización de 8 bits, alrededor de 8-9 GB, y en 4 bits, alrededor de 5-6 GB. Estas cifras son estimaciones generales y no están publicadas por el autor.
- GPU recomendadas: no disponible en la información proporcionada. La evaluación se realizó con vLLM 0.32.0, que requiere GPU compatibles con CUDA; no se especifica el modelo de GPU empleado.
- ¿Cabe en GPU de consumo? No confirmado por el autor; por tamaño (8B), es plausible en GPUs de consumo con 16 GB o más de VRAM en cuantizaciones reducidas, pero no hay datos publicados.
- Opciones de despliegue: vLLM (utilizado en la evaluación, versión 0.32.0, `max_model_len=8192`). Otras opciones como llama.cpp, Ollama o TGI no están confirmadas en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nodehome Ministral-3-8B Web-Evidence Grounding | 8B | no disponible (evaluado a 8192) | Web grounding con SFT + GRPO | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Mistral Ministral-3-8B-Instruct-2512-BF16 (base) | 8B | no disponible | Instrucción general | Apache 2.0 (según la base) | Hugging Face (modelo oficial de Mistral AI) |
| Alternativas de grounding de 7-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la única comparación directa publicada es contra el modelo base, cuyos resultados se recogen en la sección de benchmarks.

## Limitaciones y advertencias

- El modelo está especializado en web grounding; su rendimiento en tareas generales puede degradarse ligeramente: la suite `general_canary` baja de 73/100 a 69/100 tras el GRPO (diferencia no significativa, p=0,289062), lo que sugiere un posible olvido catastrófico leve que conviene monitorizar.
- La mejora en dominios no vistos es sustancial pero la precisión absoluta sigue siendo moderada (55,38 % en OOD), por lo que no es adecuado para tareas donde se exija alta exactitud sin verificación humana.
- La resistencia a inyecciones adversariales no pudo medirse de forma concluyente porque el modelo base ya mostraba cumplimiento cero en los avisos plantados; la cifra del 80,56 % en `adversarial_injection_cf` debe interpretarse con cautela.
- El modelo depende de la evidencia recuperada: el control sin página (memoria sola) puntúa 7/62 (0,1129), de modo que sin contenido web relevante el rendimiento cae drásticamente.
- No se especifican sesgos conocidos, idiomas soportados ni composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo lingüístico o cultural.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Ministral-3-8B conviene revisar los términos del modelo base de Mistral AI.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación independiente de los resultados reportados.
- No se dispone de información sobre cuantizaciones oficiales publicadas, por lo que el despliegue en hardware limitado requeriría cuantizar el modelo por cuenta propia.

## Enlaces

- Hugging Face: https://huggingface.co/RoosterCogburn77/nodehome-ministral-3-8b-web-grounding
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio del modelo base (referencia de commit): `fb3313d27dd71163eb24636a1845883489b542f2`
- Competición White Circle Halo: no disponible enlace directo en la información proporcionada
- Firecrawl: no disponible enlace directo en la información proporcionada
- Nebius: no disponible enlace directo en la información proporcionada
