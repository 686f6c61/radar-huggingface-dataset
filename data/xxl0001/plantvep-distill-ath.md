# xxl0001/PlantVEP-Distill-Ath

## Resumen

PlantVEP-Distill-Ath es un modelo de lenguaje de ADN para *Arabidopsis thaliana* (referencia TAIR10) publicado por el usuario xxl0001 en Hugging Face. Se trata de un backbone PlantCaduceus-l28 (familia Caduceus, basada en SSM/Mamba con compartición de parámetros entre hebra directa y reverso-complementaria) destilado mediante el marco PlantVEP-Distill a partir de un ensamblado de modelos fundacionales genómicos de plantas. El modelo puntúa ventanas de referencia de 512 pb sin enmascarar en una sola pasada hacia adelante: el log-likelihood ratio por posición, LLR = logP(alt) - logP(ref), actúa como puntuación de efecto de variante (VEP), donde valores más bajos indican variantes más disruptivas.

Con 112.107.264 parámetros en FP32 y un repositorio de 0,4 GB, es un modelo de tamaño medio orientado a inferencia genómica, no a generación de texto. Su relevancia radica en que ofrece una alternativa destilada y ligera frente a ensamblados de modelos genómicos de mayor coste computacional para la priorización de variantes en genética de plantas, con licencia Apache 2.0 y pesos en safetensors. El modelo no tiene descargas ni likes registrados en el momento de la consulta, lo que sugiere un artefacto de investigación recién publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Caduceus (SSM/Mamba con compartición de parámetros reverso-complementaria, `modeling_rcps.py`) |
| Parametros totales | 112.107.264 (FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 pb (ventanas de referencia de 512 pares de bases) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponible (modelo de secuencias de ADN, vocabulario de bases a/c/g/t) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32), con código Python personalizado (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Caduceus, un transformer de estado espacial (SSM) con compartición de parámetros entre la hebra directa y la reverso-complementaria (reverse-complement parameter sharing, implementado en `modeling_rcps.py`). El tokenizador usa un vocabulario de base única (a/c/g/t), lo que permite puntuar cualquier secuencia de ADN sin tokenización de k-mers. La longitud de contexto documentada es de 512 pb, coherente con el uso previsto de puntuación de ventanas de referencia.

El entrenamiento corresponde a un proceso de destilación con el marco PlantVEP-Distill: el backbone PlantCaduceus-l28 (modelo base `kuleshov-group/PlantCaduceus_l28`) se destila a partir de un ensamblado de modelos fundacionales genómicos de plantas. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF/DPO; estos datos figuran como no disponibles. La innovación técnica destacable es el cálculo directo del efecto de variante mediante LLR por posición en una sola pasada, sin necesidad de enmascarar la posición evaluada.

## Capacidades

- Puntuación de efecto de variante (VEP) en *Arabidopsis thaliana*: calcula LLR = logP(alt) - logP(ref) por posición sobre ventanas de 512 pb.
- Modelado de lenguaje de ADN con pipeline `fill-mask` y tokenizador de base única (a/c/g/t).
- Inferencia en una sola pasada hacia adelante sobre ventanas de referencia sin enmascarar.
- Compartición de parámetros reverso-complementaria, lo que aporta invariancia frente a la orientación de la hebra.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no aplica (modelo de secuencias genómicas, no de texto natural).

## Casos de uso

- Priorización de variantes en genética de plantas: dado un conjunto de variantes candidatas en *Arabidopsis thaliana*, el modelo puntúa cada alelo alternativo frente a la referencia TAIR10 mediante el LLR y ordena las variantes por disruptividad potencial (LLR más bajo = más disruptivo).
- Análisis de variantes en regiones reguladoras: al puntuar ventanas de 512 pb sin enmascarar, puede evaluar variantes en promotores y elementos cis-reguladores donde los predictores basados en codificación proteica tienen poca cobertura.
- Filtrado previo en pipelines de secuenciación: integrado como paso de scoring en un pipeline bioinformático para reducir el número de variantes que pasan a validación experimental o a análisis funcional más costoso.
- Investigación en genómica funcional: comparación de la distribución de LLR entre poblaciones o ecotipos para identificar regiones bajo selección.
- Evaluación comparativa de modelos genómicos: al ser un artefacto destilado, sirve como referencia ligera para comparar frente al ensamblado original en términos de coste y fidelidad de ranking.
- Docencia y prototipado en bioinformática: su tamaño (112 M de parámetros, 0,4 GB) permite ejecutarlo en una GPU de consumo (probado en RTX 4090) para experimentos de puntuación de variantes sin infraestructura de clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,45 GB para los pesos en FP32 (112 M de parámetros); con activaciones y overhead de PyTorch, el consumo real será de alrededor de 1-2 GB para lotes pequeños.
- GPU recomendadas: el autor indica que se ha probado en una NVIDIA RTX 4090; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM es suficiente (por ejemplo, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna con 4 GB o más de VRAM.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (probado con Python 3.8, PyTorch 2.2.x, Transformers 4.38.x y Mamba-SSM 1.2.x). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al requerir código personalizado y Mamba-SSM, estas opciones no están garantizadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlantVEP-Distill-Ath (este) | 112.107.264 | 512 pb | VEP / fill-mask en ADN de *A. thaliana* | Apache 2.0 | Hugging Face (`xxl0001/PlantVEP-Distill-Ath`) |
| PlantCaduceus_l28 (modelo base) | No disponible en la informacion proporcionada | No disponible | Modelo fundacional de ADN de plantas (Caduceus) | No disponible en la informacion proporcionada | Hugging Face (`kuleshov-group/PlantCaduceus_l28`) |
| Ensamblado de modelos genómicos de plantas (origen de la destilación) | No disponible | No disponible | Puntuación de variantes | No disponible | No disponible |

El modelo base PlantCaduceus_l28 es el punto de partida directo de la destilación; este artefacto se presenta como una versión destilada y ligera del mismo. No se dispone de datos de parámetros, contexto ni licencia del modelo base en la información proporcionada, por lo que la comparativa cuantitativa queda limitada a la relación de destilación declarada.

## Limitaciones y advertencias

- Especie única: el modelo está especializado en *Arabidopsis thaliana* (TAIR10); su uso en otras especies no está documentado.
- Contexto limitado a 512 pb: no puede modelar dependencias de largo alcance más allá de esa ventana.
- Requiere código personalizado (`trust_remote_code=True`) y la dependencia Mamba-SSM, lo que añade riesgo de seguridad y complejidad de despliegue en producción.
- No se documentan datos de entrenamiento, composición del dataset ni evaluación de sesgos; no es posible valorar la cobertura de regiones repetitivas o de baja complejidad.
- Riesgo de alucinación en el sentido de puntuaciones LLR poco calibradas fuera de la distribución de entrenamiento; no hay benchmarks publicados que respalden la calibración.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `kuleshov-group/PlantCaduceus_l28`, cuya licencia no está disponible en la información proporcionada.
- Artefacto sin descargas ni likes: no hay evidencia de uso comunitario ni de validación independiente.
- No es un modelo de chat ni de generación de texto natural; no debe emplearse para tareas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/xxl0001/PlantVEP-Distill-Ath
- Modelo base: https://huggingface.co/kuleshov-group/PlantCaduceus_l28
