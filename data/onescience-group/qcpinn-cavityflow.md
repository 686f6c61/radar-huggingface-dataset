# OneScience-Group/QCPINN-CavityFlow

## Resumen

QCPINN-CavityFlow es un paquete de investigación que reproduce el experimento de cavidad no estacionaria con tapa deslizante (unsteady lid-driven cavity) presentado en la tabla 3 del artículo QCPINN: Quantum-Classical Physics-Informed Neural Networks for Solving PDEs. No es un modelo de lenguaje: es una red neuronal informada por la física (PINN) de tipo cuántico-clásico, variante Angle-Cascade, que aproxima la solución de las ecuaciones de Navier-Stokes incompresibles mapeando coordenadas espaciotemporales (t, x, y) a los campos de velocidad y presión (u, v, p).

El paquete lo publica el grupo OneScience y está pensado para investigación en PINNs y en protocolos de entrenamiento híbridos cuántico-clásicos. El entrenamiento se realizó con simulación cuántica en CPU (PennyLane 0.40.0 sobre PyTorch 2.6.0), con diez ejecuciones independientes de 20.000 épocas cada una y puntos de colocación muestreados por secuencias de Sobol.

Es relevante ahora porque documenta de forma explícita y transparente un caso de no reproducción: el checkpoint incluido (semilla 6, época 1) no alcanza la precisión del artículo, con errores relativos L2 en el campo interno de (123,70 %, 121,43 %, 164,19 %) para (u, v, p), frente a (25,73 %, 38,00 %, 42,65 %) reportados en la tabla 3 del paper. El paquete es, por tanto, más útil como material de estudio del protocolo de entrenamiento y de sus dificultades que como sustituto de un solver numérico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PINN cuántico-clásica Angle-Cascade (circuito cuántico simulado + capas clásicas) |
| Parametros totales | 9 tensores de parámetros (recuento total no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de 3 dimensiones: t, x, y) |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante PyTorch) |
| Idiomas soportados | en (documentación; el modelo no procesa lenguaje) |
| Licencia | other |
| Formato de pesos | PyTorch (`weight/best_model.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una PINN híbrida cuántico-clásica denominada Angle-Cascade, que combina un circuito cuántico parametrizado (simulado en CPU con PennyLane) con componentes clásicos para aproximar la solución de las ecuaciones de Navier-Stokes en un dominio de cavidad. La entrada es la terna (t, x, y) y la salida son los tres campos (u, v, p). El entrenamiento emplea puntos de colocación PDE y puntos de frontera muestreados con secuencias de Sobol; el campo de referencia del autor se usa exclusivamente para validación y evaluación, nunca para actualizar gradientes.

Se completaron diez ejecuciones independientes de 20.000 épocas cada una sobre simulación cuántica en CPU. El checkpoint publicado corresponde a la semilla 6, época 1, seleccionado por validación. Solo se modificó la ruta de datos de referencia en los metadatos del checkpoint por portabilidad; los nueve tensores de parámetros son idénticos a los originales. El SHA256 del checkpoint publicado es `498bcc0dbfc053ca4824b1b6cd2914e85536d0aed1e07ad50d5ef3b4a0b11b87`, y el del checkpoint de entrenamiento original era `f24e5f3357b045ed2a49fdb8a377cd3668a5cbb8100ff3c13906e3bfce9aff11`. No se documenta el número de tokens ni composición de dataset porque no aplica: no hay corpus textual, sino datos de referencia en formato MATLAB v7.3/HDF5 (`cavity_internal`, `cavity_gamma0`, `cavity_gamma1`).

## Capacidades

- Inferencia de campos de flujo en cavidad: predice velocidad (u, v) y presión (p) en coordenadas espaciotemporales arbitrarias del dominio.
- Resolución aproximada de PDEs: aproxima soluciones de Navier-Stokes incompresibles en régimen no estacionario mediante formulación PINN.
- Investigación en PINNs: permite examinar y reproducir un protocolo de entrenamiento cuántico-clásico concreto.
- Simulación cuántica en CPU: el circuito se ejecuta con PennyLane sin necesidad de hardware cuántico real.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües; no es un modelo generativo de texto.

## Casos de uso

- Reproducción de experimentos académicos: ejecutar `scripts/run_all.slurm` para repetir las diez semillas y comparar los errores L2 obtenidos con los de la tabla 3 del artículo, documentando la brecha de reproducibilidad.
- Estudio de protocolos de entrenamiento cuántico-clásico: analizar cómo afectan el muestreo Sobol, la profundidad del circuito Angle-Cascade y el número de épocas a la convergencia de una PINN.
- Docencia en métodos numéricos y machine learning científico: usar el paquete como ejemplo práctico de formulación PINN para Navier-Stokes, con datos de referencia incluidos y métricas explícitas.
- Punto de partida para arquitecturas híbridas: reutilizar la estructura de entrenamiento (puntos PDE, puntos de frontera, validación con campo de referencia) al adaptar QCPINN a otros dominios o geometrías.
- Evaluación de infraestructura de simulación cuántica: medir tiempos de entrenamiento en CPU con PennyLane y planificar ejecuciones en clústeres SLURM.
- Análisis de robustez y sensibilidad a semillas: aprovechar las diez ejecuciones documentadas para estudiar la varianza de los resultados entre inicializaciones.

## Benchmarks y rendimiento

| Metrica | Checkpoint publicado (semilla 6, epoca 1) | Media de 10 checkpoints | Paper (tabla 3) |
|---|---|---|---|
| Error relativo L2 en u | 123,70 % | 200,42 % | 25,73 % |
| Error relativo L2 en v | 121,43 % | 274,73 % | 38,00 % |
| Error relativo L2 en p | 164,19 % | 148,86 % | 42,65 % |

Los errores superiores al 100 % indican que la predicción no supera a una referencia trivial en el campo interno; el propio autor advierte que el checkpoint incluido no constituye una afirmación de precisión a nivel del artículo.

## Requisitos de hardware

- VRAM: no aplica; el entrenamiento e inferencia documentados se ejecutan en CPU.
- GPU recomendadas: no disponible; el flujo oficial usa PyTorch 2.6.0 con wheel `+cpu`.
- GPU de consumo: no se documenta soporte ni necesidad.
- Despliegue: scripts propios (`scripts/inference.py`, `scripts/result.py`) sobre Python 3.10, PyTorch CPU y PennyLane 0.40.0; entrenamiento mediante SLURM (`scripts/run_all.slurm`).
- Latencia y throughput: no disponible; depende del número de puntos de evaluación y de la simulación del circuito cuántico.
- Almacenamiento: repositorio de 0,0 GB según Hugging Face; los datos de referencia (`cavity.mat`) se descargan aparte desde ModelScope.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Precision reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QCPINN-CavityFlow | PINN cuántico-clásica (Angle-Cascade) | 9 tensores | no aplica | L2 (123,70 / 121,43 / 164,19 %) en checkpoint publicado | other | Hugging Face + ModelScope |
| QCPINN original (paper, arXiv:2503.16678) | PINN cuántico-clásica | no disponible | no aplica | L2 (25,73 / 38,00 / 42,65 %) en tabla 3 | MIT (repositorio de software) | GitHub `afrah/QCPINN` |
| PINN clásica para cavity flow | PINN clásica (MLP) | no disponible | no aplica | no disponible en la informacion proporcionada | variable segun implementacion | multiple en literatura |

La comparación con PINNs clásicas no puede cuantificarse con los datos disponibles; el paquete no incluye una línea base clásica ejecutada en las mismas condiciones.

## Limitaciones y advertencias

- No reproduce la precisión del artículo: los errores L2 del checkpoint publicado superan el 100 % en los tres campos y la media de diez semillas es aún peor.
- El checkpoint incluido corresponde a la época 1 de la semilla 6, no al mejor resultado de las diez ejecuciones; no debe interpretarse como el techo de la arquitectura.
- El campo de referencia se usa para validación y evaluación, no para gradientes; cualquier comparación con solvers numéricos debe tener en cuenta esta separación.
- Requiere descargar `cavity.mat` desde ModelScope con un SHA256 específico (`4010d55d...`); sin ese fichero la inferencia no es reproducible.
- La licencia es "other": no se especifican términos de uso comercial; debe consultarse al autor antes de cualquier despliegue productivo.
- Solo documentación en inglés; el modelo no procesa lenguaje, por lo que las capacidades multilingües no aplican.
- Dependencia de versiones concretas (Python 3.10, PyTorch 2.6.0 CPU, PennyLane 0.40.0); cambios de versión pueden alterar resultados.
- No es adecuado como solver de producción para CFD: su error relativo lo invalida para ingeniería sin reentrenamiento y validación adicionales.
- Riesgo de sobreinterpretación: el nombre "QCPINN" puede sugerir ventaja cuántica, pero la ejecución es simulación clásica en CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/QCPINN-CavityFlow
- Articulo QCPINN (arXiv:2503.16678): https://arxiv.org/abs/2503.16678
- Repositorio de referencia del autor: https://github.com/afrah/QCPINN/tree/main/data
- Dataset de referencia en ModelScope: https://www.modelscope.cn/datasets/OneScience/QCPINN-Cavity
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio OneSkills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio OneSkills en Gitee: https://gitee.com/onescience-ai/oneskills
