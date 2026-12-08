# sef1/android-ui-action-scorer-mmbert-small-v2-repaired

## Resumen

El modelo `sef1/android-ui-action-scorer-mmbert-small-v2-repaired` es un clasificador de texto especializado en el ranking de acciones para agentes que operan interfaces de Android. Lo desarrolla el usuario sef1 y se presenta como el componente "Decision Model" del diseno de agente HOPA: un modelo pequeno, de unos 140,6 millones de parametros, pensado para ejecutarse en un telefono. Dada una tarea, las ultimas seis acciones y el texto de los nodos de interfaz visibles en pantalla, devuelve una puntuacion por cada accion candidata (los propios nodos mas siete acciones fijas como scroll o back).

Se construye sobre `jhu-clsp/mmBERT-small`, un transformer ModernBERT de 22 capas, hidden de 384 y 6 cabezas de atencion, al que se anade una cabeza de clasificacion con una unica salida. Es un modelo exclusivamente textual: no procesa capturas de pantalla, no escribe texto para teclear y no esta validado para control desatendido o sensible a la seguridad. Su relevancia actual radica en que sustituye a dos repositorios anteriores del mismo autor que fueron invalidados tras una auditoria, y en que documenta de forma transparente el proceso de reparacion de datos y la metodologia de evaluacion.

La version "repaired" corrige fugas de informacion del pipeline anterior (las acciones fijas solo aparecian entre las candidatas cuando eran la respuesta correcta, y la validacion usaba el split de test oficial). Sobre el pipeline corregido alcanza un 68,1% de top-1 en la validacion oficial de AndroidControl, con la salvedad de que es una unica ejecucion y de que el split de test se mantuvo sellado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) con cabeza de clasificacion de 1 logit |
| Parametros totales | 140.641.921 (la mayor parte corresponde a la tabla de embeddings de 256k tokens) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 22 capas, hidden 384, 6 cabezas; limites practicos por campo: goal 80 tokens, historial 255, pantalla 192, candidato 77 |
| Tipos de cuantizacion | pesos en float32; repo incluye safetensors y GGUF, sin benchmark de cuantizacion ni de CPU de telefono |
| Idiomas soportados | en (ingles) |
| Licencia | other (see-license-and-provenance-section) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un `ModernBertForSequenceClassification` con una sola salida. Se entrena desde el checkpoint preentrenado `jhu-clsp/mmBERT-small` (no desde los repositorios anteriores) con una funcion de perdida listwise de entropia cruzada con softmax completo sobre todas las candidatas, AdamW con lr 2e-5, weight decay 0.01, batch de 4 pantallas, seed 0, autocast bf16 y 2 epocas. El checkpoint publicado corresponde al paso final de la epoca 2 (paso 33.340).

La innovacion clave no esta en la arquitectura sino en la ruta de puntuacion: el modelo debe ejecutarse con un "shared-prefix scoring path" en el que el prefijo (tarea + historial + pantalla) atiende solo a si mismo, cada candidata atiende al prefijo y a si misma, y el vector de fila es la media sobre los tokens del prefijo y de la candidata. Alimentar `prefijo + candidata` con atencion ordinaria produce puntuaciones distintas (diferencia maxima de 2,9 en el ejemplo documentado). El fichero `hopa_scorer.py` implementa la ruta correcta, con una version rapida con cache y una version de referencia lenta que coinciden en torno a 1e-5.

El formato de entrada sigue la politica `P1-nocap-v1`: prefijo con `task:`, `prior_actions:` (ultimas 6 acciones como JSON compacto con claves ordenadas) y `screen:` (textos de nodos pulsables unidos por " ; ", maximo 800 caracteres); despues una fila por nodo pulsable con texto no vacio y siete filas fijas (scroll en cuatro direcciones, back, home, open app). El texto de nodo proviene de accesibilidad, descripcion de contenido, hint o tooltip y cola del resource-id; los nodos de ventanas de aplicacion van primero. Los datos de entrenamiento proceden del split oficial de train de AndroidControl reconstruido para esta version (69.555 pasos), con el mismo constructor de candidatas para entrenamiento y uso en vivo, sin insertar nunca el objetivo correcto entre las candidatas y contando como fallo los objetivos no representables.

## Capacidades

- Ranking de acciones candidatas para agentes de interfaz de Android: devuelve una puntuacion por nodo pulsable y por cada una de las siete acciones fijas.
- Condicionamiento por historial: incorpora las ultimas seis acciones como contexto para desambiguar la siguiente.
- Comprension de texto de accesibilidad de interfaz: etiquetas, descripciones de contenido, hints, tooltips y resource-id.
- Clasificacion de texto con cabeza de una salida (pipeline `text-classification`).
- Soporte de extraccion de caracteristicas (`feature-extraction` en los tags).
- No soporta vision: no procesa capturas de pantalla.
- No genera texto para teclear ni escribe contenido.
- Sin soporte documentado de tool calling ni function calling generico.
- Sin capacidades multilingues: solo ingles.
- Sin modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Desambiguacion de acciones en agentes de Android: dado un objetivo y el estado textual de la pantalla, el modelo puntua que nodo pulsar o que accion fija ejecutar, sirviendo como cabecera de decision en un bucle de agente que corre en el propio telefono.
- Navegacion guiada por reglas con guardas: integrado en un controlador con reglas deterministas de navegacion y un guard que bloquea pulsaciones erroneas, como en la prueba en vivo documentada sobre AndroidWorld (tarea "turn Wi-Fi off", 1/1 en dos ensayos).
- Pre-filtrado de candidatas en pipelines de automatizacion de pruebas: reducir el conjunto de nodos plausibles antes de un paso de ejecucion, aprovechando que las puntuaciones solo son comparables dentro de un mismo conjunto de candidatas.
- Investigacion sobre agentes de interfaz: el modelo y su codigo de referencia permiten estudiar ranking de acciones con un modelo pequeno y reproducible sobre AndroidControl.
- Prototipado en dispositivos con recursos limitados: al ser un modelo de 140,6M parametros y solo texto, es candidato a ejecucion en CPU de telefono, aunque no se incluye benchmark de CPU movil.
- Extraccion de caracteristicas de texto de interfaz: usar el encoder ModernBERT subyacente para representaciones de textos de accesibilidad en tareas auxiliares.
- Evaluacion comparativa de estrategias de representacion de historial: el autor publico anteriormente un repositorio de comparacion de historial, lo que permite reutilizar el pipeline para experimentos controlados.

