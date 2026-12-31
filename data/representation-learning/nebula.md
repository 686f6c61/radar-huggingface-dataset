# representation-learning/nebula

## Resumen

NEBULA es un modelo de visión por computador para estimación de profundidad métrica a partir de una única panorámica RGB equirectangular. Lo desarrollan Jerome Quenum, David Eigen y Michael Gormish (Nebius, Inc.), y se presenta en el artículo arXiv:2612.47882. En lugar de predecir un mapa de profundidad sobre la rejilla equirectangular (ERP), el modelo representa la escena en 131.072 puntos de Fibonacci sobre la esfera y predice la profundidad en esas direcciones, lo que evita las distorsiones polares típicas de la proyección equirectangular.

El modelo también estima incertidumbre aleatoria (aleatoric) y epistémica calibradas, lo que permite filtrar predicciones poco fiables y construir intervalos de predicción. Es relevante porque la profundidad panorámica métrica es la base de aplicaciones de realidad aumentada, robótica móvil, reconstrucción 3D y conducción autónoma, y NEBULA aborda tanto la precisión como la cuantificación de la incertidumbre en un mismo marco.

El repositorio de Hugging Face está vacío (0.0 GB) y la model card indica que el código de inferencia, los checkpoints preentrenados y las instrucciones de preparación de datos están "coming soon". Por tanto, la ficha describe el método y los resultados publicados en la model card, no un modelo descargable todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de visión para profundidad panorámica; representación esférica con 131.072 puntos de Fibonacci) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: una panorámica RGB equirectangular; salida: profundidad en 131.072 direcciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repo; la tarea es de visión, no de texto) |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoints "coming soon") |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (backbone, número de capas, tipo de transformer o CNN). Lo que sí especifica es la representación de salida: la escena se representa en 131.072 puntos de Fibonacci distribuidos sobre la esfera, y el modelo predice profundidad métrica en esas direcciones. La evaluación se realiza tanto en esos puntos de Fibonacci como en la rejilla ERP, con y sin ponderación por área, lo que sugiere que el entrenamiento usa supervisión nativa de profundidad métrica en puntos de Fibonacci.

Cada modelo se entrenó en su propio conjunto de datos con etiquetas nativas de profundidad métrica y supervisión en puntos de Fibonacci. La evaluación considera profundidades válidas superiores a 0,1 m y hasta 10 m. Además de la profundidad, el modelo produce incertidumbre aleatoria y epistémica calibradas, que se evalúan mediante cobertura de intervalos de predicción y ranking de fiabilidad. No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF/DPO (no aplica a una tarea de regresión de profundidad).

## Capacidades

- Estimación de profundidad métrica a partir de una única panorámica RGB equirectangular.
- Predicción de profundidad en 131.072 direcciones esféricas (puntos de Fibonacci), evitando la distorsión polar de la rejilla ERP.
- Estimación de incertidumbre aleatoria (aleatoric) y epistémica (epistemic) calibradas.
- Ranking de fiabilidad de predicciones mediante incertidumbre epistémica.
- Construcción de intervalos de predicción (cobertura nominal del 90%).
- Evaluación en rejilla ERP con y sin ponderación por área.
- No se reportan capacidades de generación de texto, tool calling, agentes, visión general, audio ni modo de razonamiento (etiquetas think); la información disponible no las menciona.

## Casos de uso

