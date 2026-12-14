# Synthefy/Nori-Causal

## Resumen

Nori-Causal es un modelo de descubrimiento causal estructural para datos tabulares desarrollado por Synthefy. Con aproximadamente 30,3 millones de parámetros (30.342.598), recibe una única tabla observacional y devuelve, para cada par ordenado de columnas, la probabilidad de que exista una arista causal directa entre ellas. Funciona en modo zero-shot: una pasada forward por tabla, sin ajuste por conjunto de datos, y se ha entrenado íntegramente con datos sintéticos generados a partir de modelos causales estructurales simulados.

El modelo resuelve un problema concreto en el análisis de datos tabulares: distinguir causas de efectos entre variables. En lugar de limitarse a la importancia de una característica para predecir un objetivo, Nori-Causal estima P(característica → objetivo) y P(objetivo → característica), de modo que una variable importante pero que en realidad es consecuencia (un proxy) del objetivo queda visible como tal. Esta capacidad se integra en la librería `synthefy-nori` a través de `NoriInterpreter`, que expone el ranking causal y la matriz de adyacencia de probabilidades.

Es relevante ahora porque los modelos fundacionales tabulares suelen centrarse en predicción, mientras que la interpretabilidad causal sigue dependiendo de métodos clásicos con supuestos fuertes. Nori-Causal aporta un enfoque de aprendizaje en contexto sobre datos sintéticos, con licencia Apache-2.0 y un checkpoint de solo 0,2 GB, lo que facilita su despliegue en flujos de análisis exploratorio y selección de características.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención alternada filas/columnas, pooling por columna y cabeza bilineal de aristas |
| Parametros totales | 30.342.598 (~30M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | tablas de hasta 2.048 filas (submuestreo uniforme si son mayores); hasta 25 características en una sola pasada, tablas más anchas por subconjuntos de 30 columnas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico-tabular, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoint PyTorch `.pt` (`noricausal_31m.pt` y `noricausal_31m_v1_1.pt`) |

## Arquitectura y entrenamiento

Cada celda de la tabla se embebe con la capa de entrada de Nori: embedding numérico RBF, dos valores por token y un codificador de objetivo de regresión. A continuación, seis bloques alternan atención a lo largo de las filas y a lo largo de las columnas; las filas se agregan mediante pooling (media y desviación típica por columna), quince bloques de atención operan sobre las columnas y una cabeza bilineal puntúa cada par ordenado. Una columna puede ocupar el hueco de objetivo (target slot), que el modelo interpreta como la variable de interés; sin objetivo, todas las columnas son nodos ordinarios.

Para tablas de hasta 25 características se realiza una única pasada con conocimiento del objetivo. Las tablas más anchas se leen como subconjuntos aleatorios de 30 columnas, con el objetivo en su hueco en cada subconjunto que lo contenga, más subconjuntos adicionales hasta que cada característica se haya leído con el objetivo al menos 3 veces; la puntuación de cada par se promedia sobre los subconjuntos que lo contienen. El entrenamiento se hizo exclusivamente sobre datos sintéticos (modelos causales estructurales simulados), sin datos de benchmark. Existe una versión v1.1 del mismo tamaño entrenada hasta 1,2M pasos, pensada para descubrimiento de estructura de grafo completo, con umbral calibrado de 0,864 y modo ensemble sobre diez pasadas.

## Capacidades

- Descubrimiento causal estructural sobre tablas observacionales: probabilidad de arista dirigida para cada par ordenado de columnas.
- Inferencia zero-shot en una pasada forward por tabla, sin ajuste por conjunto de datos.
- Lectura con objetivo (target-aware): estima P(característica → objetivo) y P(objetivo → característica).
- Manejo de tablas anchas mediante submuestreo de columnas y promediado de puntuaciones.
- Submuestreo uniforme de tablas de más de 2.048 filas.
- Integración con `NoriInterpreter` para combinar importancia de características y ranking causal.
- Modo ensemble (v1.1) con diez pasadas de objetivo aleatorio y umbral calibrado para obtener un grafo 0/1.
- Ejecución en GPU cuando está disponible, con fallback a CPU.
- Soporte de checkpoint local mediante ruta o variable de entorno.
- No soporta tool calling, agentes, visión ni audio; es un modelo numérico-tabular especializado.

## Casos de uso

- Selección de características con criterio causal: en un pipeline de modelado, usar `causal_ranking_` para descartar variables cuya importancia provenga de ser consecuencia del objetivo en lugar de causa, reduciendo proxies espurios antes del entrenamiento.
- Análisis exploratorio de datos: ejecutar `NoriCausal().fit(X)` sobre una tabla recién ingerida para obtener una matriz de adyacencia de probabilidades y priorizar pares de variables que revisar manualmente.
- Auditoría de modelos predictivos: complementar la importancia estándar con P(feature → target) y P(target → feature) para documentar qué variables podrían ser efectos y no causas, útil en informes de interpretabilidad.
- Investigación en ciencias aplicadas: screening de relaciones causales candidatas en datos observacionales de estudios con decenas de variables, como paso previo a un análisis causal formal.
- Descubrimiento de estructura de grafo completo: con el checkpoint v1.1 en `mode="ensemble"`, generar un grafo dirigido 0/1 sobre todas las variables para visualización y discusión en equipos de datos.
- Detección de colinealidad y relaciones deterministas: usar las probabilidades de arista como señal de alerta cuando dos columnas casi duplicadas aparecen fuertemente conectadas, para revisar la ingeniería de características.
- Docencia y prototipado: por su tamaño (~30M) y licencia Apache-2.0, sirve para demostrar descubrimiento causal en cuadernos con CPU o una GPU de consumo, sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño del modelo (~30M parámetros, checkpoint de 0,2 GB); una GPU con 2-4 GB de VRAM es suficiente en la práctica.
- GPU recomendadas: cualquier GPU moderna con soporte CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo usa GPU si está disponible.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos unos pocos GB de VRAM, e incluso en CPU.
- Opciones de despliegue: librería `synthefy-nori` (`pip install "synthefy-nori[interpretability]>=X.Y.Z"`), con checkpoint local vía `NoriCausal(checkpoint=...)` o variable de entorno `SYNTHEFY_NORICAUSAL_31M_CHECKPOINT`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el coste depende del número de filas (hasta 2.048) y del número de subconjuntos de columnas para tablas anchas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nori-Causal | ~30M | tablas de hasta 2.048 filas; 25 características por pasada | Descubrimiento causal tabular zero-shot | Apache-2.0 | Hugging Face y librería `synthefy-nori` |
| Algoritmos clásicos de descubrimiento causal (PC, GES) | no aplica | sin límite fijo, dependiente del dataset | Descubrimiento causal con supuestos estadísticos | según implementación | librerías estadísticas |
| Modelos fundacionales tabulares de predicción | variable | variable | Predicción, no causalidad | variable | variable |

No se dispone de datos comparativos de rendimiento entre Nori-Causal y alternativas en la información proporcionada.

## Limitaciones y advertencias

- La salida son probabilidades de arista; no se aplica ningún umbral por defecto. Un umbral calibrado sobre grafos sintéticos puede sobreestimar o subestimar en tablas reales, por lo que un grafo decidido no forma parte de esta release.
- `NoriInterpreter` solo admite objetivos de regresión: las etiquetas de clase no son valores numéricos y los objetivos de entrenamiento fueron casi siempre continuos.
- Datos observacionales sin garantías: la dirección de las aristas se infiere de patrones distribucionales aprendidos en modelos causales estructurales sintéticos; confusores ocultos, columnas casi duplicadas (colineales) y relaciones deterministas pueden inducir a error.
- Las puntuaciones deben tratarse como evidencia a verificar, no como conclusiones causales.
- Entrenado íntegramente con datos sintéticos; el rendimiento en tablas reales puede diferir del observado en simulación.
- Tablas de más de 2.048 filas se submuestrean uniformemente, lo que puede perder información en la cola de la distribución.
- Tablas de más de 25 características se procesan por subconjuntos de 30 columnas con promediado, lo que añade variabilidad y coste computacional.
- La versión v1.1 requiere `synthefy-nori>=0.25.0` y es opt-in; los valores por defecto mantienen `noricausal_31m.pt`.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar LICENSE y NOTICE del repositorio para obligaciones de atribución.
- No es un modelo lingüístico: no soporta generación de texto, código, visión ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/Synthefy/Nori-Causal
- Documentación: https://docs.synthefy.com/nori/
- Repositorio: https://github.com/Synthefy/synthefy-nori
- Licencia: https://github.com/Synthefy/synthefy-nori/blob/main/LICENSE
- Aviso legal: https://github.com/Synthefy/synthefy-nori/blob/main/NOTICE
