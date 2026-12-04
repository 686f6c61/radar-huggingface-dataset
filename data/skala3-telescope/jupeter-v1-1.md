# skala3-telescope/Jupeter-v1.1

## Resumen

Jupeter-v1.1 (denominado internamente HTCA v2.0, variante large) es un modelo multimodal de 52,5 millones de parametros desarrollado por skala3-telescope para el analisis automatizado de informes financieros de empresas cotizadas en Corea del Sur. El modelo recibe dos entradas simultaneas: una rejilla financiera bidimensional con series trimestrales de cuentas contables (ingresos, beneficio operativo, etc.) y fragmentos de texto externo procedentes de noticias e informes de relaciones con inversores (IR). A partir de ambas, predice una estructura de tupla tipo informe de analista (opinion, precio objetivo, tipo de analisis, pesos de agenda, tipos de evidencia y sorpresa) junto con punteros de evidencia sobre celdas de la rejilla y fragmentos de contexto.

El modelo se ha entrenado desde cero en PyTorch, no es un transformer generativo de proposito general sino un modelo discriminativo de prediccion estructurada. Su relevancia radica en que aborda una tarea muy especifica del dominio financiero coreano (estructuracion de informes de analistas y localizacion de evidencia) con un tamano muy reducido (unos 200 MB en fp32), lo que permite despliegue en hardware modesto. La ventana de contexto no se expresa en tokens de un LLM convencional, sino en funcion del numero de celdas de la rejilla y de fragmentos de texto que procesa el codificador congelado.

La licencia es Apache 2.0 y el unico idioma declarado es el coreano. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado informacion sobre el pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal PyTorch from-scratch (codificador de texto congelado + cabezas de prediccion estructurada sobre rejilla 2D) |
| Parametros totales | 52.477.797 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del numero de celdas de la rejilla y de fragmentos de texto; no se especifica en tokens) |
| Tipos de cuantizacion | No disponible (pesos en fp32 y bf16 segun la model card) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch (`best_jupeter_v1.pt`, pesos EMA) |
| Codificador de texto | `skala3-telescope/kf_deberta_ft-finale` (768 dimensiones, congelado) |
| Version de esquema | 1.0 (`PredictionInput` → `PredictionOutput`, todas las cabezas rellenas) |
| Tamano en disco | ~200 MB fp32 / ~100 MB bf16; repo de 0,2 GB |
| Hardware de entrenamiento | NVIDIA H100 80 GB |

## Arquitectura y entrenamiento

El modelo combina un codificador de texto DeBERTa afinado y congelado (`kf_deberta_ft-finale`, 768 dimensiones) que procesa los fragmentos de noticias e IR, con un modulo que trata la rejilla financiera 2D como una matriz de cuentas contables por trimestres. Sobre estas representaciones se montan varias cabezas de prediccion que producen simultaneamente la tupla estructurada de analista (opinion, target price, tipo de analisis, pesos de agenda, tipos de evidencia y sorpresa) y los punteros de evidencia: mapa de calor 2D de celdas financieras (`fin_heatmap_2d`), celdas mas relevantes (`top_cells`) y puntero al fragmento de contexto (`context_pointer`). El checkpoint incluido usa pesos EMA del epoch 29 de 30.

La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, pero si describe un protocolo de evaluacion sin fuga de informacion (`AUTO`) con conjuntos TEST, HOLDOUT (futuro), IS Only (sin datos de balance y cash flow) y una tabla editada de cuatro cuentas. Tambien reporta el delta atribuible a la segunda entrada (`DELTA_CTX`), lo que indica que el modelo aprovecha el texto externo de forma medible. No se menciona RLHF ni DPO; el entrenamiento es supervisado sobre la tarea de prediccion estructurada.

## Capacidades

