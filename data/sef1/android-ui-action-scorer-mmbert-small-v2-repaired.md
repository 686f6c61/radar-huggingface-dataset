# sef1/android-ui-action-scorer-mmbert-small-v2-repaired

## Resumen

El modelo `sef1/android-ui-action-scorer-mmbert-small-v2-repaired` es un ranker de acciones para agentes de interfaz de usuario en Android, desarrollado por el usuario sef1. Se trata de un clasificador de texto basado en `jhu-clsp/mmBERT-small` (arquitectura ModernBERT) que, dada una tarea, las ultimas 6 acciones ejecutadas y el texto de los nodos de UI visibles en pantalla, asigna una puntuacion a cada accion candidata (nodos de UI mas 7 acciones fijas como scroll, back u home). Forma parte del diseno de agente HOPA como "Decision Model", un componente pensado para ejecutarse en un telefono.

El modelo resuelve el problema de seleccion de acciones en agentes que operan sobre la accesibilidad de Android sin usar capturas de pantalla: trabaja exclusivamente con texto (texto de accesibilidad, content descriptions, hints y resource-id). Esta version "repaired" sustituye a dos repositorios anteriores del mismo autor cuyos resultados (81,05% y 75,67%) quedaron invalidados tras una auditoria, ya que el pipeline de evaluacion introducia las acciones fijas solo cuando eran la respuesta correcta y usaba el split de test oficial como validacion.

Con aproximadamente 140,6 millones de parametros (la mayor parte corresponde a la tabla de embeddings de 256k tokens), 22 capas, dimension oculta 384 y 6 cabezas de atencion, el modelo esta entrenado sobre el split de entrenamiento oficial de AndroidControl y reporta un top-1 del 68,1% en validacion oficial. Es relevante ahora como ejemplo de modelo pequeno orientado a agentes de UI en dispositivo, y como caso de estudio de reparacion de datos y pipelines de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), base `jhu-clsp/mmBERT-small`, 22 capas, hidden 384, 6 cabezas |
| Parametros totales | 140.641.921 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (caps internos: goal 80 tokens, historial 255, pantalla 192, candidato 77) |
| Tipos de cuantizacion | no disponible (pesos en float32, sin cuantizacion incluida) |
| Idiomas soportados | en (ingles) |
| Licencia | other (ver seccion de licencia y procedencia del repo) |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un `ModernBertForSequenceClassification` con una sola salida logit, construido sobre `jhu-clsp/mmBERT-small` y con una cabeza nueva de 1 logit. La innovacion principal no esta en la arquitectura sino en la ruta de scoring: se entrena y debe ejecutarse con un **shared-prefix scoring path**, donde el prefijo (tarea + historial + pantalla) atiende solo a si mismo, cada candidato atiende al prefijo y a si mismo, y el vector de fila es la media sobre los tokens del prefijo y del candidato. Alimentar `prefijo + candidato` con atencion ordinaria produce puntuaciones distintas (diferencia maxima de 2,9 en el ejemplo documentado). El script `hopa_scorer.py` implementa la ruta correcta, con version rapida cacheada y version lenta de referencia que coinciden en torno a 1e-5.

El entrenamiento parte del modelo base preentrenado (no de los repos anteriores) sobre AndroidControl, con entropia cruzada listwise full-softmax sobre todos los candidatos, AdamW con lr 2e-5, weight decay 0,01, batch de 4 pantallas, semilla 0, autocast bf16 y 2 epocas. El checkpoint publicado es el paso final (33.340) de la epoca 2. Los datos son el split de entrenamiento oficial de AndroidControl reconstruido para esta release, con 69.555 pasos; el mismo constructor de candidatos se usa en entrenamiento y en uso en vivo, el objetivo correcto nunca se inserta en los candidatos y los objetivos no representables cuentan como fallos en lugar de descartarse. El codigo de referencia esta en `reference_training/` (rutas internas, no ejecutable tal cual).

## Capacidades

