# Phoenix-ATLAS-RELIC/atlas-relic-mib-circuits

## Resumen

ATLAS-RELIC es un conjunto de artefactos de interpretabilidad mecanística, no un modelo de lenguaje generativo. Lo publica el investigador independiente Phoenix-ATLAS-RELIC bajo el paraguas del benchmark MIB (Mechanistic Interpretability Benchmark, arXiv:2504.13151) y contiene las localizaciones de circuitos para la pista 1 del benchmark (Circuit Localization). Cada artefacto es un fichero `importances.pt` que describe un grafo de atribución sobre las aristas de atención y MLP de un modelo base concreto, listo para cargarse con la librería oficial `eap.graph.Graph.from_pt()`.

El repositorio cubre las 12 celdas (modelo x tarea) del benchmark: los modelos `gpt2`, `qwen2.5`, `gemma2` y `llama3`, y las tareas `ioi`, `mcqa`, `arithmetic-addition`, `arithmetic-subtraction`, `arc-easy` y `arc-challenge`. Según la model card, el método de reconstrucción es determinista y en forma cerrada, sin descenso de gradiente, sin SAEs ni transcoders, sin semillas aleatorias y sin ajuste sobre validación; el procedimiento exacto se mantiene reservado a la espera de revisión por pares.

La relevancia es doble: por un lado, ofrece una cobertura completa del benchmark con métricas declaradas que superan la referencia publicada (EAP-IG-inputs) en 11 de 12 celdas; por otro, el hecho de que el método no sea auditable públicamente exige tratar los resultados con cautela hasta que se produzca una verificación independiente. El tamaño del repositorio es de 0,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; son grafos de atribución (aristas nodo origen -> nodo destino) sobre modelos transformer subyacentes |
| Parametros totales | No disponible (depende del modelo base de cada celda: gpt2, qwen2.5, gemma2, llama3) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los artefactos son ficheros PyTorch `.pt`, no pesos cuantizables) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`importances.pt`), compatible con `eap.graph.Graph.from_pt()` |

## Arquitectura y entrenamiento

El artefacto no contiene pesos de un modelo neuronal, sino una estructura de grafo con seis campos (`cfg`, `src_nodes`, `dst_nodes`, `edges_scores`, `edges_in_graph`, `nodes_in_graph`) que codifica la importancia de cada arista del modelo base para la tarea objetivo. El número de aristas varía por celda: 32.491 para `gpt2`, 179.749 para `qwen2.5`, 74.218 para `gemma2` y 1.592.881 para `llama3`.

Según la model card, la descomposición estructural es determinista y en forma cerrada sobre los pesos nativos del modelo, evaluada sobre el split de entrenamiento de la tarea. No se emplean gradientes, máscaras entrenadas, modelos sustitutos (SAEs, transcoders, probes), semillas aleatorias ni ajuste sobre validación. El método exacto de reconstrucción no se publica; el autor lo describe como "withheld pending expert review". Los artefactos se entregan en el formato estándar del benchmark para que cualquier tercero pueda puntuarlos en el split de test privado con el código oficial de `hannamw/MIB-circuit-track`.

Una nota de reproducibilidad relevante: en el commit `b759df34` del repositorio oficial, `run_evaluation.py` parsea `--ablation` en los nombres de fichero de salida pero omite `intervention=args.ablation` en `evaluate_area_under_curve`, por lo que ejecuta el patching contrafactual por defecto. Todas las puntuaciones reportadas usan ese modo `patching`.

## Capacidades

- Localización de circuitos mecanísticos en cuatro modelos base (`gpt2`, `qwen2.5`, `gemma2`, `llama3`) y seis tareas (`ioi`, `mcqa`, `arithmetic-addition`, `arithmetic-subtraction`, `arc-easy`, `arc-challenge`).
- Cobertura completa: 12 de 12 celdas del Track 1 del benchmark MIB.
- Salida en formato estándar EAP: cada celda es un `importances.pt` cargable con `eap.graph.Graph.from_pt()` sin código de evaluación personalizado.
- Puntuación a nivel de arista (edge-level) con métricas CMD (lower es mejor) y CPR (higher es mejor).
- No genera texto, no razona, no ejecuta código ni soporta tool calling: es un instrumento de análisis, no un modelo de inferencia.
- Complemento en Track 2 (Causal Variable Localization, 26/26 celdas) publicado en el repositorio hermano `atlas-relic-mib-causal`.

## Casos de uso

- Auditoría de circuitos en GPT-2: cargar `ioi_gpt2/importances.pt` para reproducir el análisis del circuito de la tarea IOI y contrastar la atribución con implementaciones EAP-IG de referencia.
- Investigación en interpretabilidad comparada: usar las doce celdas para estudiar cómo cambia la estructura del circuito entre arquitecturas (GPT-2 frente a Qwen 2.5, Gemma 2 y Llama 3) sobre la misma tarea.
- Evaluación de métodos de atribución: servir como baseline adicional en experimentos que comparen EAP, EAP-IG, AtP* u otros métodos de localización de circuitos, dado que las métricas están reportadas sobre el split público de test.
- Docencia y formación: el formato estándar y la API de carga (`Graph.from_pt`) permiten usar los artefactos en cursos prácticos de interpretabilidad mecanística sin necesidad de reentrenar nada.
- Reproducción de resultados publicados: ejecutar `run_evaluation.py` con `--split test --level edge --ablation patching` sobre los ficheros del repositorio para verificar las cifras declaradas (CMD medio 0,0226, CPR medio 1,6044).
- Análisis de robustez entre tareas: comparar los circuitos de `arc-easy` y `arc-challenge` en Llama 3 para estudiar si la dificultad de la tarea se refleja en una mayor dispersión de aristas relevantes.
- Punto de partida para ablaciones dirigidas: usar los grafos como hipótesis de partida en experimentos de ablación o patching sobre los modelos base, siempre validando previamente en el split público.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split público de test no visto (12/12 celdas). CMD menor es mejor; CPR mayor es mejor.

