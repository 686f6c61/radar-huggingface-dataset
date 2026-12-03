# weathernext-community/weathernext2-model2

## Resumen

WeatherNext 2 (model2) es un modelo global de prediccion meteorologica a medio plazo desarrollado por Google DeepMind y Google Research. Se distribuye a traves del repositorio comunitario `weathernext-community` en Hugging Face bajo licencia CC-BY-4.0. El modelo realiza una pasada hacia delante que avanza el estado de la atmosfera 6 horas sobre una rejilla global de 0,25° de latitud y longitud, prediciendo 13 niveles de presion de temperatura, geopotencial, viento y humedad, junto con campos de superficie, precipitacion, vientos a 100 m y un conjunto de diagnosticos de ciclones tropicales.

Tecnicamente, WeatherNext 2 es una Functional Generative Network (FGN): en lugar de inyectar un campo de ruido en la entrada o ejecutar un muestreador de difusion, el modelo extrae un unico vector de ruido de 32 dimensiones por miembro del ensemble y lo utiliza para modular la escala y el desplazamiento de cada capa de normalizacion. Una extraccion produce una prediccion autoconsistente, y un ensemble es simplemente varias extracciones, que aqui se corresponden con la dimension de lote.

Este repositorio concreto (`weathernext2-model2`) contiene los pesos del segundo entrenamiento independiente (`model2`) de un total de cuatro. Los pesos se entrenaron con datos hasta 2024 y se ajustaron finamente para la inicializacion a partir del analisis operativo HRES del ECMWF. Con 215,4 millones de parametros y un tamano de repositorio de 2,2 GB, es un modelo compacto orientado a inferencia cientifica especializada mas que a generacion de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Functional Generative Network (FGN) sobre grafo (graph neural network) con modulacion por ruido en capas de normalizacion |
| Parametros totales | 215.424.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de prediccion meteorologica, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Resolucion espacial | 0,25° (rejilla 721x1440) |
| Nodos de malla | 40.962 |
| Paso temporal | 6 horas por pasada |
| Niveles de presion | 13 |
| Dimension del vector de ruido | 32 |
| Libreria | transformers (soporte pendiente de fusion, ver PR #47874) |

## Arquitectura y entrenamiento

WeatherNext 2 se implementa como una Functional Generative Network sobre una representacion de grafo esferico con 40.962 nodos que cubren la rejilla global de 0,25°. La innovacion principal es el mecanismo de generacion estocastica: en lugar de difusion o ruido inyectado en la entrada, el modelo muestrea un vector de 32 dimensiones por miembro del ensemble y lo usa para modular la escala y el desplazamiento de todas las capas de normalizacion. Esto permite generar ensembles de forma eficiente, ya que cada miembro adicional es simplemente una fila mas en el lote.

Los pesos de este repositorio corresponden al entrenamiento `model2` sobre datos hasta 2024, con ajuste fino para inicializacion desde el analisis operativo HRES del ECMWF. Forma parte de un conjunto de cuatro entrenamientos independientes (model1 a model4) que pueden combinarse en ensembles multi-modelo. El modelo predice campos normalizados; el `WeatherNext2FeatureExtractor` se encarga de la normalizacion, los forzamientos temporales y la conversion a unidades fisicas. No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento ni la composicion completa del dataset en la informacion proporcionada.

## Capacidades

- Prediccion meteorologica global a medio plazo con paso temporal de 6 horas y resolucion de 0,25°.
- Prediccion de 13 niveles de presion de temperatura, geopotencial, viento y humedad.
- Prediccion de campos de superficie, precipitacion y vientos a 100 m.
- Diagnosticos de ciclones tropicales.
- Generacion de ensembles mediante muestreo de ruido (noise ensemble) con miembros independientes que comparten pesos.
- Rollout autorregresivo multi-paso (por ejemplo, 20 pasos equivalen a 5 dias de prediccion).
- Soporte de ensembles multi-modelo combinando los cuatro checkpoints independientes.
- No soporta tool calling, function calling, agentes ni capacidades linguisticas: no es un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio en el sentido de los modelos generativos multimodales.

## Casos de uso

- Prediccion operativa a medio plazo: el modelo genera un pronostico global a 5 dias con 20 pasos autorregresivos, adecuado para alimentar sistemas de alerta temprana meteorologica gracias a su resolucion de 0,25° y cobertura global.
- Generacion de ensembles probabilisticos: con `generate(num_members=8)` se obtienen 8 trayectorias autoconsistentes que permiten estimar la incertidumbre del pronostico, util para la gestion de riesgos en agricultura y energia.
- Prediccion de vientos a 100 m para el sector eolico: el modelo predice explicitamente vientos a 100 m, lo que permite estimar la produccion de parques eolicos con antelacion de dias.
- Seguimiento de ciclones tropicales: los diagnosticos de ciclones incluidos permiten monitorizar trayectorias e intensidad, relevante para proteccion civil en zonas costeras.
- Investigacion climatica y meteorologica: la arquitectura FGN y el codigo abierto permiten a investigadores experimentar con modulacion estocastica y ensembles eficientes en entornos academicos.
- Ensembles multi-modelo para reducir incertidumbre: combinando las extracciones de ruido independientes de model1, model2, model3 y model4 se obtiene un ensemble mas robusto para aplicaciones de alta exigencia.
- Prediccion de precipitacion para gestion hidrologica: los campos de precipitacion permiten alimentar modelos hidrologicos para anticipar crecidas o gestionar embalses.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 215,4 millones de parametros en safetensors (aproximadamente 0,86 GB en fp32 o 0,43 GB en fp16), el modelo cabe holgadamente en cualquier GPU consumer moderna; el cuello de botella es la memoria para los campos de la rejilla (721x1440 por variable y nivel) y el tamano del ensemble.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM para inferencia con ensembles moderados; A100 o H100 para ensembles grandes o rollouts largos con multiples condiciones iniciales.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4090, siempre que se ajuste el tamano del lote y el numero de miembros del ensemble.
- Opciones de despliegue: la libreria `transformers` (rama especifica `add-weathernext2` hasta la fusion del PR #47874), con `torch` y `accelerate`; `device_map="auto"` para reparto automatico. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto/paso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherNext2 (model2) | 215,4 M | 0,25° (721x1440) | 6 h por pasada | CC-BY-4.0 | Hugging Face |
| WeatherNext2 (model1, default) | 183,8 M | 0,25° (721x1440) | 6 h por pasada | CC-BY-4.0 | Hugging Face |
| WeatherNextCyclones | 183,8 M | 0,25° (721x1440) | 6 h por pasada | CC-BY-4.0 | Hugging Face |
| WeatherNext2 (model3, model4) | no disponible | 0,25° (721x1440) | 6 h por pasada | CC-BY-4.0 | Hugging Face |

Las variantes WeatherNext2 y WeatherNextCyclones comparten arquitectura y tamano (183,8 M), diferenciandose en que WeatherNextCyclones no incluye vientos a 100 m. El checkpoint de este repositorio (model2) tiene 215,4 M de parametros, ligeramente superior al default. No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El soporte en `transformers` no esta en una version publicada; requiere instalar una rama especifica de Git hasta que se fusione el PR #47874, lo que implica riesgo de cambios en la API.
- El checkpoint requiere entradas de vientos a 100 m que no estan presentes en los conjuntos de datos de muestra publicados, lo que complica la reproduccion de los ejemplos.
- El modelo predice campos normalizados; es imprescindible usar el `WeatherNext2FeatureExtractor` para la normalizacion y conversion a unidades fisicas, y un uso incorrecto produce resultados invalidos.
- El ruido lo muestrea el procesador, no el forward del modelo; pasar un segundo argumento `noise` o repetir la mascara de atencion por miembro del ensemble provoca errores.
- El modelo esta entrenado con datos hasta 2024 y ajustado para inicializacion desde HRES del ECMWF; su rendimiento fuera de ese regimen de inicializacion no esta documentado.
- No es un modelo de lenguaje: no soporta herramientas, agentes, razonamiento textual ni capacidades multilingues.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero las predicciones tienen incertidumbre inherente que debe comunicarse adecuadamente en aplicaciones de decision.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero conviene verificar los terminos de los datos de entrenamiento subyacentes.
- No se dispone de informacion sobre sesgos, limitaciones de contexto ni caveats adicionales de produccion en la documentacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/weathernext-community/weathernext2-model2
- Modelo default (model1): https://huggingface.co/weathernext-community/weathernext2
- Variante de ciclones: https://huggingface.co/weathernext-community/weathernext-cyclones
- Modelo model3: https://huggingface.co/weathernext-community/weathernext2-model3
- Modelo model4: https://huggingface.co/weathernext-community/weathernext2-model4
- Paper (arXiv:2506.10772): https://arxiv.org/abs/2506.10772
- Pull request de transformers: https://github.com/huggingface/transformers/pull/47874
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Documentacion del modelo en transformers: https://github.com/kashif/transformers/blob/add-weathernext2/docs/source/en/model_doc/weathernext2.md
