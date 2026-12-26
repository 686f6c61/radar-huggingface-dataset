# yaseralabbasi1/smart-my-files-agent-model

## Resumen

El modelo `yaseralabbasi1/smart-my-files-agent-model` es un clasificador de texto entrenado en TensorFlow/Keras por el usuario `yaseralabbasi1`, asociado al proyecto "Smart My Files Agent" (en arabe "ملفي الذكي", un asistente diario para gestionar documentos, citas y talento). El modelo se concibe como componente de clasificacion dentro de un agente conversacional que organiza archivos y extrae la intencion del usuario para su posterior gestion.

Se trata de un modelo de arquitectura recurrente con variantes comparadas: BiLSTM, GRU, Conv1D multicelda y BiLSTM con atencion. Segun la model card, la variante BiLSTM (junto con Conv1D_MultiScale y BiLSTM_Attention) alcanza Accuracy = 1.0 y Macro F1 = 1.0 sobre el conjunto de evaluacion, mientras que GRU obtiene 0.25 de accuracy y 0.08 de Macro F1. El modelo esta entrenado sobre el dataset `yaseralabbasi1/smart-my-files-agent-dataset` y trabaja en arabe e ingles.

No hay informacion publica sobre numero de parametros, longitud de contexto ni licencia. El repo pesa aproximadamente 0.1 GB, consistente con un modelo Keras de tamano moderado orientado a clasificacion y no a generacion libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo neuronal entrenado en TensorFlow/Keras; variantes BiLSTM, GRU, Conv1D_MultiScale y BiLSTM_Attention |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Arabe (ar), Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | Pesos TensorFlow/Keras (formato nativo SavedModel/Keras; no se especifica GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo emplea arquitecturas recurrentes y convolucionales de dimension moderada orientadas a clasificacion de texto. La model card compara cuatro variantes: BiLSTM, GRU, Conv1D_MultiScale y BiLSTM_Attention. La rama BiLSTM procesa secuencias en ambos sentidos, mejorando el reconocimiento de entidades y de intenciones que dependen del contexto en el que aparecen los tokens; la variante con atencion añade un mecanismo complementario para ponderar los tokens relevantes. El modelo con mejor rendimiento reportado es BiLSTM (aunque Conv1D_MultiScale y BiLSTM_Attention empatan en las metricas mostradas).

El entrenamiento se realizo sobre el dataset propio `yaseralabbasi1/smart-my-files-agent-dataset`. Segun la model card, el dataset contiene datos depurados tras procesos de eliminacion de duplicados y deteccion de valores atipicos mediante IQR y Z-Score, con revision adicional en Data Studio. No se reportan datos sobre numero de tokens, composicion del dataset ni si hubo etapa de RLHF o DPO (articulos estos propios de modelos generativos, no aplicables a un clasificador de este tipo). El modelo se distribuye como componente de un agente mas amplio que incluye una interfaz web con 14 temas visuales, fondo animado, drag-and-drop y aislamiento de datos por dispositivo.

## Capacidades

- Clasificacion de texto en arabe e ingles.
- Identificacion de intenciones relacionadas con gestion de documentos, citas y talento dentro del proyecto Smart My Files Agent.
- Reconocimiento de entidades y patrones en secuencias breves de texto.
- Integracion en un pipeline de agente como clasificador previo a acciones concretas (crear recordatorio, etiquetar archivo, asignar a un grupo de talento).
- Soporte de variantes con atencion para resaltar tokens relevantes.
- No dispone de capacidad generativa libre, ni de tool calling en sentido estricto, ni de vision, audio o modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Clasificacion de intenciones en un asistente de gestion de archivos: el modelo categoriza una frase del usuario en intenciones como "crear cita", "etiquetar documento", "buscar fichero" o "asignar talento", permitiendo al agente decidir la siguiente accion del flujo.
- Enrutado de mensajes entrantes en un espacio multi-tenant: la interfaz web del proyecto aísla datos por dispositivo, y el modelo decide a que modulo debe ir cada mensaje entrante antes de invocar la herramienta correspondiente.
- Etiquetado automatico de documentos en arabe e ingles: el clasificador asigna etiquetas a ficheros subidos (facturas, notas, actas, citas) para construir un indice navegable.
- Triaje de solicitudes de talento en un ATS ligero: el modelo puede distinguir categorias de candidatos (desarrollo, diseño, operaciones) a partir de resumenes cortos del perfil.
- Moderacion y agrupacion de comunicaciones: al clasificar mensajes con etiquetas predefinidas se reducen los costes de triaje manual de bandejas de entrada compartidas.
- Componente de un asistente personal multilingue arabe/ingles: dado que el modelo cubre ambos idiomas, se puede integrar por detras de una interfaz web con drag-and-drop para clasificar ficheros y mensajes sin salir del idioma del usuario.
- Tarea previa de enrutado en un pipeline de microservicios: al estar en TensorFlow/Keras, se puede exportar y servir detras de un endpoint ligero; actua como "router" antes de llamar a herramientas externas del agente.

## Benchmarks y rendimiento

La model card proporciona unicamente las siguientes metricas comparativas entre variantes sobre el conjunto de evaluacion del proyecto:

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| BiLSTM | 1.00 | 1.00 |
| Conv1D_MultiScale | 1.00 | 1.00 |
| BiLSTM_Attention | 1.00 | 1.00 |
| GRU | 0.25 | 0.08 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, XNLI, AraBERT benchmarks o similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo completo ocupa aproximadamente 0.1 GB, por lo que cabria en cualquier GPU consumer reciente siempre que el modelo se ejecute como clasificador.
- GPU recomendadas: no disponibles; al ser un modelo Keras/ TensorFlow de clasificacion, es viable tanto en CPU como en GPU pequenas (por ejemplo RTX 3060, RTX 4060).
- Cabe en consumer GPU: presumiblemente si, dado el tamano del repositorio, aunque no se especifican pesos individuales ni requisitos exactos.
- Opciones de despliegue: TensorFlow Serving, exportacion a TFLite para on-device, o un sencillo backend Flask/FastAPI con Keras. No se reporta soporte nativo para vLLM, llama.cpp u Ollama porque no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yaseralabbasi1/smart-my-files-agent-model (BiLSTM) | no disponible | no disponible | Accuracy 1.0, Macro F1 1.0 (conjunto propio) | no disponible | Hugging Face (repo publico) |
| Modelos BiLSTM/GRU de clasificacion multilingue arabe/ingles | no disponibles en la informacion | no disponible | no disponible | variable segun family | Hugging Face |
| Clasificadores AraBERT / CAMeLBERT lights | 20M-110M aprox. | 128-512 tokens | metricas en XNLI/GIACOMO | Apache 2.0 / MIT en la mayoria de variantes | Hugging Face, libreria Transformers |

La comparacion detallada no es posible con los datos suministrados, ya que la model card no reporta parametros ni evaluaciones cruzadas con modelos externos.

## Limitaciones y advertencias

- Los valores de Accuracy = 1.0 y Macro F1 = 1.0 en un dataset propio y no publico son sospechosos de sobreajuste, fuga de datos o un conjunto de evaluacion demasiado pequeno; no son extrapolables a produccion.
- El modelo solo se ha entrenado para clasificacion; no genera texto ni mantiene conversaciones. No debe usarse como "agente" en sentido amplio.
- No hay informacion sobre sesgos; al haberse entrenado con un dataset restringido es probable que no generalice a dominios o vocabulario fuera del ambito Smart My Files.
- Cobertura linguistica limitada a arabe e ingles; no se garantiza comportamiento en otros idiomas ni en variedades dialectales del arabe.
- Riesgo de alucinacion no aplicable como tal (no genera texto), pero si existe riesgo de clasificaciones erroneas con alta confianza en entradas fuera de distribucion.
- La licencia no se especifica; no se puede asumir uso comercial sin consultar al autor.
- La ausencia de pipeline declarado y de metricas reproducibles limita su uso serio en produccion.
- No se documenta numero de parametros, tamano de vocabulario, preprocesado ni procedimiento de tokenizacion, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/yaseralabbasi1/smart-my-files-agent-model
- Dataset asociado: https://huggingface.co/datasets/yaseralabbasi1/smart-my-files-agent-dataset
- Repositorio Space o demo: no disponible
- Paper o blog tecnico: no disponible
- Codigo fuente adicional: no disponible
