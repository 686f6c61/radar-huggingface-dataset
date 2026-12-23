# ymao17/funcmap

## Resumen

FuncMap es un modelo de aprendizaje en contexto para datos tabulares desarrollado por ymao17 (Yuncong Mao y colaboradores) que predice el resultado de cribados genéticos agrupados (pooled screens) en células T a partir de un conjunto reducido de genes ya medidos. Dado el efecto observado de al menos diez genes en un cribado, el modelo devuelve para el resto de genes una distribución del efecto estandarizado (999 cuantiles), una predicción puntual con intervalo del percentil 5 al 95, y puntuaciones de hit para genes enriquecidos y empobrecidos. El problema que resuelve es el de priorizar genes candidatos en experimentos CRISPR de células T sin necesidad de medir todo el genoma.

Técnicamente, FuncMap es un adaptador LoRA (rango 8) sobre el modelo base tabular `nvidia/Kumo-Tabular` (large), junto con un módulo H que codifica metadatos del cribado y evidencia génica (texto, ontología, interacciones, dependencias y embeddings de proteínas). Se entrenó con pérdida de cuantiles (pinball) sobre 146 cribados funcionales en células T procedentes de 33 estudios publicados (95 humanos, 40 de ratón y 11 de rata), con 1,24 millones de efectos gen-por-cribado armonizados. El repositorio ocupa 0,2 GB y los pesos se publican bajo licencia MIT.

Es relevante ahora porque aplica aprendizaje en contexto a biología funcional: el modelo no requiere reentrenamiento para un cribado nuevo, sino que usa los genes medidos como ejemplos en contexto, lo que permite integrarlo en flujos de diseño experimental con pilotos parciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 8) sobre modelo tabular en contexto `nvidia/Kumo-Tabular` (large) + módulo H de codificación de metadatos y evidencia génica |
| Parametros totales | No disponible (el modelo base no se incluye en el repositorio; el repo pesa 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; el modelo acepta de 10 a 1.000 genes medidos como ejemplos en contexto y hasta 512 genes consulta por episodio |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo tabular, no de texto generativo) |
| Licencia | MIT (pesos FuncMap); modelo base `nvidia/Kumo-Tabular` bajo OpenMDW 1.1; encoder de texto `NeuML/pubmedbert-base-embeddings` bajo Apache 2.0 |
| Formato de pesos | `funcmap_h.safetensors` (adaptadores LoRA y módulo H) + `config.json` |

## Arquitectura y entrenamiento

FuncMap combina dos componentes. El módulo H trata los genes medidos del nuevo cribado como ejemplos en contexto de un modelo tabular en contexto: cada gen es una fila cuyas características son sus efectos en cribados previos de la base de datos, resúmenes de esos efectos ponderados por la similitud de cada cribado previo, y evidencia a nivel de gen (texto, ontología, interacción, dependencia y embeddings de proteínas). Los metadatos del cribado entran mediante embeddings de columna y de tarea aprendidos. Para cada gen no medido, H produce una distribución de su efecto estandarizado mediante 999 cuantiles, entrenada con pérdida de cuantiles (pinball). Todas las salidas derivan de esa distribución: la predicción puntual es la media con intervalo del percentil 5 al 95, y las puntuaciones de hit se calculan como `q95 + 0,25·w` (enriquecido), `−q05` (empobrecido) y `max(q95, −q05) + 0,25·w` (bidireccional), donde `w = q95 − q05`.

El entrenamiento usó 146 cribados funcionales agrupados en células T de 33 estudios publicados (95 humanos, 40 de ratón, 11 de rata) con 1,24 millones de efectos gen-por-cribado, armonizados de modo que un valor positivo indica que el gen promueve la lectura. H se entrenó con episodios que muestrean un cribado, entre 10 y 1.000 de sus genes como medidos y hasta 512 como consultas, restringiendo los datos previos a otros estudios. La configuración se seleccionó mediante búsqueda factorial fraccional de 16 puntos y el paso de parada sobre estudios de validación interna retenidos. La configuración final fue LoRA de rango 8, dropout 0,1 (0,3 en entradas de cribados previos), encoders de evidencia de 1.024 dimensiones y tasa de aprendizaje 3e-4 para adaptadores y módulo H; el paso de parada seleccionado fue 250 de un calendario de 2.000 pasos. Sobre los cinco estudios de validación interna (Arce 2025, Carnevale 2022, Henriksson 2019, Schmidt 2022, Umhoefer 2026), el modelo seleccionado alcanzó Spearman 0,159 y AUROC de hit 0,801, frente a 0,155 y 0,795 antes de cualquier paso de entrenamiento. Los pesos publicados se entrenaron después sobre los 33 estudios durante 250 pasos.

## Capacidades

