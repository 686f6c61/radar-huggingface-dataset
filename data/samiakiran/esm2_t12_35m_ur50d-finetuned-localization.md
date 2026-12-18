# samiakiran/esm2_t12_35M_UR50D-finetuned-localization

## Resumen

`samiakiran/esm2_t12_35M_UR50D-finetuned-localization` es un modelo de lenguaje de proteínas derivado de ESM-2 (Evolutionary Scale Modeling 2), la familia de modelos de Meta AI para representación y predicción de secuencias de proteínas. En concreto, parte del checkpoint base `esm2_t12_35M_UR50D` (12 capas, aproximadamente 35 millones de parámetros, entrenado sobre secuencias de la base de datos UniRef50) y ha sido ajustado (fine-tuning) por el usuario samiakiran para una tarea de localización subcelular de proteínas.

El modelo tiene 33.501.375 parámetros según los metadatos del Hub y se distribuye en formato safetensors con un tamaño de repositorio de 0,5 GB. Es un modelo de propósito muy específico, publicado con visibilidad mínima (3 descargas, 0 likes) y sin model card descriptiva, licencia declarada ni idiomas especificados, lo que limita su reproducibilidad y su uso en producción.

Su relevancia es acotada: sirve como ejemplo de fine-tuning de ESM-2 para tareas de anotación funcional de proteínas, pero no constituye un modelo de referencia ni cuenta con documentación que permita evaluar su calidad frente a alternativas consolidadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM-2 (transformer de proteínas con atención, variante t12 de 12 capas) |
| Parametros totales | 33.501.375 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ESM-2 t12 admite secuencias de hasta 512 residuos en su configuración estándar, no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de secuencias de aminoácidos, no de texto natural) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en ESM-2, un transformer encoder preentrenado con un objetivo de masked language modeling sobre secuencias de proteínas. La variante `t12_35M_UR50D` corresponde a 12 capas de transformer, dimensión de embedding de 480 y 20 cabezas de atención, con aproximadamente 35 millones de parámetros, entrenada sobre UniRef50. El ajuste posterior por parte de samiakiran se orienta a la tarea de localización subcelular, aunque no se documenta el conjunto de datos, el procedimiento de entrenamiento, la función de pérdida ni el número de épocas.

No hay información sobre si se empleó RLHF, DPO, validación cruzada, ni sobre la composición exacta del dataset de fine-tuning. Tampoco se confirma qué cabeza de clasificación o estrategia de pooling se añadió sobre el encoder. La ausencia de model card impide verificar si el ajuste se realizó con los pesos congelados o con fine-tuning completo.

## Capacidades

- Extracción de representaciones (embeddings) de secuencias de proteínas a partir del encoder ESM-2 subyacente.
- Clasificación de localización subcelular de proteínas, presumiblemente como tarea principal del fine-tuning (no documentada explícitamente).
- Procesamiento de secuencias de aminoácidos en formato FASTA mediante el tokenizador de ESM.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de texto natural.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Anotación de localización subcelular en pipelines de bioinformática: el modelo puede integrarse en un flujo que reciba secuencias FASTA y devuelva una predicción de compartimento celular, útil para priorizar experimentos de validación.
- Filtrado previo en estudios de proteómica: usar las predicciones como señal débil para descartar o priorizar candidatos antes de análisis más costosos (espectrometría, microscopía).
- Generación de embeddings para clustering funcional: aprovechar el encoder ESM-2 subyacente para agrupar proteínas por similitud de representación en análisis exploratorios.
- Prototipado académico de fine-tuning de ESM-2: sirve como plantilla para investigadores que quieran replicar el ajuste sobre otras tareas de anotación funcional.
- Enriquecimiento de bases de datos internas: añadir una columna de localización predicha a catálogos de proteínas propias, siempre que se valide contra datos experimentales.
- Docencia y demostraciones: ejemplo didáctico de cómo adaptar un modelo de lenguaje de proteínas a una tarea supervisada concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 134 MB solo para pesos (33,5 M de parámetros × 4 bytes), más activaciones; en la práctica cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en FP16/BF16: aproximadamente 67 MB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está claramente sobredimensionado para hardware de gama alta.
- Cabe en GPU consumer y también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la librería `transformers` de Hugging Face con `EsmModel`/`EsmForSequenceClassification`, o el paquete `fair-esm` de Meta. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no son adecuados para modelos ESM).
- Latencia y throughput estimados: no disponibles; para secuencias de hasta 512 residuos en GPU consumer se espera latencia de milisegundos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samiakiran/esm2_t12_35M_UR50D-finetuned-localization | 33,5 M | No disponible | Localización subcelular | No disponible | Hugging Face (3 descargas) |
| facebook/esm2_t12_35M_UR50D | 35 M | 512 residuos (config. estándar) | Representación general de proteínas | MIT (según model card oficial) | Hugging Face, ampliamente usado |
| facebook/esm2_t33_650M_UR50D | 650 M | 512 residuos (config. estándar) | Representación general de proteínas | MIT (según model card oficial) | Hugging Face |
| Rostlab/prot_bert | ~420 M | 1024 residuos | Representación de proteínas | Academic/Research (verificar) | Hugging Face |

El modelo aquí descrito es una adaptación específica de ESM-2 t12; sus alternativas directas son el checkpoint base de Meta (sin fine-tuning) y variantes de mayor tamaño de la misma familia. La falta de licencia y de benchmarks impide una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Ausencia total de model card: no se documenta el dataset de fine-tuning, la métrica objetivo, el procedimiento de validación ni el rendimiento esperado.
- Licencia no declarada: no se puede asumir uso comercial permitido; conviene contactar con el autor o tratar el modelo como no apto para producción.
- Riesgo de sobreajuste y de sesgo de dominio: al desconocerse el conjunto de entrenamiento, las predicciones pueden no generalizar a organismos o tipos de proteínas distintos de los usados en el ajuste.
- Riesgo de alucinación en el sentido de predicciones confiadas pero incorrectas: sin métricas publicadas no hay forma de calibrar la fiabilidad.
- Longitud de contexto no confirmada: ESM-2 t12 está limitado a 512 residuos en su configuración estándar; proteínas más largas requerirán truncamiento o estrategias de segmentación.
- Visibilidad mínima (3 descargas, 0 likes): no hay evidencia de uso comunitario ni de revisión por pares.
- No apto para tareas distintas de la localización subcelular sin reentrenamiento o validación previa.
- El pipeline no está declarado en el Hub, lo que puede complicar la carga automática con `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samiakiran/esm2_t12_35M_UR50D-finetuned-localization
- Checkpoint base ESM-2 t12 35M: https://huggingface.co/facebook/esm2_t12_35M_UR50D
- Repositorio oficial de ESM (Meta AI): https://github.com/facebookresearch/esm
- Paper ESM-2 (Lin et al., 2023): https://www.science.org/doi/10.1126/science.ade2574
