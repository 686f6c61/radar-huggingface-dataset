# OneScience-Group/CRAI-ClimateExtremes

## Resumen

CRAI-ClimateExtremes es un modelo de reconstrucción espacial de índices de extremos climáticos desarrollado en el marco del proyecto OneScience. Su función es reconstruir regiones con datos faltantes en campos mensuales de índices de extremos de temperatura (TX90p, TN90p, TX10p y TN10p) a partir de un campo de índices incompleto y una máscara de validez. El método subyacente procede de un trabajo publicado en *Nature Communications* por equipos del Centro Alemán de Computación Climática (DKRZ), el Met Office, la Universidad de Hamburgo y otras instituciones colaboradoras.

El modelo no es un modelo de lenguaje: es una red de reconstrucción espacial entrenada sobre simulaciones históricas de CMIP6 (45 simulaciones de ocho modelos), observaciones HadEX-CAM y productos de reanálisis como ERA5. Trabaja sobre una rejilla fija de 144×192 celdas y produce una reconstrucción completa del campo a partir de observaciones dispersas, lo que resulta relevante para el análisis de extremos históricos y la reconstrucción de registros con cobertura incompleta.

Este repositorio de Hugging Face es una reproducción de ingeniería independiente de las especificaciones públicas del método, no una distribución oficial de pesos entrenados. Incluye scripts de entrenamiento, inferencia y evaluación, así como un dataset sintético de validación. La licencia declarada es Apache 2.0, y el repositorio se publicó en septiembre de 2026 con actualización en diciembre del mismo año.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional con convolución parcial y propagación de máscara (partial convolution); no se detalla la topología exacta |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de rejilla fija 144×192 con 2 canales (índice + máscara) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentación y metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`.pt`), generado localmente; el repositorio no incluye pesos preentrenados |

## Arquitectura y entrenamiento

La arquitectura se basa en convolución parcial (*partial convolution*) con propagación de máscara y una función de pérdida restringida a las regiones ausentes. La entrada tiene forma `[B, 2, 144, 192]`, correspondiente a un canal de índice climático y un canal de máscara de validez, y la salida es un campo completo `[B, 1, 144, 192]`. El modelo opera como un conjunto (*ensemble*) de miembros, cuya media y dispersión se guardan en la inferencia. El repositorio menciona que se entrena con un protocolo de cuatro índices sobre la rejilla completa de 144×192.

Según la descripción del artículo asociado, el entrenamiento utiliza índices mensuales de extremos derivados de 45 simulaciones históricas de ocho modelos CMIP6 para el periodo 1901-2014, a los que se aplican las máscaras de datos faltantes de HadEX-CAM para construir las muestras de entrenamiento. El repositorio de Hugging Face, sin embargo, incluye únicamente un dataset sintético estructurado para validación de ingeniería, que no representa la distribución real de CMIP6 ni HadEX-CAM ni el rendimiento del artículo. No se especifica en la información disponible el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de ajuste fino por refuerzo.

## Capacidades

- Reconstrucción de cuatro índices mensuales de extremos de temperatura: TX90p, TN90p, TX10p y TN10p.
- Manejo de huecos irregulares mediante convolución parcial, propagación de máscara y pérdida restringida a regiones ausentes.
- Producción de reconstrucciones de conjunto con media y dispersión por miembro.
- Evaluación integrada de métricas de reconstrucción: RMSE en región ausente, correlación de Spearman, sesgo y correlación espacial de vecindad.
- Ejecución en entornos ModelScope y OneCode para validación de flujo de trabajo completo.
- Entrenamiento distribuido multi-GPU mediante `torchrun`.
- Soporte de GPU y DCU (aceleradores domésticos chinos) con dependencias específicas.
- No dispone de tool calling, capacidades de agente, visión, audio ni generación de texto.

## Casos de uso

