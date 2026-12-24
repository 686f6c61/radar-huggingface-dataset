# Writerslogic/narrative-graph-ud

## Resumen

Writerslogic/narrative-graph-ud es un modelo de etiquetado de tokens orientado a análisis sintáctico y morfológico según el esquema Universal Dependencies (UD), desarrollado por Writerslogic y publicado bajo el identificador Writerslogic/narrative-graph-ud. Su propósito declarado es el parsing de dependencias, el etiquetado de categorías gramaticales (UPOS), la lematización y la extracción de rasgos morfológicos en textos de ficción y escritura creativa, aunque se entrena y evalúa sobre los corpus estándar de UD. La librería indicada por el autor es `narrative-graph` y el pipeline es `token-classification`; las etiquetas del repositorio mencionan Rust, ficción y escritura, lo que apunta a una implementación con componentes en Rust y un enfoque específico para análisis de narrativa.

El modelo cubre cinco idiomas (alemán, español, francés, italiano y portugués) y se publica con el conjunto de datos `universal-dependencies/universal_dependencies` como referencia de evaluación. El repositorio ocupa aproximadamente 0,5 GB, un tamaño compatible con un modelo neuronals encoder de varias capas o con un paquete que incluye vocabularios y pesos comprimidos, aunque la ficha no detalla el desglose. Su relevancia actual radica en ser una alternativa multilingüe para tareas de análisis lingüístico fino en lenguas romances y germánicas, con métricas declaradas por el autor sobre múltiples treebanks de UD r2.19.

No se han publicado en la información disponible detalles sobre la arquitectura concreta (transformer o híbrida), el número de parámetros, la longitud de contexto admitida ni los formatos de cuantización, por lo que esas filas se marcan como "no disponible" en la tabla de especificaciones. Todas las métricas de benchmarks proceden del model-index del autor y no están verificadas (`verified: false`).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas del repo indican implementación en Rust; librería `narrative-graph`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | de, es, fr, it, pt |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | no disponible (tamaño del repo: 0,5 GB) |

## Arquitectura y entrenamiento

La información proporcionada no especifica la arquitectura del modelo. Las etiquetas del repositorio incluyen `rust`, `narrative-graph`, `universal-dependencies`, `dependency-parsing`, `part-of-speech-tagging`, `lemmatization`, `morphology`, `fiction` y `writing`, y la librería declarada es `narrative-graph`. El pipeline es `token-classification`, lo que indica una salida a nivel de token con etiquetas para UPOS, rasgos morfológicos, lemas y arcos de dependencia. No se indica si se trata de un transformer encoder, un modelo híbrido ni si emplea decodificación especulativa o atención lineal.

En cuanto a los datos de entrenamiento, el modelo declara el conjunto `universal-dependencies/universal_dependencies` y evalúa sobre versiones r2.19 de los treebanks UD German-GSD, Spanish-AnCora, Spanish-GSD, French-GSD, French-Sequoia, Italian-MarkIT, Italian-Valico, Portuguese-Bosque y Portuguese-Porttinari. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset, la existencia de RLHF, DPO o ajuste supervisado adicional, ni innovaciones técnicas concretas. Ninguno de los resultados declarados en el model-index está verificado (`verified: false`).

## Capacidades

- Etiquetado morfosintáctico (UPOS) a nivel de token en alemán, español, francés, italiano y portugués.
- Extracción de rasgos morfológicos (morphological features) por token.
- Lematización de tokens en los cinco idiomas soportados.
- Parsing de dependencias sintácticas, con métricas declaradas de UAS (unlabeled attachment score) y LAS (labeled attachment score).
- Adecuado para análisis lingüístico de textos narrativos y de escritura creativa, según las etiquetas `fiction` y `writing`.
- No se indica soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües limitadas estrictamente a los cinco idiomas listados.

## Casos de uso

