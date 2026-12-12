# Will-of-D/ec-new-v5

## Resumen

ec-new-v5 es un sistema experimental de clasificación de enzimas (asignación de códigos EC, Enzyme Commission) desarrollado por el usuario Will-of-D. No se trata de un modelo de lenguaje ni de una red neuronal entrenada desde cero, sino de un pipeline híbrido de búsqueda por homología que combina MMseqs2 y DIAMOND sobre una referencia de entrenamiento, más un re-ranker basado en árboles de decisión exportado a NumPy puro. El objetivo es predecir la etiqueta EC de una secuencia proteica dada.

El modelo parte exclusivamente del fichero `train.parquet` proporcionado: 223.764 pares secuencia/EC, 186.488 secuencias únicas y 4.614 etiquetas EC distintas, sin datos externos ni pesos proteicos preentrenados. La relevancia actual es acotada: el propio autor advierte que los resultados locales no establecen una mejora fiable sobre la versión v3, y que la evaluación completa en Docker Linux sigue pendiente.

El repositorio ocupa aproximadamente 0,1 GB y no registra descargas ni interacciones en Hugging Face. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido de búsqueda por homología (MMseqs2 + DIAMOND) con re-ranker de árboles potenciados exportado a NumPy |
| Parametros totales | no disponible (no es un modelo neuronal con pesos entrenados; los árboles se exportan a NumPy puro) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: una secuencia proteica por consulta) |
| Tipos de cuantizacion | no aplica (no hay pesos neuronales que cuantizar) |
| Idiomas soportados | no aplica (entrada de secuencias proteicas, no texto natural) |
| Licencia | MIT |
| Formato de pesos | no disponible (índices de referencia MMseqs2/DIAMOND y árboles exportados a NumPy; no se especifican formatos de pesos) |

## Arquitectura y entrenamiento

El sistema ejecuta dos búsquedas independientes sobre la misma referencia de entrenamiento. MMseqs2 emplea un índice preconstruido de sensibilidad 7,5, 20 candidatos de prefiltrado, e-value 0,001 y cálculo exacto de identidad y cobertura de alineamiento. DIAMOND conserva la búsqueda very-sensitive de 50 hits de la versión v3 y una pasada ultra-sensitive opcional. Un nuevo re-ranker de árboles potenciados utiliza 83 características extraídas de la unión de las etiquetas EC candidatas de ambos buscadores; su puntuación se mezcla con la puntuación original de v3 con alpha 0,5. Si falta evidencia de MMseqs2 se conserva v3; si faltan ambas búsquedas se recurre al fallback neural train-only de v3.

El proceso de selección excluye de la referencia de recuperación el fold de clúster al 50% de identidad de cada consulta. El desarrollo usa el fold 0, con selección por el mayor límite inferior positivo de bootstrap de clúster al 95% sobre ese fold, y el modelo se congela antes de comprobar los folds 3 y 4. Los árboles comparadores se ajustan a los folds 5-14. Los resultados locales en los folds 3 y 4 son 0,799365 y 0,834617 (híbrido) frente a 0,799952 y 0,834436 (v3), con una diferencia agrupada de -0,000203 e intervalo de bootstrap al 95% de [-0,001311, +0,000667]. El ajuste final de fusión emplea 122.165 consultas out-of-fold y 441.580 filas candidatas.

## Capacidades

- Predicción de códigos EC (Enzyme Commission) a partir de secuencias proteicas.
- Búsqueda de homología con dos motores independientes (MMseqs2 y DIAMOND) y fusión de candidatos.
- Re-ranking supervisado mediante árboles potenciados con 83 características derivadas de los candidatos EC.
- Degradación controlada: si falta evidencia de MMseqs2 se mantiene v3; si faltan ambas búsquedas se usa el fallback neural train-only de v3.
- Procesamiento por lotes de 2.000 consultas en MMseqs2.
- Ejecución sin red en tiempo de predicción (los índices se construyen en el build de Docker).
- Selección automática de binario AVX2 o SSE2 según soporte, con registro de la variante exacta usada para construir el índice.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo generativo.

## Casos de uso

