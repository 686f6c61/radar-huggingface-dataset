# OneScience-Group/W-MAE

## Resumen

W-MAE (Weather Masked AutoEncoder) es un modelo de preentrenamiento para predicción meteorológica multivariable desarrollado por el grupo OneScience. Se basa en la arquitectura de masked autoencoder (MAE) aplicada al dominio de las ciencias de la Tierra: aprende primero las relaciones espaciales entre variables meteorológicas mediante reconstrucción de campos enmascarados y, posteriormente, las dependencias temporales mediante fine-tuning sobre una tarea de predicción. El modelo se describe en el artículo arXiv 2304.08754.

Este repositorio de Hugging Face es una reproducción independiente del artículo original, empaquetada como paquete ejecutable con scripts de entrenamiento, inferencia y evaluación, más un adaptador de datos para ERA5 en formato HDF5. Está orientado a flujos de trabajo AI4S (AI for Science) dentro del ecosistema OneScience, con soporte para entrenamiento distribuido mediante `torchrun` y ejecución en GPU o aceleradores DCU.

La relevancia actual del modelo reside en su enfoque de preentrenamiento auto-supervisado para datos meteorológicos: en lugar de entrenar un predictor desde cero, W-MAE aprovecha grandes volúmenes de reanálisis ERA5 sin etiquetas para aprender representaciones espaciales, y solo después se especializa en la tarea de pronóstico. El repositorio no incluye todavía pesos entrenados publicados; el directorio `weight/` está reservado y los ficheros se anuncian como "próximamente".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Masked autoencoder (MAE) sobre transformer para campos meteorologicos; preentrenamiento por reconstruccion enmascarada y fine-tuning para pronostico temporal |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre campos de 20 canales con pasos temporales de 6 horas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`); los pesos entrenados aun no estan publicados en el repositorio |

## Arquitectura y entrenamiento

W-MAE sigue el paradigma de los masked autoencoders: durante el preentrenamiento se enmascaran porciones del campo meteorologico de entrada y el modelo debe reconstruirlas, lo que fuerza el aprendizaje de correlaciones espaciales entre las 20 variables del dataset ERA5. En una segunda fase, el modelo se ajusta (fine-tuning) sobre una tarea de predicción para capturar dependencias temporales, con pasos de tiempo de seis horas. La implementación está construida en PyTorch y soporta entrenamiento distribuido con `DistributedDataParallel` vía `torchrun`.

El adaptador de datos espera ficheros HDF5 anuales bajo `data/era5/data/`, cada uno con un dataset `fields`, una lista ordenada de 20 nombres de canal, pasos temporales de seis horas y estadísticas de normalización. El entrenamiento parte de inicialización aleatoria y guarda por defecto `data/checkpoint/model_bak.pth`. La model card advierte explícitamente de que debe verificarse el orden físico de las variables ERA5 antes de un entrenamiento científico, y de que los datos sintéticos generados por `scripts/fake_data.py` usan nombres de canal de relleno y no deben emplearse en evaluación científica. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Reconstruccion de campos meteorologicos enmascarados (tarea de preentrenamiento auto-supervisada).
- Prediccion meteorologica multivariable sobre 20 canales ERA5 con resolucion temporal de 6 horas.
- Aprendizaje de relaciones espaciales entre variables meteorologicas mediante enmascarado.
- Aprendizaje de dependencias temporales mediante fine-tuning sobre tarea de pronostico.
- Entrenamiento multi-GPU con PyTorch DistributedDataParallel (`torchrun`).
- Ejecucion en aceleradores GPU y DCU (requiere DTK 25.04.2 o superior en DCU).
- Generacion de datos sinteticos compatibles con el protocolo para validacion de pipelines.
- Visualizacion de diagnosticos de reconstruccion en `outputs/inference/diagnostics/`.
- No soporta tool calling, function calling, agentes ni capacidades conversacionales: es un modelo cientifico de dominio especifico, no un LLM de proposito general.

## Casos de uso

- Preentrenamiento de campos meteorologicos enmascarados: entrenar el modelo de reconstruccion W-MAE con datos ERA5 en HDF5 que sigan el protocolo del proyecto, aprovechando el volumen de reanalisis sin necesidad de etiquetas para aprender representaciones espaciales utiles.
- Validacion local rapida de pipelines: usar los datos sinteticos generados por `scripts/fake_data.py` para comprobar la carga de datos, el entrenamiento, la inferencia y la visualizacion de resultados antes de invertir en computo con datos reales.
- Ejecucion en ModelScope / OneCode: descargar el paquete autonomo del modelo, configurar los datos en `conf/config.yaml` y ejecutar los scripts directamente en el entorno online de OneCode para prototipado AI4S.
- Entrenamiento multi-GPU en clusters: lanzar `torchrun --nproc_per_node=8 scripts/train.py` para escalar el preentrenamiento sobre nodos con multiples GPU o aceleradores DCU, con soporte de DistributedDataParallel.
- Investigacion en prediccion meteorologica: emplear el modelo como base para experimentar con fine-tuning sobre tareas de pronostico temporal y comparar estrategias de enmascarado o de normalizacion de variables ERA5.
- Reproduccion cientifica: servir como reproduccion independiente del articulo W-MAE para verificar resultados, adaptar el codigo a nuevos datasets de reanalisis o extender el adaptador de datos a otros formatos.
- Evaluacion y diagnostico de reconstrucciones: ejecutar `scripts/result.py` para validar los ficheros de reconstruccion y generar figuras de diagnostico que permitan inspeccionar la calidad del campo reconstruido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de error (RMSE, ACC u otras) ni comparaciones cuantitativas con modelos de referencia, y los pesos entrenados aun no estan publicados en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el numero de parametros no se especifica en la informacion proporcionada).
- GPU recomendadas: no disponible; la model card solo indica que se recomienda GPU o DCU.
- Aceleradores DCU: requieren DTK 25.04.2 o superior, o la version recomendada por OneScience para el cluster.
- CPU: valida para importacion y verificacion de conectividad a pequena escala; el entrenamiento e inferencia completos son lentos en CPU.
- Entrenamiento distribuido: soportado con `torchrun` y PyTorch DistributedDataParallel (ejemplo con 8 procesos por nodo).
- Opciones de despliegue: scripts propios del repositorio (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`) sobre el paquete `onescience[earth-gpu]` o `onescience[earth-dcu]`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de prediccion meteorologica (por ejemplo, modelos basados en transformers o grafos para ERA5), ni datos de parametros o rendimiento de alternativas que permitan una tabla comparativa fiable.

