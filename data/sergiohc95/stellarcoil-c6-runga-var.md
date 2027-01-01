# SergioHC95/stellarcoil-c6-runga-var

## Resumen

`SergioHC95/stellarcoil-c6-runga-var` es un modelo de tipo ONNX publicado por el usuario SergioHC95 bajo las etiquetas `coilstellaration` y `stellarator`. Por la model card, se trata de un artefacto de inferencia en precisión FP16 y forma variable ("pure FP16-CF variable-shape single-pass") orientado a la familia de tareas `coilstellaration`, un dominio de diseño de bobinas de stellarator. Según el autor, el artefacto reporta un valor "Verbatim DESC VAR" de 0,6450 en modo estricto y 0,8647 en la media, con una proyección HF de 0,203 ms.

El repositorio es muy reciente (creado el 2027-01-01), no registra descargas ni "likes" y ocupa 0,0 GB, lo que indica que los pesos no están presentes o no son cuantificables en el momento de la consulta. La model card es extremadamente escueta: no declara arquitectura, número de parámetros, licencia ni idiomas, y no ofrece enlaces a paper ni repositorio adicional.

Su relevancia actual es limitada pero específica: describe un modelo con soporte declarado para las pistas (`tracks`) `fixed_shape` y `variable_shape`, entrada de forma `(320x640x3)` sin cuantización INT8, y una declaración de cumplimiento "clean-room" (`no_eval_training: true`) que afirma no haber expuesto el entrenamiento, la generación de profesor, la calibración ni la selección a los límites del split `eval` de `proxima-fusion/coilstellaration`. Esa declaración es relevante para evaluaciones reproducibles, pero al no existir artefactos verificables debe contrastarse antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto ONNX; la model card no describe la arquitectura subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (sin INT8, segun la model card) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Forma de entrada | 320x640x3 |
| Pistas soportadas | fixed_shape, variable_shape |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La model card no proporciona información sobre la arquitectura: no se indica si el modelo es un transformer, una CNN, un UNet o una red específica para el problema de diseño de bobinas. Tampoco se detallan el número de capas, cabezas, dimensiones ocultas ni la naturaleza de las entradas del tensor `(320x640x3)`. El único dato técnico explícito es que la inferencia se ejecuta en una sola pasada ("single-pass") con forma variable y sin INT8, en FP16.

En cuanto al entrenamiento, la model card únicamente declara la propiedad `no_eval_training: true`, indicando que ni el entrenamiento, ni la generación del profesor (teacher generation), ni la calibración, ni la selección de checkpoints vieron los límites del split `eval` del dataset `proxima-fusion/coilstellaration`. No se informa del número de tokens ni de muestras, de la composición del dataset, del procedimiento de optimización ni de si hubo ajuste con refuerzo o preferencias. Tampoco se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Inferencia ONNX con soporte declarado para forma fija (`fixed_shape`) y forma variable (`variable_shape`).
- Ejecución en una sola pasada (*single-pass*) a partir de una entrada de forma `(320x640x3)`.
- Operación en FP16 sin cuantización INT8, según indica la model card.
- Proyección HF declarada en 0,203 ms, sin especificación de hardware ni condiciones de medida.
- Generación de texto: no disponible.
- Razonamiento, código, matemáticas o visión: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación reproducible del split `eval` de `proxima-fusion/coilstellaration`: el modelo declara `no_eval_training: true`, lo que permite utilizarlo como referencia dentro de protocolos que exigen aislamiento estricto del conjunto de evaluación.
- Prototipado de inferencia en formato ONNX: al distribuirse como artefacto ONNX con FP16, se puede integrar en runtimes de inferencia estándar (ONNX Runtime) para pipelines de investigación en entorno de contención.
- Experimentos de forma variable: la pista `variable_shape` permite alimentar entradas de distinta geometría sin recompilar el grafo, útil en estudios de sensibilidad geométrica sobre configuraciones de stellarator.
- Pruebas de comparación de precisión: al no usar INT8, el artefacto sirve como línea base FP16 frente a variantes cuantizadas en estudios de degradación de calidad.
- Validación en entornos con recursos limitados: si los pesos se publican, la inferencia sin INT8 con una única pasada y una proyección de 0,203 ms reportada facilita pruebas rápidas en CPU o GPU de gama media.
- Integración en pipelines de CI para comprobar la integridad del artefacto: comprobar que el ONNX carga, respeta las pistas declaradas y no introduce cuantización INT8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta las métricas internas "Verbatim DESC VAR: 0.6450 strict / 0.8647 mean" y "proj HF 0.203 ms", sin definición del benchmark, del conjunto de test ni del hardware utilizado.

## Requisitos de hardware

- VRAM estimada: no disponible (el repositorio ocupa 0,0 GB, por lo que no se pueden calcular requisitos a partir del tamaño de los pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia ONNX con ONNX Runtime; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI (el formato y el dominio no son de un LLM).
- Latencia y throughput: la model card reporta una proyección HF de 0,203 ms, sin especificar GPU, batch ni precisión del hardware de referencia.

## Comparativa con modelos similares

No disponible. La model card no menciona artefactos alternativos de la misma categoría (stellarator / coilstellaration) ni de la organización `proxima-fusion`, y el repositorio no presenta comparativas.

## Limitaciones y advertencias

- La model card no declara licencia, por lo que no se puede presumir permiso de uso comercial sin verificación externa.
- El repositorio muestra 0,0 GB y 0 descargas; los pesos pueden no estar publicados o estar en acceso restringido.
- No se especifican arquitectura, parámetros ni idiomas: es imposible estimar coste computacional o comportamiento fuera del dominio previsto.
- El dominio (stellarator / diseño de bobinas) es altamente especializado; no cabe esperar capacidades generales de lenguaje, razonamiento ni visión.
- El formato ONNX con FP16 y sin INT8 supone un coste de memoria mayor que una variante cuantizada equivalente, aunque no se dispone de cifras exactas.
- Las métricas declaradas ("0.6450 strict / 0.8647 mean" y "0.203 ms") no vienen acompañadas de definición, conjunto de evaluación, hardware ni protocolo de medida, por lo que no son reproducibles con la información actual.
- La afirmación `no_eval_training: true` es una declaración del autor: no hay evidencia verificable incluida en el repositorio.
- El modelo no incluye documentación sobre límites de contexto, sesgos o riesgo de alucinación; no es un modelo generativo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-c6-runga-var
- Dataset citado en la model card (`proxima-fusion/coilstellaration`): https://huggingface.co/datasets/proxima-fusion/coilstellaration