- Ranking de acciones candidatas para agentes de UI en Android a partir de texto de accesibilidad.
- Puntuacion de nodos de UI tappables con texto no vacio (texto de accesibilidad, content description, hint, tooltip y cola del resource-id).
- Puntuacion de 7 acciones fijas: scroll up, scroll down, scroll left, scroll right, navigate back, navigate home y open app.
- Condicionamiento por tarea e historial de las ultimas 6 acciones en formato JSON compacto con claves ordenadas.
- Clasificacion de texto en ingles (pipeline `text-classification`).
- No es un agente visual: no procesa capturas de pantalla.
- No escribe texto para teclear: no genera contenido de entrada.
- No soporta tool calling ni function calling en el sentido de API de herramientas.
- No dispone de modo thinking ni de razonamiento multi-paso explicito mas alla del ranking de un paso.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Seleccion de accion en agentes de UI Android: dado un objetivo, el historial reciente y el arbol de accesibilidad, el modelo puntua cada nodo tappable y cada accion fija, permitiendo elegir la siguiente accion sin capturas de pantalla. Es adecuado por su tamano reducido y su entrenamiento especifico sobre AndroidControl.
- Componente de decision en dispositivo: con 140,6M de parametros y pesos float32, el modelo esta disenado para ejecutarse en un telefono dentro del diseno HOPA, reduciendo la dependencia de servicios en la nube.
- Automatizacion de tareas de configuracion: el ejemplo documentado ("turn Wi-Fi off" en Settings) muestra su uso para tareas de navegacion por menus del sistema, puntuando nodos como "Network & internet" o "Battery".
- Investigacion en agentes de UI: sirve como baseline reproducible de ranking de acciones en AndroidControl, con pipeline de candidatos documentado y codigo de referencia.
- Evaluacion de pipelines de datos: el caso de la release "repaired" ilustra como auditar y corregir fugas de informacion en la construccion de candidatos y en la seleccion de splits.
- Prototipado de controladores con guardas: puede integrarse en un controlador escrito a mano que combine el ranking con reglas de navegacion deterministas y comprobaciones independientes del estado del sistema, como en la prueba en vivo sobre AndroidWorld.
- Filtrado previo de candidatos: al puntuar nodos y acciones fijas de forma comparable dentro de un mismo conjunto, puede usarse para descartar acciones poco probables antes de un controlador mas costoso.

## Benchmarks y rendimiento

Evaluacion sobre la validacion oficial de AndroidControl (634 pasos no-wait):

| Metrica | Resultado |
|---|---|
| Top-1 en todos los pasos (objetivos no cubiertos cuentan como fallo) | 68,1% (432/634, IC 95% 64,4 a 71,6) |
| Top-1 donde el objetivo es representable (605 pasos) | 71,4% |
| Objetivos sobre nodos de UI | 318/445 (71,5%) |
| Objetivos sobre acciones fijas (scroll, back, etc.) | 114/160 (71,3%) |
| Objetivos no representables como candidato (contados como fallo) | 29 |

Notas de lectura: es una sola ejecucion sobre un solo split; la epoca 2 se eligio con la perdida de validacion, por lo que la cifra es ligeramente optimista. A mitad de epoca alcanzo un pico del 69,4%; la epoca 1 dio 65,0%; la epoca 3 aumento la perdida de validacion y se descarto. El split de test oficial no se evaluo (se mantuvo sellado). Esta es una puntuacion de ranking offline con candidatos tomados del arbol de accesibilidad de AndroidControl y no dice nada por si sola sobre el exito de la tarea. El modelo eligio una accion fija en el 27% de los pasos de validacion (los objetivos fijos son el 25%).

