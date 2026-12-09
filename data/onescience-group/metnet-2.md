# OneScience-Group/MetNet-2

## Resumen

MetNet-2 es un modelo de aprendizaje profundo para la predicción probabilística de precipitación a alta resolución con un horizonte de hasta 12 horas. Fue propuesto originalmente por el equipo de Google Research en el artículo "Deep learning for twelve hour precipitation forecasts" (Nature Communications, 2022) y esta ficha corresponde a la reproducción de ingeniería publicada por OneScience-Group en Hugging Face bajo licencia Apache 2.0.

El modelo parte de entradas heterogéneas (radar MRMS, imágenes de satélite GOES, estados atmosféricos asimilados de HRRR, geografía estática e información temporal) y genera, para cada celda de la rejilla, una distribución de probabilidad condicional sobre 512 categorías de precipitación, con intervalos de dos minutos hasta las 12 horas de anticipación. El dominio espacial de referencia es de 512×512 con 641 canales de entrada.

Es relevante para el ámbito de la ciencia de la Tierra porque combina pronóstico a corto plazo (nowcasting) con un horizonte que supera ampliamente los enfoques de extrapolación de radar convencionales. Conviene subir la advertencia de que el repositorio no incluye pesos preentrenados oficiales: se trata de una reproducción que permite entrenar y validar la arquitectura con datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvLSTM con modulación FiLM dependiente del lead-time y pilas residuales dilatadas multiescala |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 641 canales sobre rejilla 512×512 y horizonte de 12 h a intervalos de 2 min |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentación y metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt); checkpoint generado localmente en result/checkpoints/metnet_2.pt |

## Arquitectura y entrenamiento

La arquitectura combina capas ConvLSTM para modelar la evolución espacio-temporal, modulación FiLM condicionada por el lead-time para adaptar la representación a cada horizonte de predicción y pilas de convoluciones residuales dilatadas multiescala para capturar estructura espacial a distintas resoluciones. La salida es una distribución condicional discreta de 512 categorías de precipitación por celda de rejilla, de la que se derivan probabilidades y CDF.

El artículo original construye los datos de entrenamiento y test con registros de 2017 a 2020 provenientes de MRMS (radar), GOES (satélite) y HRRR (estados atmosféricos asimilados), más geografía estática e información temporal, bajo un protocolo de 641 canales y dominio espacial de 512×512. El repositorio de OneScience no incluye los datos reales ni los pesos del paper: genera ocho ventanas deterministas sintéticas y construye en tiempo de ejecución solo ventanas de 32×32 con sus halos, manteniendo la forma lógica y la agrupación de canales. El autor indica explícitamente que estos datos sintéticos validan únicamente la conectividad de ingeniería y no representan distribuciones meteorológicas reales ni el rendimiento del paper. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo por otra parte esperable en un modelo meteorológico.

## Capacidades

