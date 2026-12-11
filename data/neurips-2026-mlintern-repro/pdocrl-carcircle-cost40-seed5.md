# Neurips-2026-MLIntern-Repro/pdocrl-carcircle-cost40-seed5

## Resumen

PDOCRL (carcircle, cost40, seed5) es un checkpoint de politica entrenada, no un modelo de lenguaje. Se trata de la reproduccion minimalista del articulo "Offline Constrained RL under Partial Data Coverage" (arXiv:2505.17506, NeurIPS 2026), publicada por el equipo Neurips-2026-MLIntern-Repro. El artefacto contiene los pesos de una politica neuronal entrenada con el algoritmo PDOCRL sobre el entorno OfflineCarCircle-v0 de DSRL, con un limite de coste de 40 y la semilla 5.

El modelo resuelve un problema de aprendizaje por refuerzo offline con restricciones de seguridad: aprender una politica que maximice la recompensa sin superar un presupuesto de coste acumulado, partiendo exclusivamente de un dataset de transiciones previamente recogido y bajo cobertura parcial de datos. Es relevante para la comunidad de RL seguro porque valida de forma reproducible los hiperparametros del articulo original y publica el registro completo de evaluacion.

El checkpoint es un MLP de dos capas ocultas de 256 unidades, entrenado durante 100.000 pasos de gradiente con batch de 512. No es un modelo generativo ni tiene capacidades de texto, codigo o vision: su unico cometido es emitir acciones continuas en el entorno CarCircle. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de dos capas ocultas [256, 256] (politica actor de PDOCRL) |
| Parametros totales | no disponible (MLP pequeno; no se publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de control continuo, no secuencial textual) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante, sin variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt` con `model_state` y `config`), mas `result.json` y `config.json` |
| Entorno | OfflineCarCircle-v0 (DSRL) |
| Limite de coste | 40 |
| Semilla | 5 |
| Pasos de entrenamiento | 100.000 |
| Batch size | 512 |
| Descuento (gamma) | 0.99 |
| Frecuencia de evaluacion | cada 2.500 pasos |
| Libreria | osrl |

## Arquitectura y entrenamiento

La politica es una red neuronal feedforward con dos capas ocultas de 256 unidades, entrenada con el algoritmo PDOCRL (offline constrained RL bajo cobertura parcial de datos). El entrenamiento sigue los hiperparametros del articulo: 100.000 pasos de gradiente, batch de 512, gamma de 0.99 y evaluacion cada 2.500 pasos. El objetivo combina la maximizacion de recompensa con una restriccion de coste acumulado (limite 40 en este checkpoint), lo que obliga a la politica a mantener el coste esperado por debajo del umbral mientras optimiza el retorno.

La innovacion metodologica del articulo reside en tratar el problema de cobertura parcial de datos: el dataset offline no cubre uniformemente el espacio de estados-acciones, y PDOCRL incorpora correcciones para evitar la extrapolacion erronea de valores en regiones con soporte escaso. El checkpoint se evalua con el protocolo `examples/eval/eval_pdocrl.py`, usando la puntuacion normalizada de DSRL mediante `env.get_normalized_score` sobre el checkpoint final y 10 episodios.

## Capacidades

- Generacion de acciones continuas en el entorno OfflineCarCircle-v0 de DSRL.
- Optimizacion de recompensa sujeta a una restriccion de coste acumulado (limite 40).
- Aprendizaje offline: no requiere interaccion con el entorno durante el entrenamiento.
- Operacion bajo cobertura parcial de datos, segun el planteamiento del articulo.
- Evaluacion reproducible: incluye `result.json` con el registro completo y `config.json` con la configuracion de entrenamiento.
- Carga directa mediante `osrl.algorithms.PDOCRL`.
- No soporta tool calling, function calling, agentes multi-paso, texto, codigo, matematicas, vision ni audio.

## Casos de uso

- Reproduccion de resultados academicos: cargar `model.pt` con `osrl.algorithms.PDOCRL` y replicar la evaluacion de 10 episodios para verificar la puntuacion normalizada publicada (0.421 de recompensa, 0.418 de coste).
- Baseline en investigacion de RL seguro: usar este checkpoint como referencia de politica factible (coste 16.70 frente al limite 40) al comparar nuevos algoritmos constrained.
- Estudio de la varianza entre semillas: este checkpoint corresponde a la semilla 5; combinarlo con las demas semillas del mismo autor permite medir la dispersion de recompensa y coste, que la propia model card califica de alta.
- Analisis del trade-off recompensa-coste: el par (0.421, 0.418) frente al resultado del articulo (0.63, 0.11) sirve para estudiar como distintos umbrales de coste desplazan la frontera de Pareto.
- Docencia en RL offline: ejemplo minimo y ejecutable de entrenamiento constrained con hiperparametros documentados y artefactos completos.
- Validacion de infraestructura de evaluacion: probar el pipeline `examples/eval/eval_pdocrl.py` y la normalizacion DSRL antes de lanzar experimentos propios a mayor escala.

## Benchmarks y rendimiento

Evaluacion del checkpoint final sobre 10 episodios, segun la model card:

| Metrica | Normalizada | Bruta | Referencia |
|---|---|---|---|
| Recompensa | 0.421 | 227.10 | Articulo (CarCircle, PDOCRL): 0.63 |
| Coste | 0.418 | 16.70 | Limite: 40; articulo: 0.11 |

El resultado es factible (coste bruto por debajo del limite de 40). La entrada del articulo promedia 3 semillas sobre distintos umbrales, por lo que la comparacion directa con una unica semilla no es concluyente; la propia model card senala que la varianza entre semillas es alta tambien en el articulo. No se han publicado otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; la politica es un MLP de dos capas de 256 unidades y el repositorio completo ocupa 0.0 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX 1060, RTX 3060 o superiores; tambien es viable en CPU.
- Cabe holgadamente en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: carga mediante `osrl.algorithms.PDOCRL` en PyTorch; requiere el entorno DSRL y el repositorio oficial `komin0407/PDOCRL` para la evaluacion.
- Latencia y throughput: no disponibles; al tratarse de un MLP diminuto, la latencia vendra dominada por el paso del entorno, no por la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Entorno | Recompensa normalizada | Coste normalizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PDOCRL CarCircle cost40 seed5 (este) | MLP [256,256] | OfflineCarCircle-v0 | 0.421 | 0.418 | MIT | Hugging Face |
| PDOCRL CarCircle (entrada del articulo) | MLP [256,256] | OfflineCarCircle-v0 | 0.63 | 0.11 | MIT (implementacion oficial) | GitHub |
| Otras semillas del mismo autor | MLP [256,256] | OfflineCarCircle-v0 | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos publicados de otros algoritmos constrained comparables (por ejemplo, variantes de CPO o COptiDICE) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, codigo ni imagenes; cualquier uso fuera del entorno CarCircle carece de sentido.
- Resultado de una unica semilla (seed 5) con 10 episodios de evaluacion; la incertidumbre estadistica es alta y no debe interpretarse como rendimiento esperado.
- La recompensa normalizada (0.421) queda por debajo de la entrada del articulo (0.63) y el coste normalizado (0.418) muy por encima (0.11); la discrepancia puede deberse a la semilla, al umbral concreto o a diferencias de reproducibilidad.
- Entrenado exclusivamente con datos offline de cobertura parcial; el rendimiento fuera de la distribucion del dataset no esta garantizado.
- Depende de la version de `osrl` y del entorno DSRL; cambios de version pueden romper la carga del checkpoint.
- Sin descargas ni validacion externa en el momento de la consulta; el artefacto no ha sido auditado por terceros.
- Licencia MIT permite uso comercial, pero el uso responsable recae en quien despliega la politica; no hay garantias implicitas de seguridad en entornos reales.

## Enlaces

- Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/pdocrl-carcircle-cost40-seed5
- Articulo: https://arxiv.org/abs/2505.17506
- Implementacion oficial: https://github.com/komin0407/PDOCRL
- Demo en ML Intern: https://hf.co/chat?mode=ml-intern
