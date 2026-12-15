# noemacee/coilstellaration-equiv-v15-slim

## Resumen

`coilstellaration-equiv-v15-slim` es un modelo neuronal de prediccion de bobinas (coils) para reactores de fusion tipo stellarator, desarrollado por el usuario noemacee y publicado en Hugging Face bajo licencia MIT. Resuelve la tarea de la pista `fixed_shape` del benchmark `coilstellaration-bench`: dada una superficie magnetica de plasma de forma fija, predecir la geometria de las bobinas que la confinan. Es relevante porque propone un enfoque de inferencia extremadamente ligero (912.711 parametros, 3,5 MB en formato ONNX) que puede ejecutarse en CPU monohilo en menos de 0,2 ms por muestra.

El modelo se presenta como un predictor equivariante entrenado mediante destilacion a partir de soluciones de bobinas fisicamente factibles, con una funcion de perdida basada en fisica de superficies con perturbacion (jittered surface physics loss). No es un modelo de lenguaje: es un modelo de regresion geometrica especifico de dominio, por lo que las categorias habituales de esta ficha (contexto, idiomas, tool calling) no aplican y se marcan como no disponibles.

La informacion publicada es muy escasa: el repositorio ocupa 0,0 GB segun la plataforma y no se documentan datos de entrenamiento, arquitectura interna ni comparativas con otros metodos. Los unicos resultados disponibles son los del benchmark local del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal equivariante (detalles internos no disponibles) |
| Parametros totales | 912.711 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de regresion geometrica, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | MIT |
| Formato de pesos | ONNX (3,5 MB) |

## Arquitectura y entrenamiento

El autor describe el modelo como un predictor de bobinas neural equivariante ("equivariant neural coil predictor") de 912.711 parametros. La etiqueta `onnx` indica que el artefacto distribuido es un grafo ONNX de 3,5 MB, pensado para inferencia rapida en CPU. No se especifica el tipo de capas, el numero de bloques, la dimensionalidad de las representaciones ni el mecanismo de equivarianza empleado.

En cuanto al entrenamiento, la model card indica que el modelo fue destilado a partir de soluciones de bobinas fisicamente factibles ("distilled from physics-feasible coil solutions") y entrenado con una perdida de fisica de superficies con perturbacion ("jittered surface physics loss"). No se indica el numero de muestras, la composicion del dataset, ni si se emplearon tecnicas de refinamiento posteriores. Tampoco se documenta el procedimiento de destilacion ni el profesor utilizado.

## Capacidades

- Prediccion de geometrias de bobinas para superficies de plasma de forma fija (pista `fixed_shape` de `coilstellaration-bench`).
- Inferencia en CPU monohilo con latencia media de 0,188 ms por muestra (segun el benchmark local del autor).
- Modelo de regresion geometrica de dominio especifico; no es un modelo de lenguaje.
- Soporte de tool calling / function calling: no disponible (no aplica).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingues: no aplica.
- Capacidades especiales: no disponibles.

## Casos de uso

- Exploracion rapida de configuraciones de bobinas en diseno de stellarators: el modelo permite evaluar en menos de un milisegundo por muestra si una superficie de plasma de forma fija admite una solucion de bobinas aceptable, lo que facilita filtrar candidatos antes de ejecutar optimizaciones fisicas costosas.
- Generacion de puntos de partida para optimizadores clasicos: las predicciones del modelo pueden inicializar un optimizador de bobinas basado en gradiente, reduciendo el numero de iteraciones necesarias para converger a una solucion factible.
- Barrido masivo de superficies en estudios parametricos: con 0,188 ms por muestra en CPU monohilo, es viable evaluar decenas de miles de superficies en pocos minutos en un portatil, algo inviable con simulaciones de elementos finitos.
- Integracion en pipelines de diseno automatizado: al ser un grafo ONNX de 3,5 MB, puede embeberse en herramientas de diseno o en servicios ligeros sin dependencias de GPU.
- Filtrado previo en busquedas de arquitectura de bobinas: descartar rapidamente configuraciones con baja probabilidad de exito estricto antes de lanzar simulaciones de plasma completas.
- Prototipado docente o de investigacion: el tamano reducido y la licencia MIT permiten usarlo y modificarlo libremente en entornos academicos para experimentar con metodos de prediccion de bobinas.

## Benchmarks y rendimiento

Resultados del benchmark local del autor (`eval_local.py --n 20`, CPU monohilo con `taskset -c 0`):

| Metrica | Valor |
|---|---|
| Tiempo por muestra | 0,188 ms |
| Overall strict (n=60) | 0,2500 |
| Overall soft0.9 (n=60) | 0,2667 |
| Overall mean (n=60) | 0,4345 |
| Loose strict (n=20) | 0,6000 |
| Medium strict (n=20) | 0,1500 |
| Tight strict (n=20) | 0,0000 |
| Parametros | 912.711 |

No se han publicado resultados de benchmarks frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para ejecutarse en CPU (grafo ONNX de 3,5 MB).
- GPU recomendadas: no disponibles; no se documenta uso de GPU.
- Cabe en cualquier equipo: incluso en CPU monohilo la latencia es de 0,188 ms por muestra.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) en CPU; no se documentan otras opciones.
- Latencia y throughput estimados: 0,188 ms por muestra en CPU monohilo segun el autor.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de prediccion de bobinas para stellarators ni datos de comparacion con metodos alternativos.

## Limitaciones y advertencias

- Rendimiento estricto nulo en la categoria `tight` (0,0000) y bajo en `medium` (0,1500); el modelo solo alcanza 0,6000 en `loose`, lo que sugiere que no produce soluciones factibles en los casos mas exigentes.
- El modelo esta restringido a la pista `fixed_shape`; no se documenta su comportamiento en otras pistas del benchmark.
- La informacion publicada es muy escasa: no hay detalles de arquitectura, datos de entrenamiento ni validacion externa.
- Los unicos resultados disponibles proceden del benchmark local del propio autor, no de una evaluacion independiente.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face, lo que indica ausencia de validacion por parte de la comunidad.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantias sobre la correccion fisica de las predicciones.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no aplican a un modelo de regresion geometrica.
- Para uso en produccion en diseno de reactores, las predicciones deben validarse siempre con simulaciones fisicas; el modelo no sustituye a un solver de equilibrio de plasma.

## Enlaces

- Hugging Face: https://huggingface.co/noemacee/coilstellaration-equiv-v15-slim