- Predicción del efecto de perturbaciones genéticas en cribados agrupados de células T a partir de un mínimo de 10 genes medidos.
- Salida probabilística: 999 cuantiles del efecto estandarizado, con predicción puntual e intervalo del percentil 5 al 95.
- Puntuaciones de hit para genes enriquecidos, empobrecidos y en cualquiera de las dos direcciones.
- Aprendizaje en contexto: no requiere reentrenamiento para un cribado nuevo, solo ejemplos medidos.
- Integración de evidencia heterogénea por gen: texto (vía `NeuML/pubmedbert-base-embeddings`), ontología, interacciones, dependencias y embeddings de proteínas.
- Codificación de metadatos del cribado mediante embeddings de columna y de tarea aprendidos.
- No es un modelo generativo de texto ni soporta tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Priorización de genes en cribados CRISPR de células T: tras un piloto con 10 a 50 genes medidos, FuncMap predice el efecto del resto de genes del cribado y permite seleccionar candidatos para validación experimental, reduciendo el coste de medir la librería completa.
- Diseño de experimentos parciales: un laboratorio puede planificar un cribado con una fracción reducida de genes y usar las predicciones para decidir qué genes adicionales medir, aprovechando el intervalo del percentil 5 al 95 para cuantificar la incertidumbre.
- Reanálisis de cribados publicados: dado un cribado conocido con el 80 % de genes medidos (hasta 1.000), el modelo predice los genes retenidos con Spearman 0,39 y AUROC de hit de 0,83 (enriquecidos) y 0,88 (empobrecidos).
- Transferencia entre estudios: para un cribado nuevo dentro de un estudio conocido, con 10 o 50 genes medidos, el modelo alcanza Spearman 0,26 o 0,35 y AUROC de hit de 0,77 o 0,82 (enriquecidos) y 0,84 o 0,87 (empobrecidos), útil para priorizar genes en estudios con presupuesto limitado.
- Exploración de cribados en estudios nunca vistos: con 10 o 50 genes medidos, el modelo alcanza Spearman 0,17 o 0,21 y AUROC de hit de 0,69 o 0,72 (enriquecidos) y 0,78 o 0,80 (empobrecidos), adecuado como filtro inicial antes de validación experimental.
- Integración en pipelines bioinformáticos: el paquete `sdm` descarga el modelo base `nvidia/Kumo-Tabular` en el primer uso y el repositorio `TFuncDB` en GitHub proporciona el código de uso, lo que permite incorporar las predicciones a flujos de análisis de cribados existentes.

## Benchmarks y rendimiento

Los datos de evaluación proceden de modelos leave-one-study-out del artículo (cada estudio se predice con un modelo que nunca lo vio; cinco ejecuciones con genes medidos redibujados; se muestra la media). El AUROC de hit se calcula por separado para hits enriquecidos y empobrecidos con las puntuaciones descritas.

| Escenario | Genes medidos | Spearman del efecto predicho | AUROC hit enriquecido | AUROC hit empobrecido |
|---|---|---|---|---|
| Genes retenidos de un cribado conocido | 80 % del cribado (máx. 1.000) | 0,39 | 0,83 | 0,88 |
| Cribado nuevo en un estudio conocido | 10 / 50 | 0,26 / 0,35 | 0,77 / 0,82 | 0,84 / 0,87 |
| Estudio nuevo | 10 / 50 | 0,17 / 0,21 | 0,69 / 0,72 | 0,78 / 0,80 |

Validación interna del checkpoint seleccionado (cinco estudios retenidos: Arce 2025, Carnevale 2022, Henriksson 2019, Schmidt 2022, Umhoefer 2026): Spearman 0,159 y AUROC de hit 0,801, frente a 0,155 y 0,795 antes de entrenar. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio de pesos ocupa 0,2 GB, pero el modelo base `nvidia/Kumo-Tabular` (large) se descarga aparte mediante el paquete `sdm` y su tamaño no se indica en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se usa a través del paquete `sdm` (que descarga `nvidia/Kumo-Tabular` en el primer uso) y del repositorio `TFuncDB` en GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El modelo se apoya en `nvidia/Kumo-Tabular` como base tabular en contexto, pero no se proporcionan datos de rendimiento de ese modelo ni de alternativas en el mismo dominio de cribados genéticos en células T.

## Limitaciones y advertencias

- El corpus de entrenamiento son cribados en células T, mayoritariamente CRISPR knockout; otros tipos celulares y lecturas sin parecido con las del corpus quedan fuera de lo que el modelo ha visto.
- Los cribados de ganancia de función (CRISPRa, knock-in, sobreexpresión) se aceptan, pero en el benchmark se predijeron cerca del azar.
- No se admite menos de 10 genes medidos; el modelo se entrenó con el rango de 10 a 1.000.
- Solo se generan predicciones para genes medidos en al menos un cribado previo.
- No es apto para uso clínico ni diagnóstico.
- El rendimiento en estudios nuevos es modesto (Spearman 0,17-0,21 con 10-50 genes medidos), por lo que las predicciones deben tratarse como priorización, no como resultado definitivo.
- La licencia MIT cubre los pesos de FuncMap, pero el modelo base `nvidia/Kumo-Tabular` está bajo OpenMDW 1.1 y el encoder de texto bajo Apache 2.0; conviene revisar las condiciones de cada componente para uso comercial.
- No se dispone de información sobre sesgos ni sobre riesgo de alucinación en el sentido habitual de modelos generativos; el riesgo principal es la extrapolación a dominios biológicos no representados en el corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ymao17/funcmap
- Dataset TFuncDB: https://huggingface.co/datasets/ymao17/TFuncDB
- Modelo base: https://huggingface.co/nvidia/Kumo-Tabular
- Encoder de texto: https://huggingface.co/NeuML/pubmedbert-base-embeddings
- Repositorio de código y uso (TFuncDB, GitHub): mencionado en la model card como "the `TFuncDB` GitHub repository"; URL no disponible en la información proporcionada.
- Artículo: *Predicting T Cell Function Beyond the Transcriptome* (Mao et al., 2026, preprint); URL no disponible en la información proporcionada.
