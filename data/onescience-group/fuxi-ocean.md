# OneScience-Group/FuXi-Ocean

## Resumen
FuXi-Ocean es un modelo de aprendizaje profundo para la predicción oceánica global desarrollado por un consorcio de instituciones chinas (Universidad de Tianjin, Shanghai Academy of Artificial Intelligence for Science, Universidad de Fudan, Shanghai Innovation Institute, FuXi Intelligent Computing Technology y la Universidad Tropical Oceánica de Hainan). Realiza predicción autorregresiva de campos oceánicos a intervalos de seis horas a partir de cuatro estados históricos del océano y variables atmosféricas en el instante de inicialización. El modelo predice temperatura, salinidad, corriente zonal, corriente meridional y altura de la superficie del mar sobre una rejilla global de 2160×4320 puntos, lo que corresponde a resolución que resuelve remolinos (eddy-resolving).

El repositorio de Hugging Face no contiene los pesos oficiales del modelo entrenado. Se trata de un artefacto de ingeniería que reproduce el flujo de trabajo completo (datos, entrenamiento, inferencia, evaluación y visualización) sobre seis teselas sintéticas que preservan 105 canales oceánicos, cinco canales atmosféricos, 26 niveles de profundidad y el protocolo completo de indexación global. El modelo se entrena en el artículo con reanálisis y análisis HYCOM junto con variables atmosféricas de ERA5.

La relevancia actual radica en que ofrece un marco reproducible y ejecutable para investigar métodos de predicción oceánica de alta resolución, con soporte para entrenamiento distribuido en GPU y DCU, y con interfaces de evaluación por horizonte de predicción. No obstante, el repositorio no produce una predicción global completa y sus resultados no deben interpretarse como el rendimiento del artículo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal profunda con codificación convolucional compartida, prior espaciotemporal, fusión de características históricas, atención de baja resolución y decodificación compartida |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | cuatro estados históricos del océano más variables atmosféricas de inicialización |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentación y metadatos) |
| Licencia | apache-2.0 |
| Formato de pesos | checkpoint PyTorch (.pt); no se incluyen pesos oficiales |
| Rejilla de salida | 2160×4320 global, 105 canales oceánicos, 5 canales atmosféricos, 26 niveles de profundidad |
| Resolución temporal | 6 horas por paso autorregresivo |
| Frameworks | PyTorch |

## Arquitectura y entrenamiento
La arquitectura combina una codificación convolucional compartida con un prior espaciotemporal, fusión de características históricas, atención de baja resolución y una decodificación compartida. La pérdida de entrenamiento es una Charbonnier ponderada por latitud, y el entrenamiento emplea despliegue autorregresivo multi-paso. El modelo opera sobre una rejilla científica global de 2160×4320 con 105 canales oceánicos y cinco canales atmosféricos distribuidos en 26 niveles de profundidad.

Según el artículo, el entrenamiento utiliza campos oceánicos de reanálisis y análisis HYCOM junto con variables atmosféricas cercanas a la superficie de ERA5. El repositorio, sin embargo, entrena sobre seis teselas sintéticas muestreadas que preservan las variables reales y el protocolo de coordenadas globales, pero reducen teselas, muestras, escala del modelo, épocas y longitud del despliegue. La configuración por defecto no reproduce la escala ni el rendimiento del artículo. El entrenamiento distribuido se realiza mediante `torchrun` con soporte para ocho procesos por nodo.

## Capacidades
- Predicción autorregresiva de campos oceánicos a intervalos de seis horas.
- Predicción de temperatura, salinidad, corriente zonal, corriente meridional y altura de la superficie del mar.
- Integración de variables atmosféricas de inicialización (cinco canales ERA5).
- Despliegue multi-paso con protocolo de 40 pasos en el artículo y tres pasos por defecto en el repositorio.
- Evaluación por horizonte de predicción con métricas RMSE y MBE ponderadas por latitud, comparadas con una línea base de persistencia.
- Entrenamiento distribuido multi-GPU y multi-DCU mediante `torchrun`.
- Ejecución en entornos ModelScope y OneCode.
- Interfaz de visualización de resultados y metadatos de cobertura.
- No soporta generación de texto, código, tool calling, agentes ni capacidades multimodales de lenguaje.

