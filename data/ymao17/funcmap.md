# ymao17/funcmap

## Resumen

FuncMap es un modelo especializado en la predicción de resultados de cribados genéticos funcionales (pooled screens) en linfocitos T. Lo desarrolla ymao17 (Yuncong Mao y colaboradores, según la cita del paper) y se construye como un fine-tuning del modelo tabular `nvidia/Kumo-Tabular` (variante large) mediante adaptadores LoRA de rango 8. El modelo resuelve un problema concreto: dado un cribado nuevo del que solo se han medido al menos diez genes, estimar el efecto de todos los demás genes del panel y priorizar candidatos para validación experimental.

La arquitectura combina un módulo H que codifica metadatos del cribado y evidencia génica (texto, ontología, interacciones, dependencias y embeddings de proteína) con un modelo tabular de in-context learning. Cada gen medido actúa como ejemplo en contexto (una fila de la tabla) y el modelo devuelve, para cada gen no medido, una distribución del efecto estandarizado representada por 999 cuantiles, entrenada con pérdida pinball (quantile loss).

Es relevante porque aborda un cuello de botella real en genómica funcional: los cribados CRISPR en células T son caros y solo cubren una fracción del genoma. FuncMap permite extrapolar resultados a partir de un piloto, con intervalos de confianza del 90 % y puntuaciones de hit en ambas direcciones. El corpus de entrenamiento son 146 cribados en células T procedentes de 33 estudios publicados (95 humanos, 40 de ratón, 11 de rata), con 1,24 millones de efectos gen-por-cribado armonizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo tabular de in-context learning (base `nvidia/Kumo-Tabular` large) con modulo H de codificacion de metadatos y evidencia genica; adaptadores LoRA rank 8 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (episodios de entrenamiento con 10 a 1.000 genes medidos y hasta 512 genes de consulta) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada tabular y evidencia textual via `NeuML/pubmedbert-base-embeddings`) |
| Licencia | MIT (pesos FuncMap); base `nvidia/Kumo-Tabular` bajo OpenMDW 1.1; encoder de texto bajo Apache 2.0 |
| Formato de pesos | safetensors (`funcmap_h.safetensors`) + `config.json`; el modelo base no se incluye y se descarga en el primer uso |

## Arquitectura y entrenamiento

FuncMap se compone de dos piezas. Por un lado, el modulo H, que recibe como entrada los genes medidos del nuevo cribado tratados como ejemplos en contexto de un modelo tabular: cada gen es una fila cuyas features son sus efectos en cribados previos de la base de datos, resumenes de esos efectos ponderados por similitud entre cribados, y evidencia a nivel de gen (texto, ontologia, interacciones, dependencias y embeddings de proteina). Los metadatos del cribado entran mediante embeddings aprendidos de columna y de tarea. El modulo H emite, para cada gen no medido, una distribucion de su efecto estandarizado en 999 cuantiles, entrenada con perdida pinball. Por otro lado, los adaptadores LoRA (rango 8, dropout 0,1; 0,3 en entradas de cribados previos) se aplican sobre el modelo base tabular, con encoders de evidencia de 1.024 dimensiones y tasa de aprendizaje 3e-4 para adaptadores y modulo H.

El entrenamiento usa 146 cribados funcionales en celulas T de 33 estudios (95 humanos, 40 de raton, 11 de rata), 1,24 millones de efectos gen-por-cribado armonizados de modo que un valor positivo indica que el gen promueve la lectura. Los episodios muestrean un cribado, entre 10 y 1.000 de sus genes como medidos y hasta 512 como consultas, restringiendo los datos previos a otros estudios. La configuracion se selecciono con una busqueda fractional-factorial de 16 puntos y el paso de parada (250 de un schedule de 2.000) sobre estudios de validacion interna; los pesos liberados se reentrenaron sobre los 33 estudios con esa configuracion. En los cinco estudios de validacion interna (Arce 2025, Carnevale 2022, Henriksson 2019, Schmidt 2022, Umhoefer 2026) el modelo seleccionado alcanzo Spearman 0,159 y AUROC de hit 0,801, frente a 0,155 y 0,795 antes de entrenar.

## Capacidades

- Prediccion del efecto estandarizado de genes no medidos en un cribado funcional de celulas T, con intervalo del percentil 5 al 95.
- Puntuacion de hits enriquecidos (q95 + 0,25·w) y depletados (−q05), y puntuacion de hit en cualquier direccion (max(q95, −q05) + 0,25·w), donde w = q95 − q05.
- In-context learning tabular: acepta de 10 a 1.000 genes medidos como ejemplos en contexto en cada inferencia.
- Incorporacion de metadatos del cribado (columna y tarea) y de evidencia multi-modal por gen (texto, ontologia, interacciones, dependencias, embeddings de proteina).
- Salida distribucional calibrada (999 cuantiles) que permite cuantificar incertidumbre, no solo un punto estimado.
- No soporta tool calling, agentes, vision ni audio: es un modelo tabular de dominio biologico especifico.

