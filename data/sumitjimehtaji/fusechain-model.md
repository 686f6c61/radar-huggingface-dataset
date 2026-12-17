# sumitjimehtaji/fusechain-model

## Resumen

FuseChain es un clasificador supervisado multimodal para la deteccion de cuentas de Ethereum (Externally Owned Accounts, EOA) fraudulentas. Lo desarrolla el usuario de Hugging Face sumitjimehtaji y se publica bajo el identificador `sumitjimehtaji/fusechain-model`. El modelo fusiona senales on-chain (transacciones en la cadena de bloques) con senales off-chain procedentes de datos de mercado, Reddit y Twitter para clasificar direcciones como estafa o normales.

Tecnicamente no es un modelo de lenguaje ni una red neuronal profunda: es un clasificador XGBoost entrenado sobre un conjunto de datos a nivel de direccion con 35.272 EOA de Ethereum y 31 caracteristicas multimodales. Segun la model card, alcanza un F1 de 82,5% y un AUC de 96,1% en un conjunto de test estratificado, lo que supone una mejora de 14,7 puntos de F1 frente a una linea base que solo usa caracteristicas on-chain.

Su relevancia radica en el enfoque de fusion multimodal de senales y en la incorporacion de explicabilidad mediante TreeSHAP, que permite atribuir cada prediccion a caracteristicas concretas. Es un artefacto de investigacion (proyecto de fin de grado, segun el repositorio de codigo asociado) mas que un modelo listo para produccion, y no dispone de pipeline declarado ni de descargas registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (arboles de decision con boosting por gradiente), no es un transformer |
| Parametros totales | No disponible (no aplica el concepto de parametros en el sentido de redes neuronales; hiperparametros: 200 estimadores, profundidad maxima 5) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion tabular sobre 31 caracteristicas por direccion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta `en`; el modelo no procesa texto libre, solo caracteristicas numericas precalculadas) |
| Licencia | MIT |
| Formato de pesos | joblib (serializacion de scikit-learn/XGBoost) |

## Arquitectura y entrenamiento

El modelo es un clasificador binario XGBoost entrenado con XGBoost 2.x y scikit-learn sobre Python 3.10+. La entrada consiste en 31 caracteristicas a nivel de direccion distribuidas en cuatro modalidades: 14 on-chain, 9 de Twitter, 5 de mercado y 3 de Reddit. La salida es una probabilidad de fraude entre 0 y 1 con umbral de clasificacion fijo en 0,5. Los hiperparametros declarados son `n_estimators=200`, `max_depth=5`, `learning_rate=0.05`, `min_child_weight=3`, `subsample=0.8` y `colsample_bytree=0.8`.

El conjunto de entrenamiento es el FuseChain Multimodal Ethereum Fraud Dataset, con 35.272 EOA de Ethereum y una particion estratificada 80/20 para entrenamiento y test. La innovacion principal no esta en la arquitectura del clasificador, sino en la ingenieria de caracteristicas: la fusion de senales on-chain con contexto social y de mercado. El estudio de ablacion de la model card muestra que las caracteristicas on-chain solas dan un F1 de 0,678 y un AUC de 0,919, mientras que anadir Twitter eleva el F1 a 0,825 y el AUC a 0,962; la combinacion completa de las cuatro modalidades obtiene F1 0,825 y AUC 0,961. La explicabilidad se implementa con TreeSHAP, que proporciona atribucion de caracteristicas por prediccion; segun el analisis global, las senales on-chain aportan el 58,6% de la contribucion, Twitter el 25,8%, Reddit el 10,8% y el mercado el 4,8%.

## Capacidades

- Clasificacion binaria de direcciones Ethereum como estafa o normal, con probabilidad de fraude entre 0 y 1.
- Fusion multimodal de cuatro fuentes de senales: on-chain, Twitter, Reddit y datos de mercado.
- Explicabilidad por prediccion mediante TreeSHAP (atribucion de caracteristicas).
- Analisis de contribucion global por modalidad y ranking de caracteristicas mas discriminativas.
- Procesamiento de caracteristicas tabulares numericas precalculadas; no genera texto, codigo ni realiza razonamiento.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles en las etiquetas del repositorio; el modelo en si no consume texto libre.

## Casos de uso

