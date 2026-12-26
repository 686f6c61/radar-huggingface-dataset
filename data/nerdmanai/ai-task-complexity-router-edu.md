# nerdmanai/ai-task-complexity-router-edu

## Resumen

`nerdmanai/ai-task-complexity-router-edu` es un clasificador de texto ligero desarrollado por Anthony Horton (NerdMan LLC, West Allis, Wisconsin) que enruta peticiones de usuario hacia cuatro niveles de servicio de IA: modelo local pequeno, modelo con RAG, agente con herramientas y modelo frontier con aprobacion humana. No es un modelo generativo: es un pipeline de scikit-learn (`TfidfVectorizer` + `LogisticRegression`) que actua como "dispatcher" previo a la llamada al modelo grande, con el objetivo de reducir costes en flujos de trabajo empresariales.

El artefacto serializado ocupa 241 KB y se ejecuta en CPU con una latencia declarada de 0,19 ms por consulta (unas 5.300 consultas por segundo), lo que lo hace apto para pre-filtrado en linea sin GPU. Su valor practico reside en que, segun la model card, entre el 60 % y el 85 % de las tareas cotidianas no requieren un modelo frontier de nube; desviar esas tareas a niveles locales mas baratos reduce el gasto y mantiene los datos en hardware propio.

Se publica como modelo educativo y punto de partida para prototipado rapido, con licencia Apache 2.0, dataset de entrenamiento incluido (240 ejemplos etiquetados, 60 por clase) y metricas de evaluacion verificables en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline clasico de scikit-learn: `TfidfVectorizer(ngram_range=(1, 2), max_features=4000, sublinear_tf=True)` seguido de `LogisticRegression(C=3.0, max_iter=1000)` |
| Parametros totales | No disponible en terminos de parametros de red neuronal; el artefacto `model.joblib` pesa 241 KB y el vectorizador admite hasta 4.000 features |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; es un clasificador de texto, no un modelo generativo con ventana de contexto |
| Tipos de cuantizacion | No aplica (no hay pesos en coma flotante de red neuronal; el modelo se serializa con joblib) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.joblib` (serializacion de joblib/scikit-learn); incluye `config.json`, `eval_metrics.json`, `dataset.jsonl` y `predict.py` |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal multiclase sobre representaciones TF-IDF de unigramas y bigramas, con un vocabulario limitado a 4.000 features y ponderacion `sublinear_tf`. La regresion logistica se entrena con regularizacion `C=3.0` y hasta 1.000 iteraciones. No hay red neuronal, atencion ni mecanismo de decodificacion: la salida es una etiqueta entre cuatro niveles (`tier_1_simple_local`, `tier_2_rag_knowledge`, `tier_3_tool_agent`, `tier_4_frontier_reasoning_hitl`) acompanada de probabilidades por clase.

El entrenamiento emplea 240 prompts empresariales y cotidianos, balanceados con 60 ejemplos por nivel, recogidos en `dataset.jsonl`. La evaluacion usa una particion estratificada 80/20 con `random_state=42` (48 ejemplos de test) y validacion cruzada estratificada de 5 pliegues. No se documenta uso de RLHF, DPO ni datos adicionales fuera del citado dataset. El repositorio incluye el checksum SHA-256 del artefacto en `config.json` para verificar integridad.

## Capacidades

- Clasificacion de texto en cuatro clases de complejidad de tarea con probabilidades asociadas (`predict_proba`).
- Enrutamiento de peticiones hacia niveles de servicio de IA con distintos costes y requisitos de aprobacion humana.
- Ejecucion en CPU sin GPU, con latencia declarada de 0,19 ms por consulta.
- Interfaz de linea de comandos incluida (`predict.py`) para probar prompts individuales.
- Carga mediante `huggingface_hub.hf_hub_download` y `joblib.load` en cinco lineas de Python.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: es exclusivamente un clasificador.
- Soporte multilingue limitado al ingles.

## Casos de uso

- **Pre-enrutamiento en plataformas de atencion al cliente**: antes de invocar un LLM, el clasificador decide si una consulta sencilla ("corrige estas faltas") puede resolverse con un modelo local de 3B-8B y si una consulta de politica interna debe ir a un flujo con RAG. Reduce el consumo de tokens en modelos frontier.
- **Control de costes en pipelines agenticos**: en un orquestador que ya expone herramientas, el router puede decidir si la peticion requiere un agente con acceso a calendario/CRM (`tier_3_tool_agent`) o basta con un modelo local, evitando activar el bucle de herramientas innecesariamente.
- **Gate de aprobacion humana en tareas legales o financieras**: clasificar peticiones que mencionan contratos, indemnizaciones o cifras elevadas hacia `tier_4_frontier_reasoning_hitl` permite forzar una revision humana antes de enviar el prompt a un modelo frontier.
- **Prototipado educativo de sistemas de enrutamiento**: el repositorio incluye dataset, codigo de evaluacion y metricas, por lo que sirve como base para cursos o talleres sobre arquitecturas de IA soberana y enrutamiento por coste.
- **Filtrado en linea de alto volumen**: con unas 5.300 consultas por segundo en CPU, puede colocarse delante de un endpoint de inferencia para etiquetar y derivar trafico sin anadir latencia perceptible.
- **Enrutamiento en entornos sin GPU**: despliegues en servidores modestos o en el borde donde no hay acelerador disponible y se necesita una primera capa de decision antes de llamar a modelos remotos.
- **Base para reentrenamiento con datos propios**: al incluir `dataset.jsonl` y el pipeline completo, un equipo puede sustituir los ejemplos por los de su dominio y reentrenar el clasificador en segundos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision en test reservado (n = 48) | 95,83 % (46/48) |
| Macro F1 en test reservado | 95,83 % |
| Macro F1 en validacion cruzada estratificada de 5 pliegues | 94,97 % ± 3,42 % |
| Latencia de inferencia en CPU | 0,19 ms por consulta (~5.300 consultas/s) |
| Tamano del artefacto (`model.joblib`) | 241 KB |

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| `tier_1_simple_local` | 1,0000 | 0,9167 | 0,9565 | 12 |
| `tier_2_rag_knowledge` | 0,9231 | 1,0000 | 0,9600 | 12 |
| `tier_3_tool_agent` | 0,9231 | 1,0000 | 0,9600 | 12 |
| `tier_4_frontier_reasoning_hitl` | 1,0000 | 0,9167 | 0,9565 | 12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta integramente en CPU con 241 KB de artefacto en disco.
- RAM: suficiente con unos pocos cientos de megabytes para cargar scikit-learn, joblib y el vocabulario TF-IDF.
- GPU recomendadas: ninguna; el fabricante indica explicitamente ejecucion CPU-native.
- Cabe en cualquier maquina: portatil, Raspberry Pi o contenedor pequeno.
- Despliegue: biblioteca `scikit-learn` y `joblib` en Python; opcionalmente a traves de `huggingface_hub` para descarga. No hay soporte nativo para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de pesos de red neuronal.
- Latencia y throughput declarados: 0,19 ms por consulta y aproximadamente 5.300 consultas por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `nerdmanai/ai-task-complexity-router-edu` | Clasificador TF-IDF + regresion logistica | 241 KB | Ingles | Apache 2.0 | Enrutamiento en 4 niveles, pensado para educacion y prototipado |
| Router DistilBERT de NerdManLLC (mencionado en la model card) | Clasificador transformer | No disponible | Ingles | No disponible en la informacion | Destinado a enrutamiento semantico en produccion con tickets mas largos o ruidosos |
| Clasificadores de intencion genericos basados en scikit-learn | Clasificador lineal | Variable, del orden de decenas o cientos de KB | Segun dataset | Segun implementacion | Misma familia tecnica; sin taxonomia especifica de niveles de coste |
| LLM frontier como clasificador zero-shot | Modelo generativo | Miles de millones de parametros | Multilingue | Segun proveedor | Mucho mayor coste y latencia; se usa como referencia cuando no hay datos etiquetados |

No se dispone de datos publicados de modelos comparables en la misma taxonomia de enrutamiento por coste dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 240 ejemplos en ingles de dominio empresarial; la generalizacion a otros dominios, jerga tecnica o idiomas distintos del ingles no esta garantizada.
- La evaluacion se realiza sobre 48 ejemplos de test, por lo que los intervalos de confianza de las metricas son amplios (el propio F1 en validacion cruzada muestra una desviacion de ±3,42 puntos).
- Riesgo de clasificacion erronea en prompts ambiguos o muy cortos, que puede derivar en el uso de un modelo demasiado caro o demasiado debil para la tarea.
- No es un modelo generativo: no produce respuestas, solo etiquetas. No debe usarse como sustituto de un LLM.
- No soporta tool calling, agentes ni razonamiento; su papel es exclusivamente de pre-routing.
- La model card lo declara apto para educacion, prototipado rapido y pre-enrutamiento ligero; para produccion con tickets largos o ruidosos recomienda su router DistilBERT.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene revisar las obligaciones de distribucion si se modifica el modelo.
- Al depender de un vocabulario TF-IDF limitado a 4.000 features, la incorporacion de vocabulario nuevo requiere reentrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/nerdmanai/ai-task-complexity-router-edu
- Organizacion NerdMan LLC en Hugging Face: https://huggingface.co/NerdManLLC
- Sitio web de NerdMan LLC: https://nerdmanai.com
- Archivos del repositorio citados en la model card: `model.joblib`, `config.json`, `eval_metrics.json`, `dataset.jsonl`, `predict.py` (disponibles en la pestana Files del repositorio de Hugging Face).
