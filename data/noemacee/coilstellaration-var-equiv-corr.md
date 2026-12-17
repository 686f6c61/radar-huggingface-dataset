# noemacee/coilstellaration-var-equiv-corr

## Resumen

`coilstellaration-var-equiv-corr` es un modelo neuronal en formato ONNX desarrollado por el usuario `noemacee` para el benchmark `coilstellaration`, una tarea de optimizacion de bobinas de stellarator (confinamiento magnetico para fusion nuclear). El modelo combina una semilla neuronal equivariante ("equivariant neural seed") con un corrector de gradiente fisico de un paso sobre una malla `12x12`, y soporta dos pistas de evaluacion: `fixed_shape` y `variable_shape`.

El artefacto se publica como un unico fichero ONNX de 16,75 MB (opset 17), lo que sugiere un modelo compacto orientado a inferencia rapida en lugar de un LLM generativo. La relevancia actual radica en su aplicacion a un problema de ingenieria de fusion: sustituir o acelerar optimizaciones iterativas costosas de geometria de bobinas mediante un surrogate neuronal con correccion fisica.

No se dispone de informacion sobre arquitectura interna, parametros, licencia ni idiomas; la unica metrica reportada por el autor es una evaluacion local en `variable_shape` con `n=60`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (semilla neuronal equivariante + corrector de gradiente fisico de 1 paso; red neuronal, no LLM) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de optimizacion geometrica, no de texto) |
| Tipos de cuantizacion | No disponible (artefacto distribuido en ONNX, presumiblemente FP32) |
| Idiomas soportados | No aplica / no disponible |
| Licencia | No disponible |
| Formato de pesos | ONNX (opset 17), 16,75 MB |

## Arquitectura y entrenamiento

La model card describe el modelo como una "semilla neuronal equivariante" original seguida de un "corrector de gradiente fisico de un paso" (`1-step 12x12 physics-gradient corrector`). Esto indica un diseno hibrido: una red equivariante que propone una geometria inicial de bobinas y un paso de refinamiento guiado por el gradiente de una funcion de perdida fisica sobre una discretizacion de 12x12. El modelo soporta explicitamente dos pistas de evaluacion, `fixed_shape` y `variable_shape` (`supported_tracks="fixed_shape,variable_shape"`).

No se proporcionan datos sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens o ejemplos vistos, ni si se emplearon tecnicas de ajuste fino o regularizacion especificas. Tampoco se detalla la funcion de perdida fisica ni el esquema de equivarianza (grupo de simetria, tipo de capas equivariantes). El unico dato de entrenamiento implicito es que el artefacto se exporto a ONNX opset 17 y ocupa 16,75 MB.

## Capacidades

- Prediccion de geometrias de bobinas de stellarator en las pistas `fixed_shape` y `variable_shape`.
- Refinamiento de un paso mediante gradiente de una funcion fisica sobre malla 12x12.
- Inferencia en formato ONNX (compatible con ONNX Runtime, TensorRT, etc.).
- Evaluacion local reproducible mediante el script `eval_local.py` del autor.
- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones.
- No dispone de tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Optimizacion de bobinas en diseno de stellarators: el modelo actua como surrogate rapido que propone una geometria inicial y la refina en un paso, reduciendo el coste de optimizaciones iterativas basadas en simulacion magnetica completa.
- Exploracion de espacio de diseno en `variable_shape`: permite evaluar rapidamente configuraciones con forma variable durante campanas de busqueda o barrido de hiperparametros.
- Evaluacion comparativa en el benchmark `coilstellaration`: sirve como baseline reproducible para medir mejoras de otros metodos en las metricas `strict`, `soft0.9` y `mean`.
- Integracion en pipelines de investigacion en fusion: al ser ONNX, puede embeberse en flujos Python/C++ con ONNX Runtime sin dependencias de frameworks de entrenamiento.
- Prototipado de correctores fisicos: el componente de "1-step physics-gradient corrector" puede reutilizarse como modulo de refinamiento en otros surrogates de geometria.
- Validacion local de modelos candidatos: el script `eval_local.py` y la configuracion `n=60` permiten comparar variantes del modelo en un entorno controlado antes de lanzar evaluaciones a mayor escala.

## Benchmarks y rendimiento

Unica metrica reportada por el autor en la model card (evaluacion local, pista `variable_shape`, `n=60`):

| Metrica | Valor |
|---|---|
| `strict` | 0,1667 |
| `soft0.9` | 0,2333 |
| `mean` | 0,4749 |
| Tiempo por evaluacion | 20,258 ms |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el artefacto ONNX ocupa 16,75 MB, por lo que cabe holgadamente en cualquier GPU consumer (menos de 1 GB en FP32 con overhead de runtime).
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (RTX 3060 o superior, A100, H100); tambien es viable en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier modelo actual.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), TensorRT, OpenVINO; no aplica vLLM, llama.cpp ni Ollama por no ser un LLM.
- Latencia y throughput: el autor reporta 20,258 ms por evaluacion en `variable_shape` con `n=60` (entorno no especificado).

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otros modelos comparables del benchmark `coilstellaration` ni variantes publicadas por el mismo autor.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-17, por lo que no hay validacion externa de la comunidad.
- Las metricas reportadas (`strict=0,1667`, `soft0.9=0,2333`, `mean=0,4749`) son bajas en terminos absolutos y provienen de una evaluacion local con `n=60`, muestra pequena y sin protocolo de validacion publicado.
- No se documenta la arquitectura interna, el dataset de entrenamiento ni el esquema de equivarianza, lo que dificulta la reproducibilidad.
- El modelo esta especializado en un unico dominio (geometria de bobinas de stellarator) y no es transferible a tareas generales.
- El rendimiento puede degradarse fuera de la distribucion de configuraciones usada en entrenamiento; no se reportan estudios de robustez.
- No hay informacion sobre sesgos, alucinacion ni comportamiento fuera de las pistas `fixed_shape` y `variable_shape`.

## Enlaces

- Hugging Face: https://huggingface.co/noemacee/coilstellaration-var-equiv-corr
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