- Reconstrucción de extremos climáticos históricos: el modelo toma un campo mensual incompleto de TX90p, TN90p, TX10p o TN10p junto con su máscara de validez y devuelve el campo completo, lo que permite analizar periodos con cobertura observacional escasa.
- Reconstrucción de observaciones dispersas: aplicable a registros con estaciones meteorológicas irregulares, donde la máscara marca las celdas sin dato y el modelo infiere los valores ausentes sobre la rejilla de 144×192.
- Validación de ingeniería de convolución parcial: el repositorio permite comprobar la propagación de máscara y la pérdida en región ausente con datos sintéticos estructurados antes de escalar a datos reales.
- Análisis de incertidumbre: la inferencia guarda la media y la dispersión del conjunto de miembros, útil para cuantificar la confianza de la reconstrucción en cada celda.
- Evaluación comparativa de métodos de reconstrucción: las métricas integradas (RMSE, Spearman, sesgo, correlación espacial) permiten contrastar reconstrucciones frente a referencias en estudios metodológicos.
- Formación y reproducción científica: el flujo de entrenamiento con `torchrun` y la configuración reducida por defecto facilitan la reproducción del protocolo en clústeres con GPU o DCU.
- Integración en pipelines de análisis climático: los resultados se guardan en `.npz` con metadatos en JSON, lo que permite encadenarlos con herramientas de posprocesado y visualización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio advierte explícitamente que los resultados obtenidos con el dataset sintético incluido validan únicamente la ingeniería y no representan el rendimiento del artículo. El artículo asociado (*Artificial intelligence reveals past climate extremes by reconstructing historical records*, DOI 10.1038/s41467-024-53464-2) contiene las métricas de referencia, pero no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende de la anchura de red y del número de miembros del conjunto, parámetros que el repositorio reduce en la configuración por defecto.
- GPU recomendadas: no se especifican modelos concretos; el repositorio recomienda GPU o DCU y permite CPU para validación de conectividad con la configuración de muestra pequeña.
- GPU de consumo: no se confirma compatibilidad; la rejilla de 144×192 y un conjunto de miembros sugieren que podría caber en GPU de consumo, pero no hay datos publicados al respecto.
- Aceleradores DCU: requieren DTK 25.04.2 o superior (o la versión recomendada por OneScience para el clúster en uso).
- Opciones de despliegue: scripts propios de PyTorch (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`), con soporte de `torchrun` para multi-GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rejilla / resolución | Índices | Licencia | Pesos disponibles |
|---|---|---|---|---|---|
| CRAI-ClimateExtremes | CNN con convolución parcial | 144×192 | TX90p, TN90p, TX10p, TN10p | Apache 2.0 | No (checkpoint local) |
| Método del artículo original (Nature Communications) | Reconstrucción con IA sobre CMIP6/HadEX-CAM | 144×192 | TX90p, TN90p, TX10p, TN10p | Según publicación | No especificado |
| Reanálisis ERA5 | Producto de reanálisis | Múltiples resoluciones | Variables climáticas amplias | Sujeta a términos de Copernicus | Producto de datos, no modelo |
| HadEX-CAM | Observaciones con máscara | Rejilla global | Índices de extremos | Según proyecto | Producto de datos, no modelo |

No se dispone de información suficiente para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría. Los productos incluidos en la tabla son referencias metodológicas o de datos, no modelos equivalentes con pesos comparables.

## Limitaciones y advertencias

- El repositorio no incluye pesos preentrenados oficiales; el checkpoint local (`result/checkpoints/crai_climateextremes.pt`) no debe presentarse como peso oficial del artículo.
- El dataset incluido es sintético y no representa la distribución real de CMIP6 ni HadEX-CAM; los resultados con él no reflejan el rendimiento publicado.
- El modelo está especializado en cuatro índices de extremos de temperatura sobre una rejilla fija de 144×192; no es extrapolable a otras variables, resoluciones o índices sin reentrenamiento.
- La documentación y los metadatos están en inglés; no se declaran capacidades multilingües más allá de ese idioma.
- Riesgo de sesgo derivado de los datos de entrenamiento (CMIP6, HadEX-CAM, ERA5), cuya cobertura y calidad varían por región y periodo.
- No se documentan evaluaciones de robustez fuera de la región de entrenamiento ni análisis de sensibilidad a la máscara de entrada.
- La licencia Apache 2.0 se aplica al repositorio, pero el uso de pesos, código y datos de terceros queda sujeto a las licencias de sus proyectos respectivos, según advierte el propio autor.
- Es una reproducción de ingeniería independiente, no una distribución oficial; la validez científica de los resultados depende de reproducir el protocolo del artículo con datos reales.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/CRAI-ClimateExtremes
- Artículo: https://doi.org/10.1038/s41467-024-53464-2
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
