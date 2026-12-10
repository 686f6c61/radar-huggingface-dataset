# OneScience-Group/CorrDiff

## Resumen

CorrDiff es un modelo generativo en dos etapas disenado para el downscaling atmosferico a escala kilometrica. Fue propuesto originalmente por un equipo de investigacion de NVIDIA y esta implementado en este repositorio por OneScience-Group como reproduccion del paper original. El modelo combina una etapa de regresion condicional que predice la media de alta resolucion con un modelo de difusion de residuos que genera los detalles estocasticos locales, permitiendo tanto la generacion de campos meteorologicos de alta resolucion como la produccion de pronosticos por conjuntos (ensemble).

El problema que resuelve es el de aumentar la resolucion espacial de campos atmosfericos de gran escala: partiendo de campos condicionantes de 12 canales y 36x36 pixeles, genera campos objetivo de 4 canales y 448x448 pixeles. Esta entrenado con datos de reanalisis ERA5 y simulaciones regionales de alta resolucion CWA-WRF, lo que lo hace relevante para la generacion de campos meteorologicos de alta resolucion, el downscaling a escala kilometrica y el analisis de incertidumbre mediante ensembles.

El modelo esta implementado en PyTorch, se distribuye bajo licencia Apache 2.0 y esta etiquetado para el idioma ingles. Es relevante ahora porque los pesos de entrenamiento aun no estan publicados en el repositorio (se indica que se subiran proximamente), por lo que su uso actual se limita a la validacion del flujo de trabajo de entrenamiento, inferencia y evaluacion con datos sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo en dos etapas: regresion condicional + difusion de residuos (residual corrective diffusion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de downscaling espacial, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta del repositorio) |
| Licencia | apache-2.0 |
| Formato de pesos | checkpoint PyTorch (`corrdiff.pt`); pesos de entrenamiento aun no publicados |
| Canales de entrada | 12 canales, 36x36 pixeles |
| Canales de salida | 4 canales, 448x448 pixeles |
| Frameworks | PyTorch |
| Datasets de entrenamiento | ERA5, CWA-WRF |
| Hardware recomendado | GPU o DCU; CPU solo para validacion de conectividad |

## Arquitectura y entrenamiento

CorrDiff sigue un esquema generativo en dos etapas. La primera etapa es un modelo de regresion condicional que predice la media de alta resolucion a partir de los campos condicionantes de baja resolucion. La segunda etapa es un modelo de difusion de residuos que modela las desviaciones respecto a esa media, generando los detalles estocasticos locales y permitiendo el muestreo de multiples miembros de ensemble. Esta combinacion de regresion mas difusion residual es la innovacion tecnica central del paper "Residual Corrective Diffusion Modeling for Km-scale Atmospheric Downscaling".

El entrenamiento utiliza datos de reanalisis ERA5 como condicionantes de gran escala y simulaciones regionales de alta resolucion CWA-WRF como objetivo. El repositorio incluye por defecto dos muestras sinteticas que siguen el mismo protocolo (12 canales de 36x36 de entrada y 4 canales de 448x448 de salida) para validar el flujo de trabajo de ingenieria; estas muestras sinteticas no representan distribuciones meteorologicas reales. El entrenamiento optimiza secuencialmente las etapas de regresion condicional y de difusion de residuos, y soporta entrenamiento distribuido multi-GPU mediante `torchrun`. No se especifican en la informacion disponible el numero de tokens, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Downscaling meteorologico: transforma campos condicionantes de 36x36 a campos de alta resolucion de 448x448.
- Pronostico por conjuntos (ensemble): genera multiples resultados de alta resolucion posibles mediante muestreo por difusion.
- Generacion de reflectividad radar: produce reflectividad maxima radar de alta resolucion, ausente en los campos condicionantes de ERA5, lo que permite analizar estructuras de sistemas de precipitacion a escala fina.
- Analisis de riesgo meteorologico extremo: utiliza los miembros del ensemble y la incertidumbre espacial para caracterizar la posible evolucion de precipitacion local intensa y otros fenomenos de alto impacto.
- Validacion de ingenieria local: permite comprobar los flujos de entrenamiento, inferencia y evaluacion con una cantidad pequena de datos sinteticos.
- Entrenamiento multi-GPU: soporte de entrenamiento distribuido mediante `torchrun`.
- Evaluacion integrada: calculo de MAE, RMSE, CRPS de ensemble y dispersion del ensemble, con generacion de figuras de diagnostico.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling ni agentes.

## Casos de uso

