# OneScience-Group/PrecipExtremes-GAN

## Resumen

PrecipExtremes-GAN es un modelo generativo de reducción de escala (downscaling) espacial diseñado para transformar campos atmosféricos de baja resolución en mapas de precipitación diaria de alta resolución, con especial énfasis en la representación de eventos extremos. Lo desarrollan equipos del National Institute of Water and Atmospheric Research (NIWA) de Nueva Zelanda, la University of New South Wales y otras instituciones colaboradoras, y el repositorio de Hugging Face es una reproducción de ingeniería independiente mantenida por OneScience-Group.

El modelo aborda un problema central en climatología: los modelos climáticos globales (GCM) producen precipitación a escalas demasiado gruesas para evaluar riesgos locales de inundación o diseño de infraestructuras, y los métodos deterministas tienden a suavizar los extremos. PrecipExtremes-GAN emplea una arquitectura de red generativa adversaria residual que combina una U-Net determinista con un generador residual entrenado con pérdidas MSE, adversaria y de intensidad, lo que permite preservar la estadística de la cola alta de precipitación.

Es relevante ahora porque la extrapolación de extremos a climas más cálidos es un problema abierto: el paper asociado evalúa si un GAN entrenado con datos históricos puede extrapolar correctamente cambios en el percentil 99,5 de precipitación bajo escenarios SSP3-7.0. El repositorio proporciona código de entrenamiento, inferencia y evaluación, aunque no incluye pesos oficiales entrenados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GAN residual con U-Net determinista como base y generador residual |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre rejillas espaciales) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (documentación y metadatos) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repositorio no incluye pesos; checkpoints en `.pt` generados por entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una GAN residual: primero se ajusta una U-Net determinista que aprende el mapeo principal de campos atmosféricos a precipitación, y después se entrena un generador residual que añade estructura fina sobre la predicción determinista. El entrenamiento combina tres términos de pérdida: error cuadrático medio (MSE) para fidelidad global, una pérdida adversaria para realismo estadístico y una pérdida de intensidad orientada a los extremos. La inferencia produce tres salidas: la predicción determinista de la U-Net, miembros individuales del generador residual y la media del ensemble.

Los datos del paper son simulaciones CCAM forzadas por ACCESS-CM2, con ocho predictores atmosféricos a 1,5 grados (campos U, V, T y Q a 500 y 850 hPa) para predecir precipitación diaria CCAM a ~12 km. La evaluación usa cuatro simulaciones históricas y SSP3-7.0 forzadas por GCM independientes. El repositorio de Hugging Face, sin embargo, no reproduce esas dimensiones: usa una rejilla de ingeniería `24×24 → 96×96` con datos sintéticos que validan únicamente el flujo de código, no el rendimiento del paper. No se especifica el número de tokens ni el volumen del dataset de entrenamiento original.

## Capacidades

- Reducción de escala de precipitación diaria: genera campos de alta resolución a partir de ocho predictores atmosféricos de baja resolución.
- Modelización de extremos: la pérdida de intensidad y el componente adversario están diseñados para preservar el percentil 99,5 de precipitación.
- Extrapolación climática: permite comparar cambios en extremos entre entrenamiento histórico y futuro (escenario SSP3-7.0).
- Inferencia por ensemble: genera múltiples miembros residuales y su media, lo que permite estimar incertidumbre.
- Evaluación integrada: calcula MAE diario, error en el percentil 99,5 y error de señal climática futuro frente a histórico.
- Entrenamiento distribuido: soporte de `torchrun` para multi-GPU y multi-nodo.
- Ejecución en GPU, DCU (DTK 25.04.2 o superior) y CPU para validación de conectividad.
- No soporta tool calling, agentes, visión genérica ni generación de texto: es un modelo específico de ciencia de la Tierra.

## Casos de uso

