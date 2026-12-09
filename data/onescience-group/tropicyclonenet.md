# OneScience-Group/TropiCycloneNet

## Resumen

TropiCycloneNet es un método de aprendizaje profundo multimodal para la predicción conjunta de trayectoria e intensidad de ciclones tropicales a escala global. Lo proponen investigadores de la Universidad Tecnológica de Zhejiang, la Universidad de Shandong, la Universidad Tecnológica de Tianjin y el Laboratorio Clave de Zhejiang de Procesamiento Inteligente de Información Visual, y se publicó en *Nature Communications* (DOI 10.1038/s41467-025-61087-4). El repositorio de Hugging Face es una reproducción de ingeniería independiente de las especificaciones públicas del modelo, no un checkpoint oficial entrenado.

El modelo fusiona atributos intrínsecos del ciclón, campos meteorológicos locales y variables ambientales, y genera varias trayectorias candidatas mediante múltiples generadores, lo que permite representar la incertidumbre del pronóstico. Se entrenó con casi 70 años de registros de trayectoria óptima del dataset TCND, campos ERA5 y características ambientales de seis cuencas oceánicas, y produce pronósticos a 6, 12, 18 y 24 horas de posición, presión central y viento máximo sostenido.

Es relevante porque aborda un problema operativo clásico (predicción de ciclones) con un enfoque probabilístico multimodal y porque publica tanto el benchmark (TCND) como el código, algo poco habitual en este dominio. La ficha se basa en la model card del repositorio y en la información pública disponible; el repositorio no incluye pesos preentrenados oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal multimodal con codificación conjunta temporal, espacial y ambiental y múltiples generadores (detalle de capas no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 8 estados cada 6 horas y horizonte de predicción de 4 estados (24 h) |
| Tipos de cuantizacion | no disponible (no es un modelo de lenguaje; no se documentan cuantizaciones) |
| Idiomas soportados | en (documentación y código) |
| Licencia | Apache 2.0 (código de la reproducción); paper bajo CC BY 4.0; datos TCND y pesos oficiales sujetos a sus propias licencias |
| Formato de pesos | checkpoint PyTorch `.pt` generado por el propio entrenamiento (`result/checkpoints/tropicyclonenet.pt`); no se distribuyen pesos oficiales |

## Arquitectura y entrenamiento

La arquitectura es un modelo multimodal que combina tres tipos de entrada: `Data1d` (atributos del ciclón, cuatro variables), `Data3d` (campo de geopotencial en 500 hPa de 81x81, es decir, una rejilla espacial) y variables ambientales. Cada modalidad se codifica y se fusiona mediante codificación conjunta temporal, espacial y ambiental. La salida se produce a través de varios generadores, cada uno de los cuales emite una trayectoria e intensidad candidatas con su probabilidad asociada, lo que convierte el modelo en un predictor probabilístico además de determinista.

El entrenamiento utiliza casi 70 años de registros de mejor trayectoria del dataset TCND, campos ERA5 y características ambientales de seis cuencas oceánicas. La entrada canónica son ocho estados cada seis horas que contienen los cuatro atributos del ciclón, el campo de 81x81 en 500 hPa y las variables ambientales; el objetivo son cuatro estados futuros. La model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio). El repositorio incluye datos sintéticos que preservan las formas de las modalidades, el orden temporal, el protocolo de seis cuencas y los seis generadores, reduciendo el número de ciclones, el ancho oculto y las épocas; esos resultados solo validan el flujo de ingeniería y no representan el rendimiento del paper.

## Capacidades

- Predicción de trayectoria: longitud y latitud del ciclón a horizontes de 6, 12, 18 y 24 horas.
- Predicción de intensidad: presión central y viento máximo sostenido en los mismos horizontes.
- Modelado multimodal: fusión de `Data1d`, `Data3d` y entradas ambientales en un único codificador conjunto.
- Pronóstico probabilístico: generación de seis trayectorias candidatas con sus probabilidades retenidas en la salida.
- Cobertura global: protocolo de seis cuencas oceánicas.
- Ejecución reproducible: scripts de validación de datos estructurados, entrenamiento, inferencia, métricas probabilísticas de precipitación y visualización en ModelScope o OneCode.
- Entrenamiento distribuido: soporte de DDP multi-GPU mediante `torchrun`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje; no es un modelo conversacional.

## Casos de uso

