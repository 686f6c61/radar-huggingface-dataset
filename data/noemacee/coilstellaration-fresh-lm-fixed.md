# noemacee/coilstellaration-fresh-lm-fixed

## Resumen

`coilstellaration-fresh-lm-fixed` es un artefacto en formato ONNX publicado por el usuario `noemacee` bajo el identificador `noemacee/coilstellaration-fresh-lm-fixed`. No es un modelo de lenguaje generativo al uso: la model card lo describe como un solver hibrido que combina una red neuronal de inicializacion ("neural-seeded") con un solver analitico de Levenberg-Marquardt basado en la ley de Biot-Savart, orientado a la resolucion de problemas de `fixed_shape` dentro del benchmark `coilstellaration-bench` (diseno de bobinas de stellarator).

El modelo se distribuye como un grafo ONNX de opset 17 con un tamano de 31,71 MB, y su semilla es una red equivariante de tokens de bobina denominada `coil_equiv_v20`. El solver aplica un jacobiano analitico de Biot-Savart en varias etapas con refinamiento Cholesky dentro de un `fori_loop`, escalando de matrices de 16x16 a 24x24 y finalmente a 30x30, con reinicios elipticos de desplazamiento suave.

Su relevancia es acotada pero especifica: proporciona una implementacion reproducible y ligera (31,71 MB) de un solver de optimizacion de bobinas para stellarators, un dominio de fisica de plasmas donde los metodos puramente neuronales suelen carecer de precision numerica. El autor reporta una evaluacion local con `n=60` en la que obtiene `strict=1.0000`, `soft0.9=1.0000`, `mean=1.0000` y `failed=0`, con un tiempo de 1168,6 ms en CPU de un solo nucleo con ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal equivariante de tokens de bobina (`coil_equiv_v20`) como semilla + solver analitico de Levenberg-Marquardt con jacobiano de Biot-Savart y refinamiento Cholesky en `fori_loop` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto ONNX opset 17 de 31,71 MB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

La model card describe un pipeline en dos fases. Primero, una red neuronal equivariante de tokens de bobina (`coil_equiv_v20`) genera una inicializacion para el problema de `fixed_shape`. Segundo, un solver analitico de Levenberg-Marquardt calcula el jacobiano de Biot-Savart de forma analitica y refina la solucion mediante factorizacion de Cholesky dentro de un bucle `fori_loop`, en tres etapas de dimension creciente (16x16, 24x24 y 30x30). El solver incorpora reinicios con elipses de desplazamiento suave para evitar minimos locales.

No se proporcionan datos sobre el conjunto de entrenamiento de la semilla neuronal: no se indica el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de ajuste por refuerzo o preferencias. Tampoco se detalla el numero de parametros de la red `coil_equiv_v20`. La unica cifra de rendimiento disponible es la evaluacion local reportada en la model card.

## Capacidades

- Resolucion de problemas de optimizacion de bobinas para stellarators en la tarea `fixed_shape` (`supported_tracks="fixed_shape"`).
- Generacion de inicializaciones mediante una red neuronal equivariante de tokens de bobina.
- Refinamiento numerico con jacobiano analitico de Biot-Savart y Levenberg-Marquardt multi-etapa.
- Factorizacion de Cholesky dentro de un `fori_loop` para las etapas de 16x16, 24x24 y 30x30.
- Reinicios con elipses de desplazamiento suave para escapar de minimos locales.
- Exportacion a ONNX opset 17 para inferencia portable con ONNX Runtime.
- No soporta generacion de texto, codigo, matematicas generales, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Optimizacion de bobinas en diseno de stellarators: el solver puede utilizarse para obtener configuraciones de bobinas que satisfagan la restriccion `fixed_shape` dentro del benchmark `coilstellaration-bench`, aprovechando la inicializacion neuronal y el refinamiento analitico.
- Integracion en pipelines de evaluacion de benchmarks: al ser un artefacto ONNX opset 17 de 31,71 MB, puede cargarse con ONNX Runtime en entornos de evaluacion automatizada para reproducir las metricas reportadas (`strict`, `soft0.9`, `mean`, `failed`).
- Ejecucion en CPU sin GPU: la evaluacion local reportada emplea ONNX Runtime en CPU de un solo nucleo con 1168,6 ms por evaluacion, lo que permite desplegarlo en nodos de calculo sin acelerador.
- Prototipado de metodos hibridos neuro-simbolicos: sirve como referencia de como combinar una red equivariante como semilla con un solver numerico clasico para problemas de fisica.
- Validacion de solvers de Levenberg-Marquardt en dominios fisicos: el codigo del solver (jacobiano de Biot-Savart, Cholesky en `fori_loop`, reinicios elipticos) puede reutilizarse como base para otros problemas de optimizacion con restricciones geometricas.
- Comparacion de estrategias de inicializacion: permite contrastar el rendimiento de la semilla neuronal `coil_equiv_v20` frente a inicializaciones aleatorias o heuristicas en el mismo benchmark.
- Despliegue en entornos con restricciones de memoria: el artefacto de 31,71 MB cabe en cualquier entorno con ONNX Runtime, incluidos contenedores ligeros.

## Benchmarks y rendimiento

La model card reporta una evaluacion local con `n=60`:

| Metrica | Valor |
|---|---|
| `strict` | 1.0000 |
| `soft0.9` | 1.0000 |
| `mean` | 1.0000 |
| `failed` | 0 |
| Tiempo por evaluacion (ORT CPU, 1 nucleo) | 1168,6 ms |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo evaluado; la model card reporta ejecucion en CPU de un solo nucleo con ONNX Runtime. El artefacto pesa 31,71 MB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU.
- Compatibilidad con GPU de consumo: no disponible; el artefacto es ONNX opset 17 y podria ejecutarse con ONNX Runtime en GPU, pero no se documenta.
- Opciones de despliegue: ONNX Runtime (CPU o GPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: 1168,6 ms por evaluacion en CPU de un solo nucleo con ONNX Runtime, segun la evaluacion local del autor con `n=60`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (solvers de bobinas para stellarators o artefactos ONNX del benchmark `coilstellaration-bench`).

## Limitaciones y advertencias

- La model card solo declara soporte para `fixed_shape` (`supported_tracks="fixed_shape"`); no se documenta soporte para otras tareas del benchmark.
- No se especifica la licencia, por lo que el uso comercial y la redistribucion quedan sin marco legal claro.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el artefacto no es un modelo de lenguaje.
- Las metricas reportadas (`strict=1.0000`, `soft0.9=1.0000`, `mean=1.0000`, `failed=0`) provienen de una evaluacion local del autor con `n=60`; no hay validacion independiente ni comparacion con lineas base.
- No se detalla el numero de parametros de la red `coil_equiv_v20` ni los datos de entrenamiento, lo que impide evaluar su generalizacion fuera del conjunto de evaluacion local.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion o mantenimiento por parte de la comunidad.
- El identificador incluye el sufijo `fresh-lm-fixed`, pero la model card no documenta que se corrigio respecto a versiones previas.
- El artefacto depende de ONNX opset 17; versiones antiguas de ONNX Runtime pueden no soportar el grafo.

## Enlaces

- Hugging Face: https://huggingface.co/noemacee/coilstellaration-fresh-lm-fixed
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