- Evaluación de riesgo de inundación local: el modelo genera precipitación diaria a ~12 km (en la configuración del paper) para alimentar modelos hidrológicos que estiman caudales extremos en cuencas neozelandesas.
- Análisis de cambio climático en extremos: comparando entrenamiento histórico frente a SSP3-7.0, se puede evaluar si la estadística de cola alta se extrapola de forma fiable a climas más cálidos.
- Validación de infraestructuras: ingenieros pueden usar los campos de precipitación de alta resolución para dimensionar drenajes y obras con períodos de retorno basados en el percentil 99,5.
- Reproducción de investigación: el repositorio permite validar la U-Net determinista, el GAN residual y la inferencia por ensemble en entornos ModelScope u OneCode.
- Desarrollo de pipelines AI4S: sirve como plantilla para entrenamiento distribuido con `torchrun` y evaluación de métricas de extremos en ciencia de la Tierra.
- Docencia y experimentación metodológica: con datos sintéticos `24×24 → 96×96` se puede estudiar el efecto de las pérdidas adversaria y de intensidad sin depender de datos climáticos reales.
- Benchmarking de métodos de downscaling: comparación de enfoques deterministas frente a generativos en la preservación de extremos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio indica explícitamente que los datos sintéticos solo validan el flujo de ingeniería y no representan las distribuciones, escalas ni el rendimiento del paper. El paper asociado (DOI 10.1029/2024GL112492) contiene las métricas originales, pero no se reproducen en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño de la rejilla y de la profundidad de la U-Net, no especificados.
- GPU recomendadas: no disponible; la model card solo indica que se recomienda GPU o DCU.
- GPU de consumo: no confirmado; el repositorio menciona configuración por defecto reducida (menos muestras, anchura, ensemble y épocas) que podría ejecutarse en hardware modesto, pero no se dan cifras.
- DCU: requiere DTK 25.04.2 o superior, o la versión recomendada por OneScience para el clúster.
- CPU: válida para validación de conectividad con la configuración de muestra pequeña por defecto.
- Despliegue: scripts propios de PyTorch (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución de entrada/salida | Licencia | Pesos disponibles | Contexto |
|---|---|---|---|---|---|
| PrecipExtremes-GAN | GAN residual + U-Net | 1,5° → ~12 km (paper); 24×24 → 96×96 (repo) | apache-2.0 (repo) | No incluidos | No aplica |
| U-Net determinista | CNN determinista | Similar | No disponible | No disponible | No aplica |
| Métodos de downscaling estadístico clásico | Regresión / análogos | Variable | Variable | No aplica | No aplica |

La información disponible no permite una comparación cuantitativa con alternativas concretas; los datos del paper no se reproducen en la model card.

## Limitaciones y advertencias

- El repositorio no incluye pesos oficiales entrenados; `weight/` está vacío y el paper no proporciona pesos cargables directamente.
- Los datos sintéticos del repositorio no representan las distribuciones reales de CCAM ni de los GCM; cualquier métrica obtenida con ellos es solo de ingeniería.
- Las dimensiones reales de los tensores del paper no se reportan; la rejilla `24×24 → 96×96` es una decisión de ingeniería documentada, no la del estudio original.
- El ámbito geográfico del paper es Nueva Zelanda; la extrapolación a otras regiones no está validada.
- El modelo está orientado a precipitación diaria; no modela otras variables climáticas ni resolución subdiaria.
- Riesgo de alucinación en el sentido de generar estructuras de precipitación plausibles pero no observadas, inherente a los modelos generativos adversarios.
- Sesgos potenciales derivados de los datos de entrenamiento (ACCESS-CM2/CCAM) y de la selección de predictores; no documentados en la model card.
- Licencia apache-2.0 para el código del repositorio, pero el uso de pesos y datos oficiales queda sujeto a las licencias de sus proyectos respectivos.
- Solo documentación en inglés; no hay soporte multilingüe declarado más allá de los metadatos.
- No apto para producción climática sin validación previa contra observaciones y sin pesos entrenados verificados.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/PrecipExtremes-GAN
- Paper (AGU): https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2024GL112492
- OneScience en GitHub: https://github.com/onescience-ai/OneScience
- OneSkills en GitHub: https://github.com/onescience-ai/oneskills
- OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- OneSkills en Gitee: https://gitee.com/onescience-ai/oneskills
- OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
