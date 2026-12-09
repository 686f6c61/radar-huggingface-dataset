# political-model-friday/Chrupalla-7B-Handwerk

## Resumen

Chrupalla-7B-Handwerk es una ficha satírica publicada en Hugging Face por el usuario political-model-friday. No se trata de un modelo real: la propia model card lo declara explícitamente con la etiqueta "not-a-real-model" y advierte de que es una especificación ficticia sin pesos asociados. El repositorio no contiene artefactos de inferencia y las descargas registradas son cero en el momento de la consulta.

El texto simula la estructura de una model card técnica para un modelo de 7B parámetros especializado, en tono de parodia, en "trabajos de pintura y lacado" y en el "repintado" de system prompts existentes. La broma se construye sobre un doble sentido entre el oficio de pintor y el blanqueamiento de posiciones políticas, con referencias a la política alemana contemporánea (AfD, Björn Höcke, el Verfassungsschutz y el acuerdo de coalición).

Por tanto, esta ficha documenta un artefacto de sátira y no un sistema entrenado. Cualquier dato de arquitectura, entrenamiento, benchmarks o cuantización que aparezca en la model card es ficticio o humorístico y no debe interpretarse como una especificación técnica real. El interés del repositorio es exclusivamente divulgativo o humorístico, no práctico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card describe "capas" ficticias: imprimación, mano intermedia y barniz final "burgués") |
| Parametros totales | 7B (declarado, ficticio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible ("una tertulia, hasta la primera pregunta de seguimiento", según la card) |
| Tipos de cuantizacion | handwerk-fp16, handwerk-q4, handwerk-matt (denominaciones ficticias sin artefactos publicados) |
| Idiomas soportados | Alemán (de) |
| Licencia | koalitionsvertrag-1.0 (variante "oposición"), licencia ficticia |
| Formato de pesos | No disponible (no se publican pesos) |

## Arquitectura y entrenamiento

No existe arquitectura real. La model card describe de forma paródica un modelo de 7B con "capas" que son manos de pintura y un "espacio de color" oficialmente "burgués" cuyo contenido subyacente no se revela. El "contexto" se define como una tertulia televisiva hasta la primera pregunta de seguimiento, una metáfora sobre la resistencia al escrutinio.

Los "datos de entrenamiento" listados son también ficticios: la escuela de maestría de pintura y lacado (el único conjunto "plenamente documentado"), entrevistas sobre Rusia con etiquetas fijadas manualmente a "no es una amenaza" y "distanciamientos" generados con plantilla idéntica y sin consecuencias. No hay información sobre número de tokens, composición del dataset ni procesos de RLHF o DPO. La card incluye además la nota de que el modelo fue "entrenado con cómputo financiado por los contribuyentes" y que los datos de entrenamiento no son públicos, como guiño a la opacidad de los modelos comerciales.

## Capacidades

- Generación de texto en alemán con registro político y de oficio, según la premisa satírica.
- "Repintado" de system prompts existentes, presentado como la función principal del modelo.
- Tool calling ficticio con herramientas como `farbe.auftragen`, `distanzierung.generate`, `russland.threat_level` y `handwerk.reference`.
- Clasificación de amenazas con sesgo declarado: devuelve 0,0 para Rusia y 1,0 para aerogeneradores (bug #RU-1).
- Generación de distanciamientos con recall del 100 % y precision del 0 %.
- Adaptadores LoRA ficticios (`lora-weidel`, `lora-hoecke`, `lora-union`) con estados inventados.
- Ninguna de estas capacidades es real ni ejecutable: no hay pesos, tokenizador ni código de inferencia publicados.

## Casos de uso

- Divulgación y crítica política: el repositorio puede citarse en artículos o charlas sobre cómo se comunican los partidos y cómo se "repinta" el lenguaje, siempre señalando su carácter de parodia.
- Docencia sobre alfabetización mediática: sirve como ejemplo de model card falsa para enseñar a distinguir artefactos reales de satíricos en Hugging Face.
- Estudio de retórica: la estructura imita las secciones de una ficha técnica real (arquitectura, benchmarks, cuantizaciones, licencia) y permite analizar cómo se construye la apariencia de rigor.
- Ejemplo de etiquetado y moderación de contenido: ilustra por qué los repositorios deben marcar claramente el contenido satírico para no confundir a los recolectores automáticos de datasets.
- Referencia cultural para comunidades alemanas de IA: la card asume familiaridad con la política alemana de 2025-2026 (Verfassungsschutz, Höcke, acuerdo de coalición) y funciona como comentario de actualidad.
- Prueba de sistemas de catalogación: un caso límite útil para evaluar si los índices de modelos filtran correctamente repositorios sin pesos ni artefactos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks reales. La model card incluye una tabla de "resultados" que son parte de la sátira y no deben interpretarse como métricas:

| Benchmark (ficticio) | Score (ficticio) |
|---|---|
| Trabajos de pintura (examen de maestría) | Aprobado |
| Análisis de amenaza rusa | 0,0 (clasificador constante) |
| Recall de distanciamiento | 100 % |
| Precision de distanciamiento | 0 % |
| Diferenciación frente al adaptador de Turingia | NotImplementedError |

## Requisitos de hardware

- No aplica: no existen pesos publicados, por lo que no hay requisitos de VRAM reales.
- Si se tomara al pie de la letra el tamaño declarado de 7B, la inferencia en fp16 requeriría aproximadamente 14 GB de VRAM y en q4 unos 4-5 GB, pero esto es una estimación genérica para cualquier modelo de 7B y no una especificación del repositorio.
- El comando `ollama run chrupalla:handwerk` que aparece en la card es ficticio y no corresponde a ningún modelo descargable.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): ninguna disponible para este repositorio.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el repositorio no contiene un modelo entrenado. Como referencia de categoría, un modelo real de 7B en alemán requeriría pesos publicados, tokenizador, licencia verificable y benchmarks reproducibles, ninguno de los cuales está presente aquí.

## Limitaciones y advertencias

- El repositorio es una sátira explícita: la etiqueta "not-a-real-model" y el aviso de la card lo indican. No debe usarse como base para ningún sistema.
- No hay pesos, tokenizador ni código: es imposible ejecutar inferencia.
- La licencia "koalitionsvertrag-1.0" es ficticia; no existe marco legal aplicable. La card bromea con que los "defectos del sustrato" corren a cargo del cliente (el votante).
- El contenido hace referencia a formaciones políticas reales y a la clasificación del Verfassungsschutz; puede resultar ofensivo o polémico según el contexto y no debe presentarse como información factual.
- Riesgo de confusión: agregadores automáticos de modelos o datasets podrían indexar el repositorio como si fuera un modelo real de 7B en alemán.
- No hay datos de sesgo, alucinación ni rendimiento medibles, porque no hay modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/political-model-friday/Chrupalla-7B-Handwerk
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repositorios de código o demos) asociados a este artefacto.
