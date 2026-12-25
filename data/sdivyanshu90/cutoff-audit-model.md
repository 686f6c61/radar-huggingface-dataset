# sdivyanshu90/cutoff-audit-model

## Resumen

Cutoff-audit-model es un clasificador de texto en formato ONNX desarrollado por el usuario sdivyanshu90 que se apoya en el encoder congelado de `sentence-transformers/all-MiniLM-L6-v2`. Su objetivo es auditar afirmaciones sobre fechas de soporte o retirada de productos frente a una fecha de corte (cutoff date), clasificándolas en tres estados: válida, obsoleta (stale) o no verificable. La cabeza de clasificación combina logits de reglas fijas con un residuo entrenado sobre embeddings congelados y características temporales estandarizadas.

El modelo es relevante no por su rendimiento, sino como caso documentado de publicación bajo anulación explícita del usuario (PUBLIC_BY_USER_OVERRIDE). La model card indica que el gate de validación no se superó y que la cabeza aprendida no aporta valor incremental sobre la línea base combinada de embeddings y reglas. El autor lo publica a pesar de ello por instrucción directa del propietario de la cuenta.

Los datos disponibles son escasos: el repositorio ocupa aproximadamente 0,1 GB, no registra descargas ni likes, y la información sobre parámetros totales, contexto máximo fuera de la capa del encoder y cuantizaciones no está detallada en la ficha. El modelo se anuncia bajo licencia Apache-2.0 con un dataset asociado bajo CC0-1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder MiniLM congelado (ONNX) con pooling por media sobre la máscara de atención, normalización L2 y una cabeza de clasificación residual guiada por reglas |
| Parámetros totales | No disponible (el modelo base es all-MiniLM-L6-v2; el número exacto no se indica) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 192 tokens (límite explícito del encoder) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (cabeza y código); modelo base bajo Apache-2.0 en la revisión `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`; dataset bajo CC0-1.0 |
| Formato de pesos | ONNX |
| Biblioteca | onnx |
| Tarea | Text classification |
| Semilla | 20261225 |
| Entrenamiento | Solo CPU, gasto de 0,00 USD |
| Repositorio | 0,1 GB |
| Dataset asociado | `sdivyanshu90/cutoff-audit-data` |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder MiniLM-L6-v2 en su revisión fijada, ejecutado en ONNX y congelado durante el entrenamiento. Sobre el vector resultante del pooling por media con máscara de atención y normalización L2, se añade una cabeza que suma logits fijos de reglas "libres de oráculo" (oracle-free) con un residuo entrenado sobre embeddings congelados y características temporales y de ciclo de vida estandarizadas. La cabeza se entrena mediante destilación de consistencia dentro de grupos (within-group consistency distillation).

La selección del modelo se realizó únicamente con el conjunto de entrenamiento y validación. Los artefactos de plantilla fueron eliminados tras un ablation solo en validación. El conjunto de test congelado y el holdout independiente no se emplearon para ajustar, calibrar, afinar umbrales ni seleccionar el modelo, y no se evaluaron después del fallo del gate de validación. La receta concreta de datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no está disponible en la model card.

## Capacidades

- Clasificación de afirmaciones sobre fechas de soporte o retirada en tres etiquetas: valid, stale y unverifiable.
- Evaluación relativa a una fecha de corte arbitraria que se pasa al modelo en inferencia.
- Producción de probabilidades calibradas y una medida de confianza en la salida.
- Generación de una prueba de falsabilidad (`falsifiability_test`) asociada a la evaluación.
- Ejecución en CPU sobre el bundle ONNX, sin necesidad de GPU en inferencia mínima.
- No dispone de generación de texto, razonamiento multi-paso, tool calling ni capacidades multimodales; no hay información que indique soporte multilingüe.

## Casos de uso

- Auditoría de soporte documental: dado un documento técnico que declare soporte hasta cierto año, clasificar la afirmación como válida en la fecha de corte indicada y marcar como obsoleta cualquier ventana caducada.
- Revisión de documentación de producto antes de una release: detectar automáticamente afirmaciones sobre soporte comunitario o de seguridad que hayan quedado desactualizadas respecto a la fecha objetivo.
- Control de calidad de bases de conocimiento: filtrar entradas marcadas como unverifiable cuando falta un límite temporal concreto en el texto.
- Ensamblaje de informes de cumplimiento: usar la salida calibrada y la prueba de falsabilidad como evidencia para revisores humanos, con trazabilidad de la decisión.
- Pruebas de regresión de pipelines de auditoría: servir como clasificador de referencia en conjuntos sintéticos en los que se controlan fechas de retirada insertadas artificialmente.
- Investigación sobre calibración y destilación: reutilizar el modelo como ejemplo reproducible de destilación de consistencia dentro de grupos y como referencia para comparar calibración (ECE) en tareas de clasificación temporal.

