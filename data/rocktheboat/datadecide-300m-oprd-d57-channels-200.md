# RockTheBoat/DataDecide-300M-OPRD-D57-CHANNELS-200

## Resumen

DataDecide-300M-OPRD-D57-CHANNELS-200 es un checkpoint experimental de destilación de conocimiento (on-policy knowledge distillation, OPRD) sobre el modelo base allenai/DataDecide-dolma1_7-300M, publicado por el usuario RockTheBoat en Hugging Face. Se trata de una ejecución de investigación interna (`link06_d57-channels run`) que parte del paso 42500 con semilla `seed-default` y utiliza como profesor el paso 45787 de la misma familia de modelos. Los pesos se han convertido a la arquitectura Llama para maximizar la compatibilidad con el ecosistema estándar de inferencia y entrenamiento.

El modelo tiene aproximadamente 371 millones de parámetros en los pesos almacenados y ocupa 0,7 GB en el repositorio. El entrenamiento empleó tamaño de lote 64 y una tasa de aprendizaje máxima de 2e-05, con el objetivo de reducir la pérdida de entropía cruzada (NLL) en el conjunto de validación Dolma. El resultado reportado es una NLL final de 2.3538627 frente a 2.3606719 del modelo de partida, lo que supone una mejora marginal pero medible.

Su relevancia actual es limitada desde el punto de vista de producto: no tiene descargas ni interacciones, carece de licencia definida y se enmarca en experimentos de investigación sobre estrategias de datos y destilación (DataDecide). Resulta útil como referencia para investigadores que estudien cómo varía la pérdida con recetas alternativas de destilación, pero no está pensado como base para aplicaciones en producción ni soporta, según la información disponible, capacidades conversacionales o de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, pesos convertidos) |
| Parametros totales | 371.491.840 (≈371 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | allenai/DataDecide-dolma1_7-300M |
| Tamaño del repositorio | 0,7 GB |
| Paso de entrenamiento | 200 (checkpoint experimental) |

## Arquitectura y entrenamiento

El modelo adopta la arquitectura Llama de transformer decoder-only, derivada de la familia DataDecide-dolma1_7-300M. Los pesos fueron convertidos a esa arquitectura tras el proceso de destilación, según indica explícitamente la model card, lo que permite cargarlo con implementaciones estándar (transformers, vLLM, etc.) siempre que la versión de configuración coincida con la del checkpoint base.

El entrenamiento es una ejecución experimental de destilación on-policy (OPRD) denominada `link06_d57-channels`, realizada a partir del paso 42500 con semilla `seed-default` y usando como modelo profesor el paso 45787-seed-default. Se empleó tamaño de lote 64 y tasa de aprendizaje máxima de 2e-05, sin que la información disponible especifique número de tokens, composición del dataset ni uso de RLHF o DPO. El único resultado reportado es la pérdida NLL en validación Dolma, que pasa de 2.3606719 a 2.3538627 tras 200 pasos adicionales. El código de entrenamiento se enlaza en el repositorio `adamo1139/OPRD-Link`, rama con commit `dca9246`, directorio `olmicro`.

## Capacidades

- Generación de texto en modo modelo base (no instruido, sin ajuste conversacional documentado).
- Modelado de lenguaje y cálculo de perplejidad, orientado a evaluación experimental.
- Entrenamiento por destilación de conocimiento, según las etiquetas `knowledge-distillation` y `oprd`.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de agente, razonamiento multi-paso o modo thinking: no disponibles.
- Capacidades multilingües: no documentadas.
- Capacidades de visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Evaluación comparativa de recetas de destilación: el checkpoint sirve como punto de control intermedio (paso 200 sobre el paso 42500) para medir cómo evoluciona la NLL en Dolma frente al modelo base, lo que permite a equipos de investigación validar sus variantes `link`, canales (`D57-CHANNELS`) y semillas.
- Investigación en DataDecide: los experimentos DataDecide estudian la relación entre composición de datos y rendimiento a escala de 300 M; este modelo aporta una receta registrada con métricas reproducibles para análisis estadístico del olvido catastrófico.
- Reproducción de experimentos OPRD: el enlace al código (`olmicro`) y la configuración de entrenamiento (lote 64, LR 2e-05) permiten reproducir o extender la ejecución en entornos de investigación con GPUs modestas (un solo A100 o incluso GPUs consumer con medios precisión).
- Análisis de olvido/deriva durante destilación: comparar las salidas del modelo tras 200 pasos con las del modelo base permite cuantificar cambios en distribución de probabilidades y deriva en áreas específicas del vocabulario.
- Pipeline de investigación de destilación on-policy: el checkpoint puede usarse como punto inicial para experimentos posteriores de destilación incremental, ya que se suministra el estado intermedio y el profesor original (paso 45787).
- Validación de conversión de pesos entre arquitecturas: al haberse convertido los pesos a Llama, este repositorio sirve para probar scripts de conversión y de carga en librerías estándar.

## Benchmarks y rendimiento

| Metricas | Modelo | Modelo base |
|---|---|---|
| Dolma held-out NLL | 2.3538627 | 2.3606719 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en fp16/bf16, los 371 M de parámetros ocupan aproximadamente 0,74 GB de pesos, más overhead de activaciones y caché KV; se estima un uso real de entre 1,5 y 2,5 GB según longitud de secuencia.
- Cuantizaciones posibles: al ser un modelo de 371 M y estar en safetensors, caben cuantizaciones de 8 bits, 4 bits (GPTQ/AWQ) y GGUF/llama.cpp, aunque no hay versiones pre-cuantizadas publicadas ni datos de calidad.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4070, RTX 4090, A10, L4). En una RTX 4090 el modelo cabe holgadamente y el cuello de botella estará en la longitud de secuencia.
- Cabe en GPU consumer: sí, prácticamente en cualquier GPU con 4 GB o más, e incluso en CPU con llama.cpp para inferencia puntual.
- Opciones de despliegue: transformers (PyTorch), vLLM, TGI, llama.cpp u Ollama, siempre que la arquitectura convertida coincida con la configuración esperada.
- Latencia y throughput: no disponibles; al no haber datos publicados no se puede estimar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RockTheBoat/DataDecide-300M-OPRD-D57-CHANNELS-200 | ~371 M | no disponible | no disponible | HF, 0 descargas | Checkpoint experimental de destilación |
| allenai/DataDecide-dolma1_7-300M | ~300 M | no disponible | no disponible (licencia de DataDecide) | HF público | Modelo base original de la familia DataDecide |
| Otros modelos de 300-400 M (p. ej. Qwen2.5-0.5B) | variable (hasta ~500 M) | no disponible en el contexto | variable | HF público | Alternativa generalista pero no específicamente alineada con DataDecide |