## Limitaciones y advertencias

- Los pesos entrenados no estan publicados: el directorio `weight/` esta reservado y los ficheros se anuncian como proximos, por lo que no es posible la inferencia con un modelo preentrenado listo para usar.
- Es una reproduccion independiente del articulo original, no la implementacion oficial de los autores del paper.
- El adaptador de datos exige un protocolo estricto (dataset `fields`, 20 canales ordenados, pasos de 6 horas y estadisticas de normalizacion); un orden incorrecto de las variables ERA5 invalida el entrenamiento cientifico.
- Los datos sinteticos de `scripts/fake_data.py` usan nombres de canal de relleno y no deben usarse para evaluacion cientifica.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto en el sentido de los LLM; el modelo es de dominio cientifico y su validacion debe hacerse con metricas meteorologicas estandar.
- La licencia Apache 2.0 permite uso comercial, pero al no haber pesos publicados ni benchmarks, no puede avalarse su idoneidad en produccion sin entrenamiento y evaluacion propios.
- El soporte de idiomas se limita al ingles en documentacion; el modelo no procesa lenguaje natural.
- Requiere dependencias especificas del ecosistema OneScience instaladas desde su mirror privado, lo que anade una dependencia de infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/W-MAE
- Articulo W-MAE (arXiv): https://arxiv.org/abs/2304.08754
- Dataset ERA5 de OneScience: https://huggingface.co/datasets/OneScience-Group/ERA5
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno online OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
