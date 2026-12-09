# OneScience-Group/PINN-TC

## Resumen

PINN-TC es una red neuronal informada por la fisica (Physics-Informed Neural Network, PINN) disenada para reconstruir campos tridimensionales de viento y presion de ciclones tropicales a partir de observaciones dispersas, como datos de vuelo, dropsondas o simulaciones. El modelo combina el ajuste a los datos observados con residuos de ecuaciones fisicas (momento horizontal en plano beta y continuidad en coordenadas de presion) para inferir las regiones no observadas del vortice. El metodo fue propuesto por equipos de la Universidad de Princeton, Caltech, Stanford y el GFDL de la NOAA, y se publico en *Communications Earth & Environment* (2023).

El repositorio de Hugging Face es una reproduccion de ingenieria independiente mantenida por OneScience-Group, no los pesos oficiales del articulo. Incluye scripts de entrenamiento, inferencia y evaluacion, y utiliza un conjunto de datos sinteticos pequenos para validar el flujo de trabajo. No se publican pesos oficiales ni resultados formales del paper en este repositorio. La relevancia actual radica en su aplicacion a la inicializacion de vortices y a la investigacion en asimilacion de datos meteorologicos.

La arquitectura es una PINN implementada en PyTorch, con entradas en coordenadas `[y,x,t,p]` y salidas de viento y geopotencial, mientras que la velocidad vertical se obtiene mediante las restricciones fisicas. El dominio cubre ±400 km en horizontal y 150-900 hPa en vertical, con tiempos de observacion en -3/0/+3 h.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Physics-Informed Neural Network (PINN) en PyTorch |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo fisico, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion y codigo) |
| Licencia | cc-by-4.0 |
| Formato de pesos | checkpoint PyTorch (`.pt`) generado localmente; no se incluyen pesos oficiales |

## Arquitectura y entrenamiento

PINN-TC es una red neuronal totalmente conectada que aproxima campos continuos de viento y geopotencial en funcion de coordenadas espacio-temporales y de presion. La funcion de perdida combina el error sobre las observaciones dispersas con los residuos de las ecuaciones de momento horizontal en plano beta y de continuidad en coordenadas de presion, lo que impone consistencia fisica en las regiones sin datos. El entrenamiento se realiza en dos fases con optimizadores Adam y L-BFGS, y el checkpoint resultante almacena el estado del modelo, la configuracion, el historial de entrenamiento y el estado de los optimizadores.

Los datos de entrenamiento del articulo original provienen de simulaciones T-SHiELD del huracan Ida y de observaciones de vuelo, dropsondas y radar Doppler de cola de NOAA/AOML. El repositorio, sin embargo, emplea un conjunto sintetico reducido para validar el flujo de trabajo, por lo que no reproduce la escala ni el rendimiento del paper. El dominio abarca ±400 km en horizontal, 150-900 hPa en vertical y ventanas temporales de -3/0/+3 h. Se soporta entrenamiento distribuido con `torchrun` en multiples GPU o DCU.

## Capacidades

- Reconstruccion de campos tridimensionales de viento y geopotencial a partir de observaciones dispersas.
- Inferencia de velocidad vertical y presion mediante restricciones fisicas.
- Imposicion de consistencia fisica en regiones no observadas mediante ecuaciones de momento y continuidad.
- Entrenamiento e inferencia en GPU, DCU o CPU (con configuracion reducida).
- Entrenamiento distribuido con paralelismo de datos mediante `torchrun`.
- Evaluacion con metricas cientificas: RMSE de velocidad del viento, correlacion de Pearson, residuos de EDP y RMSE radial.
- Visualizacion de comparativas de cuatro paneles (observaciones dispersas, objetivo, prediccion y error).
- Ejecucion en entornos ModelScope y OneCode.

## Casos de uso

- Inicializacion de vortices en modelos numericos de prediccion: el modelo reconstruye el estado tridimensional del ciclon a partir de observaciones de vuelo y dropsondas, proporcionando condiciones iniciales fisicamente consistentes para simulaciones de pronostico.
- Asimilacion de datos meteorologicos: permite integrar observaciones dispersas en un marco fisicamente restringido, reduciendo la necesidad de interpolaciones arbitrarias en zonas sin cobertura.
- Investigacion de ciclones tropicales: facilita el analisis de la estructura del vortice y de los campos de viento y presion en regiones donde los sensores no llegan.
- Validacion de esquemas de observacion: permite evaluar como afecta la densidad y distribucion de observaciones a la calidad de la reconstruccion, util para disenar campanas de medicion.
- Reproduccion y extension de resultados cientificos: el repositorio ofrece un pipeline completo de entrenamiento, inferencia y evaluacion para que investigadores adapten el metodo a otros eventos o dominios.
- Docencia y formacion en AI4S: el flujo de trabajo con datos sinteticos permite validar el entorno y comprender el metodo PINN sin necesidad de acceso a datos operativos de la NOAA.
- Desarrollo de modelos PINN en ciencias de la Tierra: sirve como plantilla para aplicar restricciones fisicas a otros problemas de reconstruccion de campos geofisicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio indica explicitamente que los resultados con datos sinteticos validan unicamente el flujo de ingenieria y no representan el rendimiento formal del articulo.

## Requisitos de hardware

- GPU o DCU recomendada; CPU valida el flujo de trabajo con la configuracion de muestra pequena por defecto.
- Usuarios de DCU deben instalar DTK 25.04.2 o superior (o la version recomendada por OneScience para su cluster).
- Entorno GPU: Python 3.11 con `libstdcxx-ng=12`, `libgcc-ng=12`, `gcc_linux-64=12` y `gxx_linux-64=12`.
- Entorno DCU: Python 3.11 con el paquete `onescience[earth-dcu]`; entorno GPU con `onescience[earth-gpu]`.
- Entrenamiento distribuido con `torchrun --nproc_per_node=8` para multiples GPU o DCU.
- VRAM estimada: no disponible (depende del tamano de la red y del lote, no especificado).
- Opciones de despliegue: scripts de Python (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`) y entornos ModelScope/OneCode.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (PINN para reconstruccion de campos de ciclones tropicales) en la informacion disponible.

## Limitaciones y advertencias

- El repositorio no incluye los pesos oficiales del articulo ni un checkpoint confirmado; el entrenamiento genera un checkpoint local de ingenieria sin garantia de equivalencia con los resultados del paper.
- Los datos incluidos son sinteticos y de muestra reducida; no representan la distribucion, escala ni rendimiento de T-SHiELD o NOAA.
- Las metricas de evaluacion se agregan sobre los tres tiempos de observacion y no se guardan metricas por clase ni por tiempo.
- El modelo esta orientado a investigacion en reconstruccion de ciclones tropicales; no debe usarse como sistema operativo de pronostico sin validacion adicional.
- La documentacion y el codigo estan en ingles; no se declaran capacidades multilingues.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero el repositorio no ofrece garantias de rendimiento ni soporte.
- Riesgo de sobreajuste a la fisica impuesta: si las ecuaciones o el dominio no se ajustan al evento, la reconstruccion puede ser fisicamente inconsistente.
- No se dispone de informacion sobre sesgos, alucinacion o limitaciones de contexto en el sentido de modelos de lenguaje, al no ser un modelo generativo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/PINN-TC
- Paper: https://doi.org/10.1038/s43247-023-01144-2
- OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