La información disponible no incluye benchmarks publicados para los modelos comparables, por lo que no es posible establecer una comparativa numérica de rendimiento.

## Limitaciones y advertencias

- Licencia no especificada en el repositorio: no se puede asumir uso comercial; conviene consultar la licencia del modelo base `allenai/DataDecide-dolma1_7-300M` antes de cualquier uso.
- Modelo base (no instruido): no está ajustado para diálogo, herramientas ni agentes; las capacidades conversacionales o de razonamiento estructurado no están documentadas.
- Riesgo de alucinación: al ser un modelo de 371 M entrenado mayoritariamente sobre datos Dolma, la fidelidad factual será baja y el riesgo de alucinación, alto.
- Sesgos: no se detalla composición de los datos de entrenamiento ni análisis de sesgo; los sesgos presentes en Dolma y en el modelo base no han sido cuantificados.
- Idiomas: no consta la cobertura multilingüe; es esperable un predominio del inglés, en línea con Dolma.
- Checkpoint experimental de paso 200: no representa un punto final de entrenamiento y sus métricas son únicamente la NLL de Dolma; no se han evaluado capacidades de razonamiento, código ni matemáticas.
- Sin benchmarks ni métricas de producto publicadas; no recomendado para producción.
- La conversión a arquitectura Llama puede introducir diferencias de configuración que es necesario revisar al cargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D57-CHANNELS-200
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Código de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/dca9246/olmicro
