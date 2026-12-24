# OpenSTEF/chronos-3-onnx

## Resumen

OpenSTEF/chronos-3-onnx es un repositorio de checkpoints ONNX de la familia Chronos-3, exportados por el proyecto OpenSTEF a partir de los modelos originales publicados por Amazon bajo los identificadores `amazon/chronos-3-tiny`, `amazon/chronos-3-mini`, `amazon/chronos-3-small` y `amazon/chronos-3-base`. Chronos-3 es una familia de modelos fundacionales para prediccion de series temporales: reciben una ventana de valores historicos y producen pronosticos probabilisticos sin necesidad de entrenamiento especifico por serie.

El repositorio agrupa cuatro tamanos en carpetas independientes (tiny, mini, small y base), cada una con su propia model card, sus variantes de grafo (estatico y dinamico donde existen) y las desviaciones frente a la referencia en PyTorch. El objetivo de la exportacion es su uso dentro de OpenSTEF, el framework open source de prediccion de carga y generacion para redes electricas, de modo que cada consumidor descarga unicamente el archivo del tamano que necesita.

Su relevancia actual radica en que permite ejecutar modelos fundacionales de forecasting sin dependencias de PyTorch en produccion: el formato ONNX habilita despliegue en runtimes ligeros y entornos con requisitos estrictos de latencia y portabilidad, algo critico en sistemas de gestion de redes electricas donde la inferencia se ejecuta de forma recurrente sobre miles de series.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de series temporales (Chronos-3); detalles arquitectonicos no disponibles en la informacion proporcionada |
| Parametros totales | No disponible (cuatro variantes: tiny, mini, small y base; cifras concretas no publicadas en la informacion disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible de forma explicita; se ofrecen variantes de grafo estatico y dinamico en tiny y mini |
| Idiomas soportados | No aplica (modelo de series temporales numericas); no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`chronos-3-*-static.onnx` y `chronos-3-*.onnx`) con metadatos JSON asociados |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna de Chronos-3 ni su proceso de entrenamiento: no se especifican tipo de backbone, numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo que si se documenta es la estructura de la exportacion: cada tamano se distribuye en su propia carpeta con variantes de grafo, y para tiny y mini existen dos ficheros, uno con forma estatica (`*_static.onnx`) y otro dinamico (`*.onnx`), mientras que small y base solo incluyen el grafo dinamico.

El valor tecnico anadido del repositorio reside en el pipeline de conversion, producido por la herramienta `openstef-checkpoints`, que documenta por tamano las formas de entrada/salida y la desviacion numerica respecto a la referencia en PyTorch. Las formas estaticas permiten a los runtimes de ONNX aplicar optimizaciones de grafo y asignacion de memoria mas agresivas, mientras que las dinamicas facilitan variar la longitud de la ventana de contexto historico en tiempo de ejecucion.

## Capacidades

- Prediccion de series temporales univariadas y multivariadas en modo zero-shot, sin reentrenamiento por serie.
- Generacion de pronosticos probabilisticos (cuantiles o muestras), segun la naturaleza de los modelos Chronos.
- Forecasting de series con estacionalidad y tendencia, caso habitual en demanda electrica, generacion renovable y precios.
- Inferencia via ONNX Runtime, con soporte de grafos de forma estatica para optimizacion y dinamicos para flexibilidad de longitud de entrada.
- Integracion nativa con OpenSTEF mediante la clase `HubCheckpoint`, que resuelve la descarga de un unico fichero de checkpoint y su metadata.
- Capacidades multilingues, tool calling, agentes, vision o audio: no disponibles (no aplican a este tipo de modelo).

## Casos de uso

