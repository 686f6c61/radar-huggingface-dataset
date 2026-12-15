# paradoxailab/pwm-dyn-v0.4-imd_central_india

## Resumen

PWM-Dyn v0.4 (IMD central India) es un modelo de prediccion espacio-temporal de precipitacion diaria en rejilla, desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) como parte de su serie "Paradox World Model". Se trata del modelo numero 3 de una serie de 56 publicados (numeracion 01-59) y esta especializado en pronosticar los siguientes dias de lluvia sobre la region de India central a partir de datos IMD en rejilla de 0,25 grados.

El modelo es extremadamente compacto (415.989 parametros) y se distribuye como un checkpoint PyTorch con licencia Apache-2.0. Su relevancia radica en que aborda un problema de prediccion meteorologica regional con un enfoque de modelado dinamico ligero, incorporando en esta version v0.4 mejoras de calibracion conformal por particion (split-conformal) que elevan la cobertura del intervalo del 80% desde el 54,7% de la version v0.3 hasta el 84,7%.

No es un modelo de lenguaje: es un modelo de series temporales con pipeline `time-series-forecasting`, orientado a aplicaciones meteorologicas e hidrologicas, no a generacion de texto ni a tareas de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de prediccion espacio-temporal; codigo en repositorio GitHub) |
| Parametros totales | 415.989 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision nativa) |
| Idiomas soportados | no disponible (no aplica; modelo numerico de series temporales) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch state dict (`.pt`, 1.690.122 bytes) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura concreta: indica que el codigo de la arquitectura de esta version se encuentra en el repositorio GitHub del proyecto (`paradoxailab/paradox-world-model`) y que la configuracion de entrenamiento esta almacenada en el propio archivo bajo la clave `ck['cfg']`. El modelo pertenece a la familia PWM-Dyn y esta etiquetado como "Paradox World Model", con tarea de prediccion de los siguientes dias de precipitacion en rejilla.

Los datos de entrenamiento son la rejilla diaria IMD de 0,25 grados para India central, cubriendo el periodo 2000-2024. El entrenamiento se realizo el 1 de noviembre de 2026 en un notebook de Kaggle (identificador 0387a11c3a, version 364310290) y el modelo se publico el 17 de noviembre de 2026. La version v0.4 introduce pistas de ParadoxBench-1 y calibracion conformal por particion, que mejoran la cobertura del intervalo de prediccion del 80% de 54,7% a 84,7% respecto a v0.3. El archivo distribuido corresponde a la semilla 0 de un ensamble de 3 semillas.

## Capacidades

- Prediccion de precipitacion diaria en rejilla (0,25 grados) para India central a varios dias vista.
- Generacion de intervalos de prediccion calibrados mediante conformal prediction (cobertura del 80% reportada de 84,7%).
- Inferencia sobre series temporales espacio-temporales con pesos ligeros (415.989 parametros).
- Carga directa en PyTorch mediante `torch.load` con acceso a metadatos, pesos, configuracion y resultados registrados.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: es un modelo numerico especializado.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Pronostico hidrologico regional: el modelo predice precipitacion diaria en rejilla para India central, util como entrada a modelos de escorrentia o de gestion de embalses en cuencas de la region.
- Alertas tempranas de lluvia intensa: al producir intervalos calibrados (cobertura del 80% de 84,7%), permite activar umbrales de alerta con una incertidumbre cuantificada.
- Investigacion en modelos climaticos ligeros: con 415.989 parametros, sirve como baseline reproducible para comparar arquitecturas de prediccion espacio-temporal en ParadoxBench-1 Track A.
- Integracion en pipelines de datos meteorologicos: el checkpoint PyTorch se carga en CPU o GPU y puede encadenarse a procesos ETL que consuman la rejilla IMD 0,25 grados.
- Evaluacion de calibracion probabilistica: el modelo es un caso de estudio de calibracion conformal por particion aplicada a prediccion de precipitacion.
- Prototipado en entornos con recursos limitados: su tamano minimo permite ejecutar inferencia en CPU o en GPU consumer sin requisitos de memoria significativos.
- Validacion de series temporales en benchmarks: util para reproducir el resultado reportado de MAE 2,84 mm/dia en ParadoxBench-1 Track A con el ensamble de 3 semillas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ParadoxBench-1 Track A (test) | MAE | 2,84 mm/dia | Ensamble de 3 semillas; este archivo es la semilla 0 |
| Cobertura del intervalo del 80% | Cobertura empirica | 84,7% | Mejora desde 54,7% en v0.3 |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, no aplicables a este modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 1.690.122 bytes (aproximadamente 1,6 MB) y el modelo tiene 415.989 parametros.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) y `huggingface_hub.hf_hub_download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de series temporales de este tamano).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas con otros modelos de prediccion de precipitacion ni con alternativas de la misma categoria. El unico punto de comparacion interno es la version v0.3 de la misma familia, que tenia una cobertura del intervalo del 80% de 54,7% frente al 84,7% de v0.4.

## Limitaciones y advertencias

- Ambito geografico restringido: el modelo esta entrenado exclusivamente con datos IMD de India central (2000-2024); no debe extrapolarse a otras regiones sin reentrenamiento.
- Datos de entrenamiento no incluidos: la model card indica que los datos no se distribuyen y remite a `DATA_SOURCES.md` para fuentes y terminos.
- Resultado reportado por el autor: el MAE de 2,84 mm/dia y la cobertura del 84,7% son cifras registradas por el autor en ParadoxBench-1, sin verificacion independiente en la informacion disponible.
- El archivo corresponde a la semilla 0 de un ensamble de 3 semillas; el resultado reportado es del ensamble, no necesariamente de esta semilla individual.
- Riesgo de alucinacion no aplica en el sentido de NLP, pero si existe riesgo de predicciones poco fiables fuera de la distribucion temporal o geografica de entrenamiento.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de los terminos; debe citarse mediante `CITATION.cff`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema y soporte comunitario limitados.
- No se documentan sesgos conocidos ni limitaciones de idioma (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-dyn-v0.4-imd_central_india
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Resultados: https://github.com/paradoxailab/paradox-world-model/blob/main/RESULTS.md
- ParadoxBench v0.4: https://github.com/paradoxailab/paradox-world-model/blob/main/v0.4-paradoxbench/README.md
- Indice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citacion: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#02): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.4-pems04
- Modelo siguiente (#04): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.4-imd_west_coast
- Todos los modelos: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del laboratorio: https://paradoxailab.com
