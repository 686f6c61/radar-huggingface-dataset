# nerdmanai/ai-task-complexity-router-edu

## Resumen

`nerdmanai/ai-task-complexity-router-edu` es un clasificador de texto ligero desarrollado por NerdMan LLC (Anthony Horton) que asigna cada prompt entrante a uno de cuatro niveles de complejidad: modelo local pequeno, RAG con busqueda documental, agente con tool calling o modelo frontier con aprobacion humana. No es un modelo generativo: es un pipeline de scikit-learn compuesto por un `TfidfVectorizer` con n-gramas (1,2) y `max_features=4000` seguido de una regresion logistica (`C=3.0`, `max_iter=1000`), serializado en un artefacto `model.joblib` de 241 KB.

Su relevancia practica radica en el enrutado previo de peticiones para optimizar costes: segun el autor, entre el 60 % y el 85 % de las tareas cotidianas no requieren un modelo frontier en la nube. Al clasificar la peticion en menos de 0,2 ms por consulta en CPU, permite derivar tareas simples a modelos locales de 3B-8B y reservar los modelos caros y los flujos con intervencion humana (HITL) para casos de alto riesgo.

El modelo se publica como material educativo y de prototipado rapido, con licencia Apache 2.0, entrenado exclusivamente con prompts en ingles de ambito empresarial y de oficina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: `TfidfVectorizer(ngram_range=(1,2), max_features=4000, sublinear_tf=True)` + `LogisticRegression(C=3.0, max_iter=1000)` |
| Parametros totales | No disponible (modelo lineal sobre vocabulario de 4000 features; artefacto de 241 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificador TF-IDF; no procesa secuencias con ventana de contexto) |
| Tipos de cuantizacion | No aplica (formato joblib; no se publican variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.joblib` (joblib serializado de scikit-learn) |

## Arquitectura y entrenamiento

El modelo es un clasificador de texto multiclase basado en bolsa de palabras ponderada (TF-IDF con n-gramas de 1 y 2, `max_features=4000` y `sublinear_tf=True`) seguido de una regresion logistica con `C=3.0` y `max_iter=1000`. No emplea transformers, atencion ni embeddings semanticos: la representacion depende exclusivamente de la coincidencia de terminos y bigramas del vocabulario aprendido.

El entrenamiento se realizo sobre un conjunto de 240 prompts etiquetados y equilibrados (60 por cada una de las cuatro clases), incluidos en `dataset.jsonl`. Se aplico una particion estratificada 80/20 (`random_state=42`) y validacion cruzada estratificada de 5 folds. No se documenta el uso de RLHF, DPO ni ajuste fino adicional; el artefacto resultante ocupa 241 KB y su SHA-256 se registra en `config.json`. La innovacion principal no es arquitectonica sino operativa: el enrutado por niveles de coste con latencia sub-milisegundo en CPU.

## Capacidades

- Clasificacion de prompts en cuatro categorias de complejidad: `tier_1_simple_local`, `tier_2_rag_knowledge`, `tier_3_tool_agent` y `tier_4_frontier_reasoning_hitl`.
- Salida de probabilidades por clase mediante `predict_proba`, lo que permite aplicar umbrales de confianza en el enrutado.
- Inferencia en CPU sin GPU, con latencia de 0,19 ms por consulta (aproximadamente 5300 consultas por segundo).
- Ejecucion local y soberana: el artefacto se descarga y ejecuta integramente en la maquina del usuario.
- Integracion sencilla en pipelines Python mediante `joblib` y `huggingface_hub`, con un CLI auxiliar incluido (`predict.py`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes: es un clasificador, no un modelo generativo.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Enrutado previo de peticiones en un asistente empresarial: el clasificador decide si un prompt debe ir a un modelo local de 3B-8B, a un flujo RAG, a un agente con herramientas o a un modelo frontier con aprobacion humana, reduciendo el coste por consulta.
- Control de gasto en plataformas de atencion al cliente: las consultas triviales (correcciones de texto, resumenes cortos) se derivan a modelos locales y solo las consultas de alto riesgo alcanzan modelos de pago.
- Filtrado de peticiones antes de un pipeline RAG: los prompts que requieren consulta documental se identifican y se enrutan al indice vectorial correspondiente, evitando recuperacion innecesaria.
- Activacion de flujos agénticos: las peticiones que implican acciones sobre sistemas (calendario, CRM, base de datos) se clasifican como `tier_3_tool_agent` y se envian al orquestador de herramientas.
- Puerta de aprobacion humana (HITL): las tareas legales, financieras o contractuales se marcan como `tier_4_frontier_reasoning_hitl` para exigir revision humana antes de cualquier accion irreversible.
- Prototipado educativo y formacion: el modelo sirve como ejemplo reproducible de enrutado por coste, con dataset y metricas incluidos para inspeccion y reentrenamiento.
- Monitorizacion de trafico de prompts: al clasificar en tiempo real con 5300 consultas por segundo, permite construir histogramas de complejidad y detectar cambios en la distribucion de peticiones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision en test held-out (n = 48) | 95,83 % (46/48) |
| Macro F1 en test held-out | 95,83 % |
| Macro F1 en validacion cruzada estratificada de 5 folds | 94,97 % ± 3,42 % |
| Latencia de inferencia en CPU | 0,19 ms por consulta (~5300 consultas/s) |
| Tamano del artefacto (`model.joblib`) | 241 KB |

Rendimiento por clase en el conjunto de test held-out:

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| `tier_1_simple_local` | 1,0000 | 0,9167 | 0,9565 | 12 |
| `tier_2_rag_knowledge` | 0,9231 | 1,0000 | 0,9600 | 12 |
| `tier_3_tool_agent` | 0,9231 | 1,0000 | 0,9600 | 12 |
| `tier_4_frontier_reasoning_hitl` | 1,0000 | 0,9167 | 0,9565 | 12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo y no aplica a esas evaluaciones.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta integramente en CPU.
- Memoria RAM: el artefacto ocupa 241 KB, por lo que cabe en cualquier entorno con Python y scikit-learn instalados.
- GPU recomendadas: no aplica; no se necesita GPU dedicada.
- Cabe en cualquier equipo consumer, incluidos portatiles modestos y contenedores con recursos minimos.
- Opciones de despliegue: carga directa con `joblib.load` en Python, uso del CLI incluido (`predict.py`) o integracion en servicios HTTP propios. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de pesos transformer.
- Latencia y throughput: 0,19 ms por consulta y aproximadamente 5300 consultas por segundo en CPU, segun las metricas del autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `nerdmanai/ai-task-complexity-router-edu` | Clasificador TF-IDF + regresion logistica | No disponible (artefacto de 241 KB) | No aplica | 95,83 % accuracy held-out | Apache 2.0 | Hugging Face |
| Router basado en DistilBERT (mencionado por el autor) | Clasificador transformer | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |
| Clasificadores de texto scikit-learn genericos | TF-IDF + modelos lineales | No disponible | No aplica | Depende del dataset | Variable | Ecosistema scikit-learn |

El autor menciona un router de produccion basado en DistilBERT para enrutado semantico sobre tickets mas largos o ruidosos, pero no se proporcionan datos de parametros, contexto, rendimiento ni licencia en la informacion disponible.

## Limitaciones y advertencias

- Entrenado con solo 240 prompts en ingles de ambito empresarial y de oficina; el rendimiento fuera de ese dominio o en otros idiomas no esta garantizado.
- Al basarse en TF-IDF y regresion logistica, no captura semantica ni parafrasis: prompts con vocabulario distinto al del entrenamiento pueden clasificarse incorrectamente.
- El conjunto de test held-out tiene solo 48 muestras, por lo que las metricas tienen alta varianza (la validacion cruzada muestra ± 3,42 % de desviacion en macro F1).
- Riesgo de deriva si la distribucion de peticiones cambia respecto al dataset de entrenamiento; se recomienda reentrenar con datos propios.
- No es un modelo generativo: no produce respuestas, solo etiquetas y probabilidades.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; el autor lo describe como material educativo y de prototipado, no como router de produccion.
- No se documentan sesgos especificos, pero al entrenarse con prompts empresariales en ingles puede infrarrepresentar otros contextos culturales o linguisticos.
- La clasificacion errónea de una tarea de alto riesgo hacia un tier inferior podria omitir la aprobacion humana; se recomienda combinar el clasificador con reglas de seguridad adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nerdmanai/ai-task-complexity-router-edu
- Organizacion del autor en Hugging Face: https://huggingface.co/NerdManLLC
- Sitio web de NerdMan LLC: https://nerdmanai.com
