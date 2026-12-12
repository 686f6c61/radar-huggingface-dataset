# phanerozoic/coilstellaration-coil-optimizer

## Resumen

`phanerozoic/coilstellaration-coil-optimizer` es un grafo ONNX publicado por el usuario phanerozoic que resuelve el problema inverso de diseño de bobinas de un stellarator: dado un contorno de plasma y cuatro objetivos de ingenieria, devuelve la geometria de cinco bobinas por medio periodo (tres periodos de campo) y sus corrientes en amperios. No es un modelo de lenguaje ni una red neuronal entrenada de forma convencional, sino un artefacto de inferencia que encapsula un pipeline de optimizacion numerica completo dentro de un unico grafo ONNX.

El modelo se presenta como entrada para la pista `fixed_shape` del benchmark Coilstellaration, promovido por proxima-fusion. La relevancia es doble: por un lado, demuestra que es posible empaquetar un optimizador Levenberg-Marquardt con Jacobianos analiticos, penalizaciones geometricas y busqueda multiarranque en un grafo ONNX ejecutable con onnxruntime; por otro, ofrece una referencia reproducible para quien quiera evaluar o superar el benchmark sin reimplementar la pila de optimizacion.

El repositorio ocupa 0,4 GB y contiene los pesos de un ensemble de bobinas por coil (`per_coil_ensemble_DAr7gipsQu9Mupbnsm2rAaK.onnx`, de proxima-fusion) embebidos sin modificar, junto con 53.206 coilsets del split de entrenamiento del dataset Coilstellaration almacenados en media precision. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con etapas de busqueda multiarranque, optimizador Levenberg-Marquardt (loops ONNX) y heuristica geometrica de circulos planares |
| Parametros totales | no disponible (contiene pesos embebidos de un ensemble externo y 53.206 coilsets en media precision; no se declara recuento de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de secuencia) |
| Tipos de cuantizacion | no disponible (pesos del ensemble embebidos sin cambios; coilsets en media precision, float16) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`); dataset interno en media precision |

## Arquitectura y entrenamiento

El grafo se organiza en tres etapas. La primera recoge tres arranques: uno procede del ensemble por bobina `per_coil_ensemble_DAr7gipsQu9Mupbnsm2rAaK.onnx` de proxima-fusion, con pesos intactos, al que se le piden los objetivos propios de la instancia o, cuando el error de campo supera 0,1, objetivos relajados (1,2 veces las distancias, 0,85 veces la curvatura y error de campo de 0,01 como maximo); los otros dos se seleccionan del split de entrenamiento de proxima-fusion/coilstellaration, tomando de cada uno de los dos contornos de entrenamiento mas cercanos en coeficientes de Fourier el coilset cuyos objetivos se aproximan mas a los de la instancia.

La segunda etapa es un optimizador Levenberg-Marquardt sobre los coeficientes de Fourier y las corrientes de las cinco bobinas, implementado con `Loop` de ONNX. Los residuos combinan el campo normal por encima de 0,85 del objetivo en 800 puntos del semiperiodo del contorno y penalizaciones por distancia bobina-bobina, distancia bobina-plasma (minimo 0,3 radios menores) y curvatura. Los puntos se distribuyen en 40 lineas de angulo poloidal constante con 20 puntos por semiperiodo y un desplazamiento de 0,618 del espaciado entre lineas, agrupados en cuatro conjuntos con puntos de cuadratura desplazados un cuarto de espaciado. Los Jacobianos son analiticos y cada paso resuelve el sistema lineal con doce iteraciones de gradiente conjugado. Cada arranque realiza diez pasos iniciales con malla reducida (240 puntos de contorno, 24 de cuadratura por bobina, 32 puntos por bobina para distancias y 160 para curvatura) y el mejor continua hasta 149 pasos mas con malla completa (64 y 400). Los criterios de parada y el ajuste adaptativo del umbral de campo estan codificados en el propio grafo.

La tercera etapa devuelve circulos planares dimensionados a los objetivos de distancia cuando cumplen los cuatro objetivos en las mallas del optimizador, y en caso contrario el coilset optimizado; los bucles se omiten si se devuelven los circulos. Todas las operaciones estan restringidas a las que onnxruntime 1.31 ejecuta en el hilo llamante: productos matriciales bidimensionales por debajo de 65.536 en filas por columnas por tamano interno, sin `Transpose` ni `Clip`, de modo que una ejecucion usa un solo procesador independientemente del tamano del pool de hilos de la sesion.

## Capacidades

- Diseño inverso de bobinas de stellarator: dado un contorno de plasma en coeficientes de Fourier y cuatro objetivos de ingenieria, devuelve cinco bobinas por semiperiodo y sus corrientes.
- Salida en el contrato ONNX del benchmark: `coil_x_n`, `coil_y_n`, `coil_z_n` (float32, `[5, 15]`, orden de Fourier 7 en el layout de DESC `[sin(7) .. sin(1), const, cos(1) .. cos(7)]`) y `currents` (float32, `[5]`, amperios).
- Entradas: `boundary_r_cos` y `boundary_z_sin` (float32, `[5, 9]`), `requirement_metrics` (float32, `[4]`), `n_field_periods` y `n_coils_per_half_period` (int64 escalares, 3 y 5).
- Optimizacion multiarranque con criterios de aceptacion y parada internos.
- Verificacion de restricciones geometricas: distancia minima bobina-bobina, distancia minima bobina-plasma, curvatura maxima y error de campo normalizado.
- Metadato `supported_tracks` con valor `fixed_shape`.
- No soporta tool calling, agentes, razonamiento multi-paso en lenguaje natural, vision, audio ni capacidades multilingues.

## Casos de uso

- Evaluacion del benchmark Coilstellaration: sirve como entrada de referencia en la pista `fixed_shape` para comparar nuevas propuestas de optimizacion de bobinas con una linea base reproducible.
- Generacion rapida de coilsets iniciales: dado un contorno de plasma, produce una geometria factible en una sola llamada ONNX, util como punto de partida para optimizadores de mayor fidelidad.
- Filtrado de configuraciones de plasma: al ejecutarse en un solo hilo y sin dependencias de GPU, permite barrer lotes de contornos en CPU para descartar geometrias que no alcanzan los objetivos de ingenieria.
- Integracion en pipelines de diseño asistido: el contrato ONNX con entradas y salidas bien definidas facilita insertar el modelo en herramientas de postproceso que consuman coeficientes de Fourier y corrientes.
- Estudio de sensibilidad de objetivos: variando `requirement_metrics` se puede analizar como responden las distancias y la curvatura del coilset resultante, con la heuristica de circulos planares como caso limite.
- Despliegue en entornos sin GPU ni frameworks de aprendizaje profundo: al ejecutarse con onnxruntime 1.31 en el hilo llamante, encaja en contenedores ligeros y en sistemas con pool de hilos restringido.
- Reproduccion de investigacion: el grafo documenta explicitamente mallas, tolerancias y criterios de parada, lo que facilita auditar y replicar los resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica de forma directa; el grafo esta diseñado para ejecutarse en CPU en un unico hilo. El repositorio ocupa 0,4 GB, lo que da una cota superior del espacio en disco y de la memoria necesaria para cargar los pesos embebidos y los coilsets.
- GPU recomendadas: no disponible; el diseño restringe las operaciones a las que onnxruntime 1.31 ejecuta en el hilo llamante, por lo que no se plantea aceleracion por GPU.
- Cabe en cualquier maquina de consumo con onnxruntime 1.31 instalado; no requiere GPU.
- Opciones de despliegue: onnxruntime 1.31 (unico runtime mencionado en la model card), con carga via `huggingface_hub.hf_hub_download`.
- Latencia y throughput: no disponibles; la model card no publica tiempos. El coste dominado por los bucles de Levenberg-Marquardt (hasta 30 pasos iniciales mas 149 por arranque, y hasta 250 adicionales por arranque alternativo, con hasta 420 pasos para los circulos planares) sugiere ejecuciones de segundos a minutos por instancia, aunque no se confirma con mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phanerozoic/coilstellaration-coil-optimizer | Grafo ONNX con optimizador LM embebido | no disponible | no aplica | MIT | Hugging Face |
| proxima-fusion/coilstellaration-models (ensemble `per_coil_ensemble_DAr7gipsQu9Mupbnsm2rAaK.onnx`) | Ensemble neuronal por bobina, embebido como arranque en este grafo | no disponible | no aplica | MIT | Hugging Face |
| Solucionadores de equilibrio tipo DESC | Codigo de equilibrio y optimizacion de stellarators | no aplica | no aplica | no disponible | Repositorio abierto |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre la pista `fixed_shape`: tres periodos de campo y cinco bobinas por semiperiodo; no es generalizable a otras topologias sin modificacion del grafo.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y las filas de idiomas y contexto no tienen sentido en su caso.
- La calidad de la solucion depende de la heuristica multiarranque y de la busqueda en el split de entrenamiento; instancias alejadas de los contornos de entrenamiento pueden recibir arranques poco adecuados.
- Los criterios de aceptacion se evaluan en las mallas internas del optimizador (800 puntos de contorno, 64 y 400 puntos por bobina), no necesariamente en mallas de validacion externas; una solucion aceptada puede no cumplir los objetivos en un analisis de mayor fidelidad.
- La etapa de circulos planares puede devolver una geometria trivial cuando cumple los objetivos en las mallas del optimizador, lo que conviene verificar antes de usarla en estudios fisicos.
- El grafo no usa `Transpose` ni `Clip` y limita el tamano de los productos matriciales, lo que restringe el rendimiento a un solo hilo; no se debe esperar escalado con pools de hilos grandes.
- Riesgo de sesgo heredado del dataset de entrenamiento de proxima-fusion y del ensemble embebido, cuyos pesos no se han reentrenado.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de robustez fuera del benchmark; cualquier uso en produccion requiere validacion propia.
- La licencia MIT permite uso comercial, pero el ensemble embebido procede de proxima-fusion y conserva su licencia MIT; conviene revisar los terminos del dataset Coilstellaration antes de redistribuir derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phanerozoic/coilstellaration-coil-optimizer
- Benchmark Coilstellaration (Space): https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Modelos de proxima-fusion: https://huggingface.co/proxima-fusion/coilstellaration-models
- Dataset Coilstellaration: https://huggingface.co/datasets/proxima-fusion/coilstellaration
