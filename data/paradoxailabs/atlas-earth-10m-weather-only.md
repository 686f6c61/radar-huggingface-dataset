# PARADOXAIlabs/atlas-earth-10m-weather-only

## Resumen

Atlas-Earth weather-only control es un modelo neuronal de predicción meteorológica desarrollado por ParadoxAI Lab, con 9.989.650 parámetros, diseñado específicamente como control experimental del modelo Atlas-Earth-10M. No es un modelo de lenguaje ni un sistema conversacional: es un modelo de regresión espacio-temporal entrenado para predecir variables meteorológicas sobre una malla geográfica. Su propósito no es desplegarse en producción, sino responder a una pregunta científica pre-registrada (predicción E-10 del documento PREREG_EARTH.md): si entrenar un único modelo sobre los siete elementos terrestres (meteorología incluida) degrada la precisión meteorológica respecto a un modelo entrenado solo con datos meteorológicos.

El modelo comparte diseño, datos y presupuesto de entrenamiento con Atlas-Earth-10M, pero restringe la señal de entrenamiento exclusivamente a la meteorología. Los resultados publicados indican que el entrenamiento conjunto sobre los siete elementos cuesta un 3,19 % de error de validación meteorológica (0,25876 frente a 0,25077 del control), lo que hace fracasar el umbral del 3 % fijado en la predicción E-10. El resultado se reporta como una pérdida, no como una victoria.

Es relevante ahora porque ejemplifica una práctica poco habitual en el ecosistema open source: publicar modelos de control y resultados negativos con trazabilidad completa (checkpoint, historial de validación, log de entrenamiento y sumas SHA-256). Para desarrolladores e investigadores, sirve como referencia metodológica sobre ablaciones rigurosas y como artefacto reproducible de un experimento concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de predicción meteorológica espacio-temporal; detalles no especificados en la model card) |
| Parametros totales | 9.989.650 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de rejilla espacial, no de secuencia textual) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, checkpoint `wxonly10m_best.pt` con configuración y escaladores embebidos) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (capas, mecanismos de atención, resolución de rejilla o representación de variables). Lo que sí se especifica es que el modelo es idéntico en diseño a Atlas-Earth-10M, con el mismo presupuesto de datos y de cómputo, diferenciándose únicamente en que la señal de entrenamiento se limita a la meteorología. El entrenamiento se ejecutó durante 120.000 pasos, y el checkpoint publicado corresponde al mejor estado según validación. El código de entrenamiento está disponible en el repositorio GitHub del proyecto, en `atlas/earth/train_earth.py`, invocable con la opción `--only weather`.

El experimento está pre-registrado: la predicción E-10 fijaba un límite del 3 % de degradación de error meteorológico al entrenar conjuntamente los siete elementos. El resultado observado (3,19 %) supera ese umbral, por lo que la predicción se declara fallida. El modelo incluye además el historial de validación (`wxonly10m_hist.json`), el log de entrenamiento (`train_wxonly10m.log`) y un fichero `SHA256SUMS` con el hash de cada archivo, lo que permite verificar la integridad y reproducibilidad del artefacto.

## Capacidades

- Predicción meteorológica sobre validación de 2024: error de validación de 0,25077 (métrica no especificada en la model card).
- Entrenamiento exclusivo en variables meteorológicas, sin señal de los otros seis elementos terrestres del modelo completo.
- Checkpoint con configuración y escaladores de normalización embebidos, lo que facilita la reutilización del pipeline de inferencia.
- Artefacto de control para ablaciones: permite comparar directamente contra Atlas-Earth-10M bajo idéntico diseño y presupuesto.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo thinking, visión, audio ni generación de texto.

## Casos de uso

