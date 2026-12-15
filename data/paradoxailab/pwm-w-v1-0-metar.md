# paradoxailab/pwm-w-v1.0-metar

## Resumen

PWM-W v1.0 METAR es un modelo de predicción de series temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model. Se trata de un modelo pequeño, de 1.260.997 parámetros, entrenado para predecir las próximas 24 horas de temperatura, humedad y viento a partir de informes METAR de seis aeropuertos de la India, incluido Delhi Palam.

El modelo se publica bajo licencia Apache-2.0 y se distribuye como un checkpoint de PyTorch (`.pt`) de aproximadamente 5,18 MB. Su relevancia radica en ser un ejemplo de modelado espacio-temporal de bajo coste aplicado a datos meteorológicos reales, con una arquitectura que combina autocorrección y un ensamblado de dos arquitecturas (adoptado solo si mejora en más de 2 sigma). La model card no registra resultados de evaluación en el README de esta versión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (ensamblado de dos arquitecturas segun la model card; el codigo esta en el repositorio de GitHub) |
| Parametros totales | 1.260.997 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de series temporales, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La model card indica que esta versión incorpora autocorrección y un ensamblado de dos arquitecturas, que se adopta únicamente si la mejora supera las 2 sigma. El código de la arquitectura y la configuración de entrenamiento (`ck['cfg']`) están disponibles en el repositorio de GitHub y en el propio checkpoint, respectivamente. No se detalla en la información proporcionada el tipo concreto de arquitectura (transformer, SSM u otra) ni el número de tokens o composición del dataset de entrenamiento.

Los datos de entrenamiento son informes METAR de seis aeropuertos de la India, incluido Delhi Palam. El modelo se entrenó el 9 de noviembre de 2026 en una ejecución de Kaggle (`pwm-v10`) y se publicó el 17 de noviembre de 2026. Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y términos se documentan en `DATA_SOURCES.md`.

## Capacidades

- Predicción de las próximas 24 horas de temperatura, humedad y viento a partir de informes METAR.
- Modelado espacio-temporal sobre datos meteorológicos de seis aeropuertos de la India.
- Autocorrección y ensamblado de dos arquitecturas como mecanismo de mejora.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No se documentan capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Predicción meteorológica local a corto plazo: el modelo genera las próximas 24 horas de temperatura, humedad y viento para aeropuertos concretos de la India a partir de informes METAR, lo que permite alimentar paneles operativos de aeródromos.
- Planificación de operaciones aeroportuarias: con predicciones de viento y temperatura a 24 horas, los equipos de handling y mantenimiento pueden anticipar condiciones adversas en pistas y rampa.
- Investigación en modelado espacio-temporal: el checkpoint incluye la configuración y los registros de ejecución (`ck['results']`), lo que facilita reproducir y auditar el entrenamiento como caso de estudio.
- Prototipado de bajo coste: con 1,26 millones de parámetros y 5,18 MB de pesos, el modelo se puede cargar en CPU (`map_location="cpu"`) para experimentos rápidos sin GPU.
- Integración en pipelines de datos meteorológicos: al ser un modelo PyTorch pequeño, puede incrustarse en servicios de ingesta que consuman METAR y emitan pronósticos a 24 horas.
- Evaluación comparativa de técnicas de ensamblado: el criterio de adopción (mejora superior a 2 sigma) sirve como referencia metodológica para decidir cuándo un ensamblado aporta valor real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay resultado registrado en el README de `delhi-v1.0`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 5,18 MB y el modelo tiene 1.260.997 parámetros, por lo que cabe holgadamente en CPU.
- GPU recomendadas: no se requieren GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en consumer GPU: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: carga directa con `torch.load` desde PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (predicción espacio-temporal de series meteorológicas a partir de METAR) ni datos de rendimiento para establecer una comparación.

## Limitaciones y advertencias

- No hay resultados de evaluación registrados en la model card de esta versión, por lo que no se puede verificar su precisión de forma independiente.
- El alcance geográfico se limita a seis aeropuertos de la India, incluido Delhi Palam; no se documenta generalización a otras regiones.
- La tarea se restringe a temperatura, humedad y viento en un horizonte de 24 horas; no cubre otras variables meteorológicas.
- No es un modelo de lenguaje ni de propósito general: no debe usarse para generación de texto, razonamiento o tareas fuera de la predicción de series temporales.
- El estado del modelo figura como "not recorded" en la model card.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento (METAR) no se incluyen y sus términos deben consultarse en `DATA_SOURCES.md`.
- El identificador del repositorio en la model card aparece como `PARADOXAIlabs/pwm-w-v1.0-metar` mientras que el ID de Hugging Face es `paradoxailab/pwm-w-v1.0-metar`; conviene verificar la ruta correcta al descargar.
- El checkpoint se carga con `weights_only=False`, lo que implica ejecutar código arbitrario potencialmente; debe hacerse solo desde fuentes de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-w-v1.0-metar
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- README de la rama `delhi-v1.0`: https://github.com/paradoxailab/paradox-world-model/blob/delhi-v1.0/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#30 PWM-W v0.9 live): https://huggingface.co/PARADOXAIlabs/pwm-w-live-v0.9
- Modelo siguiente (#33 PWM-W v1.0 WMO): https://huggingface.co/PARADOXAIlabs/pwm-w-v1.0-wmo
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
