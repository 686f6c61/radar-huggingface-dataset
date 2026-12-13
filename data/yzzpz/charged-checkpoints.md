# yzzpz/Charged-checkpoints

## Resumen

Charged-checkpoints es un repositorio de pesos entrenados para la previsión probabilística del volumen horario de carga de vehículos eléctricos por estación. Lo publica el usuario yzzpz y acompaña al proyecto Charged, cuyo código y conjunto de datos están disponibles por separado en GitHub y Hugging Face. No es un modelo de lenguaje generalista, sino una colección de checkpoints de series temporales orientados a una tarea concreta de predicción energética.

El backbone principal es Kairos_23m, un modelo de series temporales de aproximadamente 23 millones de parámetros que el código de entrenamiento descarga automáticamente. Sobre él se montan distintas cabezas de predicción: una de predicción puntual, otra de cuantiles por estación (el método principal) y variantes generativas basadas en difusión (CSDI y difusión con estado absorbente). El repositorio incluye además checkpoints de referencia de 15 métodos base para comparación.

La relevancia actual reside en que la previsión probabilística de demanda de carga es un problema operativo real para gestores de red y operadores de puntos de recarga. El repositorio facilita la reproducibilidad de los resultados con un protocolo de evaluación definido (horizontes de 24, 48 y 72 horas, métrica principal crpsΣ) sobre seis ciudades, con particiones limpias y semillas múltiples.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone de series temporales Kairos_23m con cabezas de predicción puntual, cuantiles por estación y difusión (CSDI, difusión con estado absorbente); incluye PatchTST y TimeDiff como referencias |
| Parámetros totales | Aproximadamente 23 millones (backbone Kairos_23m) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de entrada seq_l = 72 pasos horarios; horizontes de predicción H = 24, 48 y 72 |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo de series temporales, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | .pth (PyTorch) |

## Arquitectura y entrenamiento

El núcleo es Kairos_23m, un backbone de previsión de series temporales de unos 23 millones de parámetros. Sobre él se entrenan varias cabezas: una de predicción puntual (plain_pre72_fold6.pth), una cabeza de cuantiles por estación que constituye el método principal (quant_pre72_fold6.pth) y variantes generativas de difusión, concretamente CSDI por bloques y un esquema de difusión con estado absorbente. Como ablación de backbone y cabeza se incluyen checkpoints PatchTST con cabeza cuantílica, y como referencia TimeDiff sin mezcla futura.

El entrenamiento se realiza sobre una partición limpia con ventana de entrada de 72 pasos horarios y evaluación en los horizontes 24, 48 y 72. Los datos provienen del conjunto Charged-data, con seis ciudades (LOA, JHB, MEL, SPO, SZH y AMS). Ámsterdam se reporta por separado porque alrededor del 95,9 % de sus estaciones permanecen congeladas durante el periodo de test, y se excluye de las medias entre ciudades. No se detalla en la información disponible el número de tokens ni la composición exacta del dataset, ni si hubo ajuste por RLHF o DPO (no aplicable en este dominio). Se advierte explícitamente que la variante TimeDiff con mezcla futura no se incluye porque su muestreador colapsa (MPIW50 ≈ 0,02) y sus métricas no son válidas.

## Capacidades

- Previsión puntual del volumen horario de carga por estación a horizontes de 24, 48 y 72 horas.
- Previsión probabilística mediante cabeza de cuantiles por estación, con métricas crpsΣ, PICP y MPIW.
- Generación de escenarios mediante difusión (CSDI y difusión con estado absorbente) para modelar incertidumbre.
- Evaluación comparativa frente a 15 métodos base, incluidos OpenCity-Plus y UniTS-FT.
- Soporte de múltiples semillas por método y ciudad para análisis de robustez.
- No dispone de tool calling, capacidades de agente, multilingüismo ni visión; su alcance es exclusivamente la previsión de series temporales energéticas.

## Casos de uso

