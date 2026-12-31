# shawqiyahia/epi-management-arabic-classifier-2400

## Resumen

El modelo `shawqiyahia/epi-management-arabic-classifier-2400` es un clasificador de texto en arabe desarrollado por el usuario de Hugging Face shawqiyahia, orientado a la gestion del Programa Ampliado de Inmunizacion (EPI, por sus siglas en ingles). Recibe mensajes o consultas en arabe y los asigna automaticamente a una de 12 categorias operativas del sistema de gestion del programa, como vacunas y dosis, sesiones de inmunizacion, tarjetas sanitarias, centros de salud, almacenes y cadena de frio, informes y seguimiento, o beneficiarios y tutores.

Tecnicamente se trata de una red neuronal recurrente de tipo LSTM bidireccional con capa de embedding, dropout y una capa densa de salida, empaquetada en formato Keras. Es un modelo pequeno y especializado, no un modelo generativo: su funcion es la clasificacion supervisada de textos cortos en un dominio muy concreto del ambito sanitario arabe.

Su relevancia es limitada pero practica: permite enrutar automaticamente consultas y mensajes hacia el departamento o area correspondiente dentro de un sistema de gestion sanitaria, reduciendo la carga de triaje manual. Para desarrolladores que trabajen en salud publica digital en paises arabohablantes puede servir como componente de un pipeline de atencion o gestion de tickets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embedding + BiLSTM + Dropout + Dense (salida de clasificacion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | Keras (libreria indicada: keras); artefactos concretos no disponibles |
| Tarea | text-classification |
| Numero de clases | 12 |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card es una pila secuencial: una capa de Embedding, seguida de una capa Bidirectional LSTM, una capa de Dropout, una capa Dense y la salida de clasificacion. Este diseno es tipico de clasificadores supervisados para textos cortos, donde el LSTM bidireccional captura dependencias secuenciales en ambas direcciones y el dropout regulariza el sobreajuste. El modelo esta implementado con la libreria Keras.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, el porcentaje de arabes dialectales frente a arabe estandar moderno, ni sobre tecnicas de ajuste como RLHF o DPO (no aplicables en un clasificador). Tampoco se detallan procesos de validacion, estratificacion de clases ni metricas de entrenamiento. Las 12 clases cubren areas operativas del programa de inmunizacion: administracion geografica, tarjetas sanitarias y vacunacion, informes y seguimiento, inventario y destruccion, mensajes y consultas, vacunas y dosis, almacenes y cadena de frio, stock y movimientos de inventario, centros de salud, beneficiarios y tutores, sesiones de inmunizacion, y solicitudes de suministro y acceso.

## Capacidades

- Clasificacion de textos en arabe en 12 categorias especificas del dominio de gestion del programa de inmunizacion (EPI).
- Enrutamiento automatico de mensajes y consultas hacia el area o departamento correspondiente.
- Clasificacion de textos cortos de caracter administrativo y sanitario en arabe.
- Salida de una unica etiqueta de clase; no genera texto ni respuestas.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento explícito ni de capacidades de vision, audio o multimodalidad.
- Capacidad multilingue limitada al arabe; no hay datos de otros idiomas.

## Casos de uso

- Triaje de consultas ciudadanas en un sistema de gestion sanitaria: el modelo clasifica mensajes recibidos en arabe y los asigna automaticamente a la categoria relevante (por ejemplo, vacunas y dosis o centros de salud) para su encaminamiento al equipo correspondiente.
- Clasificacion de correos o formularios de solicitud de suministro: los textos que piden aprovisionamiento se identifican como solicitudes de suministro y acceso o como movimientos de inventario, permitiendo priorizacion en el sistema de tickets.
- Automatizacion de la bandeja de entrada en centros de salud: mensajes sobre tarjetas sanitarias, beneficiarios o sesiones de inmunizacion se separan de los operativos de almacen y cadena de frio.
- Analisis de encuestas o feedback ciudadano: textos de satisfaccion o quejas en arabe se agrupan por categoria para construir indicadores de gestion por area.
- Indexacion y etiquetado automatico de documentacion administrativa: informes, registros de inventario y bitacoras de seguimiento reciben una etiqueta de clase, facilitando la busqueda y recuperacion en un archivo interno.
- Prefiltrado en pipelines de analitica operativa: antes de aplicar modelos mas costosos, el clasificador asigna una etiqueta rapida a cada texto corto para enrutar tareas de revision humana o de extraccion de datos.
- Clasificacion de mensajes de seguimiento a tutores: los textos sobre beneficiarios se separan de los relacionados con administracion geografica o almacenes, ayudando a los equipos de vigilancia epidemiologica a priorizar contactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja (modelo basado en Embedding + BiLSTM), estimacion no disponible de forma exacta; cabe con holgura en cualquier GPU de gama de entrada y en CPU.
- GPU recomendadas: no se requiere GPU; funciona en CPU y en GPU consumer como GTX 1060 o superiores sin problemas previsibles. Para lotes grandes puede usarse cualquier GPU consumer como RTX 3060 o RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual y en la mayoria de CPU.
- Opciones de despliegue: Keras/TensorFlow en Python, TF Serving, o exportacion a SavedModel; no se dispone de version GGUF ni de soporte conocido para vLLM, llama.cpp o Ollama. Integracion directa en APIs REST con Flask, FastAPI o un servicio interno de prediccion.
- Latencia y throughput estimados: no disponibles; por el tamano y la arquitectura recurrente se espera latencia de milisegundos en CPU, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shawqiyahia/epi-management-arabic-classifier-2400 | no disponible (Keras, tamano de repo 0.0 GB) | no disponible | no publicado | no disponible | Hugging Face (36 descargas, 2 likes) |
| Modelos de clasificacion arabe con LSTM | no disponible | no disponible | no disponible | no disponible | no se han identificado alternativas concretas |
| Modelos arabes basados en transformadores (por ejemplo, AraBERT) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible | Hugging Face |

No se dispone de datos suficientes para establecer comparativas cuantitativas honestas con modelos similares en la misma tarea. Las alternativas de clasificacion de texto arabe basadas en transformadores existen, pero no se conocen resultados comparables en esta informacion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la cardinalidad y representatividad del corpus de entrenamiento son desconocidas.
- Riesgo de alucinacion: no aplica en un clasificador generativo, pero puede haber errores de clasificacion, especialmente ante textos que pertenezcan a varias categorias o a jerga no vista en entrenamiento.
- Limitaciones de contexto e idioma: entrenado solo en arabe; no cubre dialectos o mezclas de idioma no presentes en los datos, ni textos largos o muy ruidosos. La longitud maxima de entrada no esta documentada.
- Restricciones de licencia: la licencia no disponible impide confirmar si el uso comercial es legitimo; debe contactarse al autor antes de un despliegue en produccion.
- Caveats para produccion: no hay metricas de precision/recall/F1 publicadas; el numero de descargas y likes es bajo, lo que sugiere un modelo poco validado. Conviene auditarlo con un conjunto propio de validacion y practicar revision humana en los casos sensibles.
- Repo con tamano indicado de 0.0 GB: no queda claro si los pesos estan realmente incluidos o solo el codigo; debe comprobarse antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shawqiyahia/epi-management-arabic-classifier-2400
- Perfil del autor: https://huggingface.co/shawqiyahia
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
