# OneScience-Group/GRACE-SEDA

## Resumen

GRACE-SEDA es un modelo de asimilación de datos auto-supervisada (self-supervised data assimilation) diseñado para reconstruir anomalías de almacenamiento total de agua (TWSA, Total Water Storage Anomalies) a resolución global de 0,5 grados. Lo desarrollan equipos que incluyen el ETH Zurich (Departamento de Geodesia Espacial) y se publicó en la revista *Nature Water* (DOI 10.1038/s44221-024-00194-w). El repositorio de Hugging Face es una reproducción de ingeniería independiente de las especificaciones públicas del modelo original, mantenida por OneScience-Group.

El modelo resuelve un problema clásico de teledetección hidrológica: las misiones GRACE/GRACE-FO ofrecen observaciones de gravedad con resolución espacial gruesa (del orden de cientos de kilómetros), mientras que los modelos hidrológicos como WGHM aportan estructura espacial fina pero con sesgos sistemáticos. GRACE-SEDA combina ambas fuentes mediante un codificador-decodificador residual con doble restricción auto-supervisada, generando campos TWSA de alta resolución sin necesidad de etiquetas densas de referencia.

La relevancia actual radica en que permite obtener series temporales de almacenamiento de agua a 0,5 grados con estimación de incertidumbre (mediante un ensemble profundo de cinco modelos) y análisis de balance hídrico, algo crítico para monitorización de sequías, gestión de acuíferos y estudios de cambio climático. No es un modelo de lenguaje: es un modelo científico de regresión espacial entrenado con PyTorch, y su "contexto" no es una ventana de tokens sino una malla geográfica global.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador residual (residual encoder-decoder) con doble restriccion auto-supervisada; ensemble profundo de 5 modelos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; resolucion espacial de salida 0,5 grados global |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones tipo GGUF/AWQ) |
| Idiomas soportados | en (documentacion); el modelo opera sobre datos numericos, no texto |
| Licencia | Apache 2.0 (repositorio de reproduccion); paper original CC BY 4.0; pesos y datos originales con sus propios terminos |
| Formato de pesos | no disponible (no se incluyen pesos en `weight/`; el autor original los distribuye via GitLab ETH) |

## Arquitectura y entrenamiento

La arquitectura es un codificador-decodificador residual que toma como entrada variables hidrologicas de JPL GRACE, el modelo WGHM, GLDAS y coordenadas espaciales, y produce campos TWSA globales a 0,5 grados. La innovacion central es el esquema de doble restriccion auto-supervisada: durante el entrenamiento se optimiza simultaneamente un termino de agregacion GRACE (que fuerza a que el promedio espacial de la salida coincida con las observaciones gravimetricas de baja resolucion) y un termino estructural WGHM (que impone coherencia con los patrones espaciales finos del modelo hidrologico). Esto evita depender de etiquetas de alta resolucion, que no existen a escala global.

El entrenamiento se realiza en PyTorch con soporte para multiples GPU mediante `torchrun` (el repositorio documenta `--nproc_per_node=2` como ejemplo). La inferencia restaura los cinco modelos del ensemble y la evaluacion reporta correlacion, error de agregacion y estimacion de incertidumbre. El repositorio incluye scripts de validacion de datos sinteticos (`fake_data.py`), entrenamiento (`train.py`), inferencia (`inference.py`) y postproceso (`result.py`). No se documentan en la informacion disponible el numero de tokens ni la composicion exacta del dataset mas alla de las fuentes citadas.

## Capacidades

- Reconstruccion de anomalias de almacenamiento total de agua (TWSA) a resolucion global de 0,5 grados.
- Downscaling (reduccion de escala) de agregados GRACE a alta resolucion espacial.
- Asimilacion auto-supervisada que equilibra los agregados de GRACE con la estructura espacial de WGHM.
- Estimacion de incertidumbre mediante ensemble profundo de cinco modelos.
- Analisis de balance hidrico a partir de los campos reconstruidos.
- Entrenamiento multi-GPU y multi-proceso mediante `torchrun`.
- Ejecucion en GPU y en aceleradores DCU (requiere DTK 25.04.2 o compatible).
- Validacion en CPU con configuracion de muestra pequena para comprobar conectividad.
- Metricas hidrologicas y visualizacion integradas en el flujo de evaluacion.
- No soporta tool calling, agentes, vision ni generacion de texto: es un modelo numerico de regresion espacial.

