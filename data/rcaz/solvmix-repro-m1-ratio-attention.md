# RCaz/solvmix-repro-m1-ratio-attention

## Resumen

solvmix-repro-m1-ratio-attention es un modelo neuronal de regresion entrenado para predecir la conductividad ionica de disoluciones de electrolitos (expresada como log10 sigma en mS/cm) a partir de la formulacion: lista de disolventes con sus proporciones molares, identificador de sal (12 sales posibles), concentracion en mol/L y temperatura en kelvin. Lo desarrolla el usuario RCaz como reproduccion a pequena escala de la mitad predictiva del articulo arXiv:2504.18728, un trabajo sobre modelos de mezclas de disolventes para electrolitos.

No es un modelo de lenguaje: es una red de ~228.417 parametros que combina un codificador por molecula de estilo RGCN (64 dimensiones) con una capa de self-attention de 4 cabezas en la que las matrices Q/K/V se escalan por la proporcion molar de cada disolvente (ecuaciones D15-D19 del paper), seguida de un MLP que emite la regresion final. El interes practico esta en que la atencion ponderada por proporcion mejora la generalizacion fuera de distribucion: obtiene el mejor error de los cinco variantes evaluadas tanto en el split de temperatura OOD (log-RMSE 0,618) como en el de disolvente OOD (0,406).

El modelo se entreno sobre el dataset RCaz/calisol23-solvmix-repro (13.269 filas derivadas de CALiSol-23) con semilla 42, y se distribuye con checkpoints para los tres regimenes de evaluacion. Su relevancia es acotada pero clara: sirve como referencia reproducible y ligera para quien quiera validar la contribucion arquitectonica del paper (el escalado por ratio molar en la atencion) sin necesidad de reentrenar el sistema completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder por molecula tipo RGCN (64-d, 3 rondas) + self-attention de 4 cabezas con Q/K/V escalados por ratio molar + MLP de regresion |
| Parametros totales | 228.417 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular: lista de disolventes, sal, concentracion, temperatura) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo cientifico sin entrada/salida de texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | checkpoints PyTorch (.pt): `m1_ratio_attn__random.pt`, `m1_ratio_attn__temp_ood.pt`, `m1_ratio_attn__solvent_ood.pt` |

## Arquitectura y entrenamiento

La arquitectura procesa cada molecula de disolvente con un encoder de tres rondas de paso de mensajes de estilo RGCN que produce embeddings de 64 dimensiones. Sobre el conjunto de moleculas de la formulacion se aplica una capa de self-attention con 4 cabezas en la que las proyecciones Q, K y V se escalan por la proporcion molar de cada disolvente, siguiendo las ecuaciones D15-D19 del articulo arXiv:2504.18728. La salida agregada pasa por un MLP que predice directamente log10 sigma en mS/cm. La entrada incluye ademas la identidad de la sal (12 clases), la concentracion en mol/L y la temperatura en K.

El entrenamiento se realizo sobre RCaz/calisol23-solvmix-repro, un subconjunto de 13.269 filas derivadas de CALiSol-23, con semilla 42 y los hiperparametros recogidos en `scripts/train.py` del bucket de reporte. No se documenta en la informacion disponible el numero de tokens (no aplica), la composicion detallada del dataset ni si hubo tecnicas de ajuste adicionales como RLHF o DPO (no aplicables a un modelo de regresion). La innovacion tecnica destacable es precisamente el escalado por ratio molar en las matrices de atencion, que el autor presenta como la variante ganadora en los dos regimenes de generalizacion fuera de distribucion.

## Capacidades

- Prediccion de conductividad ionica (log10 sigma en mS/cm) para formulaciones de electrolitos con uno o varios disolventes.
- Manejo de mezclas multicomponente de disolventes mediante proporciones molares.
- Condicionamiento por identidad de sal (12 sales en el vocabulario de entrenamiento), concentracion (mol/L) y temperatura (K).
- Generalizacion fuera de distribucion: checkpoints especificos para split aleatorio, OOD por temperatura y OOD por disolvente.
- No soporta generacion de texto, codigo, matematicas simbolicas, vision, audio, tool calling ni razonamiento multi-paso; es un regresor numerico puro.
- No dispone de capacidades multilingues ni de modo de razonamiento explicito.

## Casos de uso

