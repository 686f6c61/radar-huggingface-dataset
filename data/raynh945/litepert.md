# Raynh945/LitePert

## Resumen

LitePert es un modelo ligero para la prediccion de respuestas a perturbaciones en celulas individuales (single-cell perturbation response prediction). Lo desarrolla Raynh945 y se publica bajo el identificador Raynh945/LitePert en Hugging Face. El modelo resuelve un problema concreto de biologia computacional: dado un perfil de expresion genica de control, predecir como cambia ese perfil cuando se aplica una perturbacion (por ejemplo, un knockout genico o un compuesto). La innovacion principal es que sustituye los modelos de deep learning pesados habituales en este dominio por una red neuronal de dos capas, mucho mas ligera computacionalmente.

La variante LitePert-MV combina las estimaciones de la red neuronal con regresiones sobre medidas complementarias de similitud entre dianas, lo que segun la model card reduce el error cuadratico medio (MSE) un 22,72 % en las nueve ejecuciones estandar respecto a LitePert base, y un 17,06 % cuando se retienen dianas agrupadas por proceso biologico. El modelo se evalua sobre las lineas celulares Adamson, Norman y Replogle RPE1, y cuenta con una extension especifica para K562.

El repositorio ocupa 0,3 GB e incluye pesos neuronales, datos preparados, caracteristicas funcionales, regresiones ajustadas y una extension K562. No es un modelo de lenguaje ni usa la infraestructura de Transformers: se distribuye como tensores en NumPy y SafeTensors con codigo de carga propio, y no dispone de pipeline ni endpoint de inferencia alojado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de dos capas (MLP) para regresion; LitePert-MV anade regresiones sobre similitud de dianas |
| Parametros totales | no disponible (18 cabezas de 48 tensores entrenados cada una; recuento total no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de regresion sobre perfiles de expresion, no secuencial) |
| Tipos de cuantizacion | no disponible (tensores en NumPy y SafeTensors; no se documentan cuantizaciones) |
| Idiomas soportados | en (documentacion y metadatos) |
| Licencia | litepert-and-upstream-terms (software y parametros originales bajo MIT; entradas de terceros con terminos propios en SOURCES.md) |
| Formato de pesos | NumPy y SafeTensors dentro de archivos zip (litepert-core.zip, litepert-mv.zip, litepert-k562.zip) |

## Arquitectura y entrenamiento

LitePert es una red neuronal de dos capas que toma un perfil de expresion de control y predice el cambio esperado tras una perturbacion. El paquete principal contiene 18 cabezas ("heads"), cada una con 48 tensores entrenados, junto con el codigo del modelo y el cargador. La variante LitePert-MV anade 54 regresiones ajustadas y seis modelos de combinacion para el conjunto Norman, que combinan las predicciones neuronales con regresiones sobre tres matrices de similitud calculadas a partir de caracteristicas funcionales (1.667 dianas, vectores funcionales normalizados, caracteristicas de descripcion y relaciones GO).

El entrenamiento cubre las lineas celulares Adamson, Norman y Replogle RPE1 bajo dos protocolos de particion y tres semillas. La coleccion exportada no incluye las matrices celulares de origen, los codigos de barras celulares, checkpoints externos ni los estados del optimizador originales. La model card indica que los 18 cabezas exportadas se compararon con el checkpoint original sobre un ejemplo retenido usando una entrada de control media, y que los 36 arrays densos se reprodujeron por SHA-256. Se advierte explicitamente de que promediar predicciones no lineales no es equivalente a predecir sobre una unica entrada media. No se documentan detalles sobre numero de tokens, composicion del dataset ni uso de RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Prediccion de respuestas a perturbaciones en celulas individuales a partir de un perfil de expresion de control.
- Modelado de cambios de expresion genica para lineas celulares Adamson, Norman y Replogle RPE1.
- Extension especifica para la linea K562 con 10 cabezas entrenadas y cinco grupos retenidos.
- Combinacion de estimaciones neuronales con regresiones sobre similitud funcional (LitePert-MV), incluyendo modelos de combinacion para el conjunto Norman.
- Uso de caracteristicas funcionales: 1.667 dianas, relaciones GO y tres matrices de similitud.
- Ejecucion en CPU mediante ejemplos incluidos, sin necesidad de descargas externas de modelos.
- Verificacion de integridad mediante checksums SHA-256 y programa de reconstruccion de matrices.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; no es un modelo generativo de texto.

## Casos de uso

- Priorizacion de experimentos de perturbacion: dado un perfil de control, predecir que genes cambian de expresion ante un knockout candidato, de modo que el laboratorio pueda seleccionar que perturbaciones validar experimentalmente y reducir coste.
- Analisis de datos de cribado (screening) de celulas individuales: usar las predicciones como referencia para detectar perturbaciones con respuesta atipica frente al comportamiento esperado por el modelo.
- Evaluacion comparativa de metodos: servir como linea base ligera frente a modelos mas pesados (como GEARS o scGPT) en tareas de prediccion de respuesta a perturbaciones, gracias a su bajo coste computacional.
- Extension a nuevas lineas celulares: la estructura de cabezas y la extension K562 sirven de plantilla para entrenar cabezas adicionales sobre nuevos conjuntos de datos.
- Investigacion en biologia de sistemas: estudiar relaciones funcionales entre dianas mediante las matrices de similitud y las relaciones GO incluidas.
- Docencia y prototipado: los ejemplos en CPU y la ausencia de dependencias de GPU permiten reproducir el flujo completo en portatiles o entornos sin acelerador.
- Validacion de pipelines bioinformaticos: el programa de reconstruccion y los checksums permiten verificar la integridad de matrices y predicciones en entornos de produccion.