## Casos de uso

- Monitorizacion de sequias a escala regional: el modelo genera campos TWSA de 0,5 grados que permiten detectar deficits de almacenamiento de agua en acuiferos y cuencas, superando la resolucion gruesa de GRACE.
- Gestion de recursos hidricos: los gestores pueden usar las series de TWSA reconstruidas para estimar tendencias de agotamiento de acuiferos y planificar extracciones, aprovechando el analisis de balance hidrico del modelo.
- Investigacion climatologica: los campos de alta resolucion permiten estudiar la variabilidad interanual del ciclo del agua y su relacion con eventos climaticos extremos.
- Downscaling de productos satelitales: el modelo actua como paso intermedio para llevar agregados gravimetricos a mallas compatibles con modelos hidrologicos regionales o de cultivos.
- Cuantificacion de incertidumbre en estudios de impacto: el ensemble de cinco modelos proporciona bandas de incertidumbre utiles para informes de evaluacion y politicas publicas.
- Validacion cruzada de modelos hidrologicos: los investigadores pueden comparar las salidas de WGHM o GLDAS con la reconstruccion asimilada para identificar sesgos estructurales.
- Docencia y reproduccion cientifica: el repositorio incluye scripts de datos sinteticos y entrenamiento que permiten reproducir el flujo completo en entornos academicos con GPU o DCU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la evaluacion reporta correlacion, error de agregacion y estimacion de incertidumbre, pero no incluye cifras numericas concretas ni comparaciones cuantitativas con otros metodos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del modelo no se documenta y los pesos no se incluyen en el repositorio.
- GPU recomendadas: se recomienda GPU o DCU; el repositorio documenta entrenamiento multi-GPU con `torchrun` (ejemplo con 2 procesos).
- Aceleradores DCU: requieren DTK 25.04.2 o version compatible recomendada por OneScience.
- CPU: valida para comprobacion de conectividad con la configuracion de muestra pequena por defecto, no para entrenamiento real.
- Opciones de despliegue: scripts propios en PyTorch (`train.py`, `inference.py`, `result.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion / contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GRACE-SEDA (este) | Asimilacion auto-supervisada, encoder-decoder residual + ensemble de 5 | 0,5 grados global | Apache 2.0 (reproduccion); paper CC BY 4.0 | Repo HF + pesos en GitLab ETH |
| WGHM | Modelo hidrologico global basado en procesos | Resolucion variable, sin asimilacion GRACE | Terminos propios | Distribucion academica |
| GLDAS | Modelo de superficie terrestre (asimilacion de observaciones) | ~0,25 grados, sin TWSA directo | Terminos propios (NASA) | Abierto via NASA |
| Downscaling estadistico de GRACE | Metodos de regresion/machine learning supervisado | Variable | Variable | Multiples implementaciones |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- El repositorio de Hugging Face no incluye pesos entrenados en `weight/`; para uso real hay que obtenerlos del GitLab del ETH Zurich, con sus propios terminos de uso.
- Es una reproduccion de ingenieria independiente, no el repositorio oficial del autor; puede divergir de la implementacion original.
- La resolucion de salida esta fijada en 0,5 grados; no se documenta soporte para otras resoluciones.
- El modelo depende de las fuentes de entrada (JPL GRACE, WGHM, GLDAS, coordenadas); errores o sesgos en esas fuentes se propagan a la salida.
- La incertidumbre se estima con un ensemble de cinco modelos; no se documenta calibracion probabilistica formal.
- No es un modelo de lenguaje ni soporta texto, codigo, vision ni tool calling; cualquier uso en esos dominios no esta soportado.
- La licencia Apache 2.0 aplica al repositorio de reproduccion, pero los pesos y datos originales conservan sus propios terminos; verificar antes de uso comercial.
- No se documentan sesgos geograficos especificos, pero al entrenar con productos globales puede haber menor fidelidad en regiones con cobertura GRACE debil (latitudes altas, zonas de montana).
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si existe riesgo de artefactos espaciales en la reconstruccion fuera del dominio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/GRACE-SEDA
- Paper (Nature Water): https://doi.org/10.1038/s44221-024-00194-w
- Codigo, modelos y pesos oficiales (ETH Zurich): https://gitlab.ethz.ch/spacegeodesy_public/grace_seda
