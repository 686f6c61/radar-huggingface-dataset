# tommytracx/ThoxEvidence-Run4-Research-Preview

## Resumen
ThoxEvidence-Run4-Research-Preview es un adaptador LoRA de investigación sobre el modelo médico google/medgemma-2-E4B-it, desarrollado por el usuario tommytracx para la plataforma ThoxMD. Su propósito es la extracción estructurada de información médica: a partir de un fragmento de estudio clínico, el modelo propone cuatro campos PICO (población, intervención, grupo comparador y resultado primario) que después revisa un humano.

Se trata de una "engineering preview" con resultados agregados publicados pero sin pesos disponibles: tanto el adaptador LoRA como el bundle cuantizado en LiteRT-LM de precisión mixta permanecen privados. La evaluación independiente Run 4 sobre un conjunto congelado de 160 registros sintéticos arrojó un resultado de FAIL en la puerta C1 (154/160 registros válidos, 96,25%, frente al mínimo exigido del 98%), aunque superó las otras cinco puertas, incluyendo 124/160 registros exactos en CPU LiteRT-LM (frente a 125/160 del adaptador BF16 y 72/160 de la build Run 3 en 8 bits).

Su relevancia es limitada pero ilustrativa: muestra el proceso de evaluación con puertas predeclaradas para tareas de extracción de información clínica, y constituye un caso documentado de cómo se reportan resultados negativos en un modelo de dominio médico con licencia restringida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre google/medgemma-2-E4B-it (transformer multimodal de Google) |
| Parametros totales | No disponible (el modelo base MédGemma 2 E4B tiene unos 4.000 millones de parámetros efectivos según su nomenclatura; el adaptador LoRA añade un conjunto mucho menor) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Bundle LiteRT-LM de precisión mixta; adaptador BF16 evaluado por separado; build previa Run 3 en 8 bits |
| Idiomas soportados | inglés (en) |
| Licencia | other — Health AI Developer Foundations (HAI-DEF) |
| Formato de pesos | No disponibles públicamente (pesos privados); el autor menciona un bundle LiteRT-LM y un adaptador LoRA BF16 |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA (referencia arxiv:2106.09685 en las etiquetas) ajustado sobre google/medgemma-2-E4B-it, un modelo médico multimodal de Google. La arquitectura subyacente es la del transformer de MédGemma 2, con parcheo de adaptadores de bajo rango para la tarea de extracción de campos PICO. No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La model card describe la evaluación sobre un conjunto de 160 registros sintéticos, etiquetado de forma independiente por doble anotador y congelado. Se evaluaron dos builds: un bundle completo LiteRT-LM ejecutado en CPU y el adaptador BF16 por separado. No se publican ejemplos individuales ni informes detallados; solo agregados. No hay información sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades
- Extracción de información estructurada: propone cuatro campos PICO (población, intervención, comparador, resultado primario) a partir de fragmentos de estudios clínicos.
- Salida con formato validable: los registros pueden comprobarse sintácticamente (validez) y compararse campo a campo con una referencia.
- Gestión explícita de campos vacíos: la puerta C4 mide "false fills" (rellenos falsos) cuando un campo debe quedar nulo, con un límite del 5% (obtuvo 3,97%).
- Control de omisiones: la puerta C5 mide campos poblados que el modelo deja vacíos, con un límite del 3% (obtuvo 1,17%).
- Capacidad de trabajar sobre el modelo base multimodal, aunque la tarea evaluada es exclusivamente de texto en inglés.
- No se documenta soporte de tool calling, function calling, uso agéntico ni modo de razonamiento explícito.

## Casos de uso
- Revisión sistemática de literatura médica: el modelo convierte extractos de ensayos clínicos en borradores PICO que un revisor humano valida antes de incluirlos en una síntesis. Es adecuado porque reduce el tiempo de extracción manual siempre que un humano verifique cada campo, tal como exige el propio autor.
- Cribado de estudios para metaanálisis: con 3,97% de falsos rellenos y 1,17% de omisiones sobre el conjunto de evaluación, el borrador puede usarse como primera pasada para priorizar qué estudios revisar a fondo.
- Control de calidad de extracciones existentes: comparar el borrador del modelo con extracciones previas para detectar discrepancias en población o intervención.
- Normalización de registros clínicos sintéticos: en pipelines de generación de datasets de evaluación, el modelo puede servir para proponer la estructura PICO que luego se valida manualmente.
- Investigación sobre evaluación de modelos médicos: el conjunto de puertas predeclaradas (C1 a C6) y los resultados agregados publicados sirven como caso de estudio metodológico para diseñar evaluaciones reproducibles con resultados negativos.
- Prototipado de interfaces de revisión asistida: el flujo de la demo pública en thox.ai (extracto de estudio, borrador PICO y revisión humana) muestra cómo integrar el modelo en una herramienta de revisión, aunque la demo usa un estudio sintético fijo y no ejecuta el modelo real.

## Benchmarks y rendimiento
Resultados publicados por el autor en la model card (evaluación independiente sobre 160 registros sintéticos congelados):

| Build | Registros validos | Registros exactos | Campos poblados exactos | Campos exactos totales |
|---|---:|---:|---:|---:|
| Run 4 LiteRT-LM CPU | 154/160 | 124/160 | 461/514 | 580/640 |
| Run 4 BF16 adapter | 154/160 | 125/160 | 462/514 | 580/640 |
| Referencia publica (estricta) | 0/160 | 0/160 | 0/514 | 0/640 |
| Run 3 bundle 8-bit | 153/160 | 72/160 | 402/514 | 513/640 |