## Benchmarks y rendimiento

La model card reporta resultados relativos entre variantes, no valores absolutos de benchmarks estandar:

| Metrica | LitePert base | LitePert-MV | Reduccion |
|---|---|---|---|
| MSE medio en las 9 ejecuciones estandar | referencia | menor | 22,72 % |
| MSE reteniendo dianas agrupadas por proceso biologico | referencia | menor | 17,06 % |

No se publican valores absolutos de MMLU, HumanEval, GSM8K ni benchmarks equivalentes, ya que no es un modelo de lenguaje. Las tablas de resultados completas estan en el repositorio de GitHub del proyecto (carpeta results). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el modelo es una red de dos capas y los ejemplos se ejecutan en CPU, por lo que la huella es minima (el repositorio completo ocupa 0,3 GB).
- GPU recomendadas: no se requieren; los demos funcionan en CPU. Para el conjunto completo de 18 cabezas con el checkpoint scGPT-human seria necesario descargar dicho checkpoint externo, cuyo requisito no se detalla.
- Cabe en cualquier GPU de consumo e incluso en CPU; no se documentan requisitos de VRAM especificos.
- Opciones de despliegue: scripts Python incluidos (load_litepert.py, load_k562.py, verify.py) con PyTorch >=2.6 y <3, NumPy, h5py y safetensors. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LitePert | MLP de dos capas para respuesta a perturbaciones | no disponible | no aplica | litepert-and-upstream-terms | Hugging Face, repo 0,3 GB |
| GEARS | Modelo de grafos para prediccion de perturbaciones | no disponible en la informacion | no aplica | no disponible | Matrices referenciadas en SOURCES.md |
| scGPT-human | Transformer para celulas individuales | no disponible en la informacion | no disponible | no disponible | Checkpoint externo en Hugging Face (wanglab) |

La comparacion cuantitativa con GEARS o scGPT no se detalla en la informacion disponible; la model card solo menciona que las matrices GEARS deben obtenerse por separado para la evaluacion completa por celula. No se dispone de datos de rendimiento comparativo directo.

## Limitaciones y advertencias

- Los resultados se evaluaron en lineas celulares y protocolos experimentales concretos; no establecen rendimiento en nuevas poblaciones ni protocolos.
- Riesgo de generalizacion limitada: la model card advierte que el rendimiento en nuevos contextos no esta garantizado.
- Promediar predicciones no lineales no equivale a predecir sobre una entrada media; usar la entrada agregada puede introducir sesgo.
- La coleccion excluye matrices celulares de origen, codigos de barras, checkpoints externos, registros de entrenamiento privados y estados del optimizador, lo que limita la reproducibilidad completa del entrenamiento.
- Los resultados retenidos deben mantenerse fuera del ajuste del modelo; la model card lo advierte explicitamente.
- Licencia mixta: el software y los parametros originales son MIT, pero las entradas de terceros y derivados tienen terminos propios recogidos en SOURCES.md; es necesario revisarlos antes de uso comercial.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling ni agentes; no debe evaluarse con benchmarks de NLP.
- Idiomas: solo documentacion en ingles; no aplica soporte multilingue.
- No hay endpoint de inferencia alojado ni pipeline de Transformers; la integracion requiere el codigo incluido.

## Enlaces

- Hugging Face: https://huggingface.co/Raynh945/LitePert
- Repositorio GitHub: https://github.com/Ray-nh/LitePert
- Checksums: https://huggingface.co/Raynh945/LitePert/resolve/main/SHA256SUMS
- Fuentes y reutilizacion de datos: https://huggingface.co/Raynh945/LitePert/blob/main/SOURCES.md
- Tablas de resultados: https://github.com/Ray-nh/LitePert/tree/main/results
- Pesos neuronales: https://huggingface.co/Raynh945/LitePert/resolve/main/litepert-core.zip
- Datos preparados: https://huggingface.co/Raynh945/LitePert/resolve/main/litepert-prepared.zip
- Caracteristicas funcionales: https://huggingface.co/Raynh945/LitePert/resolve/main/litepert-features.zip
- LitePert-MV: https://huggingface.co/Raynh945/LitePert/resolve/main/litepert-mv.zip
- Extension K562: https://huggingface.co/Raynh945/LitePert/resolve/main/litepert-k562.zip
- Checkpoint scGPT-human: https://huggingface.co/wanglab/scGPT-human/resolve/a24c237737a40f3720f75abb555489e9fe753be6/best_model.pt
