# weathernext-community/weathernext-cyclones-model3

## Resumen

WeatherNext Cyclones (model3) es la variante especializada en ciclones tropicales de WeatherNext 2, el sistema de predicción meteorológica desarrollado por Google DeepMind. El modelo es una red neuronal generativa funcional (Functional Generative Network, FGN) que realiza una pasada forward para avanzar el estado de la atmósfera en 6 horas sobre una rejilla de 0,25° de latitud/longitud, prediciendo 13 niveles de presión de temperatura, geopotencial, viento y humedad, además de campos de superficie, precipitación y 17 diagnósticos de ciclones tropicales.

Esta revisión concreta (model3) es la que se ejecutó en producción durante la temporada de huracanes del Atlántico de 2025, conocida públicamente como FNV3 (la versión postprocesada del NHC se denominó GDMI). El repositorio aloja el entrenamiento número 3, con datos hasta 2024, y dispone de revisiones alternativas que permiten evaluar el modelo en años que no ha visto durante el entrenamiento.

Con 215 millones de parámetros y un peso de repositorio de 4,0 GB, el modelo está pensado para investigación meteorológica y evaluación de predicciones ciclónicas, no como un servicio de pronóstico operativo de propósito general. Su arquitectura es idéntica a la de WeatherNext 2; solo difieren en el entrenamiento y en que WeatherNext 2 predice además vientos a 100 m.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Functional Generative Network (FGN); grafo neuronal sobre rejilla lat/lon de 0,25° |
| Parametros totales | 215.419.937 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de 2 fotogramas de análisis HRES separados 6 horas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico, no lingüístico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Libreria | transformers (>= 5.26.0) |
| Resolucion espacial | 0,25° lat/lon (rejilla 721 x 1440) |
| Paso temporal | 6 horas por pasada forward |
| Niveles de presion | 13 |
| Diagnosticos de ciclon | 17 (existencia, velocidad de viento, radios de viento de 34/50/64 nudos por cuadrante, radio de viento máximo, presión central) |

## Arquitectura y entrenamiento

El modelo es una Functional Generative Network: en lugar de inyectar un campo de ruido en la entrada o ejecutar un muestreador de difusión, extrae un único vector de ruido de 32 dimensiones por miembro del ensemble y lo utiliza para modular la escala y el desplazamiento de todas las capas de normalización. Una extracción produce un pronóstico autoconsistente, y un ensemble es simplemente varias extracciones, que aquí equivalen a la dimensión de batch. La arquitectura es idéntica a la de WeatherNext 2 y se apoya en una representación de grafo neuronal sobre la rejilla geográfica.

El entrenamiento se realizó sobre análisis HRES y datos de reanálisis hasta 2024 para la revisión `main`. El repositorio ofrece tres revisiones con distintos cortes temporales: `main` (entrenado hasta 2024, operativo en la temporada 2025), `<2024` (entrenado hasta 2023, reproduce los resultados del paper para 2024) y `<2023` (entrenado hasta 2022, reproduce los resultados para 2023). No se detalla en la información disponible el número exacto de tokens ni la composición completa del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables en este dominio). La innovación principal es el esquema de modulación por ruido en las normalizaciones, que sustituye a los samplers de difusión y permite generar ensembles de forma trivial.

## Capacidades

- Predicción meteorológica global a 6 horas por paso, con 13 niveles de presión de temperatura, geopotencial, viento y humedad.
- Predicción de campos de superficie, precipitación y 17 diagnósticos de ciclones tropicales (existencia, viento, radios de viento por cuadrante, presión central, radio de viento máximo).
- Generación de ensembles mediante ruido independiente por miembro, con la dimensión de batch como eje del ensemble.
- Rollout autorregresivo de múltiples pasos (`generate()`), con muestreo de ruido nuevo en cada paso de 6 horas.
- Soporte de ensembles multimodelo combinando los cuatro checkpoints entrenados de forma independiente.
- No soporta tool calling, function calling ni razonamiento multi-step en el sentido de los modelos de lenguaje; es un modelo numérico de dominio específico.
- No dispone de capacidades multilingües, de visión general ni de audio.

## Casos de uso

