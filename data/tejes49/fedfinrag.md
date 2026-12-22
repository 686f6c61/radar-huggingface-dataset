# tejes49/FedFinRag

## Resumen

FedFinRag es un prototipo de investigacion publicado por el usuario tejes49 en Hugging Face, formado por dos perceptrones multicapa (MLP) muy pequenos (14-64-32-1, 3.073 parametros) entrenados para clasificacion tabular de fraude sobre el simulador sintetico PaySim. El repositorio incluye dos variantes: B1, entrenada de forma centralizada con los datos agrupados, y B3, entrenada con FedAvg mediante la libreria Flower sobre 5 clientes simulados no-IID (Dirichlet alpha = 0.1) durante 20 rondas.

El modelo resuelve una tarea acotada de clasificacion binaria de transacciones fraudulentas a partir de columnas tabulares de PaySim (tipo de transaccion, importe, saldos de origen y destino). Su relevancia es puramente metodologica: sirve como referencia reproducible para comparar aprendizaje federado frente a entrenamiento centralizado en un caso financiero sintetico, no como sistema real de deteccion de fraude. El propio autor advierte explicitamente de que no debe usarse para tomar decisiones sobre clientes o transacciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptron multicapa) de 3 capas: 14-64-32-1 |
| Parametros totales | 3.073 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (modelo tabular, sin entrada de texto libre) |
| Licencia | MIT |
| Formato de pesos | safetensors (`B1_centralized.safetensors`, `B3_fedavg.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es un MLP de tres capas densas con dimensiones 14-64-32-1, es decir, 14 caracteristicas de entrada, dos capas ocultas de 64 y 32 neuronas y una salida escalar (probabilidad de fraude). El preprocesado se exporta desde un pipeline de scikit-learn a JSON plano (`preprocessor.json`), sin pickle, y el codigo de inferencia (`load_model.py`) aplica ingenieria de caracteristicas y preprocesado antes de la pasada por la red.

La variante B1 se entrena de forma centralizada sobre los datos agrupados. La variante B3 se entrena con FedAvg usando Flower sobre 5 clientes simulados con particion no-IID (Dirichlet alpha = 0.1) durante 20 rondas. Los cinco "bancos" son en realidad particiones de un unico dataset sintetico, no entidades reales. No se empleo privacidad diferencial ni agregacion segura, y no se probo ningun ataque de privacidad. El autor indica que la capa RAG descrita en el paper asociado no forma parte de este repositorio.

## Capacidades

- Clasificacion binaria tabular de fraude sobre columnas de PaySim (`type`, `amount`, `oldbalanceOrg`, `newbalanceOrig`, `oldbalanceDest`, `newbalanceDest`, `nameDest`).
- Inferencia con dos variantes seleccionables por nombre (`B1_centralized` o `B3_fedavg`).
- Umbrales de decision congelados en validacion: 0.999526 para B1 y 0.986522 para B3.
- Preprocesado reproducible en JSON sin dependencia de pickle.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Reproduccion academica de experimentos de aprendizaje federado: el par B1/B3 permite comparar entrenamiento centralizado frente a FedAvg en un entorno controlado y con codigo abierto, util para validar implementaciones de Flower antes de escalar a datasets reales.
- Docencia en sistemas distribuidos y privacidad: los cinco clientes simulados con particion Dirichlet alpha = 0.1 sirven como ejemplo didactico de heterogeneidad no-IID y de sus efectos sobre la convergencia.
- Pruebas de integracion de pipelines de inferencia tabular: el loader en PyTorch con preprocesado en JSON permite verificar extremo a extremo un flujo de caracteristicas tabulares sin dependencias pesadas (solo `torch`, `safetensors`, `numpy` y `pandas`).
- Baseline de referencia para clasificacion tabular desbalanceada: con 4.010 fraudes sobre 955.744 filas de test (prevalencia 0.42%), sirve como punto de partida para medir mejoras de modelos mas complejos sobre el mismo split.
- Estudio de dependencia de caracteristicas: el autor documenta que la precision media de validacion de FedAvg cae de 1.0000 a 0.6729 sin caracteristicas de saldo del emisor y a 0.1687 usando solo tipo y cantidad, lo que convierte al modelo en un caso de analisis de atajos en datos sinteticos.
- Prototipado de umbrales operativos: los umbrales congelados y las metricas de precision/recall permiten ilustrar el compromiso entre falsos positivos y falsos negativos en escenarios de fraude, siempre sobre datos sinteticos.

## Benchmarks y rendimiento

Resultados publicados en el split de test retenido de PaySim (955.744 filas, 4.010 fraudes, umbral congelado en validacion):

| Modelo | Precision | Recall | F1 | FP | FN |
|---|---|---|---|---|---|
| B1 centralized | 1.0000 | 0.9873 | 0.9936 | 0 | 51 |
| B3 FedAvg | 0.9985 | 0.9833 | 0.9908 | 6 | 67 |

Los resultados corresponden a una unica semilla y un unico split; el autor advierte de que la diferencia de 0.0028 en F1 no debe sobreinterpretarse. La prevalencia de fraude en test (0.42%) difiere de la de entrenamiento (0.08%).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (3.073 parametros en safetensors); el consumo real lo domina el entorno de Python y pandas.
- GPU recomendadas: no requiere GPU; funciona en CPU sin penalizacion apreciable.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna.
- Opciones de despliegue: inferencia directa con el script `load_model.py` del repositorio; no hay integracion publicada con vLLM, llama.cpp, Ollama ni TGI (son motores para modelos de lenguaje, no aplicables a este MLP tabular).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia interna, el propio repositorio compara sus dos variantes (B1 centralizado y B3 FedAvg) en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- Datos sinteticos: entrenado y evaluado solo sobre el simulador PaySim; el autor advierte explicitamente de que no es un sistema real de deteccion de fraude y no debe usarse para decisiones sobre clientes o transacciones reales.
- Atajo del simulador: la condicion `oldbalanceOrg == amount` captura aproximadamente el 99% del fraude en validacion; las puntuaciones dependen fuertemente de las caracteristicas de saldo.
- Clientes simulados: los cinco "bancos" son particiones de un unico dataset, no entidades independientes.
- Sin garantia de privacidad: FedAvg comparte parametros, no registros, pero no se uso privacidad diferencial ni agregacion segura, y no se probo ningun ataque de privacidad.
- Desplazamiento de prevalencia: los umbrales se ajustaron en validacion y la prevalencia de fraude varia en el tiempo (0.42% en test frente a 0.08% en entrenamiento).
- Capa RAG ausente: la capa de retrieval aumentado descrita en el paper asociado no forma parte de este repositorio.
- Evaluacion limitada: una sola semilla y un solo split.
- Licencia del dataset: el entrenamiento usa PaySim (Lopez-Rojas et al., 2016); debe verificarse la licencia del dataset en su pagina de origen antes de reutilizarlo. Los datos de entrenamiento no se incluyen en el repositorio.
- Licencia del modelo: MIT, sin restricciones conocidas para uso comercial, aunque las limitaciones tecnicas anteriores desaconsejan cualquier uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tejes49/FedFinRag
- Paper asociado (titulo citado en la model card, aun no publico): *FedFin-RAG: Federated Learning and Evidence-Grounded Retrieval-Augmented Generation for Financial Fraud Investigation Support*
- PaySim (Lopez-Rojas et al., 2016): referencia citada en la model card; no se proporciona URL en la informacion disponible.
