# psychometrics-ai/seedling-124m-mamba-seed2026

## Resumen

seedling-124m-mamba-seed2026 es un modelo de generacion de texto de 124 millones de parametros publicado por psychometrics-ai dentro de la suite Seedling. Por el nombre del repositorio y la nomenclatura, se trata de un modelo basado en arquitectura Mamba (state space model, SSM) y no en un transformer clasico, aunque la model card no lo confirma de forma explicita. El identificador incluye "seed2026", lo que sugiere que forma parte de un conjunto de ejecuciones de entrenamiento con distinta semilla de inicializacion, orientadas a estudios de reproducibilidad o de variabilidad de entrenamiento.

El modelo esta etiquetado para generacion de texto en ingles (`language: en`) y se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones significativas. Su relevancia ahora mismo es limitada: la model card indica "Training in progress; the model card will be added when training finishes", es decir, el autor declara que el entrenamiento sigue en curso y que la documentacion se completara al terminar. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y ocupa 12,5 GB, un tamano desproporcionado para 124M de parametros que probablemente refleja checkpoints intermedios o artefactos de entrenamiento acumulados.

No hay informacion publicada sobre dataset, hiperparametros, longitud de contexto ni resultados de evaluacion. Cualquier dato de esa naturaleza debe considerarse no disponible hasta que el autor publique la model card definitiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (state space model), segun la nomenclatura del repositorio; no confirmado en la model card |
| Parametros totales | 124 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio usa `transformers`; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La denominacion "mamba" apunta a una arquitectura de space state model con tiempo continuo discretizado y parametrizacion selectiva, alternativa a la atencion cuadratica de los transformers, con coste de inferencia lineal en la longitud de secuencia. Sin embargo, la model card no proporciona detalles sobre el numero de capas, dimension del estado interno (`d_state`), expansion factor, ni sobre si se trata de Mamba puro o de una variante hibrida con capas de atencion. El tag `transformers` indica integracion con la libreria de Hugging Face, presumiblemente mediante la implementacion de Mamba disponible en la misma.

Respecto al entrenamiento, la unica informacion disponible es que sigue en curso. No se especifica el numero de tokens, la composicion del corpus, la presencia de datos filtrados o deduplicados, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO. El sufijo "seed2026" sugiere una configuracion experimental con semilla fijada, pero no hay documentacion que desarrolle el proposito del experimento.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento basico a escala de 124M de parametros: capacidad limitada por el tamano, sin datos de evaluacion que la cuantifiquen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multipaso: no disponible.
- Capacidades multilingues: solo ingles segun el tag de idioma.
- Modo de razonamiento explicito o vision: no disponible.
- Capacidades especiales: no se documenta ninguna.

## Casos de uso

- Prototipado de pipelines de generacion en Hugging Face: el modelo se puede cargar con `transformers` y sirve para validar integraciones de inferencia antes de pasar a modelos mayores, dado su bajo coste de memoria en precision completa.
- Investigacion sobre arquitecturas SSM: util como punto de partida para comparar el comportamiento de Mamba frente a transformers pequenos en tareas de generacion controlada.
- Estudios de reproducibilidad y varianza de entrenamiento: el sufijo de semilla permite analizar la dispersion de resultados entre ejecuciones si el autor publica la serie completa de la suite Seedling.
- Generacion de texto auxiliar en entornos con recursos muy limitados: 124M de parametros caben en CPU y en GPUs de gama baja, lo que permite experimentos de bajo coste.
- Base para ajuste fino sobre dominios acotados: el tamano reducido facilita el fine-tuning en una sola GPU consumer, siempre que se confirme la compatibilidad practica de la arquitectura Mamba con las herramientas de entrenamiento habituales.
- Evaluacion comparativa de tokenizadores y longitudes de contexto: si finalmente se publica la ventana de contexto, puede emplearse como referencia de bajo coste en pruebas de escalado de secuencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que el entrenamiento esta en curso.

## Requisitos de hardware

- VRAM estimada para inferencia con 124M de parametros: aproximadamente 0,5 GB en FP16/BF16 y alrededor de 0,25 GB en cuantizacion de 8 bits, sin contar estados intermedios de la SSM ni buffers de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM dedicada; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problema, aunque el hardware grande es innecesario.
- Cabe en GPU consumer con holgura y tambien en CPU, al ser un modelo de 124M.
- Opciones de despliegue: `transformers` es la via documentada. vLLM, llama.cpp, Ollama y TGI no estan confirmados para esta arquitectura concreta en el repositorio; la integracion de Mamba en estos motores depende de la version y no se puede asegurar.
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio ocupa 12,5 GB, muy por encima del peso esperado de 124M de parametros, por lo que conviene revisar que artefactos se descargan antes de clonar completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| seedling-124m-mamba-seed2026 | 124M | no disponible | MIT | Hugging Face, 0 descargas, entrenamiento en curso | Arquitectura SSM segun nomenclatura |
| GPT-2 124M (OpenAI/HF) | 124M | 1024 tokens | MIT (pesos publicados por OpenAI) | Ampliamente disponible | Transformer, ampliamente evaluado, ecosistema maduro |
| Mamba-130M (state-spaces) | 130M | no comparable directamente (SSM) | Apache 2.0 | Hugging Face | Referencia oficial de Mamba, con paper y benchmarks publicados |
| Pythia-160M (EleutherAI) | 160M | 2048 tokens | Apache 2.0 | Hugging Face | Suite de reproducibilidad con checkpoints documentados |

La comparativa se basa en datos publicos de los modelos alternativos; para seedling-124m-mamba-seed2026 no hay datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenamiento en curso: los pesos publicados pueden ser intermedios y no representativos del modelo final; no se garantiza estabilidad ni calidad de generacion.
- Ausencia total de documentacion tecnica: sin contexto, dataset ni hiperparametros, no es posible evaluar riesgos de sesgo o de contaminacion de datos.
- Riesgo de alucinacion: esperable y no medido; a 124M de parametros la fidelidad factual es baja.
- Solo ingles: el modelo no esta etiquetado para otros idiomas; su uso en castellano no esta soportado oficialmente.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento, que no se documenta.
- Tamano del repositorio (12,5 GB) desproporcionado para 124M de parametros: posible presencia de checkpoints intermedios u otros artefactos; revisar antes de descargar en produccion.
- Compatibilidad de despliegue no confirmada fuera de `transformers`: no asumir soporte en vLLM, llama.cpp u Ollama sin probarlo.
- 0 descargas y 0 likes: sin evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2026
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