| Celda | Modelo | Aristas | Test CMD | Test CPR |
|---|---|---:|---:|---:|
| `ioi_gpt2` | gpt2 | 32.491 | 0,0126 | 1,9086 |
| `ioi_qwen2.5` | qwen2.5 | 179.749 | 0,0060 | 1,7189 |
| `ioi_gemma2` | gemma2 | 74.218 | 0,0143 | 3,4826 |
| `ioi_llama3` | llama3 | 1.592.881 | 0,0071 | 1,7218 |
| `mcqa_qwen2.5` | qwen2.5 | 179.749 | 0,0478 | 1,2870 |
| `mcqa_gemma2` | gemma2 | 74.218 | 0,0206 | 1,7353 |
| `mcqa_llama3` | llama3 | 1.592.881 | 0,0238 | 0,9448 |
| `arithmetic-addition_llama3` | llama3 | 1.592.881 | 0,0040 | 1,0368 |
| `arithmetic-subtraction_llama3` | llama3 | 1.592.881 | 0,0039 | 1,0238 |
| `arc-easy_gemma2` | gemma2 | 74.218 | 0,0215 | 1,9507 |
| `arc-easy_llama3` | llama3 | 1.592.881 | 0,0565 | 1,1973 |
| `arc-challenge_llama3` | llama3 | 1.592.881 | 0,0531 | 1,2456 |
| **Media (12/12)** | 4 modelos | — | **0,0226** | **1,6044** |

Comparación declarada frente a la referencia publicada número 1 del Track 1 (`EAP-IG-inputs`: CMD 0,0625, CPR 1,4458): la media de CMD en test público es un 63,8 % inferior, con un balance de 11 victorias, 1 empate y 0 derrotas entre las doce celdas. Estas cifras son declaraciones del autor y no consta verificación independiente en la información disponible.

## Requisitos de hardware

- Los artefactos pesan en total 0,1 GB; cualquier equipo con Python y PyTorch puede cargarlos.
- Para cargar y manipular los grafos basta con CPU y unos pocos GB de RAM; el modelo base solo se necesita si se va a ejecutar la evaluación con `hannamw/MIB-circuit-track`.
- Evaluación completa: requiere cargar el modelo base correspondiente (`gpt2`, `qwen2.5`, `gemma2` o `llama3`) y ejecutar patching contrafactual sobre el split de test. GPU recomendada: A100 o H100 para Llama 3 y Gemma 2; una RTX 4090 puede ser suficiente para GPT-2 y Qwen 2.5 en precisión reducida, aunque no hay cifras de VRAM ni de latencia publicadas.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el flujo es `pip install` del repositorio `hannamw/MIB-circuit-track`, `eap.graph.Graph.from_pt()` y `run_evaluation.py`.
- Throughput y latencia: no disponibles.

## Comparativa con modelos similares

| Criterio | ATLAS-RELIC (Track 1) | EAP-IG-inputs (referencia MIB) | ACDC / AtP* (métodos clásicos) |
|---|---|---|---|
| Tipo | Artefactos de localización de circuitos | Artefactos de localización de circuitos | Algoritmos de descubrimiento de circuitos |
| Cobertura | 12/12 celdas | Referencia publicada del benchmark | Cobertura variable según implementación |
| CMD medio (test público) | 0,0226 (declarado) | 0,0625 | No disponible en la información |
| CPR medio (test público) | 1,6044 (declarado) | 1,4458 | No disponible en la información |
| Método auditable | No (reservado a revisión) | Sí (publicado) | Sí (publicado) |
| Licencia | Apache 2.0 | Según repositorio del benchmark | Según implementación |
| Disponibilidad | Hugging Face | Repositorio MIB | Repositorios académicos |

## Limitaciones y advertencias

- El método de reconstrucción no se publica; los resultados no son reproducibles de forma independiente más allá de volver a puntuar los artefactos ya generados.
- Las métricas son declaraciones del autor; no consta verificación por terceros en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la señal de validación comunitaria.
- No es un modelo de lenguaje: no genera texto, no responde a prompts ni soporta tool calling; usarlo como tal sería un error de categoría.
- La nota de reproducibilidad sobre `run_evaluation.py@b759df34` implica que las cifras reportadas asumen patching contrafactual por defecto; comparaciones con otras configuraciones de ablación pueden no ser directamente equiparables.
- El correo de contacto es una cuenta personal de Gmail y el autor se identifica como investigador independiente; conviene contrastar cualquier uso en producción con revisión experta.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero no otorga derechos sobre los modelos base subyacentes (GPT-2, Qwen 2.5, Gemma 2, Llama 3), cuyas licencias son independientes y, en el caso de Llama 3, restrictivas.
- No hay información sobre sesgos, alucinación o cobertura idiomática porque el artefacto no realiza inferencia lingüística.

## Enlaces

- Repositorio Hugging Face (Track 1): https://huggingface.co/Phoenix-ATLAS-RELIC/atlas-relic-mib-circuits
- Repositorio hermano (Track 2, Causal Variable Localization): https://huggingface.co/Phoenix-ATLAS-RELIC/atlas-relic-mib-causal
- Benchmark MIB (paper): https://arxiv.org/abs/2504.13151
- Repositorio oficial del benchmark: https://github.com/hannamw/MIB-circuit-track
- Contacto del autor: Phoenix.ATLAS.RELIC@gmail.com