## Casos de uso

- Priorizacion de genes en cribados CRISPR de celulas T: a partir de un piloto con al menos diez genes medidos, FuncMap puntua el resto del panel y permite seleccionar candidatos para validacion experimental, reduciendo el coste de un cribado completo.
- Diseno de cribados parciales: planificar que subconjunto de genes medir primero para maximizar la calidad de la extrapolacion, usando los intervalos de confianza como criterio de cobertura.
- Reanalisis de cribados publicados: dado un cribado con cobertura incompleta, completar los genes no medidos apoyandose en los 146 cribados del corpus y obtener puntuaciones de hit comparables.
- Busqueda de hits depletados (esencialidad) en celulas T: la puntuacion de deplecion (−q05) permite ordenar genes candidatos a esencialidad en el contexto del cribado, util para estudios de dependencia.
- Triaje antes de experimentos de seguimiento: usar el intervalo del 90 % para descartar genes con prediccion incierta y concentrar recursos en los de mayor score y menor anchura de intervalo.
- Integracion en pipelines bioinformaticos: el paquete `sdm` descarga el modelo base en el primer uso y el checkpoint se distribuye como safetensors, lo que facilita su incorporacion en flujos de analisis existentes.
- Estudio de transferencia entre estudios y especies: el corpus incluye cribados humanos, de raton y de rata, lo que permite explorar predicciones en nuevos estudios dentro del dominio de celulas T.

## Benchmarks y rendimiento

Evaluacion del paper con modelos leave-one-study-out (cada estudio predicho por un modelo que nunca lo vio; cinco ejecuciones con genes medidos redibujados; se muestra la media). AUROC de hit para hits enriquecidos y depletados puntuados por separado.

| Escenario | Genes medidos | Spearman del efecto predicho | AUROC hit enriquecido | AUROC hit depletado |
|---|---|---|---|---|
| Genes no vistos de un cribado conocido | 80 % del cribado (max. 1.000) | 0,39 | 0,83 | 0,88 |
| Nuevo cribado en un estudio conocido | 10 / 50 | 0,26 / 0,35 | 0,77 / 0,82 | 0,84 / 0,87 |
| Nuevo estudio | 10 / 50 | 0,17 / 0,21 | 0,69 / 0,72 | 0,78 / 0,80 |

Validacion interna del checkpoint liberado (cinco estudios): Spearman 0,159 y AUROC de hit 0,801, frente a 0,155 y 0,795 sin entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 0,2 GB (adaptadores LoRA y configuracion), pero el modelo base `nvidia/Kumo-Tabular` se descarga aparte y su huella no se especifica.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el paquete `sdm` (descarga el modelo base en el primer uso); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo tabular de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de prediccion de cribados funcionales en celulas T con in-context learning tabular. La comparativa con alternativas de la misma categoria queda como no disponible.

## Limitaciones y advertencias

- El corpus son cribados en celulas T, mayoritariamente CRISPR knockout. Otros tipos celulares y readouts distintos a los del corpus quedan fuera de lo que el modelo ha visto.
- Los cribados de ganancia de funcion (CRISPRa, knock-in, sobreexpresion) se aceptan pero se predijeron cerca del azar en el benchmark.
- No soporta menos de 10 genes medidos; el entrenamiento uso entre 10 y 1.000.
- Solo predice genes medidos en al menos un cribado previo del corpus.
- No apto para uso clinico ni diagnostico.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las predicciones son estimaciones estadisticas con incertidumbre; los intervalos del 90 % deben interpretarse como tal y no como garantias.
- Sesgos conocidos: la composicion del corpus (predominio humano y de knockout) puede sesgar las predicciones hacia ese tipo de experimentos.
- Restricciones de licencia: los pesos FuncMap son MIT, pero el modelo base `nvidia/Kumo-Tabular` esta bajo OpenMDW 1.1 y el encoder de texto bajo Apache 2.0; el uso comercial debe respetar esas condiciones.
- El modelo base no se incluye en el repo; la primera ejecucion requiere descarga y conexion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ymao17/funcmap
- Dataset de entrenamiento: https://huggingface.co/datasets/ymao17/TFuncDB
- Modelo base: https://huggingface.co/nvidia/Kumo-Tabular
- Encoder de texto: https://huggingface.co/NeuML/pubmedbert-base-embeddings
- Paper: Mao et al., 2026, "Predicting T Cell Functions Beyond the Transcriptome" (preprint; sin URL en la informacion disponible)
- Codigo y uso: repositorio GitHub `TFuncDB` (sin URL en la informacion disponible)
