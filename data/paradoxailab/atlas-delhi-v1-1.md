# paradoxailab/atlas-delhi-v1.1

## Resumen

Atlas-Delhi v1.1 es un modelo de forecasting espacio-temporal desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) como parte de la serie Paradox World Model (modelo 35 de 56 liberados, número de serie 38). Su tarea concreta es predecir las siguientes 24 horas de concentración de PM2.5 en estaciones de monitorización de calidad del aire en Delhi.

El modelo se entrena con datos de la Junta Central de Control de la Contaminación (CPCB) de Delhi procedentes de 39 estaciones continuas de calidad del aire, con todo el histórico disponible desde 2018 (19.082 ventanas de entrenamiento). Cada checkpoint contiene 967.632 parámetros y el repositorio incluye dos checkpoints correspondientes a distintas etapas de entrenamiento (B y C).

Es relevante porque aplica un enfoque de modelado del mundo (world model) a un problema de salud pública crítico en una de las ciudades más contaminadas del mundo, con una mejora registrada en validación de 20,807 frente a 22,127 del modelo anterior de 16 meses. La licencia Apache-2.0 facilita su reutilización en investigación y despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal PyTorch para forecasting espacio-temporal (detalles de capas no disponibles) |
| Parametros totales | 967.632 por checkpoint (2 checkpoints en el archivo: B y C) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de 24 h de predicción; longitud de entrada no especificada) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch nativo, sin versiones GGUF/quantizadas) |
| Idiomas soportados | No aplica (modelo de series temporales, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pt` (state dict; archivo de 7.783.583 bytes) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que es un modelo PyTorch de forecasting espacio-temporal. El código de arquitectura está en el repositorio de GitHub del proyecto y la configuración de entrenamiento se almacena en el propio archivo (`ck['cfg']`). El modelo procesa datos de 39 estaciones de calidad del aire de Delhi y genera predicciones a 24 horas de PM2.5.

El entrenamiento se realizó el 13 de noviembre de 2026 en Kaggle (run `atlas-long-s300`) con 19.082 ventanas de datos históricos desde 2018. El archivo contiene dos checkpoints (B y C) que corresponden a etapas de entrenamiento distintas; el registro indica qué etapa usa cada resultado. No se especifican el número de tokens, la composición exacta del dataset ni si hubo ajuste por refuerzo o preferencias (no aplica en este tipo de modelo).

## Capacidades

- Predicción de PM2.5 a 24 horas vista en estaciones de monitorización de Delhi.
- Modelado espacio-temporal con 39 estaciones como entradas.
- Forecasting de series temporales con ventanas históricas desde 2018.
- No soporta tool calling, function calling ni agentes (no es un modelo de lenguaje).
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- **Alertas de calidad del aire en Delhi**: el modelo predice PM2.5 a 24 h para cada estación, lo que permite emitir avisos sanitarios anticipados a la población y a los servicios de emergencia con un día de antelación.
- **Planificación de episodios de contaminación**: los gestores ambientales pueden usar las predicciones para activar protocolos de restricción de tráfico o de actividad industrial en las horas previstas de mayor concentración.
- **Integración en cuadros de mando urbanos**: los resultados del modelo pueden alimentar paneles de control de la administración local para el seguimiento continuo de la calidad del aire en 39 puntos de la ciudad.
- **Investigación en modelado espacio-temporal**: el código y los checkpoints abiertos permiten reproducir y extender el enfoque a otras ciudades o contaminantes con datos CPCB equivalentes.
- **Evaluación comparativa de modelos de forecasting**: el registro de resultados (20,807 vs 22,127 del modelo de 16 meses) sirve como referencia para comparar arquitecturas de predicción de series temporales.
- **Sistemas de recomendación de salud personal**: aplicaciones móviles pueden consultar las predicciones por estación para recomendar a los usuarios cuándo evitar actividades al aire libre.
- **Análisis retrospectivo de políticas públicas**: con el histórico desde 2018 y las predicciones del modelo se pueden evaluar el impacto de medidas pasadas sobre los niveles de PM2.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. El único dato registrado es la métrica de validación del autor:

| Metrica | Atlas-Delhi v1.1 | Modelo anterior (16 meses) |
|---|---|---|
| Validación | 20,807 | 22,127 |

La métrica concreta (RMSE, MAE, etc.) no se especifica en la model card; solo se indica el valor y que la versión actual fue adoptada por mejorar al modelo anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB (967.632 parámetros por checkpoint, pesos en float32 de aproximadamente 4 MB).
- GPU recomendadas: cualquier GPU consumer sirve; no requiere aceleradores de datacenter como A100 o H100.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, incluso CPU) y en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo (carga directa con `torch.load`); no hay versiones GGUF, Ollama, vLLM ni TGI publicadas.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo (menos de 1 M de parámetros) la inferencia en CPU debería ser de milisegundos, pero no hay datos publicados.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La serie Paradox World Model incluye 56 modelos liberados, y la model card referencia las versiones anteriores y posteriores de la misma familia (Atlas-Delhi v1.0 y v1.2), pero no se aportan datos de benchmarks de terceros.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas-Delhi v1.1 | 967.632 | No disponible | Validación 20,807 | Apache-2.0 | Hugging Face |
| Atlas-Delhi v1.0 | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Atlas-Delhi v1.2 | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Otros modelos de forecasting de PM2.5 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Sesgo geográfico**: el modelo está entrenado exclusivamente con datos de Delhi (39 estaciones CPCB) y no se ha validado en otras ciudades o países.
- **Riesgo de alucinación en sentido amplio**: como modelo de forecasting, puede producir predicciones inexactas en episodios atípicos (p. ej., eventos meteorológicos extremos) no representados en el histórico.
- **Limitación de contexto**: la model card no especifica la longitud de la ventana de entrada; solo se conoce la ventana de predicción de 24 h.
- **Dependencia de la calidad de los datos CPCB**: errores o huecos en las estaciones de monitorización afectarán a las predicciones.
- **Restricciones de licencia**: Apache-2.0 permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni mantenimiento.
- **Repositorio sin descargas ni likes**: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.
- **Datos de entrenamiento no incluidos**: los datos no se distribuyen en el repositorio; solo se referencian sus fuentes y términos en `DATA_SOURCES.md`.
- **Documentación incompleta**: la arquitectura exacta, la métrica de validación y los detalles de entrenamiento no están descritos en la model card; hay que consultar el repositorio de GitHub para más información.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-delhi-v1.1
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Registro Atlas: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Versión anterior (v1.0): https://huggingface.co/PARADOXAIlabs/atlas-delhi-v1.0
- Versión siguiente (v1.2): https://huggingface.co/PARADOXAIlabs/atlas-delhi-v1.2
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio web: https://paradoxailab.com