- Deteccion de direcciones fraudulentas en plataformas de analisis blockchain: el modelo puede puntuar direcciones EOA en tiempo casi real con las 31 caracteristicas precalculadas y devolver una probabilidad de fraude para priorizar alertas.
- Revision de transacciones en exchanges o custodios: integrar la puntuacion como senal adicional en los sistemas de cumplimiento (KYC/AML) para marcar cuentas con riesgo elevado antes de permitir retiradas o depositos.
- Investigacion academica sobre fusion multimodal: el modelo y su estudio de ablacion sirven como linea base reproducible para comparar estrategias de combinacion de senales on-chain y off-chain.
- Auditoria explicable de alertas: gracias a TreeSHAP, un analista puede consultar que caracteristicas concretas (por ejemplo `eth_net_flow_max` o `twitter_avg_retweets_mean`) explican una clasificacion concreta, lo que facilita la revision humana y el reporte regulatorio.
- Monitorizacion de riesgo reputacional en redes sociales: las caracteristicas de Twitter y Reddit permiten detectar direcciones asociadas a menciones de fraude o a patrones de sentimiento negativo, utiles en equipos de analisis de amenazas cripto.
- Filtrado previo en pipelines de datos: usar el clasificador como etapa de triaje en un pipeline que procese grandes volumenes de direcciones, descartando las de bajo riesgo antes de aplicar analisis mas costosos.
- Generacion de etiquetas para entrenamiento de modelos posteriores: las predicciones con alta confianza pueden servir como pseudoetiquetas para ampliar datasets de deteccion de fraude.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre un conjunto de test estratificado (particion 80/20):

| Metrica | Normal | Scam | Global |
|---|---|---|---|
| Precision | 0,96 | 0,89 | 0,95 |
| Recall | 0,98 | 0,77 | 0,95 |
| F1-Score | 0,97 | 0,83 | 0,95 |
| AUC-ROC | - | - | 0,961 |
| Exactitud | - | - | 95% |

Estudio de ablacion por modalidad:

| Configuracion | Caracteristicas | F1 | AUC |
|---|---|---|---|
| Solo on-chain | 14 | 0,678 | 0,919 |
| On-chain + mercado | 19 | 0,721 | 0,936 |
| On-chain + mercado + Reddit | 22 | 0,802 | 0,955 |
| On-chain + mercado + Twitter | 28 | 0,825 | 0,962 |
| On-chain + mercado + Reddit + Twitter | 31 | 0,825 | 0,961 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo XGBoost con 200 arboles de profundidad 5, la inferencia se ejecuta en CPU con requisitos de memoria muy reducidos (del orden de megabytes para el modelo serializado, aunque el tamano exacto del repositorio figura como 0,0 GB).
- GPU recomendadas: no aplica; XGBoost puede ejecutarse en CPU y, opcionalmente, en GPU, pero no se especifican requisitos.
- Cabe en cualquier GPU consumer y en equipos sin GPU; no requiere aceleracion grafica.
- Opciones de despliegue: carga mediante la libreria `joblib` en Python 3.10+ con XGBoost 2.x y scikit-learn; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la informacion disponible. La model card solo referencia una linea base interna de caracteristicas on-chain (F1 0,678, AUC 0,919) frente a la cual se mide la mejora de la fusion multimodal. No se dispone de datos de otros clasificadores de fraude en Ethereum para establecer una comparativa externa.

## Limitaciones y advertencias

- El recall para la clase "scam" es de 0,77, lo que implica que aproximadamente una de cada cuatro direcciones fraudulentas no se detecta con el umbral de 0,5.
- La model card no documenta sesgos conocidos ni analisis de sesgo por subgrupos; no disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion.
- El modelo depende de caracteristicas precalculadas de Twitter, Reddit y mercado; si esas fuentes dejan de estar disponibles o cambian su distribucion, el rendimiento puede degradarse.
- La licencia MIT permite uso comercial, pero el modelo procede de un proyecto de investigacion (FYP) y no se documenta validacion en produccion ni mantenimiento.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no tiene pipeline declarado; la madurez y el soporte son limitados.
- El modelo solo procesa las 31 caracteristicas del esquema documentado en `address_features_metadata.json`; cualquier caracteristica adicional o con distinto nombre requerira reentrenamiento.
- El umbral de clasificacion es fijo en 0,5; en aplicaciones con costes asimetricos de falsos positivos y negativos convendra recalibrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sumitjimehtaji/fusechain-model
- Dataset FuseChain: https://huggingface.co/datasets/Nileshka/fusechain-data
- Repositorio de codigo FuseChain: https://github.com/NileshFdo/FuseChain-FYP
