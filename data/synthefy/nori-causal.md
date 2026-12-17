# Synthefy/Nori-Causal

## Resumen

Nori-Causal es un modelo fundacional tabular de aproximadamente 30 millones de parámetros (30.342.598 exactamente) desarrollado por Synthefy. Su tarea es el descubrimiento de estructura causal: recibe una única tabla observacional y devuelve, para cada par ordenado de columnas, la probabilidad de que exista una arista causal directa entre ellas. Funciona en modo zero-shot, con un único forward pass por tabla y sin ajuste por conjunto de datos.

El modelo se entrena íntegramente con datos sintéticos generados a partir de modelos causales estructurales (SCM) simulados, lo que evita depender de benchmarks reales durante el entrenamiento. En la librería `synthefy-nori` alimenta la vista causal de `NoriInterpreter`, que junto a la importancia de cada característica para predecir el objetivo reporta P(característica → objetivo) y P(objetivo → característica), permitiendo detectar características importantes que en realidad son efectos o proxies del objetivo y no causas.

Su relevancia actual radica en que ofrece una alternativa ligera (checkpoint de unos 0,2 GB) y de licencia Apache-2.0 al descubrimiento causal clásico basado en tests estadísticos o en ajuste por dataset, con soporte para tablas de hasta 25 características en una sola pasada y estrategia de subconjuntos para tablas más anchas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tabular con atención alternada por filas y columnas, pooling por columna y cabeza bilineal de aristas |
| Parametros totales | 30.342.598 (~30M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 2.048 filas por tabla (submuestreo uniforme si es mayor); 25 características en una pasada, subconjuntos aleatorios de 30 columnas para tablas más anchas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo tabular, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint PyTorch `.pt` (`noricausal_31m.pt` y `noricausal_31m_v1_1.pt`) |

## Arquitectura y entrenamiento

Cada celda de la tabla se embebe mediante la capa de entrada de Nori: embedding numérico RBF con dos valores por token y un codificador de objetivo de regresión. A continuación, seis bloques alternan atención a través de filas y a través de columnas; después se aplica pooling por columna (media y desviación estándar), quince bloques de atención operan a través de las columnas y una cabeza bilineal puntúa cada par ordenado de columnas. Una columna puede ocupar el "target slot", que el modelo interpreta como la variable de interés; sin objetivo, todas las columnas son nodos ordinarios.

Para tablas de hasta 25 características se realiza una única pasada target-aware. En tablas más anchas se leen subconjuntos aleatorios de 30 columnas, con el objetivo en el target slot de cada subconjunto que lo contiene, más subconjuntos adicionales hasta que cada característica se haya leído con el objetivo al menos 3 veces; la puntuación de cada par se promedia sobre los subconjuntos que lo contienen. El entrenamiento se realiza exclusivamente sobre SCM sintéticos; no se emplean datos de benchmark. Existe un segundo checkpoint, v1.1 (`noricausal_31m_v1_1.pt`), con los mismos 30.342.598 parámetros, entrenado hasta 1,2 millones de pasos sobre SCM sintéticos y orientado al descubrimiento de estructura de grafo completo; su umbral calibrado es 0,864 y su SHA-256 es `6238ec649f30f4d4c9b740fc9aae125de96b27c273bf79eec2ebdc1a319550bc`.

## Capacidades

- Descubrimiento de estructura causal en tablas observacionales: probabilidad de arista causal directa para cada par ordenado de columnas.
- Inferencia zero-shot con un único forward pass por tabla, sin ajuste por conjunto de datos.
- Modo target-aware: una columna designada como variable de interés; con `NoriInterpreter` reporta P(característica → objetivo) y P(objetivo → característica).
- Ranking de causas y efectos candidatos por característica, junto con cobertura del objetivo e importancia.
- Detección de características cuyo poder predictivo proviene de ser consecuencia (proxy) del objetivo.
- Modo ensemble en v1.1: diez pasadas target-aware con columnas objetivo aleatorias (fijadas por `random_state`) y promedio de probabilidades de arista.
- Umbral calibrado opcional (`threshold="calibrated"`) para obtener un grafo dirigido decidido (0/1) a partir de las probabilidades.
- Ejecución en GPU cuando está disponible, con fallback a CPU.
- No dispone de capacidades de generación de texto, código, visión, audio ni tool calling: es un modelo estrictamente tabular.

## Casos de uso

- Análisis de importancia de características con control causal: en un pipeline de modelado predictivo, usar `NoriInterpreter(causal=True)` para separar características que son causas del objetivo de aquellas que son efectos o proxies, evitando decisiones de ingeniería de características basadas en correlaciones espurias.
- Descubrimiento de estructura de grafo completo en datos tabulares: con el checkpoint v1.1 en `mode="ensemble"`, `n_targets=10` y `threshold="calibrated"`, obtener un grafo dirigido 0/1 sobre todas las variables de una tabla de hasta 25 características en una sola pasada.
- Selección de variables en estudios observacionales: priorizar variables con alta P(variable → objetivo) para modelos predictivos o para diseño de experimentos posteriores, descartando candidatas con alta P(objetivo → variable).
- Detección de proxies en datos empresariales: identificar métricas que parecen predictoras pero que el modelo puntúa como consecuencias del objetivo, útil en analítica de negocio y en auditoría de modelos.
- Screening previo a experimentación: generar hipótesis de relaciones causales sobre tablas de hasta 2.048 filas (submuestreo uniforme para tablas mayores) antes de invertir en ensayos controlados.
- Integración en pipelines de interpretabilidad: instalar `synthefy-nori[interpretability]` y añadir la vista causal a flujos existentes de explicabilidad de modelos de regresión sobre datos tabulares.
- Análisis exploratorio de datos sintéticos: al estar entrenado solo con SCM sintéticos, sirve para validar estructuras causales en conjuntos simulados antes de trasladar el análisis a datos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 0,2 GB en disco y el modelo tiene ~30M parámetros, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican modelos concretos; el modelo usa GPU cuando está disponible y cae a CPU en caso contrario.
- Cabe en GPU de consumo: sí, por tamaño de checkpoint (0,2 GB) y número de parámetros (~30M); no se detallan modelos concretos.
- Opciones de despliegue: librería `synthefy-nori` (PyTorch), con `NoriCausal` y `NoriInterpreter`; carga de checkpoint local mediante `checkpoint="path/to/noricausal_31m.pt"` o las variables de entorno `SYNTHEFY_NORICAUSAL_31M_CHECKPOINT` y `SYNTHEFY_NORICAUSAL_31M_V1_1_CHECKPOINT`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. Se indica un único forward pass por tabla (hasta 25 características) y diez pasadas en modo ensemble para v1.1.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia interna de la propia familia, se comparan los dos checkpoints publicados:

| Modelo | Parametros | Contexto | Uso previsto | Licencia |
|---|---|---|---|---|
| Nori-Causal v1 (`noricausal_31m.pt`) | 30.342.598 | 2.048 filas; 25 características por pasada | Relaciones característica-objetivo en tablas reales pequeñas; modo por defecto | Apache-2.0 |
| Nori-Causal v1.1 (`noricausal_31m_v1_1.pt`) | 30.342.598 | 2.048 filas; subconjuntos de 30 columnas | Descubrimiento de estructura de grafo completo; opt-in, requiere `synthefy-nori>=0.25.0` | Apache-2.0 |

## Limitaciones y advertencias

- Entrenado íntegramente con datos sintéticos (SCM simulados); no se usan datos de benchmark en el entrenamiento, lo que puede introducir sesgos de dominio frente a tablas reales.
- Las probabilidades de arista son el resultado por defecto y no se aplica ningún corte; el grafo decidido es opt-in mediante `threshold="calibrated"`.
- El umbral calibrado se ajustó sobre grafos sintéticos y puede sobreestimar o subestimar en tablas reales; se recomienda contrastar el grafo decidido con las probabilidades.
- `NoriInterpreter` solo admite objetivos de regresión: las etiquetas de clase no son valores numéricos y los objetivos de entrenamiento fueron casi siempre continuos.
- Los datos observacionales no ofrecen garantías causales: los confusores ocultos, las columnas casi duplicadas (colineales) y las relaciones deterministas pueden inducir a error.
- Las puntuaciones deben tratarse como evidencia a verificar, no como conclusiones causales.
- Las tablas con más de 2.048 filas se submuestrean de forma uniforme, con la consiguiente pérdida de información.
- Las tablas con más de 25 características se procesan mediante subconjuntos aleatorios de 30 columnas con promediado, lo que introduce variabilidad según la semilla.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y avisos (ver LICENSE y NOTICE del repositorio).

## Enlaces

- Hugging Face: https://huggingface.co/Synthefy/Nori-Causal
- Documentación: https://docs.synthefy.com/nori/
- Repositorio: https://github.com/Synthefy/synthefy-nori
- Licencia: https://github.com/Synthefy/synthefy-nori/blob/main/LICENSE
- Aviso legal: https://github.com/Synthefy/synthefy-nori/blob/main/NOTICE