Puertas de evaluación:

| Puerta | Requisito | Resultado |
|---|---|---|
| C1 Validez | Al menos 98% válidos | FAIL · 154/160 (96,25%) |
| C2 Conversión | Como máximo 3 puntos porcentuales por debajo de BF16 | PASS · 124/160 frente a 125/160 y 461/514 frente a 462/514 |
| C3 Referencia | Superar la referencia tras eliminar una valla Markdown | PASS · 124/160 frente a 27/160 y 461/514 frente a 369/514 |
| C4 Falsos rellenos | Como máximo 5% de nulos esperados | PASS · 5/126 (3,97%) |
| C5 Omisiones | Como máximo 3% de campos poblados | PASS · 6/514 (1,17%) |
| C6 Build previa | Igualar o superar Run 3 en ambas medidas de exactitud | PASS · 124/160 frente a 72/160 y 461/514 frente a 402/514 |

En el holdout de fuentes separado se reportan 285/320 registros exactos en BF16, según el gráfico incluido en la model card. No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El modelo base MédGemma 2 E4B no tiene memoria exacta documentada aquí; el bundle LiteRT-LM fue evaluado en CPU, lo que sugiere que el diseño apunta a ejecución sin GPU.
- GPU recomendadas: no disponible. La evaluación independiente se realizó en CPU con LiteRT-LM.
- ¿Cabe en GPU consumer? No hay datos verificados; el autor indica que el rendimiento en hardware objetivo no está verificado.
- Opciones de despliegue: LiteRT-LM (biblioteca declarada en Hugging Face) y una preparación de Ollama descrita como no verificada ("Ollama preparation notes"). No se documentan vLLM ni TGI.
- Latencia y throughput: no disponibles. El autor señala que la importación en Ollama y el rendimiento en hardware objetivo siguen sin verificar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxEvidence Run 4 | LoRA sobre MédGemma 2 E4B | No disponible | Extracción PICO | HAI-DEF (other) | Pesos privados |
| google/medgemma-2-E4B-it (base) | No disponible (nomenclatura E4B) | No disponible | Multimodal médico general | HAI-DEF (other) | Público en Hugging Face |
| ThoxEvidence Run 3 (8-bit) | LoRA sobre el mismo base | No disponible | Extracción PICO | HAI-DEF (other) | Pesos privados |
| Referencia estricta (prompt/template) | No aplica | No disponible | Extracción PICO | No disponible | Usada como baseline en la evaluación |

No se dispone de comparativas con otros modelos de extracción de información clínica en la información proporcionada.

## Limitaciones y advertencias
- Resultado de evaluación negativo: la puerta C1 (validez mínima del 98%) falló con 96,25% (154/160); el autor declara el Run 4 como FAIL y no autoriza más puntuaciones sobre el conjunto congelado.
- Pesos privados: el adaptador LoRA y el bundle LiteRT-LM no se distribuyen; el modelo no es reproducible ni ejecutable por terceros.
- Uso clínico no aprobado: la model card indica explícitamente que no se aprueba ningún uso clínico ni la distribución del modelo.
- Evaluación sobre datos sintéticos: el conjunto de 160 registros es sintético, lo que limita la extrapolación a estudios clínicos reales.
- Solo inglés: el modelo está etiquetado únicamente para inglés.
- Riesgo de alucinación: no cuantificado de forma directa, pero el 3,97% de falsos rellenos y el 1,17% de omisiones indican que el borrador siempre requiere revisión humana campo a campo.
- Licencia restrictiva: Health AI Developer Foundations (HAI-DEF) de Google; hay que revisar los términos en el enlace oficial antes de cualquier uso, especialmente comercial.
- Despliegue sin verificar: la importación en Ollama y el rendimiento en hardware objetivo no están verificados, y no hay mediciones de latencia ni throughput.
- La demo pública de thox.ai no ejecuta el modelo real, sino un estudio sintético fijo con clave de respuestas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tommytracx/ThoxEvidence-Run4-Research-Preview
- Página del proyecto ThoxMD: https://www.thox.ai/thoxmd
- Experiencia interactiva y walkthrough (4:09): https://www.thox.ai/thoxmd#experience
- Vídeo MP4 del walkthrough: https://www.thox.ai/media/experience/md/research-desk.mp4
- Brief citado: https://www.thox.ai/images/thoxmd/evidence-brief.md
- Escenarios de revisión: https://www.thox.ai/thoxmd#research-scenarios
- Trial lab: https://www.thox.ai/thoxmd#trial-lab
- Vista previa de revisión de evidencia: https://www.thox.ai/thoxmd#evidence-review
- Anuncio (RELEASE.md): https://huggingface.co/tommytracx/ThoxEvidence-Run4-Research-Preview/blob/main/RELEASE.md
- Resultados agregados (CSV): https://huggingface.co/tommytracx/ThoxEvidence-Run4-Research-Preview/blob/main/assets/aggregate-results.csv
- Notas de preparación de Ollama: https://huggingface.co/tommytracx/ThoxEvidence-Run4-Research-Preview/blob/main/OLLAMA-PREVIEW.md
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Paper LoRA (arxiv:2106.09685): https://arxiv.org/abs/2106.09685