## Casos de uso
- Predicción oceánica autorregresiva: el modelo predice estados oceánicos futuros a partir de cuatro estados históricos y variables atmosféricas de inicialización, validando la tarea principal sobre teselas sintéticas muestreadas.
- Validación de métodos centrales: permite comprobar la codificación convolucional compartida, el prior espaciotemporal, la fusión de características históricas, la atención de baja resolución, la decodificación compartida y la pérdida Charbonnier ponderada por latitud.
- Validación de ingeniería local: verifica indexación, recortes con solapamiento, contratos de datos, inferencia, evaluación e interfaces de visualización para el protocolo de rejilla global de 2160×4320, sin producir una predicción global completa.
- Ejecución en ModelScope/OneCode: valida datos estructurados, entrenamiento, inferencia, métricas por horizonte y visualización en entornos en la nube de IA4S.
- Entrenamiento multi-GPU: valida el entrenamiento distribuido y el flujo de checkpoints mediante `torchrun` con ocho procesos por nodo.
- Investigación en predicción oceánica de alta resolución: sirve como base reproducible para experimentar con métodos de resolución de remolinos y cadencias subdiarias antes de escalar a datos reales de HYCOM y ERA5.
- Evaluación comparativa con persistencia: calcula RMSE y MBE ponderadas por latitud por horizonte para comparar el modelo con una línea base de persistencia sobre teselas muestreadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio indica explícitamente que los datos sintéticos validan únicamente el flujo de ingeniería y no representan las distribuciones reales de HYCOM o ERA5, la escala de entrenamiento ni el rendimiento del artículo.

## Requisitos de hardware
- Se recomienda GPU o DCU; una CPU puede usarse para validación de conectividad con la configuración de muestra pequeña por defecto.
- Usuarios de DCU deben instalar DTK 25.04.2 o superior, o la versión recomendada por OneScience compatible con el clúster actual.
- Entorno GPU: Python 3.11 con `libstdcxx-ng=12`, `libgcc-ng=12`, `gcc_linux-64=12` y `gxx_linux-64=12`.
- Entorno DCU: Python 3.11 con el paquete `onescience[earth-dcu]`.
- Entorno GPU: paquete `onescience[earth-gpu]`.
- Entrenamiento distribuido: `torchrun` con `--nproc_per_node=8` para ocho GPU o DCU por nodo.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Opciones de despliegue: scripts de Python (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`) y entornos ModelScope/OneCode; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (predicción oceánica global con aprendizaje profundo) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias
- El repositorio no incluye los pesos oficiales del modelo; el checkpoint local es un artefacto entrenado sobre teselas sintéticas y no declara compatibilidad con los pesos del artículo.
- El enlace de disponibilidad de código del artículo (https://doi.org/10.5281/zenodo.17412508) no debe tratarse como un enlace confirmado de descarga de pesos.
- Los datos sintéticos no representan las distribuciones reales de HYCOM o ERA5, la escala de entrenamiento ni el rendimiento del artículo.
- La inferencia por defecto ejecuta tres pasos autorregresivos sobre teselas de prueba y marca las salidas como `sampled_tiles` e `is_complete_global=false`; no constituye una predicción global completa.
- Los experimentos formales requieren datos reales de HYCOM y ERA5 y recursos de computación a escala completa.
- El modelo está orientado a investigación y validación de ingeniería; no se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas propias de modelos de lenguaje.
- La licencia apache-2.0 permite uso comercial, pero la ausencia de pesos oficiales limita la aplicabilidad directa en producción.
- No se documentan tipos de cuantización ni formatos alternativos de pesos.

## Enlaces
- Hugging Face: https://huggingface.co/OneScience-Group/FuXi-Ocean
- Artículo: A deep learning global ocean forecasting model with sub-daily and eddy-resolving resolution — https://doi.org/10.1038/s41612-026-01444-2
- Declaración de disponibilidad de código del artículo: https://doi.org/10.5281/zenodo.17412508
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