- Predicción operativa de trayectoria e intensidad de ciclones tropicales: el modelo genera diagnósticos de existencia, velocidad de viento y presión central cada 6 horas, adecuados para alimentar sistemas de alerta temprana en servicios meteorológicos.
- Investigación sobre génesis y evolución de ciclones: las revisiones con distintos cortes temporales permiten evaluar el modelo en años no vistos y analizar su capacidad de generalización en cuencas como el Atlántico.
- Generación de ensembles probabilísticos: con `num_members=8` o más se obtienen distribuciones de pronóstico que permiten estimar incertidumbre en la intensidad y radios de viento de un ciclón.
- Evaluación comparativa de modelos meteorológicos: al compartir arquitectura con WeatherNext 2, sirve para aislar el efecto del entrenamiento específico en ciclones frente al modelo general.
- Simulación de escenarios de riesgo para reaseguro y gestión de catástrofes: los radios de viento de 34/50/64 nudos por cuadrante son directamente utilizables en modelos de daño y exposición.
- Docencia y divulgación en ciencias atmosféricas: el ejemplo de la model card y el demo oficial permiten reproducir pronósticos de ciclones concretos (por ejemplo, el huracán Milton en octubre de 2024) con código mínimo.
- Investigación sobre modelos generativos en dominios físicos: el esquema FGN de modulación por ruido en las normalizaciones es un caso de estudio para quien diseñe modelos generativos sin difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 215 millones de parámetros; en fp32 ocupa aproximadamente 0,9 GB de pesos, y en fp16/bf16 unos 0,45 GB. El consumo real depende del tamaño de la rejilla (721 x 1440) y del número de miembros del ensemble, que multiplica el uso de memoria.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para un único miembro en bf16; para ensembles de 8 miembros o rollouts largos se recomienda 24 GB o más (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4070 (12 GB) o superiores para un solo miembro; para ensembles grandes conviene una RTX 4090 o una GPU de datacenter.
- Opciones de despliegue: la librería transformers (>= 5.26.0) con PyTorch y accelerate; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware, del número de pasos autorregresivos y del tamaño del ensemble.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / paso | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherNext Cyclones (model3) | 215 M | 0,25°, 6 h | 2 fotogramas HRES | CC-BY-4.0 | Hugging Face |
| WeatherNext 2 | No disponible | 0,25°, 6 h | 2 fotogramas HRES | No disponible | Hugging Face |
| GraphCast (DeepMind) | No disponible | 0,25°, 6 h | 2 fotogramas | No disponible | Repositorio de DeepMind |
| Pangu-Weather (Huawei) | No disponible | 0,25°, 6 h | 2 fotogramas | No disponible | Repositorio de Huawei |

La comparación con GraphCast y Pangu-Weather es cualitativa: ambos son modelos deterministas de predicción meteorológica a resolución 0,25° y paso de 6 horas, mientras que WeatherNext Cyclones es generativo y añade diagnósticos específicos de ciclones. No se dispone de datos de benchmarks comparativos en la información proporcionada para cuantificar diferencias de rendimiento.

## Limitaciones y advertencias

- El modelo produce diagnósticos de ciclón en rejilla, no trayectorias; la extracción de tracks es un paso separado que no está incluido en este repositorio.
- Requiere datos de entrada en formato HRES con latitud ascendente, los niveles de presión del checkpoint y todos los campos configurados, incluidos los estáticos; un preprocesado incorrecto invalida el pronóstico.
- La revisión `main` está entrenada hasta 2024, por lo que su evaluación en años posteriores no refleja su rendimiento operativo real.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con reanálisis HRES hereda los sesgos de ese sistema de asimilación.
- Riesgo de alucinación en el sentido de generar estructuras plausibles pero físicamente inconsistentes en pronósticos de largo plazo o en regiones con pocos datos de entrenamiento.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se especifican restricciones adicionales de DeepMind para uso operativo.
- El modelo no sustituye a los sistemas operativos de predicción; su uso en producción requiere validación y postprocesado (como el que aplica el NHC).
- La versión de transformers necesaria (>= 5.26.0) puede no estar disponible en todos los entornos; conviene verificar la compatibilidad antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/weathernext-community/weathernext-cyclones-model3
- Modelo WeatherNext 2: https://huggingface.co/weathernext-community/weathernext2
- Paper (arXiv:2506.10772): https://arxiv.org/abs/2506.10772
- Documentación de transformers para WeatherNext 2: https://huggingface.co/docs/transformers/main/en/model_doc/weathernext2
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Repositorio de DeepMind WeatherNext: https://github.com/google-deepmind/weathernext