- Prediccion de carga electrica en redes de distribucion: OpenSTEF utiliza estos checkpoints para generar pronosticos a corto plazo de demanda por subestacion o feeder, aprovechando que Chronos-3 funciona en zero-shot y evita entrenar un modelo por serie.
- Pronostico de generacion renovable: series de produccion solar y eolica pueden alimentarse directamente al modelo para obtener distribuciones predictivas que alimenten la planificacion de despacho y la gestion de reservas.
- Integracion en pipelines de OpenSTEF en produccion: la carga de un unico fichero ONNX via `HubCheckpoint` reduce el tamano de descarga y las dependencias, lo que simplifica el despliegue en entornos containerizados de operadores de red.
- Servicios de forecasting en edge o entornos sin PyTorch: al ser ONNX, el modelo puede ejecutarse con ONNX Runtime en hardware modesto o en plataformas donde instalar el stack de PyTorch no es viable.
- Deteccion de anomalias en series operativas: comparar la prediccion probabilistica con el valor observado permite marcar desviaciones significativas en sensores, contadores o telemetria de red.
- Analisis de escenarios y simulacion: generar multiples trayectorias muestreadas del pronostico para alimentar estudios de riesgo, capacidad o congestion en planificacion de red.
- Prevision de precios de mercados electricos: series horarias de precio pueden modelarse con el mismo pipeline, reutilizando la infraestructura de inferencia ONNX ya desplegada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que cada carpeta de tamano incluye su propia documentacion con variantes, formas y desviacion respecto a la referencia en PyTorch, pero no se proporcionan cifras concretas de error (MAE, MASE, wQL) ni comparativas publicadas en esta ficha.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio completo ocupa 4,3 GB, pero cada checkpoint se descarga por separado, por lo que el consumo real depende del tamano elegido (tiny, mini, small o base).
- GPU recomendadas: no disponibles en la informacion proporcionada. Al tratarse de un modelo ONNX de forecasting, es esperable que las variantes tiny y mini sean ejecutables en CPU y en GPUs de consumo, mientras que small y base requieren mas memoria; no obstante, no hay cifras confirmadas en la documentacion disponible.
- Cabe en GPU de consumo: no confirmado; depende del tamano seleccionado.
- Opciones de despliegue: ONNX Runtime (via OpenSTEF con `openstef_foundation_models`), y cualquier runtime compatible con ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTEF/chronos-3-onnx | No disponible (4 tamanos: tiny, mini, small, base) | No disponible | Exportacion ONNX de Chronos-3 para forecasting | Apache 2.0 | Hugging Face, repo de 4,3 GB |
| amazon/chronos-3-tiny | No disponible | No disponible | Modelo original en PyTorch | No disponible en esta ficha | Hugging Face (referencia upstream) |
| amazon/chronos-3-base | No disponible | No disponible | Modelo original en PyTorch | No disponible en esta ficha | Hugging Face (referencia upstream) |
| Otros modelos fundacionales de series temporales | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los modelos de los que se tiene referencia directa en la informacion proporcionada: los checkpoints originales de Amazon de los que derivan estas exportaciones. No se dispone de datos de rendimiento ni de especificaciones detalladas de terceros para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Alucinacion y sesgos: no hay informacion especifica en la documentacion disponible; al ser un modelo de forecasting numerico, el riesgo se traduce en pronosticos mal calibrados fuera de la distribucion de entrenamiento.
- Dominio: los tags y el ecosistema apuntan a un uso orientado al sector energetico (OpenSTEF), aunque no se documentan restricciones formales de dominio.
- Cobertura de idiomas: no aplica; el modelo opera sobre series numericas.
- Licencia: Apache 2.0, permisiva para uso comercial, con atribucion a los autores originales de los pesos (Amazon). La herramienta de exportacion `openstef-checkpoints` esta bajo MPL-2.0, licencia que no se extiende a los pesos.
- Trazabilidad: las exportaciones ONNX pueden presentar pequenas desviaciones numericas respecto a la referencia en PyTorch; la model card indica que cada carpeta documenta dichas desviaciones, por lo que conviene revisarlas antes de sustituir el modelo original en produccion.
- Descarga selectiva: es necesario elegir explicitamente el tamano y el archivo (estatico o dinamico) adecuados; descargar el repositorio completo implica 4,3 GB.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, con creacion el 15 de diciembre de 2026 y ultima actualizacion el 18 de diciembre de 2026; se trata de una publicacion muy reciente sin validacion comunitaria acumulada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpenSTEF/chronos-3-onnx
- Carpeta chronos-3-tiny: https://huggingface.co/OpenSTEF/chronos-3-onnx/tree/main/chronos-3-tiny
- Carpeta chronos-3-mini: https://huggingface.co/OpenSTEF/chronos-3-onnx/tree/main/chronos-3-mini
- Carpeta chronos-3-small: https://huggingface.co/OpenSTEF/chronos-3-onnx/tree/main/chronos-3-small
- Carpeta chronos-3-base: https://huggingface.co/OpenSTEF/chronos-3-onnx/tree/main/chronos-3-base
- Modelo original tiny: https://huggingface.co/amazon/chronos-3-tiny
- Modelo original mini: https://huggingface.co/amazon/chronos-3-mini
- Modelo original small: https://huggingface.co/amazon/chronos-3-small
- Modelo original base: https://huggingface.co/amazon/chronos-3-base
- Proyecto OpenSTEF: https://github.com/OpenSTEF/openstef
- Herramienta de exportacion: https://github.com/OpenSTEF/openstef-checkpoints
