# SergioHC95/stellarcoil-zero-v12-1p-var

## Resumen

StellarCoil-Zero-v12-1p-Var es un modelo ONNX desarrollado por SergioHC95 presentado como un solucionador algebraico de conjuntos de bobinas (coilset) para el benchmark CoilStellaration, orientado a física de fusión por confinamiento magnético y, en concreto, a configuraciones de tipo stellarator. No se trata de una red neuronal convencional: el autor lo describe como un modelo puramente algebraico con un único parámetro escalar, cero nodos `Constant` y ninguna ponderación aprendida, empaquetado en un archivo `model.onnx` de 496.135 bytes (0,47 MiB) e identificado con el hash SHA-256 `b34188022ad7c48b76054571843c9ec9bd7180d1ac02a424a9c17752df2f8b20`.

Su relevancia radica en dos aspectos. Por un lado, cubre las 17 celdas de la rejilla `(n_field_periods, n_coils_per_half_period)` en las dos pistas del benchmark, `fixed_shape` y `variable_shape`, lo que lo convierte en una pieza reutilizable para los flujos de evaluación del benchmark. Por otro, el autor declara mejoras concretas de ingeniería respecto a iteraciones anteriores: un jacobiano Biot-Savart SO(3)-BLAS 3,79 veces más rápido, una corrección exacta en dos operaciones para la rejilla impar DESC de 161×161 en `d_cp`, una protección frente a desbordamiento en float32 para `I / mean(|I|)`, verificación de grueso a fino y una reparametrización por longitud de arco tipo Newton controlada por umbral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo algebraico puro en ONNX; no hay red neuronal ni atención. Un parametro escalar de nivel superior y uno recursivo, con 0 nodos `Constant` |
| Parametros totales | 1 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye como `model.onnx` en float32 aparentemente, pero la model card no lo especifica |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje; la tarea es numérica sobre datos de física) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, 496.135 bytes / 0,47 MiB) |

## Arquitectura y entrenamiento

La arquitectura es explícitamente algebraica: el autor describe el modelo como "100% pure algebraic physics" con cero pesos aprendidos y cero constantes ocultas en el subgrafo. Funciona como un solucionador de bobinas que opera sobre las 17 celdas de `(n_field_periods, n_coils_per_half_period)` en las pistas `fixed_shape` y `variable_shape`. Entre los componentes técnicos declarados están el cálculo del jacobiano Biot-Savart acelerado con SO(3)-BLAS, una corrección para el cálculo de `d_cp` sobre la rejilla impar de DESC (161×161) implementada en dos operaciones, una guarda contra desbordamiento en float32 para la expresión `I / mean(|I|)`, un esquema de verificación de grueso a fino y una reparametrización de longitud de arco con método de Newton condicionada por un umbral.

En cuanto al entrenamiento, la información indica que no hay entrenamiento convencional: el modelo cuenta con un único parámetro escalar algebraico y ningún peso aprendido. La model card marca la sección de higiene como `no_eval_training` y afirma que la validación se realizó exclusivamente sobre un conjunto `val_test` interno de retención con bordes disjuntos, extraído del split `train` de `proxima-fusion/coilstellaration`, con la bandera `eval_split_touched: false`, es decir, sin exposición al split oficial `eval`. No solo no hay RLHF/DPO, sino que no se describe ningún proceso de optimización de parámetros.

## Capacidades

- Resolución de conjuntos de bobinas para el benchmark CoilStellaration en las 17 celdas de `(n_field_periods, n_coils_per_half_period)`.
- Soporte simultáneo de las pistas `fixed_shape` y `variable_shape` en un único artefacto ONNX.
- Evaluación frente a las utilidades oficiales de métricas de DESC (`metrics_utils_v2`), verosímilmente compatible con `desc-opt==0.17.1` según la tabla de la model card.
- Cálculo de jacobianos Biot-Savart con aceleración SO(3)-BLAS.
- Guarda numérica frente a desbordamiento en float32 en la normalización de corrientes `I / mean(|I|)`.
- Verificación de grueso a fino y reparametrización de longitud de arco vía Newton con umbral, orientadas a la robustez numérica del solucionador.
- No se declaran capacidades de generación de texto, visión, audio, tool calling, agentes ni multilingüismo; el artefacto no es un modelo de lenguaje.

## Casos de uso

- Ejecución de la línea base del benchmark CoilStellaration: utilizar el modelo como solucionador de referencia en las 17 celdas de la rejilla para obtener métricas de factibilidad estricta y puntuación media frente a las utilidades DESC oficiales, aprovechando que el autor reporta resultados sobre `val_test` con 7.951 y 2.743 muestras.
- Prototipado de pipelines de optimización de bobinas: integrar el ONNX en un bucle de búsqueda o refinamiento que necesite recalcular jacobianos Biot-Savart de forma rápida, donde la mejora declarada de 3,79× en el jacobiano SO(3)-BLAS reduce el coste por iteración.
- Verificación de rejillas impares en DESC: escenarios que requieran evaluar `d_cp` sobre la rejilla de 161×161 con corrección exacta en dos operaciones, útil para reproducir configuraciones de evaluación en las que versiones previas arrastraban errores numéricos.
- Despliegue ligero en entornos sin GPU: con un artefacto de 0,47 MiB y cero pesos aprendidos, el modelo se puede distribuir en contenedores ONNX Runtime en CPU y ejecutar en nodos de cálculo modestos, con latencias del orden de 484 a 617 ms por evaluación en la plataforma x86_64 citada.
- Automatización de regresión numérica en CI: incluir el ONNX como caso de prueba que compare las salidas frente a valores de referencia y detecte cambios de precisión o desbordamientos en float32 antes de liberar versiones del pipeline de física.
- Evaluación comparativa de solucionadores: usar el modelo como control algebraico sin parámetros aprendidos frente a aproximaciones basadas en redes neuronales entrenadas, aprovechando que el autor garantiza ausencia de fuga hacia el split `eval`.
- Investigación sobre reparametrización de longitud de arco: reproducir el esquema de Newton con umbral para estudiar su efecto en la convergencia de la optimización de conjuntos de bobinas en configuraciones `fixed_shape` y `variable_shape`.

