# vincent1512/exposure-tiny-4p

## Resumen

ExposureTiny es un modelo de vision por computador basado en ConvNeXt-Tiny que predice cuatro parametros de correccion de exposicion (`ev`, `shadows`, `highlights` y `contrast`) a partir de una imagen de entrada. No genera imagenes nuevas: su salida son cuatro valores numericos que una herramienta de revelado aplica sobre la imagen original para corregir subexposicion o sobreexposicion. El modelo lo publica el usuario `vincent1512` en Hugging Face bajo el identificador `vincent1512/exposure-tiny-4p`.

Se trata de una version de prueba entrenada durante 300 pasos con lotes de 32 imagenes, no de un entrenamiento completo de 3.000 pasos, por lo que su calidad debe considerarse preliminar. El repo ocupa 0,1 GB y se distribuye en formato PyTorch (`.pt`). Su interes practico reside en que aborda la correccion de exposicion como un problema de regresion de parametros de revelado en lugar de una tarea de generacion de imagen, lo que evita artefactos generativos y permite auditoria y control del resultado final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (regresor de 4 parametros) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada 224x224 en evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El backbone es ConvNeXt-Tiny, una red convolucional moderna con bloques de convolucion 7x7, normalizacion LayerNorm y activaciones GELU, adaptada aqui como cabecera de regresion que emite cuatro escalares: exposicion (`ev`), sombras (`shadows`), altas luces (`highlights`) y contraste (`contrast`). La salida no es una imagen, sino los parametros de ajuste que la herramienta de procesado aplica sobre la imagen original. La evaluacion reportada se realizo a 224x224.

El entrenamiento consistio en 300 pasos con lotes de 32 imagenes sobre PPR10K, un dataset de retoque de retratos con imagenes de expertos (version experto A como referencia). El autor indica que esta es una version de prueba y que el entrenamiento completo previsto es de 3.000 pasos. No se detalla en la informacion disponible el numero total de tokens o imagenes vistas, la composicion exacta del dataset, ni si se aplicaron tecnicas de refinamiento como RLHF o DPO (no aplicables de forma habitual a este tipo de tarea).

## Capacidades

- Prediccion de cuatro parametros de ajuste de exposicion a partir de una imagen: `ev`, `shadows`, `highlights` y `contrast`.
- Correccion de imagenes subexpuestas: reduce la desviacion de luminancia L* frente a la referencia del experto de 12,68 a 4,87 en el subconjunto de 207 imagenes subexpuestas de validacion.
- Correccion de imagenes sobreexpuestas: reduce la desviacion de 8,56 a 4,39 en las 75 imagenes sobreexpuestas de validacion.
- Integracion con herramientas de revelado: la salida son parametros numericos, por lo que puede conectarse a un pipeline de edicion no destructiva.
- Inferencia en CPU o GPU mediante PyTorch, con un script de linea de comandos.
- No genera imagenes ni contenido visual nuevo.
- No soporta tool calling, agentes, capacidades multilingues ni modos de razonamiento.

## Casos de uso

- Correccion automatica de lotes de fotografias subexpuestas: el modelo emite un `ev` y unos ajustes de sombras y altas luces por imagen que se aplican en el revelado, evitando el ajuste manual foto a foto en catalogos grandes.
- Preliminar de revelado en flujos de edicion no destructiva: como solo devuelve cuatro numeros, el fotografo puede aceptar, rechazar o modificar el ajuste propuesto sin perder la imagen original.
- Procesado de imagenes de camaras o dispositivos con exposicion inconsistente: los parametros predichos sirven como punto de partida para normalizar la luminancia antes de etapas posteriores de vision por computador.
- Filtrado de calidad en pipelines de retrato: el autor advierte que no debe usarse en imagenes ya bien expuestas, por lo que un uso razonable es aplicar el modelo solo a imagenes detectadas previamente como sub o sobreexpuestas.
- Experimentacion academica con PPR10K: el modelo sirve como linea base reproduccionble para comparar estrategias de regresion de parametros de revelado frente a enfoques generativos.
- Integracion en un CLI de procesado por lotes: el script `python -m ml.tiny_exposure.model best.pt --image anh.jpg` permite incorporar la inferencia a scripts de automatizacion sobre directorios de imagenes.
- Prototipado de un asistente de revelado: los cuatro parametros son interpretables y auditables, lo que facilita construir una interfaz que muestre al usuario el ajuste propuesto antes de aplicarlo.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre las 401 imagenes de validacion de PPR10K a 224x224. La metrica es la desviacion de luminancia L* respecto a la imagen del experto A (menor es mejor). No se han ejecutado pruebas sobre el conjunto de test.

| Grupo | Imagenes | Antes | Despues | Imagenes que empeoran |
|---|---|---|---|---|
| Subexpuestas | 207 | 12,68 | 4,87 | 2,4% |
| Sobreexpuestas | 75 | 8,56 | 4,39 | 2,7% |
| Bien expuestas | 119 | 3,39 | 3,53 | 20,2% |
| Todas | 401 | 9,15 | 4,38 | 7,7% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo es de vision y no de lenguaje.

## Requisitos de hardware

- El repo pesa 0,1 GB, lo que es coherente con un ConvNeXt-Tiny en precision estandar; la VRAM de inferencia estimada es de aproximadamente 0,5 a 1 GB en FP32 para una sola imagen a 224x224 (estimacion orientativa, no reportada por el autor).
- Cabe con holgura en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU sin GPU dedicada para inferencia por lotes pequenos.
- Para entrenamiento del backbone completo se recomendarian GPUs de 8 GB o mas (por ejemplo RTX 3070/4070 o superiores), aunque el autor no detalla requisitos de entrenamiento.
- Despliegue mediante PyTorch directamente, a traves del script `ml.tiny_exposure.model` del repo `vida-research`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye referencias a modelos comparables de correccion de exposicion basados en prediccion de parametros de revelado, ni datos de otros regresores sobre PPR10K.

## Limitaciones y advertencias

- Es una version de prueba de 300 pasos, no la version completa de 3.000 pasos; el rendimiento puede mejorar sustancialmente con el entrenamiento completo.
- En imagenes bien expuestas empeora el resultado en el 20,2% de los casos y la desviacion aumenta de 3,39 a 3,53; el autor desaconseja explicitamente su uso en imagenes ya correctamente expuestas.
- Los resultados son solo de validacion; no hay evaluacion en el conjunto de test.
- El entrenamiento se realizo con PPR10K, que contiene unicamente imagenes de retratos: no hay garantia de generalizacion a paisajes, escenas nocturnas, interiores u otros dominios.
- El dataset PPR10K esta restringido a uso en investigacion no comercial; cualquier uso comercial derivado del modelo entrenado con esos datos presenta riesgo legal no resuelto.
- La licencia del modelo no esta especificada en la informacion disponible, lo que impide confirmar condiciones de redistribucion o uso comercial.
- La evaluacion se realizo a 224x224; el comportamiento a resoluciones mayores no esta documentado.
- No se reportan sesgos demograficos, aunque al tratarse de un dataset de retratos existe riesgo de comportamiento diferencial segun tono de piel o iluminacion.
- No hay informacion sobre cuantizacion, por lo que las estimaciones de despliegue en precision reducida no estan verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/vincent1512/exposure-tiny-4p
- Repositorio de codigo citado por el autor: `vida-research` (carpeta `ml/tiny_exposure/`); no se proporciona URL en la informacion disponible.
- Dataset de entrenamiento citado: PPR10K (restricciones de uso no comercial); no se proporciona URL en la informacion disponible.