- Prediccion de tuplas estructuradas de informe de analista: opinion, precio objetivo, tipo de analisis, pesos de agenda, tipos de evidencia y sorpresa.
- Localizacion de evidencia sobre la rejilla financiera 2D: mapa de calor de celdas (`fin_heatmap_2d`), top de celdas (`top_cells`) y puntero a fragmento de contexto (`context_pointer`).
- Fusion multimodal de datos numericos tabulares (series trimestrales de cuentas) con texto de noticias e IR.
- Soporte de rejillas parcialmente editadas: las cuentas no disponibles pueden dejarse como `None`.
- Manejo de datos preliminares (`Prelim`) con periodo y fecha de anuncio.
- Salida validada con Pydantic v2 (`PredictionOutput`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al coreano.

## Casos de uso

- Estructuracion automatica de informes de analista: dado un historico financiero trimestral y noticias recientes, el modelo genera la tupla opinion, precio objetivo y tipo de analisis, util para prellenar fichas de analisis en un CRM financiero.
- Extraccion de evidencia para auditoria: los punteros `top_cells` y `context_pointer` permiten rastrear que celdas de la rejilla y que fragmento de noticia sustentan una prediccion, lo que facilita la revision humana.
- Deteccion de sorpresas en resultados trimestrales: con datos preliminares (`Prelim`) y la rejilla historica, el modelo estima la magnitud de la sorpresa frente a expectativas, util para alertas tempranas tras un anuncio de resultados.
- Analisis de sentimiento y direccion de precio objetivo: la metrica `tp_dir_f1` de 0,7408 en TEST indica capacidad de clasificar la direccion del precio objetivo, aplicable a paneles de seguimiento de consenso.
- Priorizacion de agenda informativa: los pesos de agenda (`agenda_ndcg10` de 0,2546) permiten ordenar los temas relevantes de un valor para resumenes diarios de analistas.
- Clasificacion de tipo de analisis: con `atype_acc` de 73,4% en TEST, puede etiquetar automaticamente el enfoque del informe (por ejemplo, resultados, estrategia o valoracion).
- Filtrado de noticias relevantes para un valor: el puntero de contexto ayuda a seleccionar que fragmentos de noticias e IR son los que mas influyen en la prediccion, reduciendo ruido en pipelines de monitorizacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion `AUTO` sin fuga, `metrics_jupeter_v1.json`):

| Metrica | TEST (Full) | HOLDOUT (futuro) | IS Only | 4 cuentas editadas | DELTA_CTX (aporte de Input 2) |
|---|---|---|---|---|---|
| `tp_dir_f1` | 0,7408 | 0,6895 | 0,7399 | 0,7394 | +0,0161 |
| `ev_mean_auc` | 0,7383 | 0,7322 | 0,7379 | 0,7384 | +0,0578 |
| `atype_acc` / `macro_f1` | 73,4% / 0,4771 | 80,8% / 0,4502 | 73,3% / 0,4773 | 73,4% / 0,4757 | +0,0692 |
| `agenda_ndcg10` | 0,2546 | 0,2626 | 0,2510 | 0,2492 | +0,0339 |
| `agenda_vec_cos` | 0,6381 | 0,6751 | 0,6380 | 0,6428 | +0,0431 |
| `ptr_21_top3_hit` | 91,43% | 93,25% | 95,49% | 97,49% | +0,0120 |
| `ptr_2d_top5_hit` (197 celdas) | 92,52% | 95,76% | 96,67% | 97,66% | +0,0112 |
| `tp_ret_mae` (sin encadenamiento) | 17,96% | 21,48% | 17,92% | 18,02% | +0,407 pp de mejora |
| `nb_pr_auc` (sin encadenamiento) | 0,2260 | 0,1583 | 0,2291 | 0,2151 | +0,0347 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos del modelo (52,5 M de parametros, ~200 MB en fp32, ~100 MB en bf16), mas la memoria del codificador de texto congelado y del runtime de PyTorch.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; el entrenamiento se realizo en una NVIDIA H100 80 GB pero la inferencia no requiere ese hardware.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: carga directa con PyTorch mediante `JupeterV1Model` o el wrapper `JupeterV1Predictor`; no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI (no es un LLM generativo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de un modelo de dominio muy especifico (finanzas coreanas, prediccion estructurada) y no de un LLM generativo, por lo que las comparaciones habituales con modelos de proposito general no son directamente aplicables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jupeter-v1.1 | 52,5 M | No disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo soporta coreano; no se ha validado en otros idiomas.
- Dominio restringido a finanzas de empresas cotizadas en Corea del Sur; su uso fuera de ese contexto no esta documentado.
- No es un modelo generativo: no produce texto libre, solo tuplas estructuradas y punteros de evidencia.
- `tp_ret_mae` de 17,96% en TEST y 21,48% en HOLDOUT indica un error considerable en la prediccion del retorno del precio objetivo; no debe usarse como unica senal de inversion.
- `nb_pr_auc` de 0,2260 en TEST es bajo, lo que limita su utilidad para clasificacion de precision en ese aspecto.
- `agenda_ndcg10` de 0,2546 sugiere margen de mejora en la ordenacion de agendas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de predicciones incorrectas o sobreajuste a patrones historicos.
- No se han publicado analisis de sesgos; al entrenarse con datos financieros coreanos puede heredar sesgos del mercado y de las fuentes de noticias utilizadas.
- La licencia Apache 2.0 permite uso comercial, pero el codificador de texto base (`kf_deberta_ft-finale`) es un modelo separado cuyo licenciamiento debe verificarse por separado.
- El repositorio no tiene descargas ni validacion externa; el modelo no ha sido contrastado por la comunidad.
- El checkpoint se carga con `weights_only=False`, lo que implica confiar en el contenido del archivo; conviene auditar el codigo antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/skala3-telescope/Jupeter-v1.1
- Codificador de texto: https://huggingface.co/skala3-telescope/kf_deberta_ft-finale
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