- Ablación metodológica en investigación: usar este checkpoint como referencia para medir el coste de entrenar un modelo multi-elemento frente a uno especializado, replicando el protocolo E-10 con los mismos datos y pasos.
- Reproducción de resultados negativos: el log de entrenamiento y el historial de validación permiten auditar la curva de convergencia y verificar el 3,19 % de degradación reportado.
- Estudio de transferencia entre dominios: comparar representaciones internas del control meteorológico con las de Atlas-Earth-10M para localizar qué componentes del modelo multi-elemento interfieren con la predicción meteorológica.
- Base para experimentos de especialización: partir de este checkpoint para entrenar variantes meteorológicas con más datos o mayor presupuesto, dado que su licencia Apache 2.0 lo permite.
- Docencia y formación en metodología experimental: ejemplo completo de pre-registro, control, métrica y reporte de fallo en un repositorio público.
- Verificación de integridad de artefactos: el fichero `SHA256SUMS` sirve como caso práctico de validación de checkpoints en pipelines de investigación reproducibles.

## Benchmarks y rendimiento

| Modelo | Error de validación meteorológica, 2024 (menor es mejor) |
|---|---:|
| Atlas-Earth weather-only control (este modelo) | 0,25077 |
| Atlas-Earth-10M (siete elementos) | 0,25876 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es lingüístico. La model card indica explícitamente que este modelo no fue evaluado sobre 2025 y no formula ninguna afirmación de predicción propia.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 9,99 M de parámetros, el checkpoint en float32 ocupa aproximadamente 40 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; una RTX 4090 o A100 es sobredimensionada para este modelo y solo tendría sentido en el contexto de comparaciones con Atlas-Earth-10M.
- Cabe en GPU consumer: sí, en cualquier modelo moderno (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `wxonly10m_best.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Error meteorologico 2024 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas-Earth weather-only control | 9.989.650 | no aplica | 0,25077 | Apache 2.0 | Hugging Face |
| Atlas-Earth-10M | no disponible | no aplica | 0,25876 | no disponible en la informacion | Hugging Face |
| Otros modelos meteorologicos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos meteorológicos de terceros (por ejemplo, GraphCast, Pangu-Weather o FourCastNet) en la documentación proporcionada, por lo que no se establece comparación cuantitativa con ellos.

## Limitaciones y advertencias

- Es un modelo de control, no un sistema de predicción operativa: la model card declara explícitamente que no formula ninguna afirmación de predicción propia.
- No fue evaluado sobre datos de 2025; su única métrica publicada corresponde a validación de 2024.
- La métrica de error (0,25077) no se define en la model card: no se especifica si es RMSE, MAE normalizado u otra, ni sobre qué variables y regiones se calcula.
- No se detalla la arquitectura interna, la resolución espacial, las variables de entrada/salida ni el volumen de datos de entrenamiento.
- El resultado del experimento es negativo (E-10 falló con 3,19 % frente al límite del 3 %), por lo que no debe citarse como evidencia de que el entrenamiento multi-elemento sea beneficioso.
- Licencia Apache 2.0: permite uso comercial y modificación, pero al ser un artefacto de investigación sin garantías de rendimiento operativo, su uso en producción meteorológica no está respaldado por validación independiente.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de extrapolación fuera de la distribución de entrenamiento (años, regiones o variables no cubiertas).
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PARADOXAIlabs/atlas-earth-10m-weather-only
- Modelo completo Atlas-Earth-10M: https://huggingface.co/PARADOXAIlabs/atlas-earth-10m
- Pre-registro del experimento: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/PREREG_EARTH.md
- Código de entrenamiento: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/earth/train_earth.py
- Visión general de la familia de modelos: https://github.com/paradoxailab/paradox-world-model/blob/main/MODELS_ALL.md
- Web del laboratorio: https://paradoxailab.com
- Aplicación Atlas en vivo: https://atlaswebapp.paradoxailab.com
- GitHub: https://github.com/paradoxailab
- X: https://x.com/paradoxailab
- LinkedIn del laboratorio: https://www.linkedin.com/company/paradoxai-lab/
- YouTube: https://www.youtube.com/@paradoxailab
- Substack: https://paradoxailab.substack.com
- Instagram: https://www.instagram.com/paradoxailab/
- LinkedIn de Aditya Kumar: https://www.linkedin.com/in/aditya-kumar16/
- LinkedIn de Anupam Singh: https://www.linkedin.com/in/anupam16singh/
