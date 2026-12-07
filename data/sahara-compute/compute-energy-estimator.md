# sahara-compute/compute-energy-estimator

## Resumen

Compute energy estimator es un modelo de regresion tabular publicado por sahara-compute que estima el consumo electrico simulado de un trabajo de computacion, incluyendo la sobrecarga de las instalaciones (el factor PUE). No es una red neuronal ni un transformer: se trata de un arbol de decision supervisado ajustado sobre 640 ejemplos generados de forma sintetica con semilla fija 1729, y cuyos parametros se serializan como JSON portable en lugar de un checkpoint de pesos.

El modelo resuelve un problema muy acotado: dado un conjunto de cinco variables de entrada (numero de GPU, vatios por GPU, vatios del host, horas de ejecucion y PUE), devuelve una estimacion numerica del consumo energetico. Su relevancia practica es limitada y de caracter prototipo: sirve como pieza de demostracion dentro del ecosistema sahara-compute, no como herramienta de medida real. La model card es explicita al senalar que los datos son deterministicos y sinteticos, muestreados aleatoriamente a partir de rangos de entrada y reglas de dominio simplificadas, no mediciones reales.

La inferencia requiere unicamente Python 3, sin red ni dependencias de terceros, y no es compatible con los pipelines automaticos de Transformers. El modelo esta etiquetado para ingles y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arbol de decision supervisado (regresion tabular) |
| Parametros totales | no disponible (parametros serializados como JSON portable) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 5 campos) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON portable (parametros del arbol serializados) |

## Arquitectura y entrenamiento

El modelo es un arbol de decision de regresion entrenado de forma supervisada sobre 640 ejemplos generados sinteticamente con semilla fija 1729. La entrada consiste en cinco variables: `gpu_count`, `gpu_draw_w`, `host_draw_w`, `hours` y `pue`. El dataset de entrenamiento se publica como `sahara-compute/compute-energy-estimator-data`. Los ejemplos se generan mediante muestreo aleatorio determinista de rangos de entrada combinado con reglas de dominio simplificadas, no a partir de mediciones reales de consumo.

No hay informacion sobre el numero de tokens de entrenamiento (no aplica), composicion del dataset mas alla de lo indicado, ni procesos de RLHF o DPO. La innovacion tecnica destacable es la portabilidad: los parametros ajustados se serializan como JSON y la inferencia se ejecuta con Python 3 puro, sin dependencias de terceros ni acceso a red. El modelo no es compatible con los pipelines automaticos de Transformers.

## Capacidades

- Regresion tabular: estima un valor numerico continuo de consumo energetico a partir de cinco campos de entrada.
- Inferencia local sin dependencias: solo requiere Python 3, sin red ni librerias de terceros.
- Determinismo: el entrenamiento usa semilla fija y los ejemplos son deterministicos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues mas alla del etiquetado en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prototipado de pipelines de estimacion energetica: sirve como componente de referencia para validar la integracion de un estimador tabular en un flujo de calculo antes de sustituirlo por un modelo entrenado con datos reales.
- Docencia y demostracion de regresion tabular: el modelo ilustra el ciclo completo de generacion de datos sinteticos, ajuste de un arbol de decision y serializacion portable de parametros.
- Pruebas unitarias de infraestructura: al ser determinista y sin dependencias, puede usarse como stub en tests que necesiten una salida numerica estable de consumo energetico.
- Estimacion rapida en entornos air-gapped: la inferencia con Python 3 puro permite ejecutarlo en sistemas sin red ni gestores de paquetes.
- Calculo de sobrecarga de instalaciones en simulaciones: incorpora el factor PUE como entrada, util para explorar escenarios de eficiencia de centro de datos en maquetas.
- Generacion de datos de ejemplo para validar dashboards de sostenibilidad: produce valores de consumo coherentes con reglas de dominio simplificadas para poblar prototipos de visualizacion.

## Benchmarks y rendimiento

Evaluacion sobre ejemplos de test reservados del mismo dominio ilustrativo, excluidos del entrenamiento:

| Metrica | Valor |
|---|---|
| MAE | 2.51859655 |
| RMSE | 3.83745957 |
| Ejemplos de test | 160 |
| Prediccion de ejemplo | 0.7577313333333334 |

No se han publicado comparaciones con otros modelos en la informacion disponible. La propia model card advierte que estas metricas no son evidencia de generalizacion en el mundo real.

## Requisitos de hardware

- VRAM: no aplica; el modelo no usa GPU para inferencia.
- GPU recomendadas: ninguna; la inferencia es CPU pura con Python 3.
- Cabe en cualquier equipo consumer: el requisito es unicamente un interprete de Python 3.
- Opciones de despliegue: ejecucion directa mediante el modulo `inference` incluido en el repositorio; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; al ser un arbol de decision serializado en JSON, la latencia esperada es de microsegundos a milisegundos por prediccion, aunque no se han publicado cifras.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (estimadores tabulares de consumo energetico publicados en Hugging Face).

## Limitaciones y advertencias

- Los datos de entrenamiento son sinteticos y deterministicos, generados por muestreo aleatorio y reglas de dominio simplificadas, no mediciones reales.
- Las metricas de evaluacion no constituyen evidencia de generalizacion en el mundo real.
- Entradas fuera de los rangos o tematicas documentadas pueden producir predicciones poco fiables.
- No debe usarse para decisiones consecuentes sin validacion independiente.
- El modelo esta etiquetado solo para ingles y su dominio es muy estrecho (cinco variables de entrada).
- No es compatible con los pipelines automaticos de Transformers ni con los formatos de pesos habituales (safetensors, GGUF).
- La licencia Apache-2.0 permite uso comercial, pero la falta de validacion real desaconseja su uso en produccion sin sustitucion por un modelo entrenado con datos medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahara-compute/compute-energy-estimator
- Dataset de entrenamiento: https://huggingface.co/datasets/sahara-compute/compute-energy-estimator-data
