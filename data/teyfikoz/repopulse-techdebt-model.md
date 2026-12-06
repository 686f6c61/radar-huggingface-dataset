# teyfikoz/repopulse-techdebt-model

## Resumen

RepoPulse Tech Debt Model v1.0.0 es un modelo ONNX publicado por el usuario teyfikoz bajo licencia MIT, disenado especificamente para estimar la deuda tecnica de repositorios de codigo a partir de un conjunto de diez caracteristicas estaticas del repositorio. No es un modelo de lenguaje generativo, sino un predictor tabular que recibe metricas como el numero de ficheros, la complejidad media, la cobertura de tests o la antiguedad del ultimo commit, y devuelve una puntuacion de deuda tecnica en una escala de 0 a 100, ademas de una clasificacion de hotspot.

El modelo se distribuye integrado en la libreria `repopulse`, con una API de alto nivel (`RepoPulse().analyze_local(...)`) que automatiza la extraccion de caracteristicas y la inferencia. Su relevancia practica reside en la posibilidad de integrar auditorias de calidad de codigo en pipelines de CI/CD sin depender de servicios externos, al ejecutarse localmente en formato ONNX.

La informacion publica es muy limitada: el repositorio ocupa 0,0 GB, no registra descargas ni likes, no declara pipeline de Hugging Face y el autor indica que el entrenamiento se realizo sobre 15.000 muestras sinteticas generadas artificialmente, ya que el dataset real de Kaggle estaba restringido. Esto condiciona fuertemente la fiabilidad de las metricas reportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo tabular exportado a ONNX; no se especifica la familia) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 10 caracteristicas) |
| Tipos de cuantizacion | no disponible (formato ONNX, no se documentan variantes) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Se trata de un modelo predictivo tabular exportado a ONNX, con una entrada compuesta por diez caracteristicas numericas: `file_count`, `avg_complexity`, `comment_ratio`, `test_coverage_pct`, `lines_per_function`, `duplicate_code_pct`, `dependency_count`, `last_commit_days`, `open_issues` y `pr_cycle_days`. La salida incluye una estimacion continua de deuda tecnica (escala 0-100) y una clasificacion de hotspot.

El entrenamiento se realizo sobre 15.000 muestras sinteticas "realistas", segun reconoce el autor, porque el dataset real de Kaggle estaba restringido. No se documentan el numero de epochs, la funcion de perdida, el esquema de validacion, la composicion exacta del dataset ni si hubo ajuste fino o calibracion posterior. Tampoco se especifica el tipo de modelo (regresor lineal, arboles potenciados, red neuronal pequena u otro), lo que impide evaluar su complejidad real.

## Capacidades

- Prediccion de deuda tecnica en escala 0-100 a partir de metricas estaticas del repositorio.
- Clasificacion de hotspots con una precision declarada del 94,3% sobre el conjunto de evaluacion del autor.
- Extraccion automatica de caracteristicas desde un repositorio local mediante la API `analyze_local`.
- Ejecucion local en formato ONNX, sin dependencia de APIs externas.
- Integracion con la libreria `repopulse` para uso programatico en Python.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa lenguaje natural).

## Casos de uso

- Auditoria de calidad en CI/CD: ejecutar `analyze_local` sobre el repositorio en cada pull request para obtener una puntuacion de deuda tecnica y bloquear merges si supera un umbral configurado, aprovechando que el modelo corre localmente en ONNX.
- Priorizacion de refactorizaciones: usar la clasificacion de hotspot para identificar los repositorios o modulos con mayor riesgo y asignar esfuerzo de refactorizacion de forma objetiva.
- Dashboards de salud de codigo: alimentar paneles internos con la puntuacion de deuda tecnica y las diez caracteristicas de entrada para hacer seguimiento temporal de la evolucion del proyecto.
- Evaluacion de dependencias de terceros: analizar repositorios open source antes de adoptarlos como dependencia, comparando su puntuacion de deuda tecnica con alternativas.
- Onboarding de equipos: generar un informe inicial de deuda tecnica al incorporar un equipo a un repositorio heredado, destacando los hotspots mas criticos.
- Investigacion sobre metricas de calidad: servir como linea base reproducible (licencia MIT, modelo ONNX) para experimentos academicos sobre prediccion de deuda tecnica, siempre que se tenga en cuenta el origen sintetico de los datos.

## Benchmarks y rendimiento

| Metrica | Valor declarado por el autor |
|---|---|
| MAE de deuda tecnica (escala 0-100) | 4,25 puntos |
| Precision de hotspot | 94,3% |

No se han publicado resultados comparativos con otros modelos de estimacion de deuda tecnica en la informacion disponible. Las cifras anteriores proceden exclusivamente de la model card y no han sido verificadas de forma independiente; ademas, se calcularon sobre datos sinteticos, por lo que su transferencia a repositorios reales no esta demostrada.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano del repositorio (0,0 GB) y el formato ONNX, la huella de memoria es probablemente inferior a 1 GB, pero no se confirma.
- GPU recomendadas: no se requieren; la inferencia ONNX puede ejecutarse en CPU.
- Compatibilidad con GPU de consumo: previsiblemente si (RTX 3060, RTX 4090, etc.), aunque no se documenta.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) y la libreria `repopulse` en Python.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de prediccion de deuda tecnica con caracteristicas, licencia y formato equivalentes.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: el autor reconoce que el dataset real estaba restringido, por lo que el modelo puede no generalizar a repositorios reales.
- Metricas no verificadas: el MAE de 4,25 y la precision de 94,3% proceden de la propia model card y no hay evaluacion independiente.
- Sin documentacion de arquitectura: se desconoce el tipo de modelo interno, lo que dificulta la auditoria tecnica.
- Sin informacion sobre sesgos: no se documenta ningun analisis de sesgo por lenguaje de programacion, tamano de repositorio o dominio.
- Riesgo de sobreajuste al esquema de caracteristicas: el modelo solo acepta las diez metricas listadas; repositorios con caracteristicas fuera de ese rango pueden producir predicciones poco fiables.
- Licencia MIT: permite uso comercial, pero al no haber garantias explicitas de rendimiento, no debe usarse como unico criterio para decisiones criticas.
- Repositorio practicamente vacio en Hugging Face (0 descargas, 0 likes) y sin pipeline declarado: la madurez y el mantenimiento del proyecto no estan garantizados.
- No apto para tareas de lenguaje natural, generacion de codigo ni analisis semantico del codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teyfikoz/repopulse-techdebt-model
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados al modelo.
