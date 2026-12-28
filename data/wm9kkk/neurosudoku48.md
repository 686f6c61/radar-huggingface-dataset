# wm9kkk/NeuroSudoku48

## Resumen

NeuroSudoku48 es un modelo de 111.678 parámetros desarrollado por el usuario wm9kkk que resuelve tableros de Sudoku completos en una única pasada de inferencia. El modelo recibe una cuadrícula de 9 × 9 con ceros en las casillas vacías y devuelve como salida una cuadrícula de la misma forma con los 81 dígitos resueltos. No utiliza máscaras específicas del Sudoku, backtracking ni correcciones externas: la relación posicional se aprende directamente de los datos.

La arquitectura es un Transformer compartido que mantiene 48 estados ocultos paralelos y los propaga a lo largo de 60 pasos, combinándolos al final mediante una cabeza de pooling aprendida. Se distribuye en dos formatos listos para producción: ONNX (opset 18) y TorchScript, ambos con grafos y pesos autocontenidos. El modelo se entrenó con 990.000 pares sintéticos de tablero enigma y solución, con unicidad verificada por un solucionador clásico.

Es relevante porque demuestra que una red neuronal muy pequeña (unos 0,11 M de parámetros, repositorio de 0,0 GB) puede resolver problemas combinatorios de Sudoku con precisión alta en CPU, lo que abre la puerta a inferencia embebida sin GPU. El idioma declarado es "zxx" (sin contenido lingüístico), coherente con una tarea puramente numérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer compartido con 48 estados ocultos paralelos y 60 pasos, más cabeza de pooling aprendida |
| Parametros totales | 111.678 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana textual; entrada fija de 9 × 9 (81 casillas) |
| Tipos de cuantizacion | No disponible (solo se distribuye en formatos de precisión estándar) |
| Idiomas soportados | zxx (sin contenido lingüístico) |
| Licencia | No disponible |
| Formato de pesos | ONNX (opset 18) y TorchScript |

## Arquitectura y entrenamiento

El núcleo del modelo es un Transformer compartido que ejecuta 48 estados ocultos en paralelo durante 60 pasos de inferencia. Cada estado arranca con un desplazamiento (offset) fijo distinto, y una cabeza de pooling entrenada combina las predicciones de los 48 estados para producir la cuadrícula de salida de 9 × 9 en una única llamada. La arquitectura aprende de datos la relación entre posiciones, sin incorporar reglas del Sudoku codificadas a mano.

El entrenamiento utilizó 990.000 pares sintéticos de enigma y solución generados con un solucionador clásico que verificaba la unicidad de cada puzle durante la generación. La cabeza de pooling se entrenó con 20.736 predicciones sobre 432 tableros de entrenamiento. No se han publicado detalles sobre el optimizador, la composición por dificultad del dataset ni la duración del entrenamiento.

## Capacidades

- Resolución completa de tableros de Sudoku 9 × 9 en una única pasada de inferencia (salida de Las 81 casillas simultáneamente).
- Entrada de cuadrícula 9 × 9 con valores enteros de 0 a 9, donde 0 indica casilla vacía.
- Generación de tabla completa de dígitos como tensor int64 en ONNX y tensor int64 en TorchScript.
- Inferencia en CPU sin requisitos de GPU.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso textual ni capacidades multilingües.
- No dispone de modo de pensamiento (thinking), visión ni audio.
- No puede certificar una solución ni detectar puzles ambiguos.

## Casos de uso

- Resolución de puzles de Sudoku en aplicaciones móviles o de escritorio: el modelo puede ejecutarse íntegramente en CPU con ONNX Runtime y devolver la solución completa de un tablero en una sola inferencia, lo que simplifica la integración para aplicaciones sin GPU.
- Validación automática de tableros generados por un generador clásico: el modelo resuelve el tablero y un módulo de comparación verifica que la solución coincide con la referencia, útil para pipelines de test de generadores de Sudoku.
- Procesamiento por lotes de un banco de puzles: al ser de muy pequeño tamaño (111.678 parámetros), es apto para ejecutar cientos de resoluciones consecutivas en entornos con presupuesto de cómputo limitado; el autor reporta 120 puzles resueltos en 33,57 segundos en CPU.
- Inferencia en dispositivos embebidos o de borde: el modelo ONNX con 0,0 GB de repositorio puede desplegarse en Raspberry Pi, dispositivos IoT o navegadores mediante ONNX Runtime Web, sin necesidad de aceleradores externos.
- Componente educativo o de benchmark: sirve como caso práctico de aplicación de Transformers ligeros a tareas combinatorias no lingüísticas, ideal para demostrar arquitecturas de estados paralelos en un entorno controlado.
- Generación de datos de entrenamiento sintéticos por imitación: el modelo como oráculo rápido para etiquetar tableros de Sudoku en pipelines de aumento de datos, aunque, al poder cometer errores, su uso requiere validación posterior.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (sin datos de benchmarks estándar como MMLU, HumanEval o GSM8K, no aplicables a una tarea numérica):

| Evaluacion | Tableros exactos | Nota |
|---|---:|---|
| Muestra de Sudoku.com, ONNX, 20 por dificultad | 120/120 | 33,57 s de inferencia total en CPU |
| Extremo, usado durante desarrollo | 200/200 | — |
| Extremo, reservado para test de exportación | 100/100 | — |
| Holdout sintético, PyTorch | 999/1.000 | — |

No se han publicado resultados de benchmarks en la informacion disponible para tareas estándar de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima, no disponible en cifras exactas; el modelo es de 111.678 parámetros y cabe sobradamente en memoria RAM estándar en CPU.
- GPU recomendadas: no es necesario GPU; funciona en CPU con ONNX Runtime (CPUExecutionProvider) o PyTorch en CPU.
- Cabe en consumer GPU: sí, en cualquier GPU consumer (incluso integrada) y también en CPU sin aceleración.
- Opciones de despliegue: ONNX Runtime (opset 18) y TorchScript. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: el autor reporta 33,57 segundos para 120 puzles en CPU, es decir, aproximadamente 0,28 s por puzle en promedio; no se especifica el hardware de CPU utilizado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. No hay referencias a alternativas de resolución de Sudoku neuronal con parámetros, contexto y licencia documentados.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroSudoku48 | 111.678 | Cuadricula 9×9 fija | 120/120 en Sudoku.com; 999/1.000 en holdout sintetico | No disponible | ONNX y TorchScript |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo puede cometer errores, incluidos cambios sobre dígitos dados como pistas (gives) del tablero original.
- No puede certificar una solución ni detectar puzles ambiguos o mal formados.
- El idioma declarado es "zxx", lo que confirma que no tiene ninguna capacidad lingüística; no sirve para texto, chat ni otras tareas de NLP.
- La licencia no está disponible, por lo que no se puede confirmar si se permite uso comercial; debe consultarse con el autor antes de desplegarlo en producción.
- El formato de entrada es estricto (tensor 9 × 9 de enteros en rango 0-9 con nombre `board` en ONNX) y la salida es un tensor de la misma forma; entraña riesgo de incompatibilidad con entornos que no respeten el esquema exacto.
- No hay datos sobre sesgos conocidos ni sobre robustez frente a puzles fuera de la distribución de entrenamiento (por ejemplo, puzles de fuentes distintas a Sudoku.com o sintéticos).
- Aunque el rendimiento reportado es alto, las cifras provienen exclusivamente del autor y no han sido auditadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/wm9kkk/NeuroSudoku48
- Sudoku.com (muestra usada por el autor): https://sudoku.com/ru/
- No se han encontrado otros enlaces a papers, blogs, repositorios o demos en la información disponible.
