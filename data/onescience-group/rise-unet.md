# OneScience-Group/RISE-UNet

## Resumen

RISE-UNet es un modelo de aprendizaje profundo disenado para la prediccion subestacional de humedad del suelo en la zona radicular y para la previsión de sequías repentinas (flash droughts). Lo proponen investigadores de la Universidad de Auburn y combina pronosticos dinamicos de modelos climaticos con una red neuronal convolucional de tipo UNet++ enriquecida con bloques residuales, inception y squeeze-and-excitation. El modelo predice recursivamente anomalias semanales de humedad del suelo para las semanas 1 a 5 y estima probabilidades de sequía mediante un ensemble de 11 miembros.

El repositorio de Hugging Face es una reproduccion de ingenieria independiente de las especificaciones publicas del modelo, publicada por OneScience-Group. No se ha confirmado la existencia de un checkpoint preentrenado oficial con licencia independiente: el codigo del articulo original esta en OSF, pero los pesos entrenados no se distribuyen en este repositorio. El entrenamiento y la inferencia se validan con datos sinteticos que preservan la rejilla de 48x96 a 0,5 grados, los 11 miembros del ensemble y el protocolo recursivo de cinco semanas.

El modelo trabaja sobre rejillas regionales de Estados Unidos continental, China y Australia, usando datos de humedad del suelo GLEAM (0-100 cm), reanalisis ERA5 y reforecasts de GEFSv12 y ECMWF S2S. Su relevancia radica en cubrir el hueco de prediccion entre los pronosticos meteorologicos a corto plazo y las predicciones estacionales, un rango (subestacional, 2-6 semanas) historicamente con baja habilidad predictiva para variables hidrologicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo UNet++ con bloques residuales, inception y squeeze-and-excitation, prediccion recursiva |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo espacial, no secuencial de texto); rejilla regional de 48x96 a 0,5 grados |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion); el modelo no procesa lenguaje natural |
| Licencia | Apache 2.0 (codigo del repositorio); articulo original bajo CC BY-NC-ND 4.0 |
| Formato de pesos | checkpoint PyTorch (`rise_unet.pt`); no se distribuyen pesos preentrenados oficiales |

## Arquitectura y entrenamiento

RISE-UNet es una red convolucional espacial, no un transformer. Combina operaciones de UNet++ (conexiones densas entre niveles del encoder y decoder) con bloques residuales para facilitar el entrenamiento profundo, modulos inception para capturar patrones multi-escala y squeeze-and-excitation para recalibrar canales de caracteristicas. La prediccion es recursiva: la salida de la semana t se realimenta como entrada para predecir la semana t+1, generando cinco anomalias semanales consecutivas. La incertidumbre se modela con un ensemble de 11 miembros de pronosticos dinamicos combinado con dropout estocastico en inferencia, lo que produce una distribucion probabilistica de la humedad del suelo.

El entrenamiento usa humedad del suelo en la zona radicular de GLEAM (0-100 cm), reanalisis ERA5 y reforecasts de GEFSv12 y ECMWF S2S. La funcion de perdida incluye supervision profunda en multiples niveles de la red y una restriccion sobre la dispersion del ensemble, optimizada con la metrica CRPSexp (Continuous Ranked Probability Score exponencial). Se desconoce el numero exacto de tokens o muestras de entrenamiento, la composicion detallada del dataset y si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). El repositorio incluye datos sinteticos que reducen el numero de inicializaciones, el ancho de la red y las epocas para verificar el flujo de trabajo, sin reproducir el rendimiento del articulo.

## Capacidades

- Prediccion de anomalias de humedad del suelo en la zona radicular para las semanas 1 a 5 sobre rejillas regionales de Estados Unidos continental, China y Australia.
- Deteccion y prevision de sequías repentinas mediante umbral del percentil 20 de humedad del suelo.
- Prediccion probabilistica por ensemble con 11 miembros y dropout estocastico en inferencia.
- Modelado hibrido que fusiona reanalisis (ERA5, GLEAM) con reforecasts dinamicos (GEFSv12, ECMWF S2S).
- Entrenamiento multi-GPU mediante `torchrun` con paralelismo de datos (DDP).
- Evaluacion con metricas probabilisticas: ACC semanal, CRPS y GSS de sequía.
- Ejecucion en entornos GPU y DCU (aceleradores domesticos) a traves del framework OneScience.
- Generacion de visualizaciones de error espacial (figura de la semana 3).