- Reconstrucción 3D de interiores: a partir de una panorámica de una habitación, NEBULA genera un mapa de profundidad métrica en 131.072 direcciones esféricas que puede convertirse en nube de puntos o malla; es adecuado porque la representación esférica evita la distorsión polar de la proyección equirectangular.
- Realidad aumentada en movilidad: insertar objetos virtuales en una escena capturada con una cámara 360 requiere profundidad métrica fiable; el modelo la proporciona desde una sola imagen y con incertidumbre para descartar zonas dudosas.
- Navegación de robots móviles con cámaras panorámicas: el robot puede estimar distancias a obstáculos en todas las direcciones con una única captura; el filtrado por incertidumbre epistémica reduce el riesgo de decisiones basadas en predicciones poco fiables.
- Modelado de escenas para gemelos digitales: en la evaluación sobre Structured3D el modelo alcanza un AbsRel de 0,0363 en puntos de Fibonacci, lo que lo hace adecuado para reconstrucción de interiores con precisión centimétrica en el rango de 0,1 a 10 m.
- Conducción autónoma y vehículos aéreos: la profundidad panorámica métrica permite percibir el entorno completo con una sola cámara; la cobertura del 90,1% en intervalos de predicción nominales del 90% facilita la integración en sistemas que necesitan incertidumbre calibrada.
- Control de calidad de predicciones en producción: la incertidumbre epistémica permite ordenar las predicciones por fiabilidad; en Stanford 2D-3D-S, quedarse con la mitad de puntos de menor incertidumbre epistémica reduce el AbsRel un 20,5%, de 0,1404 a 0,1116, lo que sirve para descartar automáticamente regiones poco fiables.

## Benchmarks y rendimiento

La model card reporta el error relativo absoluto (AbsRel) en el split de test completo, con profundidades válidas entre 0,1 m y 10 m. Valores más bajos indican mejor precisión.

| Dataset | Fibonacci AbsRel ↓ | ERP AbsRel ↓ | Area-weighted ERP AbsRel ↓ |
|---|---|---|---|
| Structured3D | 0,0363 | 0,0356 | 0,0386 |
| Stanford 2D-3D-S | 0,1404 | 0,1364 | 0,1403 |
| Matterport3D | 0,1387 | 0,1269 | 0,1398 |

Resultados de incertidumbre reportados en la model card:

| Metrica | Valor |
|---|---|
| AbsRel con la mitad de puntos de menor incertidumbre epistémica (Stanford 2D-3D-S) | 0,1116 (reducción del 20,5% frente a 0,1404) |
| Cobertura de intervalos de predicción nominales del 90% (aleatoria + epistémica) | 90,1% |
| Cobertura de intervalos de predicción nominales del 90% (solo epistémica) | 8,0% |

Cada modelo se entrenó en su propio dataset, por lo que los resultados no son directamente comparables entre filas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros ni checkpoints).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; la model card indica que el código de inferencia y los checkpoints están "coming soon".
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado en la información disponible modelos comparables ni tablas comparativas con alternativas de la misma categoría (estimación de profundidad panorámica métrica). La model card solo compara el modelo consigo mismo en distintos datasets y métricas.

## Limitaciones y advertencias

- El repositorio de Hugging Face está vacío (0.0 GB): no hay pesos, código ni pipeline descargables en el momento de redactar esta ficha.
- La licencia no está especificada, por lo que no se puede confirmar el uso comercial.
- La evaluación se limita a profundidades válidas entre 0,1 m y 10 m; el comportamiento fuera de ese rango no está documentado.
- Los resultados por dataset no son directamente comparables entre sí porque cada modelo se entrenó en su propio conjunto de datos.
- La incertidumbre epistémica por sí sola ofrece una cobertura muy baja (8,0% frente al 90% nominal); es necesario combinar aleatoria y epistémica para obtener intervalos calibrados.
- No se detalla la arquitectura interna, el número de parámetros ni los datos de entrenamiento, lo que dificulta evaluar coste computacional y sesgos.
- La etiqueta de idioma es "en", pero la tarea es de visión; no hay información sobre sesgos geográficos o de dominio de los datasets de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones de profundidad incorrectas en regiones con poca textura o fuera de la distribución de entrenamiento; la incertidumbre estimada ayuda a detectarlas.

## Enlaces

- Hugging Face: https://huggingface.co/representation-learning/nebula
- arXiv: https://arxiv.org/abs/2612.47882
- Project page: https://representation-learning.github.io/nebula/
- GitHub: https://github.com/representation-learning/nebula
- Datasets: https://github.com/representation-learning/nebula/blob/main/DATA.md
- Perfil del autor: https://jquenum.github.io/
- Perfil de David Eigen: https://deigen.net
- Perfil de Michael Gormish: https://www.linkedin.com/in/michaelgormish