- Pronóstico operativo de trayectoria a corto plazo: el modelo predice posición a 6-24 horas con varios candidatos, lo que permite a un centro meteorológico emitir avisos con una estimación de incertidumbre en lugar de una única trayectoria determinista.
- Estimación de intensidad para alertas: la predicción de presión central y viento máximo sostenido alimenta la clasificación de categoría de huracán y la activación de protocolos de evacuación costera.
- Investigación climática comparativa: al cubrir seis cuencas y casi 70 años de registros, sirve para estudiar tendencias de intensificación y validar métodos de *nowcasting* frente a baselines estadísticos.
- Generación de escenarios de riesgo para reaseguros: las seis trayectorias candidatas con probabilidad permiten construir distribuciones de pérdida en lugar de un único escenario, útil para modelado catastrófico.
- Validación de pipelines de datos Earth Science: los scripts de datos sintéticos y evaluación permiten verificar la integración de ERA5, TCND y variables ambientales antes de lanzar un entrenamiento completo.
- Reproducción y extensión académica: el código Apache 2.0 y los scripts de entrenamiento distribuido permiten a un grupo de investigación reentrenar con nuevas cuencas, variables o arquitecturas de generador.
- Docencia y prototipado en ModelScope/OneCode: el flujo completo (datos, entrenamiento, inferencia, métricas y visualización) se ejecuta en entornos gestionados, lo que facilita demostraciones sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados con datos sintéticos no representan el rendimiento del paper y que no se proporciona un checkpoint preentrenado oficial verificable con licencia explícita. Las métricas que reporta el script de evaluación son MAE de trayectoria en círculo máximo, MAE de presión y MAE de velocidad del viento, pero no se incluyen valores numéricos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del modelo no se documenta y no se distribuyen pesos. La entrada incluye un campo de 81x81 por estado y ocho estados, lo que implica un uso de memoria moderado pero no cuantificado.
- GPU recomendadas: no se especifican modelos concretos. La model card recomienda GPU o DCU; para DCU exige DTK 25.04.2 o una versión compatible recomendada por OneScience.
- CPU: puede ejecutar la configuración de conectividad por defecto con datos sintéticos de muestra pequeña.
- Cabe en GPU de consumo: probablemente sí para la configuración sintética, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: scripts propios de PyTorch (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`), paquete `onescience[earth-gpu]` o `onescience[earth-dcu]`, y entrenamiento DDP con `torchrun`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | Horizonte | Licencia | Pesos disponibles |
|---|---|---|---|---|---|
| TropiCycloneNet | Multimodal DL, generadores múltiples | Global, 6 cuencas | 24 h | Apache 2.0 (código) | No (solo checkpoint propio) |
| Modelos numéricos operativos (p. ej. HWRF, GFS) | Física dinámica | Global o regional | Días | Dominio público / institucional | No aplica |
| Baselines estadísticos de trayectoria (climatología y persistencia) | Estadístico | Global | 24-120 h | Variable | No aplica |

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas de aprendizaje profundo del mismo dominio.

## Limitaciones y advertencias

- No se distribuyen pesos preentrenados oficiales: el repositorio solo permite entrenar desde cero o ejecutar con datos sintéticos, por lo que no es usable directamente en producción sin un entrenamiento previo.
- Los resultados con datos sintéticos no representan el rendimiento del paper; cualquier métrica obtenida del flujo por defecto es solo una comprobación de ingeniería.
- Horizonte limitado a 24 horas; no cubre predicción a medio plazo (48-120 h) que sí ofrecen los modelos numéricos operativos.
- Dependencia de datos ERA5 y TCND: la calidad y disponibilidad de estas fuentes condicionan la reproducibilidad; sus licencias son independientes de la Apache 2.0 del código.
- Riesgo de error en casos extremos: los ciclones de rápida intensificación y los cambios de trayectoria bruscos son los escenarios donde los modelos de aprendizaje profundo suelen fallar con más frecuencia; la model card no documenta análisis de errores por régimen.
- Idiomas: la documentación está en inglés y chino; no hay soporte multilingüe más allá de eso.
- Sesgos potenciales: el entrenamiento con casi 70 años de registros históricos puede infrarrepresentar regímenes climáticos recientes; no se documenta ningún análisis de sesgo por cuenca.
- Uso comercial: el código es Apache 2.0, pero el paper es CC BY 4.0 y los datos y pesos oficiales quedan sujetos a sus propios términos, que deben revisarse antes de un despliegue comercial.
- Requiere GPU o DCU para un entrenamiento realista; la ejecución en CPU solo está validada para la configuración sintética mínima.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/TropiCycloneNet
- Paper: https://doi.org/10.1038/s41467-025-61087-4
- Código oficial del paper: https://github.com/xiaochengfuhuo/TropiCycloneNet
- OneScience en GitHub: https://github.com/onescience-ai/OneScience
- OneSkills en GitHub: https://github.com/onescience-ai/oneskills
- OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- OneSkills en Gitee: https://gitee.com/onescience-ai/oneskills