- Predicción probabilística de precipitación por celda de rejilla con distribución condicional sobre 512 categorías.
- Pronóstico con horizonte de hasta 12 horas a intervalos de 2 minutos.
- Integración de entradas multimodales: radar, satélite, estados atmosféricos, geografía estática y variables temporales.
- Generación de CDF y probabilidades acumuladas a partir de la distribución discreta.
- Evaluación con métricas probabilísticas: CRPS discreto, Brier Score y CSI en múltiples umbrales de precipitación.
- Entrenamiento distribuido multi-GPU mediante torchrun.
- Ejecución en entornos GPU y DCU (con DTK 25.04.2 o superior).
- Soporte de ejecución en ModelScope y OneCode para flujos AI4S.
- No soporta tool calling, function calling, agentes ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Nowcasting operativo de precipitación: el modelo permite generar mapas probabilísticos a 2 minutos de resolución y hasta 12 horas, adecuados para alertas tempranas en servicios meteorológicos que ya dispongan de flujos MRMS/GOES/HRRR.
- Análisis de riesgo de precipitación extrema: la distribución sobre 512 categorías permite calcular probabilidad de superar umbrales críticos y derivar avisos por inundación o lluvias intensas.
- Validación de métodos núcleo: sirve para reproducir y verificar experimentalmente los componentes ConvLSTM, la modulación FiLM por lead-time y las pilas residuales dilatadas en un entorno controlado.
- Investigación académica en predicción meteorológica con deep learning: punto de partida reproducible para comparar variantes arquitectónicas bajo el mismo protocolo de 641 canales y 512 categorías.
- Validación de ingeniería local: el script de datos sintéticos permite ejercitar el contrato lógico completo 641×512×512 sin materializar la entrada completa, útil para pruebas de CI en pipelines de ciencia de datos.
- Formación y docencia: el flujo de entrenamiento, inferencia y evaluación con datos sintéticos facilita demostraciones reproducibles en cursos de AI4S sin necesidad de acceso a datos meteorológicos restringidos.
- Despliegue en clústeres con aceleradores nacionales: la compatibilidad con DCU y DTK permite ejecutar entrenamiento e inferencia en infraestructuras no NVIDIA, relevante en entornos con requisitos de soberanía tecnológica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio indica explícitamente que los resultados obtenidos con datos sintéticos validan únicamente la ingeniería y no representan el rendimiento del paper. Las métricas que el propio flujo calcula (CRPS discreto, Brier Score y CSI) solo tienen sentido con datos reales de MRMS, GOES y HRRR y recursos de cómputo completos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La entrada lógica es de 641×512×512, lo que implica un volumen de datos muy elevado; el repositorio mitiga esto construyendo solo ventanas de 32×32 con halos en tiempo de ejecución.
- GPU recomendadas: no se especifican modelos concretos. El autor recomienda GPU o DCU; para DCU se requiere DTK 25.04.2 o superior.
- CPU: válida únicamente para validación de conectividad con la configuración de muestra pequeña por defecto.
- Entrenamiento multi-GPU: el ejemplo del repositorio usa torchrun con 8 procesos por nodo.
- Cabe en GPU de consumo: no confirmado; la configuración por defecto reduce número de muestras, anchura de red, bloques residuales y pasos de entrenamiento, pero no reduce los 641 canales, las 512 categorías ni el protocolo de 12 horas.
- Opciones de despliegue: scripts de PyTorch del propio repositorio (train.py, inference.py, result.py) y paquete onescience con extras earth-gpu o earth-dcu. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, algo coherente con que no es un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Horizonte | Resolución temporal | Licencia | Pesos preentrenados |
|---|---|---|---|---|---|
| MetNet-2 (OneScience) | ConvLSTM + FiLM + residual dilatado | 12 h | 2 min | Apache 2.0 | No incluidos; entrenamiento local |
| MetNet (Google Research) | Arquitectura predecesora, axial self-attention | 8 h | 1 min | No disponible en la información | No disponible en la información |
| DGMR (DeepMind) | GAN generativa para nowcasting | ~90 min | 5 min | No disponible en la información | No disponible en la información |

No se dispone en la información proporcionada de datos de rendimiento comparativo entre estos modelos, por lo que la comparativa se limita a alcance, horizonte y disponibilidad de pesos.

## Limitaciones y advertencias

- El repositorio no incluye pesos preentrenados oficiales; el checkpoint generado localmente no debe presentarse como peso oficial del paper.
- Los datos sintéticos incluidos validan solo la conectividad de ingeniería y no representan distribuciones meteorológicas reales ni el rendimiento publicado.
- Para obtener resultados con validez científica se requieren datos reales de MRMS, GOES y HRRR y recursos de cómputo completos, no disponibles en el repositorio.
- La configuración por defecto reduce muestras, anchura de red, bloques residuales y pasos de entrenamiento, por lo que no reproduce el régimen del paper.
- El modelo está orientado exclusivamente a precipitación; no cubre otras variables meteorológicas ni tareas de lenguaje.
- No se documentan sesgos específicos, pero cualquier modelo entrenado con datos regionales (MRMS/GOES/HRRR cubren principalmente Estados Unidos) heredará sesgos geográficos y de cobertura.
- Riesgo de calibración deficiente de las probabilidades si se entrena con datos sintéticos o con subconjuntos reducidos.
- La licencia Apache 2.0 se aplica al código de este repositorio; el uso de pesos, datos y proyectos de terceros queda sujeto a sus propias licencias y términos.
- No se especifican requisitos de VRAM ni latencias, lo que dificulta planificar despliegues en producción.
- El idioma de la documentación es únicamente inglés.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/MetNet-2
- Paper: https://doi.org/10.1038/s41467-022-32483-x
- OneScience en GitHub: https://github.com/onescience-ai/OneScience
- OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