## Benchmarks y rendimiento

Resultados de validación (no de test). Los datos corresponden a 360 filas y 60 grupos no vistos.

| Modelo | Macro-F1 | ECE | Clean-valid recall | Perturbation consistency |
|---|---:|---:|---:|---:|
| Zero-shot prototype | 0,4316760 | 0,0377803 | 0,6583333 | 0,5166667 |
| Embedding-only logistic | 0,9777693 | 0,0076837 | 0,9500000 | 0,9555556 |
| Rule-only logistic | 0,9694184 | 0,0294576 | 1,0000000 | 1,0000000 |
| Combined embedding+rule logistic | 1,0000000 | 0,0000680 | 1,0000000 | 1,0000000 |
| Head-bypassed fixed rules | 0,3162946 | 0,2083837 | 0,1166667 | 0,9111111 |
| **Selected residual candidate** | **0,9888858** | **0,0082959** | **1,0000000** | **0,9888889** |

Recall por clase del candidato: valid 1,0; stale 1,0; unverifiable 0,9666667. La mejora mínima de macro-F1 sobre el peor baseline y sobre subconjuntos contrafactuales es -0,0128205, por debajo del +0,02 requerido, lo que provoca el fallo del gate de valor incremental. No se proporcionan resultados de test congelado ni de holdout.

Caso de fallo documentado (`d01-g265-r4`): la afirmación dice que Cinder protocol vX-265 tenía buena reputación desde su publicación del 2020-02-23, pero no ofrece fecha de retirada ni límite de soporte para el cutoff 2020-12-21. La etiqueta oráculo es `unverifiable` y el candidato predijo `stale` con confianza 0,9391299.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio pesa 0,1 GB en total, lo que sugiere una huella pequeña en CPU.
- GPU recomendadas: no disponible; el entrenamiento se ejecutó en CPU y el bundle ONNX está orientado a inferencia en CPU.
- Cabeza en GPU de consumo: no hay datos específicos, aunque el tamaño del repositorio sugiere que puede ejecutarse en cualquier máquina básica.
- Motores de despliegue: ONNX Runtime para el bundle (la inferencia mínima se documenta con `python3 src/predict.py --root . --claim '...' --cutoff-date YYYY-MM-DD`). No hay mención a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han descrito modelos comparables en la información proporcionada. Como referencia, el propio autor compara el candidato frente a baselines internos (regresión logística sobre embeddings, solo reglas, combinado y prototipo zero-shot), cuyos resultados figuran en la tabla de validación anterior. No hay datos de otros modelos públicos de auditoría de fechas de corte para una comparación externa.

## Limitaciones y advertencias

- La versión publicada falló el gate de validación: la mejora de macro-F1 mínima frente a baselines es de -0,0128205, lo que incumple el umbral de +0,02. La publicación se produjo por anulación explícita del propietario de la cuenta (`PUBLIC_BY_USER_OVERRIDE`), no porque el modelo haya pasado las comprobaciones.
- El baseline combinado simple (embedding+rule logistic) supera al candidato en validación (Macro-F1 1,0000000 frente a 0,9888858), lo que cuestiona el valor de la cabeza aprendida.
- El texto de la model card advierte de sesgo de plantilla sintética y de autoría automática (AI-author bias) en el dataset.
- El holdout independiente es independiente del generador, pero no de personas, por lo que la evaluación no está libre de sesgo humano.
- No debe inferirse soporte real de ningún producto a partir de las predicciones del modelo, según indica el propio autor.
- Existe un caso de fallo documentado en la clase `unverifiable` (predicción `stale` con confianza 0,93), lo que evidencia un riesgo de clasificación errónea cuando faltan límites temporales expresos.
- El encoder está limitado a 192 tokens, de modo que afirmaciones con contexto amplio o límites temporales alejados del segmento inicial pueden quedar truncados.
- No hay información disponible sobre sesgos lingüísticos ni sobre evaluación en idiomas distintos del inglés o en dominios distintos del sintético.
- Aunque la licencia Apache-2.0 permite uso comercial, la model card desaconseja explícitamente usar el artefacto para inferir soporte real de productos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdivyanshu90/cutoff-audit-model
- Dataset de entrenamiento y evaluación: sdivyanshu90/cutoff-audit-data (referenciado en la model card)
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Revisión fijada del base: `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`
- Informe de gate: `gate-report.json` (mencionado en la model card; no se enlaza externamente)
- Paper, blog, repositorio o demo adicionales: no disponibles
