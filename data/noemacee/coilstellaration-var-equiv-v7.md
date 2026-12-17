# noemacee/coilstellaration-var-equiv-v7

## Resumen

`coilstellaration-var-equiv-v7` es un modelo neuronal puro y equivariante desarrollado por el usuario de Hugging Face `noemacee`, orientado al benchmark `coilstellaration-bench` de diseño de bobinas para reactores de fusión de tipo stellarator. El modelo procesa configuraciones de bobinas como tokens y predice propiedades físicas bajo un esquema de pérdida física multi-regimen (`loose`, `medium`, `tight`) sobre una superficie de 24x24 y con `P_BS=32`.

Con 4,36 millones de parámetros y un tamaño de repositorio de 8,87 MB en formato ONNX (opset 17), el modelo está pensado para inferencia rápida (1,205 ms por evaluación local) y soporta dos pistas de evaluación: `fixed_shape` y `variable_shape`. Su relevancia radica en que aborda un problema de ingeniería de fusión —la optimización de geometrías de bobinas— mediante un modelo ligero, equivariante y desplegable en entornos con recursos limitados, aunque la información pública disponible sobre el modelo es muy escasa.

No se dispone de datos sobre licencia, idiomas soportados ni pipeline de uso, por lo que su aplicabilidad en producción fuera del benchmark debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer equivariante de tokens de bobina + ResMLP |
| Parametros totales | 4,36 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX, opset 17) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo combina atención equivariante sobre tokens de bobina con un bloque ResMLP. La naturaleza equivariante implica que las predicciones son invariantes o covariantes frente a transformaciones geométricas de las bobinas, lo que es deseable en un problema físico con simetrías. Soporta explícitamente dos pistas de evaluación, `fixed_shape` y `variable_shape`, lo que permite evaluar tanto configuraciones de geometría fija como variable.

El entrenamiento emplea una pérdida física multi-regimen con currículo (`loose`, `medium`, `tight`), sobre una superficie de 24x24 y con `P_BS=32`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (poco probable dado el dominio físico). Tampoco se detallan innovaciones adicionales como decodificación especulativa.

## Capacidades

- Evaluación de configuraciones de bobinas de stellarator en las pistas `fixed_shape` y `variable_shape`.
- Predicción de propiedades físicas bajo distintos regímenes de exigencia (`loose`, `medium`, `tight`).
- Inferencia rápida: 1,205 ms por evaluación local en el conjunto `variable_shape` con `n=60`.
- Exportación a ONNX (opset 17), lo que facilita el despliegue en runtimes de inferencia estándar.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento.

## Casos de uso

- Exploración de geometrías de bobinas en entornos de simulación: el modelo puede evaluar rápidamente configuraciones candidatas (1,205 ms por evaluación) antes de lanzar simulaciones físicas costosas, gracias a su naturaleza equivariante y su bajo coste computacional.
- Búsqueda y optimización de diseños en `variable_shape`: al soportar geometrías variables, permite integrarse en bucles de optimización evolutiva o basada en gradientes para refinar formas de bobina.
- Filtrado previo en pipelines de diseño de stellarators: con 4,36 M de parámetros y formato ONNX, puede desplegarse como etapa de cribado en un pipeline mayor que descarte configuraciones poco prometedoras.
- Evaluación comparativa en el benchmark `coilstellaration-bench`: sirve como línea base reproducible para comparar con otros modelos del mismo benchmark, dado que expone métricas `strict`, `soft0.9` y `mean`.
- Despliegue en entornos con recursos limitados: el tamaño de 8,87 MB en ONNX permite ejecutarlo en CPU o en GPUs de gama baja, útil en estaciones de trabajo de laboratorio.
- Prototipado de investigación en fusión: al ser un modelo pequeño y equivariante, es adecuado como punto de partida para experimentos académicos sobre aprendizaje equivariante aplicado a física de plasmas.

## Benchmarks y rendimiento

Resultados locales reportados por el autor (`eval_local.py`, pista `variable_shape`, `n=60`):

| Metrica | Valor |
|---|---|
| strict | 0,1500 |
| soft0.9 | 0,2333 |
| mean | 0,4783 |
| Latencia | 1,205 ms |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (4,36 M de parámetros, ~17 MB de pesos; el repositorio ONNX ocupa 8,87 MB), por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no se requiere GPU dedicada; funciona en CPU y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) sin restricciones.
- Cabe en consumer GPU: sí, con margen amplio.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo, opset 17); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: 1,205 ms por evaluación local en `variable_shape` con `n=60` (dato del autor).

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables dentro del benchmark `coilstellaration-bench` ni alternativas públicas de la misma categoría (modelos equivariantes para diseño de bobinas de stellarator).

## Limitaciones y advertencias

- Información muy escasa: no se documentan licencia, idiomas, pipeline ni detalles del dataset de entrenamiento.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Riesgo de alucinación no evaluado en el dominio físico; las predicciones deben validarse contra simulaciones de referencia.
- El rendimiento reportado (`strict=0,1500`, `soft0.9=0,2333`) es moderado y procede de una única evaluación local con `n=60`, sin validación externa publicada.
- El modelo está especializado exclusivamente en el dominio de bobinas de stellarator; no es un modelo de propósito general.
- No se especifican limitaciones de contexto ni de idioma porque el modelo no procesa texto natural.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/noemacee/coilstellaration-var-equiv-v7
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