- Cribado de formulaciones de electrolitos: dado un conjunto de disolventes con sus ratios molares, una sal, una concentracion y una temperatura, el modelo devuelve una estimacion rapida de conductividad que permite priorizar candidatos antes de medirlos en laboratorio.
- Optimizacion de mezclas binarias y ternarias de disolventes: al condicionar por proporciones molares, se puede barrer sistematicamente el espacio de composicion y localizar maximos de conductividad sin sintetizar cada muestra.
- Estudio de sensibilidad a temperatura: con el checkpoint `temp_ood` (log-RMSE 0,618) se pueden explorar rangos termicos menos representados en entrenamiento y detectar formulaciones cuyo comportamiento se degrada al calentar o enfriar.
- Extrapolacion a disolventes poco frecuentes: el checkpoint `solvent_ood` (log-RMSE 0,406) esta pensado para evaluar formulaciones con disolventes fuera de la distribucion de entrenamiento, util en exploracion de nuevos co-disolventes.
- Docencia y reproduccion cientifica: el modelo, con 228.417 parametros y script de entrenamiento publico, sirve como ejemplo minimo y ejecutable de la contribucion arquitectonica del paper para cursos o replicas.
- Baseline interno en proyectos de ML para materiales: por su tamano reducido y su licencia permisiva, se puede integrar como referencia contra la que comparar modelos mas grandes de prediccion de propiedades de electrolitos.
- Validacion de pipelines de datos experimentales: permite comprobar de forma barata si nuevas mediciones de conductividad son consistentes con las tendencias aprendidas de CALiSol-23.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (log-RMSE sobre el conjunto de test; menor es mejor):

| Split | log-RMSE |
|---|---|
| Aleatorio (random) | 0,651 |
| OOD por temperatura (temp-OOD) | 0,618 |
| OOD por disolvente (solvent-OOD) | 0,406 |

El autor indica que la variante ratio-attention es la mejor de las cinco variantes evaluadas en temp-OOD y solvent-OOD. No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas adicionales (R2, MAE en unidades fisicas).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 228.417 parametros (menos de 1 MB en fp32) y puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En GPU, cualquier tarjeta consumer (incluso integradas) sirve.
- Cabe en cualquier GPU consumer y en entornos sin GPU (portatiles, contenedores ligeros, CI).
- Opciones de despliegue: PyTorch nativo cargando los checkpoints `.pt`; el autor publica un Space de demostracion (RCaz/solvmix-repro-demo) y el script de entrenamiento en el bucket de reporte. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (regresores de conductividad de electrolitos con atencion ponderada por ratio molar) con especificaciones publicadas. El propio articulo arXiv:2504.18728 seria la referencia natural, pero esta ficha solo reproduce su mitad predictiva a pequena escala y no se han facilitado resultados de las otras variantes ni del modelo original.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| solvmix-repro-m1-ratio-attention | 228.417 | no aplica | CC-BY-4.0 | Hugging Face (repo de 0,0 GB) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de regresion cientifica, no un LLM: no genera texto ni responde a instrucciones en lenguaje natural.
- Entrenado exclusivamente sobre 13.269 filas de CALiSol-23; la cobertura de sales se limita a 12 clases y la de disolventes a los presentes en el dataset.
- Riesgo de extrapolacion incorrecta fuera del rango de concentracion y temperatura cubierto en entrenamiento; los propios splits OOD muestran errores de 0,4-0,65 en log10, que en unidades fisicas puede suponer desviaciones notables.
- No hay informacion sobre sesgos, calibracion de incertidumbre ni validacion experimental independiente; las predicciones no deben sustituir mediciones de laboratorio en decisiones criticas.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar los terminos del dataset de origen (CALiSol-23) antes de redistribuir derivados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado en diciembre de 2026: se trata de un artefacto de reproduccion reciente y sin validacion comunitaria.
- El campo `pipeline` no esta definido en Hugging Face, por lo que no se puede cargar con `transformers` de forma estandar; requiere cargar los checkpoints `.pt` manualmente con PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RCaz/solvmix-repro-m1-ratio-attention
- Dataset de entrenamiento: https://huggingface.co/datasets/RCaz/calisol23-solvmix-repro
- Demo (Space): https://huggingface.co/spaces/RCaz/solvmix-repro-demo
- Bucket con el reporte y `scripts/train.py`: https://huggingface.co/buckets/RCaz/solvmix-repro
- Articulo de referencia: https://arxiv.org/abs/2504.18728