- Downscaling meteorologico operativo: el modelo recibe campos condicionantes de 12 canales y 36x36 pixeles y genera campos de 4 canales y 448x448 pixeles, lo que permite obtener resolucion kilometrica a partir de datos de gran escala de ERA5 en pipelines de postproceso.
- Pronostico por conjuntos: mediante muestreo multiple del modelo de difusion de residuos se generan varios miembros de ensemble, adecuado para cuantificar la incertidumbre de la prediccion a escala local.
- Generacion de reflectividad radar: el modelo sintetiza reflectividad maxima radar de alta resolucion que no esta presente en los campos condicionantes de ERA5, util para analizar la estructura de sistemas de precipitacion a escala fina.
- Analisis de riesgo de meteorologia extrema: el uso de miembros de ensemble y de la dispersion espacial permite caracterizar la posible evolucion de precipitacion local intensa y otros fenomenos de alto impacto, adecuado para estudios de riesgo.
- Validacion de pipelines de entrenamiento e inferencia: con los dos datos sinteticos incluidos se puede comprobar el flujo completo (entrenamiento, inferencia y evaluacion) antes de escalar a datos reales, util para equipos que preparan sus propios datasets.
- Investigacion en modelos generativos para ciencias de la Tierra: la arquitectura de regresion mas difusion residual sirve como base reproducible para experimentos de downscaling con otros dominios geograficos, siempre que se adapten los datos al protocolo NPZ.
- Entrenamiento distribuido en clusters: el soporte de `torchrun --nproc_per_node=8` permite escalar el entrenamiento a multiples GPU o DCU en entornos de computacion cientifica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados obtenidos con datos sinteticos solo sirven para validar el flujo de ingenieria y no representan el rendimiento completo reportado en el paper. Las metricas que el repositorio calcula son MAE, RMSE, CRPS de ensemble y dispersion del ensemble, pero no se proporcionan valores numericos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no se especifican modelos concretos; la model card recomienda GPU o DCU, con soporte para DTK 25.04.2 o superior en entornos DCU.
- Cabe en GPU de consumo: no disponible; no se detalla el consumo de memoria.
- CPU: se puede usar para validacion de conectividad con una configuracion pequena, aunque el entrenamiento e inferencia completos son mas lentos.
- Opciones de despliegue: scripts propios del repositorio (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`), con soporte de entrenamiento distribuido mediante `torchrun`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.
- Entorno: Python 3.11, paquete `onescience[earth-gpu]` o `onescience[earth-dcu]`, instalacion via pip desde el mirror de OneScience.

## Comparativa con modelos similares

| Modelo | Enfoque | Entrada/salida | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| CorrDiff (este repositorio) | Regresion + difusion de residuos | 12x36x36 a 4x448x448 | apache-2.0 | Pesos de entrenamiento aun no publicados; datos sinteticos incluidos |
| CorrDiff original (NVIDIA) | Regresion + difusion de residuos | Downscaling a escala km | no disponible en la informacion | Paper publicado; repositorio original no detallado en la informacion |
| Otros modelos de downscaling atmosferico | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos suficientes para comparar parametros, contexto o rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Los pesos de entrenamiento aun no estan publicados: el repositorio indica que se subiran proximamente a la carpeta `weight/`, por lo que la inferencia con pesos reales no esta disponible actualmente.
- Los datos incluidos por defecto son sinteticos y no representan distribuciones meteorologicas reales; los resultados obtenidos con ellos solo validan el flujo de ingenieria.
- La configuracion de entrenamiento por defecto esta pensada para validacion rapida del flujo de trabajo; los experimentos formales deben usar la escala de datos, configuracion de modelo y calendario de entrenamiento del paper.
- Los datos reales deben preprocesarse y convertirse al protocolo NPZ especifico (`input: float32 [N,12,36,36]`, `target: float32 [N,4,448,448]`), que no equivale al formato de descarga original de los datasets.
- El modelo esta entrenado para el dominio geografico del experimento de Taiwan (CWA-WRF); su aplicacion a otras regiones requiere reentrenamiento o adaptacion.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio es una reproduccion del paper original y la model card no detalla restricciones adicionales sobre los datos de entrenamiento.
- El idioma etiquetado es ingles; no aplica soporte multilingue en el sentido de modelos de lenguaje.
- No se especifican requisitos de VRAM ni latencias, lo que dificulta la planificacion de despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/CorrDiff
- Paper: https://arxiv.org/abs/2309.15214
- Repositorio GitHub de OneScience: https://github.com/onescience-ai/OneScience
- Repositorio GitHub de skills: https://github.com/onescience-ai/oneskills
- Repositorio Gitee de OneScience: https://gitee.com/onescience-ai/onescience
- Repositorio Gitee de skills: https://gitee.com/onescience-ai/oneskills
- Entorno online OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