- Análisis sintáctico de manuscritos narrativos: el modelo puede etiquetar UPOS y dependencias en capítulos de novela en español, francés, italiano o portugués para medir complejidad sintáctica, longitud de oraciones y variedad de estructuras.
- Lematización y normalización de corpus multilingües: útil para indexar textos de ficción y construir índices de frecuencia léxica normalizada por lema en cinco idiomas.
- Extracción de rasgos morfológicos para estudios estilométricos: permite cuantificar el uso de tiempos verbales, personas gramaticales y modos en un corpus de escritura creativa.
- Control de calidad lingüística en pipelines editoriales: el etiquetado UPOS y de rasgos morfológicos puede alimentar reglas de revisión para detectar concordancias o usos anómalos en textos en castellano.
- Construcción de bases de datos de dependencias para investigación en humanidades digitales: el modelo puede procesar corpus en los cinco idiomas y producir anotaciones compatibles con el esquema UD.
- Preprocesamiento para sistemas de generación asistida de escritura: las dependencias y lemas pueden usarse como señales auxiliares en herramientas de reescritura o sugerencia de estilo.
- Análisis comparativo entre idiomas: al cubrir lenguas romances y germánicas con el mismo esquema, permite comparar estructuras sintácticas entre traducciones de un mismo texto.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en el model-index y no están verificados (`verified: false`). Todos corresponden al split `test` de los treebanks indicados.

| Treebank (UD r2.19) | UPOS | Morph. features | Lemma | UAS | LAS |
|---|---|---|---|---|---|
| German-GSD | 94,8 | 83,1 | 96,3 | 79,3 | 74,1 |
| Spanish-AnCora | 97,9 | 97,4 | 98,7 | 86,6 | 82,5 |
| Spanish-GSD | 95,6 | 95,9 | 96,5 | 85,1 | 80,1 |
| French-GSD | 97,5 | 97,2 | 98,0 | 87,9 | 84,8 |
| French-Sequoia | 98,2 | 95,7 | 98,1 | 89,5 | 86,4 |
| Italian-MarkIT | 94,2 | 87,8 | 85,9 | 77,3 | 70,8 |
| Italian-Valico | 93,8 | 85,4 | 86,4 | 81,4 | 74,0 |
| Portuguese-Bosque | 95,5 | 84,5 | 97,7 | 85,5 | 80,5 |
| Portuguese-Porttinari | 97,0 | 86,0 | 98,6 | 88,0 | 83,4 |

## Requisitos de hardware

- No se ha publicado información sobre VRAM estimada, GPU recomendadas ni requisitos mínimos en la información disponible.
- El tamaño del repositorio es de 0,5 GB, dato que puede orientar sobre huella en disco, pero no equivale necesariamente a la memoria necesaria durante la inferencia.
- No se indica si el modelo cabe en GPU de consumo (por ejemplo, RTX 4090) ni qué cuantizaciones admite.
- No se documentan opciones de despliegue compatibles (vLLM, llama.cpp, Ollama, TGI u otras); la librería declarada es `narrative-graph`.
- No se publican estimaciones de latencia ni throughput.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables ni de sus métricas, por lo que no es posible construir una tabla comparativa fiable.

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Writerslogic/narrative-graph-ud | no disponible | no disponible | ver tabla de benchmarks | CC-BY-SA-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Todas las métricas declaradas en el model-index son `verified: false`; conviene reproducirlas antes de usarlas en producción.
- No se documentan sesgos conocidos, pero al entrenarse sobre treebanks de UD (AnCora, GSD, Sequoia, MarkIT, Valico, Bosque, Porttinari) puede heredar los sesgos y dominios de esos corpus.
- No hay información sobre tasas de alucinación ni comportamiento fuera de dominio; las tareas son de etiquetado, no génеrativas.
- La cobertura lingüística se limita a alemán, español, francés, italiano y portugués; otros idiomas no están soportados.
- La licencia CC-BY-SA-4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; conviene revisar su compatibilidad con el uso comercial previsto.
- No se especifican el contexto máximo, los formatos de pesos ni las cuantizaciones soportadas, lo que dificulta planificar el despliegue.
- Al ser un modelo de reciente publicación (creado el 17 de diciembre de 2026) con 0 descargas y 0 likes, la comunidad aún no ha validado su comportamiento ni su integración real en pipelines.
- La etiqueta `rust` y la librería `narrative-graph` sugieren un ecosistema propio que puede requerir dependencias o utilidades no estándar.
- No se detalla el proceso de entrenamiento ni las licencias de los datos subyacentes más allá de la referencia al dataset de UD, por lo que el cumplimiento de los términos de los treebanks originales debe verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/Writerslogic/narrative-graph-ud
- Dataset de referencia: https://huggingface.co/datasets/universal-dependencies/universal_dependencies
- No se han encontrado en la información disponible papers, blogs, repositorios de código ni demos adicionales.
