# OneScience-Group/Pangu_Weather

## Resumen

Pangu-Weather es un modelo global de prediccion meteorologica de medio plazo desarrollado originalmente por Huawei Cloud y reproducido en este repositorio por la comunidad OneScience-Group. Resuelve el problema de la prediccion numerica del tiempo a escala planetaria sustituyendo parte del coste computacional de los modelos fisicos tradicionales (como el IFS del ECMWF) por inferencia de una red neuronal entrenada sobre reanalisis ERA5. Predice tanto variables de superficie como variables de niveles de presion en altura.

El modelo se basa en una arquitectura 3D Earth-Specific Transformer, disenada especificamente para la geometria esferica de la Tierra y para capturar dependencias tridimensionales (latitud, longitud y nivel de presion). Se entrena sobre ERA5, el reanalisis del ECMWF, y esta orientado a pronostico de corto a medio plazo con pasos temporales tipicos de 6 horas.

Este repositorio no es el lanzamiento oficial de Huawei, sino una reproduccion del paper original con pesos entrenados sobre ERA5 de 1979 a 2025. Segun la model card, a un plazo de pronostico de 6 horas estos pesos superan a los pesos ONNX oficiales de codigo abierto. La relevancia actual reside en que permite reentrenar, validar y desplegar un modelo meteorologico de referencia dentro del ecosistema OneScience, con soporte para GPU y DCU y ejecucion multi-GPU mediante torchrun.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 3D Earth-Specific Transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana temporal basada en pasos de pronostico de 6 h) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en formato PyTorch; existen pesos ONNX oficiales de referencia) |
| Idiomas soportados | en, zh (documentacion y model card) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (.pth); pesos ONNX oficiales mencionados como referencia comparativa |

## Arquitectura y entrenamiento

La arquitectura es un transformer 3D especifico para la Tierra: en lugar de tratar la entrada como una secuencia o una imagen 2D, modela el estado atmosferico como un volumen tridimensional indexado por latitud, longitud y nivel de presion. Esto permite capturar interacciones verticales entre niveles atmosfericos, algo que los enfoques 2D previos no resolvian bien. El modelo predice variables de superficie y variables de niveles superiores de presion, y se ejecuta de forma iterativa con pasos de 6 horas para producir pronosticos de corto a medio plazo.

El entrenamiento se realiza sobre ERA5 en formato HDF5. Este repositorio incluye pesos entrenados con ERA5 del periodo 1979-2025 y proporciona scripts de entrenamiento (mono-GPU y multi-GPU con torchrun), inferencia y evaluacion/visualizacion. La model card indica que a 6 horas de plazo estos pesos superan a los pesos ONNX oficiales, aunque no se aportan cifras detalladas de esa comparacion. No se especifica en la informacion disponible el numero exacto de tokens, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables en el sentido habitual a un modelo meteorologico).

## Capacidades

- Prediccion de variables de superficie (por ejemplo, temperatura a 2 m, presion a nivel del mar, viento a 10 m, segun el diseno del modelo original).
- Prediccion de variables de niveles de presion en altura (temperatura, viento, geopotencial en multiples niveles).
- Pronostico global de corto a medio plazo con pasos iterativos de 6 horas.
- Entrenamiento y reentrenamiento sobre ERA5 en formato HDF5.
- Ejecucion multi-GPU mediante torchrun y soporte para aceleradores DCU con DTK.
- Validacion rapida local con datos sinteticos para comprobar carga de datos, entrenamiento, inferencia y visualizacion.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje; no es un modelo generativo de texto.

## Casos de uso

- Investigacion en prediccion meteorologica: reentrenar el modelo con subconjuntos de ERA5 para estudiar el efecto de distintos periodos o variables en la calidad del pronostico, usando los scripts de entrenamiento incluidos.
- Validacion de pipelines de datos ERA5: emplear datos sinteticos y los scripts de inferencia para verificar que la carga de HDF5, el preprocesado y la visualizacion funcionan antes de lanzar entrenamientos largos.
- Despliegue de referencia para comparativas: usar los pesos entrenados 1979-2025 como linea base frente a los pesos ONNX oficiales en experimentos de evaluacion a plazos cortos como 6 horas.
- Formacion y docencia en AI4S: el entorno OneCode y los scripts permiten demostrar de extremo a extremo como se entrena e infiere un modelo meteorologico neuronal sin infraestructura propia compleja.
- Entrenamiento distribuido a escala: lanzar entrenamientos multi-GPU con torchrun sobre clusters con GPU o DCU para reproducir o ampliar el entrenamiento del paper.
- Integracion en flujos de evaluacion meteorologica: generar pronosticos en `result/output/` y analizarlos con el script de evaluacion para comparar con reanalisis u otras fuentes.
- Experimentacion con arquitecturas 3D en ciencias de la Tierra: reutilizar el codigo como base para adaptar el transformer 3D a otras variables geoespaciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la informacion disponible. La model card unicamente afirma que los pesos incluidos (entrenados con ERA5 1979-2025) superan a los pesos ONNX oficiales de codigo abierto a un plazo de pronostico de 6 horas, sin aportar cifras concretas de error (RMSE, ACC u otras metricas).

## Requisitos de hardware

- Se recomienda GPU o DCU para entrenamiento e inferencia; la CPU solo es adecuada para importacion y verificacion de conectividad a pequena escala.
- VRAM estimada: no disponible en la informacion proporcionada.
- GPU recomendadas: no se especifican modelos concretos; la model card solo indica GPU o DCU genericas.
- Para DCU se requiere DTK 25.04.2 o superior (o la version recomendada por OneScience para el cluster).
- Despliegue: scripts propios de OneScience (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`), con paquetes `onescience[earth-gpu]` o `onescience[earth-dcu]`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pangu-Weather (este repositorio) | 3D Earth-Specific Transformer | Pronostico global de corto a medio plazo, pasos de 6 h | apache-2.0 | Pesos PyTorch entrenados 1979-2025 en Hugging Face |
| Pangu-Weather oficial (Huawei Cloud) | 3D Earth-Specific Transformer | Pronostico global de corto a medio plazo | no disponible en la informacion | Pesos ONNX oficiales de codigo abierto |
| Otros modelos meteorologicos neuronales (GraphCast, FourCastNet, etc.) | no disponible en la informacion | no disponible | no disponible | no disponible |

La comparacion con alternativas como GraphCast o FourCastNet no puede detallarse con datos de esta fuente; se indica como no disponible.

## Limitaciones y advertencias

- Es una reproduccion no oficial del paper original; la calidad y fidelidad respecto al modelo de Huawei Cloud no estan garantizadas mas alla de lo indicado en la model card.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y las etiquetas habituales de modelos conversacionales no aplican.
- El repositorio de datos ERA5 contiene solo una porcion del dataset completo por limites de tamano; el reentrenamiento completo requiere descargar datos adicionales.
- La afirmacion de superioridad frente a los pesos ONNX a 6 horas no viene acompanada de metricas verificables en la informacion disponible.
- No se detallan sesgos, tasas de alucinacion (concepto no aplicable) ni limitaciones de dominio mas alla de las propias de un modelo entrenado exclusivamente con ERA5.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar los terminos de los datos ERA5 y de los pesos originales de Huawei antes de un despliegue en produccion.
- El rendimiento en CPU es bajo; no es apto para inferencia en produccion sin acelerador.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/OneScience-Group/Pangu_Weather
- Paper original (Nature): https://www.nature.com/articles/s41586-023-06185-3
- Dataset ERA5 de OneScience: https://huggingface.co/datasets/OneScience-Group/ERA5
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
