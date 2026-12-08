# ymao17/funcmap

## Resumen

FuncMap es un modelo especializado en la predicción de resultados de cribados genéticos funcionales (pooled screens) en células T. Lo desarrolla ymao17 (Yuncong Mao y colaboradores, con autores de instituciones como Stanford y UCSF segun la cita del preprint) y se apoya en el modelo base tabular `nvidia/Kumo-Tabular` mediante adaptadores LoRA. El problema que resuelve es concreto: dado un cribado con solo diez genes medidos, estima el efecto de todos los genes restantes con intervalos de confianza, permitiendo priorizar candidatos sin repetir un experimento completo.

La innovación clave es tratar los genes medidos como ejemplos de contexto (in-context learning) dentro de un modelo tabular: cada gen es una fila cuyas características provienen de sus efectos en 146 cribados previos de T células, resúmenes ponderados por similitud de cribado y evidencia a nivel de gen (texto, ontología, interacciones, dependencia y embeddings de proteína). Para cada gen no medido, el módulo H genera una distribución de su efecto estandarizado mediante 999 cuantiles entrenados con pérdida pinball (quantile loss).

El modelo tiene relevancia práctica porque reduce el coste experimental en genómica funcional: en lugar de medir miles de genes, basta con un piloto de diez a mil genes para obtener predicciones con intervalos del 90 % y puntuaciones de hit en ambas direcciones. Es un modelo de nicho, orientado a investigación en inmunología y genética, no a propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo tabular de in-context learning sobre NVIDIA Kumo-Tabular (large) con adaptadores LoRA y módulo H para codificar metadatos de cribado y evidencia génica |
| Parámetros totales | no disponible (solo se publican adaptadores LoRA; el modelo base no se incluye en el repo) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 a 1.000 genes medidos como ejemplos de contexto; hasta 512 genes de consulta por episodio |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no lingüístico; el codificador de texto es PubMedBERT) |
| Licencia | MIT (pesos FuncMap); modelo base NVIDIA Kumo-Tabular bajo OpenMDW 1.1; codificador de texto NeuML/pubmedbert-base-embeddings bajo Apache 2.0 |
| Formato de pesos | safetensors (`funcmap_h.safetensors`), más `config.json` |

## Arquitectura y entrenamiento

FuncMap combina un modelo tabular preentrenado (NVIDIA Kumo-Tabular, variante large) con adaptadores LoRA de rango 8 y un módulo H que codifica metadatos del cribado y evidencia génica. Cada gen medido se representa como una fila cuyas características incluyen sus efectos en cribados previos de la base de datos, resúmenes de esos efectos ponderados por similitud entre cribados y evidencia a nivel de gen (texto, ontología, interacción, dependencia y embeddings de proteína). Los metadatos del cribado entran mediante embeddings aprendidos de columna y de tarea. La salida es una distribución del efecto estandarizado representada por 999 cuantiles, entrenada con pérdida pinball (quantile loss).

El entrenamiento usa 146 cribados funcionales en células T procedentes de 33 estudios publicados (95 humanos, 40 de ratón, 11 de rata), con 1,24 millones de efectos gen-por-cribado armonizados de forma que un valor positivo indica que el gen promueve la lectura. Los episodios de entrenamiento muestrean un cribado, entre 10 y 1.000 genes medidos y hasta 512 genes de consulta, restringiendo los datos previos a otros estudios. La configuración se seleccionó con una búsqueda factorial fraccional de 16 puntos y el paso de parada (250 de una programación de 2.000 pasos) se eligió sobre estudios de validación interna retenidos: Arce 2025, Carnevale 2022, Henriksson 2019, Schmidt 2022 y Umhoefer 2026. Con esa configuración, el modelo alcanzó Spearman 0,159 y AUROC de hit 0,801 en validación interna, frente a 0,155 y 0,795 antes de entrenar. Los pesos liberados se entrenaron finalmente sobre los 33 estudios durante 250 pasos.

## Capacidades

- Predicción del efecto de perturbaciones génicas en cribados pooled de células T a partir de un mínimo de diez genes medidos.
- Estimación con intervalos del 90 % (percentiles 5 y 95) para cada gen no medido.
- Puntuaciones de hit enriquecido (`q95 + 0,25·w`) y de hit empobrecido (`−q05`), además de una puntuación de hit en cualquier dirección (`max(q95, −q05) + 0,25·w`).
- Aprendizaje en contexto: los genes medidos del nuevo cribado actúan como ejemplos de contexto del modelo tabular.
- Integración de evidencia heterogénea: texto biomédico, ontología, interacciones proteína-proteína, dependencia y embeddings de proteína.
- Manejo de metadatos de cribado mediante embeddings de columna y de tarea.
- No soporta tool calling, agentes ni generación de texto: es un modelo predictivo tabular, no un LLM conversacional.

## Casos de uso