## Benchmarks y rendimiento

Los resultados que figuran a continuación proceden de la tabla de verificación de la model card. El autor indica que se obtuvieron sobre el conjunto interno de retención `val_test` del split `train` de `proxima-fusion/coilstellaration`, sin tocar el split oficial `eval`, y con las utilidades oficiales de métricas de DESC marcadas como `metrics_utils_v2` (referencia `desc-opt==0.17.1` en la cabecera de la tabla).

| Pista (`val_test`, n) | Factibilidad estricta | Puntuación media | Estricta / media / laxa | Tiempo x86_64 2T → proyección HF |
| --- | ---: | ---: | --- | --- |
| `variable_shape` (7.951 / 7.951, 17 celdas) | 0,9842 (7.825 / 7.951) | 0,9980 | 96,80% / 98,42% / 99,96% | 617,0 ms → ~328 ms |
| `fixed_shape` (2.743 / 2.743) | 0,9829 | 0,9992 | 100,0% en laxa | 484,3 ms → ~258 ms |

No se han publicado resultados de benchmarks comparativos frente a otros solucionadores en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual, ya que el artefacto es un ONNX de 496.135 bytes (0,47 MiB) y cero pesos aprendidos; el consumo de memoria vendrá dominado por los tensores intermedios de la evaluación y no por los parámetros del modelo. No se dispone de medición de pico de memoria.
- GPU recomendadas: no hay recomendación específica del autor. Dado el tamaño y el carácter algebraico, el modelo es ejecutable en CPU; en GPU es probable que el cuello de botella sea el lanzamiento de kernels y no el cómputo, pero no se han publicado cifras por GPU concreta.
- Cabe en GPU de consumo: sí, por tamaño (0,47 MiB); no se han publicado tiempos para RTX 4090, A100 ni H100.
- Opciones de despliegue: ONNX Runtime es el entorno natural para un artefacto `model.onnx`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo algebraico no lingüístico.
- Latencia y throughput: la model card reporta 617,0 ms por evaluación en `variable_shape` y 484,3 ms en `fixed_shape` sobre x86_64 con la configuración `2T`, y proyecta aproximadamente 328 ms y 258 ms respectivamente en el hardware de Hugging Face. El número de evaluaciones por segundo equivalente sería de aproximadamente 1,6 (`variable_shape`) y 2,1 (`fixed_shape`) en x86_64 2T, calculado a partir de los tiempos citados.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Cobertura | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| StellarCoil-Zero-v12-1p-Var | ONNX algebraico para coilset de stellarator | 1 escalar, 0 pesos aprendidos | 17 celdas, `fixed_shape` y `variable_shape` | Apache-2.0 | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| Alternativas de la misma categoría | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

La model card no incluye referencias a modelos comparables, y la información disponible no permite construir una comparativa con cifras.

## Limitaciones y advertencias

- No es un modelo neuronal: no hay pesos aprendidos, por lo que no se le deben atribuir capacidades de generalización propias de un modelo entrenado; su comportamiento depende íntegramente de las fórmulas algebraicas implementadas.
- Alcance restringido al benchmark: la validación declarada se limita al conjunto `val_test` interno de `proxima-fusion/coilstellaration` y a las 17 celdas de la rejilla; no hay evidencia publicada sobre su comportamiento fuera de esas configuraciones.
- No se han publicado resultados en el split oficial `eval`; el autor indica explícitamente `eval_split_touched: false`, de modo que el rendimiento en el benchmark oficial no está verificado en la información disponible.
- Factibilidad no perfecta: en `variable_shape` la factibilidad estricta es 0,9842 (126 muestras de 7.951 fuera del criterio estricto) y en `fixed_shape` es 0,9829, por lo que existen casos límite que no cumplen el criterio estricto.
- Dependencia de versión: las métricas se reportan frente a las utilidades oficiales de DESC `metrics_utils_v2` y con la referencia `desc-opt==0.17.1`; cambios de versión podrían alterar la comparabilidad de los resultados.
- Riesgo numérico: la propia model card incluye una guarda frente a desbordamiento en float32 en `I / mean(|I|)`, lo que indica que la precisión simple puede ser problemática en ciertos regímenes.
- Licencia: Apache-2.0 permite uso comercial con los deberes habituales de atribución y conservación de avisos; no se declaran restricciones adicionales de uso en la información disponible.
- Sesgos y multilingüismo: no son aplicables a este tipo de artefacto; los campos de idiomas no están disponibles porque el modelo no procesa lenguaje.
- Metadatos incompletos: la tarea (`pipeline`) no está definida, el repositorio ocupa 0,0 GB según la plataforma, los idiomas no están disponibles y el modelo no registra descargas ni likes, por lo que no se puede medir de forma independiente la adopción o la validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-zero-v12-1p-var
- Benchmark CoilStellaration (Space de evaluación): https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Dataset: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Paper CoilStellaration (Ewers et al.): arXiv:2611.12689
- Paper ConStellaration (Cadena et al.): arXiv:2506.19583