- Anotación funcional de proteínas en pipelines bioinformáticos: el sistema asigna un código EC a cada secuencia consultada usando búsqueda por homología contra una referencia conocida, adecuado para lotes grandes gracias al procesamiento en bloques de 2.000 consultas.
- Clasificación masiva de metagenomas: con 11.367 entradas procesadas en 452,4 segundos en CPU de Mac, el pipeline puede integrarse en flujos de anotación por lotes donde no se dispone de GPU.
- Prefiltrado de candidatos en estudios enzimáticos: la combinación de MMseqs2 (rápido) y DIAMOND (sensible) permite generar candidatos EC con distinto equilibrio sensibilidad/velocidad antes de validación experimental.
- Reproducción de experimentos de comparación de buscadores: el repositorio documenta hashes del fichero de entrenamiento y resultados por fold, lo que facilita replicar la comparación entre v3 y el híbrido en entornos controlados.
- Evaluación en contenedores aislados sin red: al construirse los índices en el build de Docker y ejecutarse la predicción offline, encaja en entornos con restricciones de conectividad.
- Docencia e investigación sobre fusión de evidencia: el re-ranker con 83 características y el esquema de blending con alpha 0,5 sirven como caso de estudio de combinación de señales de búsqueda en clasificación de proteínas.
- Integración en servicios de anotación con límites de tiempo: el diseño con límite de 220 s para MMseqs2 y presupuesto compartido de 535 s para búsquedas está pensado para un evaluador de 600 s.

## Benchmarks y rendimiento

| Fold | v3 L4 | Hybrid L4 | Diferencia |
|---|---:|---:|---:|
| 3 | 0,799952 | 0,799365 | -0,000587 |
| 4 | 0,834436 | 0,834617 | +0,000181 |

Diferencia agrupada: -0,000203; intervalo de bootstrap de clúster al 95%: [-0,001311, +0,000667].

Comprobación de tiempo de ejecución local: 11.367 entradas únicas de validación pública produjeron una EC válida cada una en 452,4 segundos en CPU de Mac, con límites de 16 MiB por fichero escrito, 256 ficheros abiertos y 10 MiB de pila, y ambos buscadores con dos hilos. El autor indica que no se ha probado el build/ejecución en Docker Linux ni los límites de CPU/memoria del evaluador.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU, sin pesos neuronales.
- GPU recomendadas: no aplica; el pipeline está diseñado para ejecución en CPU.
- Cabe en hardware de consumo: sí, según la comprobación local en CPU de Mac; no se han validado los límites de CPU/memoria del evaluador.
- Despliegue: Docker (build que genera ambos índices de referencia con binarios Linux incluidos), con selección de binario AVX2 o SSE2 y uso consistente de la misma variante en inferencia.
- Latencia y throughput: 452,4 segundos para 11.367 entradas únicas en CPU de Mac (aproximadamente 25 entradas por segundo, dato derivado del tiempo medido); límite de 220 s para MMseqs2 por lote y presupuesto compartido de 535 s para búsquedas dentro de un evaluador de 600 s.
- Almacenamiento: repositorio de aproximadamente 0,1 GB más los índices generados en el build.

## Comparativa con modelos similares

| Modelo | Enfoque | Datos | Licencia | Disponibilidad |
|---|---|---|---|---|
| ec-new-v5 | MMseqs2 + DIAMOND + re-ranker de árboles | Solo `train.parquet` (223.764 pares) | MIT | Hugging Face (0 descargas) |
| v3 (versión previa del mismo autor) | Búsqueda DIAMOND very-sensitive con fallback neural train-only | Mismo conjunto de entrenamiento | no disponible | Referenciada en la model card de ec-new-v5 |
| Alternativas de terceros para clasificación EC | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El propio autor declara que los resultados locales no establecen una mejora fiable sobre v3; la diferencia agrupada es negativa (-0,000203) y el intervalo de bootstrap incluye el cero.
- La evaluación completa en Docker Linux y los límites de CPU/memoria del evaluador no se han probado localmente; las comprobaciones en macOS no certifican el rendimiento en Linux.
- Los folds 3 y 4 ya se habían usado en experimentos previos del proyecto, por lo que no constituyen un conjunto de test nuevo ni una estimación de leaderboard.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de asignaciones EC incorrectas cuando la homología es débil o ambigua.
- Solo se entrena con el fichero `train.parquet` proporcionado, sin bases de datos proteicas externas ni pesos preentrenados; la cobertura queda limitada a las 4.614 etiquetas EC presentes.
- Dependencia de binarios Linux incluidos y de la variante AVX2/SSE2 registrada en el build; si el ejecutable no puede correr en inferencia se recurre al pipeline v3 original.
- Los límites de tiempo (220 s para MMseqs2, 535 s para búsquedas) pueden dejar consultas sin procesar; en ese caso se conserva la predicción de v3.
- Licencia MIT: permite uso comercial, pero no se han publicado garantías de rendimiento ni validación externa.
- Sin descargas ni interacciones registradas en Hugging Face; no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Will-of-D/ec-new-v5
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
