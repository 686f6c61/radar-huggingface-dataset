# Piter254/Shimmer-26B-A4B-EXL3-4.14bpw

## Resumen

Shimmer-26B-A4B-EXL3-4.14bpw es una cuantizacion en formato EXL3 (EXLlamav3) a 4,14 bits por peso (bpw) del modelo base LatitudeGames/Shimmer-26B-A4B, publicada por el usuario Piter254 en Hugging Face. Se trata de un artefacto derivado cuyo proposito es reducir el espacio en disco y la memoria necesaria para la inferencia del modelo original manteniendo, en la medida de lo posible, su calidad numerica, a cambio de ejecutarse con el motor de inferencia EXLlamav3 en GPUs NVIDIA.

El modelo base se distribuye bajo licencia Apache 2.0 y la cuantizacion conserva esa misma licencia. El repo ocupa aproximadamente 17,1 GB y los metadatos del Hub indican 8.516.606.414 parametros almacenados en el artefacto de pesos, un dato coherente con un modelo del orden de 26.000 millones de parametros en precision original cuantizado a ~4,14 bpw, aunque los parametros activos no se reflejan en la informacion disponible.

Su relevancia es practica: permite desplegar un modelo de 26B de parametros en GPUs de consumo o de gama profesional con memoria limitada mediante EXLlamav3, un motor optimizado para cuantizacion EXL3. La model card no incluye informacion adicional sobre arquitectura, datos de entrenamiento, capacidades o benchmarks, por lo que las secciones siguientes reflejan esa ausencia de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base LatitudeGames/Shimmer-26B-A4B; tag "gemma4" en el Hub) |
| Parametros totales | ~26.000 millones segun el nombre del modelo; 8.516.606.414 parametros segun los metadatos del artefacto cuantizado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4,14 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion EXL3 para EXLlamav3) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion, no a un entrenamiento desde cero. El artefacto deriva de LatitudeGames/Shimmer-26B-A4B y utiliza el esquema de cuantizacion EXL3 del motor EXLlamav3, con una tasa de 4,14 bits por peso. La arquitectura subyacente, los datos de entrenamiento, el numero de tokens y cualquier etapa de ajuste (RLHF, DPO, etc.) no estan disponibles en la model card ni en los metadatos proporcionados.

El sufijo A4B del nombre base sugiere un esquema de mezcla de expertos con parametros activos reducidos, pero la informacion disponible no confirma el numero de expertos, los parametros activos ni la composicion de la arquitectura, por lo que estos datos se declaran no disponibles.

## Capacidades

- Generacion de texto y razonamiento general: capacidades heredadas del modelo base, no documentadas en la ficha.
- Generacion de codigo y matematicas: no disponible.
- Vision, audio o multimodalidad: no disponible.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas en los metadatos).
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: ejecutar un modelo del orden de 26B parametros cuantizado a 4,14 bpw con EXLlamav3 en GPUs con 24 GB o menos de VRAM, donde el modelo en precision original no cabria.
- Despliegue en servidores de gama profesional: servir el modelo en estaciones con RTX A6000/A6000 Ada o similares, aprovechando el menor uso de memoria de la cuantizacion.
- Prototipado y experimentacion: evaluar la calidad del modelo base en tasas de cuantizacion cercanas a 4 bits antes de decidir un despliegue definitivo en mayor o menor precision.
- Aplicaciones de generacion de texto en local: chat, resumen o redaccion en entornos sin acceso a la nube, siempre que se valide el comportamiento real del modelo base en la tarea concreta.
- Servicios con restricciones de privacidad: mantener los datos en una maquina local con GPU NVIDIA, al no requerir llamadas a APIs externas.
- Investigacion sobre cuantizacion: comparar el rendimiento de EXL3 a 4,14 bpw frente a otras tasas o esquemas (GGUF, AWQ, GPTQ) sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17 GB de pesos segun el tamano del repo; con overhead de contexto y cache KV, se recomienda al menos 20-24 GB de VRAM para contextos moderados (estimacion, no dato publicado).
- GPUs recomendadas: cualquier GPU NVIDIA con 24 GB o mas, como RTX 3090, RTX 4090, RTX A6000, L40S; tambien cabe en A100/H100 sobradamente si el objetivo es latencia o contexto largo.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3090/4090 (24 GB) si se limita el contexto; en GPUs de 16 GB la viabilidad no esta confirmada.
- Opciones de despliegue: EXLlamav3 (formato nativo EXL3); otras herramientas (vLLM, llama.cpp, Ollama, TGI) no soportan este formato de cuantizacion de forma directa, salvo conversion, que no esta documentada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shimmer-26B-A4B-EXL3-4.14bpw | ~26B (8,5B en artefacto) | no disponible | EXL3 4,14 bpw | Apache 2.0 | Hugging Face |
| LatitudeGames/Shimmer-26B-A4B | ~26B | no disponible | Original (sin cuantizar) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Shimmer-26B-A4B | no disponible | no disponible | no disponible | Apache 2.0 (heredada) | no disponible |

No hay datos publicados en la informacion disponible para comparar rendimiento con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; dependen del modelo base y no se documentan en la ficha.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la cuantizacion a 4,14 bpw puede introducir degradacion adicional respecto al modelo original.
- Limitaciones de contexto o idioma: no documentadas; no se declaran idiomas ni longitud de contexto.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribucion y avisos de licencia; conviene revisar la licencia del modelo base para confirmar compatibilidad.
- Caveat importante: el formato EXL3 requiere EXLlamav3 para su ejecucion, lo que limita la portabilidad frente a GGUF u otros formatos soportados por llama.cpp, Ollama o vLLM. El repo tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de calidad ni de funcionamiento verificado.

## Enlaces

- https://huggingface.co/Piter254/Shimmer-26B-A4B-EXL3-4.14bpw
- https://huggingface.co/LatitudeGames/Shimmer-26B-A4B
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