Resultado en vivo (AndroidWorld): muy limitado. Con el modelo dentro de un controlador escrito a mano (reglas de navegacion deterministas, guarda que bloquea toques erroneos y comprobaciones independientes del estado del sistema para la finalizacion), la tarea "turn Wi-Fi off" obtuvo 1/1 en el checker propio de AndroidWorld en cada uno de dos intentos. Es una sola tarea y parte del trabajo lo hizo el controlador, no solo el ranker. Ejecuciones anteriores con el modelo y un bucle simple dieron 0/3 en tres tareas de prueba (Wi-Fi, brillo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 140,6M de parametros en float32, el peso de los pesos ronda los 0,56 GB, por lo que la inferencia en CPU es viable.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU consumer moderna es suficiente, aunque no se han publicado benchmarks.
- Cabe en GPU consumer: si, por el tamano del modelo, aunque el autor no incluye benchmark en CPU de telefono ni en GPU.
- Opciones de despliegue: `transformers>=5` (probado con 5.20.2), `torch`, `tokenizers` y `huggingface_hub`; el script `example.py` se ejecuta en CPU. El repo es compatible con text-embeddings-inference y endpoints, segun los tags.
- Latencia y throughput: no disponibles. No se incluye benchmark en CPU de telefono, ni cuantizacion, ni bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sef1/android-ui-action-scorer-mmbert-small-v2-repaired | 140,6M | no disponible | Ranking de acciones UI Android (texto) | other | Hugging Face |
| sef1/android-ui-action-scorer-mmbert-small (invalidado) | no disponible | no disponible | Ranking de acciones UI Android (pipeline defectuoso) | no disponible | Hugging Face, resultados no validos |
| sef1/android-ui-action-scorer-history-comparison (invalidado) | no disponible | no disponible | Ranking de acciones UI Android (pipeline defectuoso) | no disponible | Hugging Face, resultados no validos |
| jhu-clsp/mmBERT-small (modelo base) | no disponible | no disponible | Encoder multilingue ModernBERT | no disponible | Hugging Face |

No se dispone de otros modelos comparables de ranking de acciones de UI Android en la informacion proporcionada. Los dos repositorios anteriores del mismo autor estan explicitamente invalidados y no deben compararse con esta version.

## Limitaciones y advertencias

- No es un agente visual: no procesa capturas de pantalla, solo texto de accesibilidad.
- No escribe texto para teclear; no cubre acciones de entrada de texto.
- No esta validado para control desatendido ni para entornos sensibles a la seguridad.
- Las puntuaciones solo son comparables dentro de un mismo conjunto de candidatos.
- El uso con `AutoModel` ordinario no es equivalente: es obligatorio el shared-prefix scoring path de `hopa_scorer.py`, o las puntuaciones diferiran (hasta 2,9 de diferencia maxima en el ejemplo).
- Resultado en vivo muy limitado: una sola tarea en AndroidWorld con un controlador escrito a mano; 0/3 en pruebas previas con bucle simple.
- Evaluacion en una sola ejecucion y un solo split; la epoca se eligio con la perdida de validacion, por lo que la cifra es ligeramente optimista.
- El split de test oficial no se evaluo; no hay resultados de test.
- Brecha de datos conocida: los controles deshabilitados no se guardaron como deshabilitados, por lo que la validacion offline incluye controles que un agente en vivo excluiria.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un clasificador de ranking, el riesgo se manifiesta como eleccion de acciones incorrectas mas que como texto inventado.
- Idioma limitado al ingles.
- Licencia "other" con seccion de licencia y procedencia en el repo; es necesario revisarla antes de uso comercial.
- El codigo de entrenamiento de referencia no es ejecutable tal cual (rutas internas).
- No hay benchmark de latencia ni de consumo en telefono, a pesar de estar disenado para ejecutarse en dispositivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sef1/android-ui-action-scorer-mmbert-small-v2-repaired
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Repo anterior invalidado: https://huggingface.co/sef1/android-ui-action-scorer-mmbert-small
- Repo anterior invalidado: https://huggingface.co/sef1/android-ui-action-scorer-history-comparison
- Paper de AndroidControl (arxiv:2406.03679): https://arxiv.org/abs/2406.03679
- Paper referenciado (arxiv:2509.06888): https://arxiv.org/abs/2509.06888