## Casos de uso

- Prevision subestacional de humedad del suelo: el modelo predice anomalias semanales para las semanas 1-5 sobre la rejilla de 48x96, permitiendo a servicios meteorologicos anticipar deficits hidricos con hasta cinco semanas de antelacion.
- Alerta temprana de sequías repentinas: identificando eventos por debajo del percentil 20, los gestores de recursos hidricos pueden activar protocolos de restriccion o reserva antes de que la sequía sea visible en indicadores superficiales.
- Planificacion agricola: los agricultores de las regiones cubiertas pueden ajustar calendarios de riego y siembra segun la probabilidad de deficit de humedad en la zona radicular, que es la variable directamente relevante para los cultivos.
- Gestion de embalses y recursos hidricos: las predicciones probabilisticas del ensemble de 11 miembros permiten cuantificar la incertidumbre y dimensionar reservas con niveles de confianza explicitos.
- Investigacion climatica: el modelo sirve como referencia hibrida para estudiar la habilidad predictiva subestacional y comparar el valor anadido del deep learning frente a los pronosticos dinamicos puros.
- Validacion de pipelines cientificos: el repositorio permite ejecutar el flujo completo (datos sinteticos, entrenamiento, inferencia, evaluacion) en ModelScope o OneCode para verificar infraestructura antes de desplegar con datos reales.
- Entrenamiento distribuido en clusters: mediante `torchrun` con DDP se puede escalar el entrenamiento a multiples GPU o DCU para reproducir el modelo a escala completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio indica explicitamente que los resultados con datos sinteticos solo verifican el flujo de trabajo y no representan el rendimiento del articulo. Las metricas que el pipeline calcula (ACC semanal, CRPS, GSS de sequía) no incluyen valores de referencia en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es una CNN de tamano moderado sobre una rejilla de 48x96, por lo que se espera un consumo bajo, pero no se proporcionan cifras.
- GPU recomendadas: no se especifican modelos concretos; la model card recomienda GPU o DCU.
- CPU: puede ejecutar la configuracion de conectividad con muestra pequena por defecto.
- DCU: requiere DTK 25.04.2 o version compatible recomendada por OneScience.
- Cabe en GPU de consumo: probablemente si, dado el tamano de la rejilla y la naturaleza convolucional, aunque no se confirma con cifras.
- Opciones de despliegue: scripts de Python con PyTorch (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`), entrenamiento multi-GPU con `torchrun` y DDP; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (prediccion subestacional de humedad del suelo con deep learning) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No se distribuyen pesos preentrenados oficiales: el repositorio es una reproduccion de ingenieria y el checkpoint del articulo no esta confirmado con licencia independiente.
- Los resultados con datos sinteticos no representan el rendimiento real del modelo; no deben citarse como validacion cientifica.
- Cobertura geografica limitada a Estados Unidos continental, China y Australia; no se garantiza su validez en otras regiones.
- El modelo depende de datos de entrada especificos (GLEAM, ERA5, GEFSv12, ECMWF S2S) sujetos a sus propias licencias y terminos de uso.
- El articulo original esta bajo CC BY-NC-ND 4.0, lo que restringe usos comerciales de la publicacion, aunque el codigo del repositorio es Apache 2.0.
- La prediccion recursiva a cinco semanas puede acumular error a medida que avanza el horizonte.
- No procesa lenguaje natural ni ofrece tool calling, agentes o capacidades multimodales; es un modelo cientifico de regresion espacial.
- Riesgo de sesgo derivado de los datos de entrenamiento (reanalisis y reforecasts) y de la representatividad de las regiones cubiertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/RISE-UNet
- Articulo: https://doi.org/10.1038/s41467-025-62761-3
- Codigo del articulo original: https://osf.io/6y4kh/
- OneScience en GitHub: https://github.com/onescience-ai/OneScience
- OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- OneSkills en GitHub: https://github.com/onescience-ai/oneskills
- OneSkills en Gitee: https://gitee.com/onescience-ai/oneskills