## Benchmarks y rendimiento

Evaluacion sobre la validacion oficial de AndroidControl (634 pasos no-wait):

| Metrica | Resultado |
|---|---|
| Top-1 en todos los pasos (objetivos no cubiertos cuentan como fallo) | 68,1% (432/634, IC 95% 64,4 a 71,6) |
| Top-1 donde el objetivo es representable (605 pasos) | 71,4% |
| Objetivos de nodo de interfaz | 318/445 (71,5%) |
| Objetivos de accion fija (scroll, back, etc.) | 114/160 (71,3%) |
| Objetivos no representables como candidata (contados como fallo) | 29 |

Notas de lectura: es una unica ejecucion sobre un unico split; la epoca 2 se eligio por perdida de validacion, por lo que la cifra es ligeramente optimista (a mitad de epoca alcanzo un pico del 69,4%; la epoca 1 dio 65,0%; la epoca 3 aumento la perdida y se descarto). El split de test oficial no se puntuo (se mantuvo sellado). El modelo eligio una accion fija en el 27% de los pasos de validacion, frente a un 25% de objetivos fijos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 140,6M parametros en float32 el peso ronda los 560 MB, y en bf16/fp16 unos 280 MB, mas el overhead de activaciones y la tabla de embeddings de 256k tokens.
- GPU recomendadas: no disponibles en la informacion; por tamano cabe en cualquier GPU consumer moderna (RTX 3060 en adelante) y en CPU.
- Cabe en GPU consumer: si, por tamano; sin benchmark publicado.
- Opciones de despliegue: `transformers>=5` (probado con 5.20.2), `torch`, `tokenizers`, `huggingface_hub`; el repo incluye pesos GGUF; tags de `text-embeddings-inference` y `endpoints_compatible`.
- Latencia y throughput: no disponibles; el ejemplo `example.py` se ejecuta en CPU, pero no se publican cifras de latencia ni de throughput, ni benchmark de CPU de telefono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (mmBERT-small action scorer) | 140,6M | limites por campo (goal 80, historial 255, pantalla 192) | Ranking de acciones UI Android | other | Hugging Face |
| jhu-clsp/mmBERT-small (base) | aprox. 140,6M | no disponible | Encoder de texto general | no disponible | Hugging Face |
| Repos anteriores del autor (invalidados) | no disponible | no disponible | Ranking de acciones UI Android | no disponible | Hugging Face (invalidados) |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada; la comparacion con los repositorios anteriores es cualitativa: el pipeline reparado obtiene 68,1% de top-1, mientras que el checkpoint antiguo, re-puntuado sobre el pipeline corregido, elegia una accion fija en cada pantalla y obtenia un 2,8%.

## Limitaciones y advertencias

- No es un agente visual: no procesa capturas de pantalla y no escribe texto para teclear.
- No esta validado para control desatendido ni para entornos sensibles a la seguridad.
- Resultado en vivo muy limitado: una sola tarea ("turn Wi-Fi off") con 1/1 en dos ensayos, y parte del trabajo lo hizo el controlador, no solo el ranker; ejecuciones previas con un bucle simple dieron 0/3 en tres tareas de prueba.
- Evaluacion offline unica y sobre un solo split, con seleccion de epoca por perdida de validacion (cifra ligeramente optimista); el split de test no se puntuo.
- Las puntuaciones solo son comparables dentro de un mismo conjunto de candidatas.
- Es imprescindible usar la ruta de puntuacion shared-prefix; con atencion ordinaria las puntuaciones difieren (hasta 2,9 en el ejemplo).
- Hueco de datos conocido: los controles deshabilitados no se guardaron como deshabilitados, por lo que la validacion offline incluye controles que un agente en vivo excluiria.
- Solo ingles; sin capacidades multilingues.
- Licencia "other" con seccion de procedencia y licencia; revisar las condiciones antes de uso comercial.
- Riesgo de alucinacion en el sentido de seleccion erronea de accion: el modelo puede elegir una accion fija cuando no corresponde (27% de los pasos frente a un 25% de objetivos fijos).
- Los repositorios anteriores del autor estan invalidados; no comparar sus cifras (81,05%, 75,67%) con las de este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sef1/android-ui-action-scorer-mmbert-small-v2-repaired
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Repositorio anterior invalidado: https://huggingface.co/sef1/android-ui-action-scorer-mmbert-small
- Repositorio de comparacion de historial invalidado: https://huggingface.co/sef1/android-ui-action-scorer-history-comparison
- Paper de AndroidControl (arXiv:2406.03679): https://arxiv.org/abs/2406.03679
- Paper referenciado (arXiv:2509.06888): https://arxiv.org/abs/2509.06888
- Codigo de referencia de entrenamiento: carpeta `reference_training/` del repositorio (rutas internas, no ejecutable tal cual)
- Script de puntuacion: `hopa_scorer.py` del repositorio
- Ejemplo de uso: `example.py` del repositorio