- Planificación de capacidad de red: el modelo predice la carga horaria por estación a 24-72 horas, lo que permite a los operadores dimensionar refuerzos de red y detectar horas punta con antelación.
- Gestión de precios dinámicos: la salida cuantílica (PICP, MPIW) permite fijar tarifas con intervalos de confianza calibrados según la incertidumbre prevista.
- Programación de mantenimiento: la predicción puntual por estación ayuda a elegir franjas de baja demanda para intervenciones sin afectar al servicio.
- Integración con agregadores de recarga: los escenarios generados por difusión alimentan simulaciones de balance energético y de compra de electricidad en mercados mayoristas.
- Investigación en previsión probabilística: el repositorio sirve como banco de pruebas reproducible con métricas estandarizadas y comparación frente a 15 métodos base.
- Despliegue en sistemas de gestión de flotas: la previsión a 72 horas permite planificar rutas de recarga y reservas de puntos con antelación.
- Evaluación de políticas energéticas: el análisis multi-ciudad (LOA, JHB, MEL, SPO, SZH, AMS) permite comparar patrones de demanda entre contextos urbanos distintos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye ficheros de métricas (468 JSON de métricas probabilísticas y 487 de métricas puntuales agrupadas), pero sus valores concretos no se detallan en la model card. La métrica principal declarada es crpsΣ, complementada con PICP y MPIW, además de MAE, RMSE y R² para predicción puntual. Los resultados por ciudad y horizonte deben consultarse en el README del repositorio de GitHub y en docs/baselines_protocol.md.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con un backbone de unos 23 millones de parámetros, la inferencia cabe holgadamente en GPUs de consumo, aunque el tamaño exacto depende de la cabeza y del lote.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente para el backbone; para entrenamiento y para las variantes de difusión se recomiendan GPUs de 16 GB o superiores (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 o superiores para inferencia.
- Opciones de despliegue: PyTorch nativo (pesos .pth); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Charged (Kairos_23m + cabeza cuantílica) | ~23 M | seq_l = 72, H = 24/48/72 | Previsión probabilística de carga de VE | No disponible | Hugging Face (yzzpz/Charged-checkpoints) |
| PatchTST (ablación incluida) | No disponible | seq_l = 72, H = 24 | Previsión de series temporales | No disponible | Incluido en el repositorio |
| TimeDiff (referencia incluida) | No disponible | seq_l = 72 | Previsión por difusión | No disponible | Incluido en el repositorio |
| CSDI (referencia incluida) | No disponible | Ventanas de test por ciudad | Difusión para series temporales | No disponible | Incluido en el repositorio |

La comparación se limita a los métodos incluidos en el propio repositorio; no se dispone de datos de rendimiento cruzado con modelos externos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de dominio específico: solo predice volumen de carga de VE por estación; no es un modelo de lenguaje ni sirve para tareas generales.
- Cobertura geográfica limitada a seis ciudades (LOA, JHB, MEL, SPO, SZH, AMS); la generalización a otras redes no está validada.
- Ámsterdam se excluye de las medias entre ciudades por tener aproximadamente el 95,9 % de estaciones congeladas en test; sus resultados no son comparables directamente.
- La variante TimeDiff con mezcla futura no es válida (colapso del muestreador, MPIW50 ≈ 0,02) y no debe usarse.
- Los subconjuntos de evaluación de algunos baselines usan 256 ventanas de test (128 en SZH para CSDI), lo que puede afectar a la comparabilidad.
- OpenCity-Plus se adapta con cabeza de 99 cuantiles manteniendo el backbone congelado, por lo que no está completamente ajustado.
- UniTS-FT es un baseline de apéndice con prompts por ciudad y pool residual, no el UniTS oficial basado en rejilla.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de deriva del modelo si cambian los patrones de uso de la red de recarga respecto al periodo de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yzzpz/Charged-checkpoints
- Código en GitHub: https://github.com/yzzpz1015/Charged
- Conjunto de datos: https://huggingface.co/datasets/yzzpz/Charged-data
- Backbone Kairos_23m: https://huggingface.co/mldi-lab/Kairos_23m
- Protocolo de evaluación: docs/baselines_protocol.md en el repositorio de GitHub
