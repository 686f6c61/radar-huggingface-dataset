# xxl0001/PlantVEP-Distill-Maize

## Resumen

PlantVEP-Distill-Maize es un modelo de lenguaje de ADN especializado en el genoma de referencia del maíz (Zea mays, B73 RefGen v5), desarrollado por el usuario xxl0001. Se trata de un backbone PlantCaduceus-l28 inicializado a partir de PlantVEP-Distill-Ath y destilado sobre el genoma de referencia del maíz mediante el marco PlantVEP-Distill, a partir de un ensamble de modelos fundacionales genómicos de plantas.

El modelo puntúa ventanas de referencia de 512 pb sin enmascarar en un único pase forward; el log-likelihood ratio por posición LLR = logP(alt) - logP(ref) se utiliza como puntuación de efecto de variante (variant effect score), donde valores más bajos indican mayor disruptividad. Es relevante para tareas de predicción de efectos de variantes en genómica vegetal, un ámbito donde los modelos de lenguaje de ADN específicos de especie son escasos.

Cuenta con 112.107.264 parámetros en pesos FP32 (112.107.280 según metadatos del Hub), un tamaño de repositorio de 0,4 GB y licencia Apache 2.0. La arquitectura Caduceus incorpora compartición de parámetros reverse-complement.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Caduceus (PlantCaduceus-l28) con compartición de parámetros reverse-complement |
| Parámetros totales | 112.107.264 (112.107.280 según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 pb (ventanas de referencia) |
| Tipos de cuantización | No disponible (pesos publicados en FP32) |
| Idiomas soportados | No aplica (secuencias de ADN; vocabulario de bases a/c/g/t) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Caduceus, un backbone de tipo SSM (state space model) con compartición de parámetros reverse-complement, implementado en los ficheros `configuration_caduceus.py`, `modeling_caduceus.py` y `modeling_rcps.py`. El tokenizador utiliza un vocabulario de base única (a/c/g/t).

El entrenamiento consiste en destilación sobre el genoma de referencia del maíz (Zea mays, B73 RefGen v5) a partir de un ensamble de modelos fundacionales genómicos de plantas, usando el marco PlantVEP-Distill. El modelo se inicializa desde PlantVEP-Distill-Ath. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica destacable es la compartición de parámetros reverse-complement, que permite al modelo procesar de forma coherente ambas hebras del ADN, junto con la estrategia de destilación desde un ensamble de modelos fundacionales para obtener un modelo específico de especie.

## Capacidades

- Puntuación de ventanas de referencia de ADN de 512 pb sin enmascarar en un único pase forward.
- Cálculo de log-likelihood ratio por posición (LLR = logP(alt) - logP(ref)) como puntuación de efecto de variante.
- Predicción de efectos de variantes genómicas en el genoma del maíz (Zea mays, B73 RefGen v5).
- Modelado de lenguaje enmascarado (pipeline fill-mask) sobre secuencias de ADN con vocabulario a/c/g/t.
- Procesamiento coherente de ambas hebras mediante compartición de parámetros reverse-complement.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica a secuencias de ADN).

## Casos de uso

- Predicción de efectos de variantes en maíz: dado un SNP o variante en una ventana de 512 pb, el modelo calcula el LLR por posición para priorizar variantes potencialmente disruptivas en programas de mejora genética.
- Anotación funcional de variantes en estudios de asociación (GWAS): usar la puntuación LLR como característica adicional para filtrar variantes candidatas en regiones no codificantes del genoma del maíz.
- Priorización de variantes en pipelines de genómica vegetal: integrar el modelo en flujos de análisis para ordenar variantes por probabilidad de impacto funcional antes de validación experimental.
- Investigación en modelos fundacionales de ADN específicos de especie: servir como punto de partida o referencia para destilar modelos en otras especies de plantas usando el marco PlantVEP-Distill.
- Evaluación comparativa de arquitecturas SSM en genómica: utilizar el backbone Caduceus con compartición reverse-complement como baseline en experimentos de modelado de lenguaje de ADN.
- Análisis de secuencias reguladoras en el genoma del maíz: puntuar ventanas de 512 pb para detectar regiones con patrones de probabilidad anómalos que puedan indicar elementos funcionales.
- Desarrollo de herramientas de apoyo a la edición génica: estimar el impacto de ediciones puntuales mediante el LLR antes de diseñar experimentos de edición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,45 GB solo para pesos (112 M de parámetros × 4 bytes), más memoria para activaciones y overhead; el repositorio ocupa 0,4 GB.
- GPU recomendadas: el autor indica que el modelo fue probado en una NVIDIA RTX 4090 con Python 3.8, PyTorch 2.2.x, Transformers 4.38.x y Mamba-SSM 1.2.x.
- Cabe en GPU consumer: sí, dado el tamaño reducido de parámetros (112 M) y el formato FP32.
- Opciones de despliegue: la model card muestra uso con `transformers` (`AutoModel.from_pretrained` con `trust_remote_code=True`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; la dependencia de Mamba-SSM 1.2.x y código personalizado condiciona el despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlantVEP-Distill-Maize | 112 M | 512 pb | Efecto de variantes en maíz (fill-mask) | Apache 2.0 | Hugging Face |
| PlantVEP-Distill-Ath | No disponible | No disponible | Modelo base del que se inicializa | No disponible | Hugging Face (referenciado como base_model) |
| Otros modelos genómicos de plantas del ensamble PlantVEP-Distill | No disponible | No disponible | Modelos fundacionales genómicos de plantas | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en el genoma de referencia del maíz (Zea mays, B73 RefGen v5); su uso en otras especies o variedades no está validado.
- La longitud de contexto está limitada a ventanas de 512 pb, lo que restringe el análisis a regiones locales.
- El modelo requiere `trust_remote_code=True` y código personalizado (`configuration_caduceus.py`, `modeling_caduceus.py`, `modeling_rcps.py`), lo que implica revisar el código antes de ejecutarlo en producción.
- Depende de Mamba-SSM 1.2.x, lo que puede complicar la integración en entornos con versiones distintas.
- No se han publicado benchmarks ni métricas de validación en la información disponible, por lo que el rendimiento real en tareas downstream no está cuantificado.
- Riesgo de alucinación en el sentido de puntuaciones LLR no calibradas: no hay información sobre calibración de las probabilidades.
- El modelo tiene 0 descargas y 0 likes en el Hub, lo que indica ausencia de validación por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de validación externa desaconseja su uso en producción sin evaluación propia.
- No se dispone de información sobre sesgos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/xxl0001/PlantVEP-Distill-Maize
- Modelo base: https://huggingface.co/xxl0001/PlantVEP-Distill-Ath