- Priorización de genes en cribados CRISPR knockout de células T: tras un piloto con diez genes medidos, el modelo predice el efecto del resto y permite seleccionar candidatos para validación experimental, reduciendo el coste de un cribado completo.
- Análisis de cribados parciales ya existentes: si un experimento midió solo el 20 % de la librería, FuncMap completa las predicciones para los genes no medidos con intervalos de confianza.
- Diseño de librerías de seguimiento: las puntuaciones de hit enriquecido y empobrecido permiten separar genes candidatos a activadores de los candidatos a represores de la lectura.
- Transferencia entre estudios: con 50 genes medidos en un estudio nuevo, el modelo alcanza Spearman 0,21 y AUROC de hit enriquecido 0,72, útil para cribados en laboratorios sin datos previos propios.
- Integración en pipelines bioinformáticos: el paquete `sdm` descarga el modelo base en el primer uso y permite incorporar FuncMap a flujos de análisis reproducibles en Python.
- Exploración de hipótesis en inmunología: priorizar genes para estudios de función en células T a partir de evidencia multimodal (texto, ontología, interacciones) sin necesidad de nuevos experimentos.
- Reproducibilidad y benchmarking metodológico: las tablas de entrenamiento se publican con el modelo, lo que permite reentrenar, auditar o comparar con otros métodos de predicción de cribados.

## Benchmarks y rendimiento

Evaluación con modelos leave-one-study-out (cada estudio se predice con un modelo que nunca lo vio; cinco ejecuciones con genes medidos redibujados; se muestra la media). AUROC de hit para hits enriquecidos y empobrecidos puntuados por separado.

| Escenario | Genes medidos | Spearman del efecto predicho | AUROC hit enriquecido | AUROC hit empobrecido |
|---|---|---|---|---|
| Genes retenidos de un cribado conocido | 80 % del cribado (máx. 1.000) | 0,39 | 0,83 | 0,88 |
| Cribado nuevo en un estudio conocido | 10 / 50 | 0,26 / 0,35 | 0,77 / 0,82 | 0,84 / 0,87 |
| Estudio nuevo | 10 / 50 | 0,17 / 0,21 | 0,69 / 0,72 | 0,78 / 0,80 |

Validación interna (cinco estudios retenidos): Spearman 0,159 y AUROC de hit 0,801 con el modelo seleccionado, frente a 0,155 y 0,795 sin entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 0,2 GB (solo adaptadores LoRA y configuración); el modelo base `nvidia/Kumo-Tabular` se descarga aparte y su tamaño no se especifica en la información disponible.
- GPU recomendadas: no disponible. Al ser un modelo tabular de tamaño moderado (base Kumo-Tabular large más LoRA rango 8), es probable que quepa en GPU de consumo, pero no se confirma en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado; no hay datos publicados en la información disponible.
- Opciones de despliegue: paquete `sdm` (descarga el modelo base en el primer uso) y librería `funcmap`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo tabular.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. FuncMap es un modelo especializado en predicción de cribados genéticos en células T y no se han identificado en la documentación modelos comparables de la misma categoría con parámetros, contexto y licencia verificables.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FuncMap | no disponible | 10-1.000 genes medidos | Spearman 0,39 (genes retenidos); AUROC 0,83/0,88 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El corpus es exclusivamente de cribados en células T, mayoritariamente CRISPR knockout. Otros tipos celulares y lecturas sin precedente en el corpus quedan fuera del dominio del modelo.
- Los cribados de ganancia de función (CRISPRa, knock-in, sobreexpresión) se aceptan pero se predijeron cerca del azar en el benchmark.
- No soporta menos de diez genes medidos; el entrenamiento usó entre 10 y 1.000.
- Solo predice genes medidos en al menos un cribado previo de la base de datos.
- No apto para uso clínico ni diagnóstico.
- Riesgo de alucinación en sentido estadístico: las predicciones son estimaciones con incertidumbre y los intervalos pueden no cubrir el efecto real en escenarios fuera de distribución.
- Sesgos potenciales derivados del desequilibrio del corpus (95 estudios humanos frente a 40 de ratón y 11 de rata) y de la composición de la base TFuncDB.
- La licencia MIT cubre los pesos FuncMap, pero el modelo base NVIDIA Kumo-Tabular está bajo OpenMDW 1.1 y el codificador de texto bajo Apache 2.0; conviene revisar las condiciones de uso comercial de cada componente.
- El modelo base no se incluye en el repositorio y debe descargarse por separado, lo que añade una dependencia externa al despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ymao17/funcmap
- Modelo base: https://huggingface.co/nvidia/Kumo-Tabular
- Codificador de texto: https://huggingface.co/NeuML/pubmedbert-base-embeddings
- Dataset: https://huggingface.co/datasets/ymao17/TFuncDB
- Repositorio de código y uso (TFuncDB, GitHub): no disponible como URL directa en la información proporcionada
- Paper: Mao et al., 2026, "Predicting T Cell Functions Beyond the Transcriptome" (preprint; sin URL directa en la información proporcionada)
