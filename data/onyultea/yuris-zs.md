# ONYULTEA/YURIS-ZS

## Resumen

YURIS-ZS es una receta de inferencia zero-shot publicada por ONYULTEA (onyultea.kr) que combina las lecturas de varios modelos de pesos abiertos para producir decisiones estructuradas calibradas. No es un checkpoint con pesos propios: el repositorio de Hugging Face no contiene parámetros, sino la descripción del método, la configuración de fusión y los resultados de evaluación. El sistema responde tres tipos de decisión en el formato de una petición "System One": elección única con distribución de probabilidad completa (`choice`), sí/no con probabilidad (`noul`) y escala graduada con distribución (`score`).

La relevancia del trabajo está en su enfoque de calibración sin entrenamiento: ningún modelo se ajusta ni se modifica, y la fusión se construye mediante suma ponderada de log-probabilidades, rotación de opciones, lecturas en inglés y coreano, y correcciones de calibración sin etiquetas (PMI contra el prompt de solo pregunta y eliminación parcial de la media por grupo). Sobre el split `test` del dataset LocalLLaMA/typed-decisions (400 casos, 2.000 decisiones) reporta una exactitud de 0,7970 con un ECE de 0,0335, lo que indica una calibración notable para un método que no entrena.

El proyecto se apoya en seis modelos base de terceros usados tal cual se publicaron bajo Apache-2.0, entre ellos Qwen3.8-27B como componente principal y Qwen4-35B-A3B. La receta está pre-registrada con hashes de ficheros y un registro de selección de unos treinta hiperparámetros, aunque el autor declara explícitamente que la estructura se exploró sobre los primeros 200 casos de `test` antes de la ejecución final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: receta de inferencia sobre modelos transformer de terceros (no hay checkpoint propio) |
| Parametros totales | No disponible (depende de los componentes; el mayor es Qwen3.8-27B) |
| Parametros activos | No disponible (Qwen4-35B-A3B es MoE, pero no se detalla su número de activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y coreano (lecturas en ambos idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica: el repositorio solo contiene model card y resultados; no hay pesos |

## Arquitectura y entrenamiento

YURIS-ZS no entrena ni ajusta ningún modelo. Cada decisión se puntúa como una suma ponderada de log-probabilidades y la respuesta es el primer máximo (argmax). El pipeline tiene tres etapas: primero, cada modelo componente se lee de varias formas (vistas de prompt con y sin plantilla de razonamiento, en inglés y coreano; promedio por rotación de opciones, rotando las opciones y devolviendo las probabilidades a su posición original; lectura directa de log-probabilidad del marcador de respuesta; y dos lecturas muestreadas en modo razonamiento). Segundo, se aplica una fusión por tipo de decisión con pesos propios para cada lectura y compuertas sobre el margen top-2 de la puntuación acumulada. Tercero, se aplica calibración sin etiquetas: corrección de prior condicional a la pregunta mediante PMI contra el prompt de solo pregunta, eliminación parcial de la media por grupo y una temperatura de salida.

Los pesos, compuertas, constantes de calibración y temperatura se seleccionaron sobre el split `train` (1.200 casos) con una regla pre-registrada y hashes de ficheros: en cada bloque de 300 casos, los primeros 150 seleccionan y los últimos 150 validan, añadiendo componentes de uno en uno en orden fijo. El autor reconoce que la estructura de la receta y la lista de candidatos se exploraron sobre los primeros 200 casos de `test` antes de esa ejecución, por lo que el diseño no fue ciego a `test`, aunque los pesos enviados no usan etiquetas de `test`. Los prompts y el código no se publican; sí las predicciones, la configuración y el registro de pre-registro.

## Capacidades

- Clasificación zero-shot con salida probabilística calibrada en tres formatos: elección única con distribución completa, sí/no con probabilidad y escala graduada con distribución.
- Fusión de lecturas de múltiples modelos de pesos abiertos sin modificar sus pesos.
- Lectura bilingüe inglés-coreano de los mismos prompts.
- Modo razonamiento (lecturas muestreadas con plantilla de razonamiento) como una de las vistas de cada componente.
- Rotación de opciones para reducir el sesgo posicional en tareas de elección.
- Calibración sin etiquetas mediante PMI y normalización por grupo, orientada a métricas probabilísticas (Brier, ECE, KL).
- No soporta generación de texto libre, tool calling, agentes ni visión: el alcance es exclusivamente la decisión estructurada.

## Casos de uso

- Moderación de contenido con umbral probabilístico: la salida `noul` con probabilidad calibrada permite fijar umbrales operativos ajustables y auditar el ECE del sistema antes de desplegarlo en producción.
- Enrutado de tickets de soporte: la salida `choice` con distribución completa permite asignar cada consulta a una categoría y, cuando la distribución es plana, derivarla a revisión humana en lugar de forzar una etiqueta.
- Encuestas y escalas Likert automatizadas: la salida `score` con distribución graduada encaja en la codificación de respuestas abiertas en escalas de 1 a 5 o 1 a 7 con incertidumbre explícita.
- Evaluación A/B de proveedores de modelos: al leer varios modelos de pesos abiertos con la misma receta, sirve como banco de pruebas para comparar su calibración en una tarea concreta antes de comprometerse con uno.
- Sistemas de decisión con requisito de calibración: entornos donde importa más la probabilidad reportada que la etiqueta (riesgo crediticio simple, triaje, priorización) y donde un ECE bajo es un requisito contractual.
- Investigación en ensembles y calibración: la configuración pública (`selection.json`, `STAGES.md`, `prereg/`) permite reproducir la selección de hiperparámetros y estudiar técnicas de fusión sin entrenamiento.
- Clasificación multilingüe inglés-coreano: útil para pipelines que ya operan en ambos idiomas y quieren una única receta de decisión en lugar de dos clasificadores separados.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre LocalLLaMA/typed-decisions, split `test` (400 casos, 2.000 decisiones), autoevaluados con su reimplementación de la regla de referencia del benchmark (argmax del primer máximo, ECE con 10 bins de igual anchura). El re-scoring por parte de los mantenedores del dataset está pendiente a fecha de la model card.

| Metrica | Valor |
|---|---|
| Exactitud | 0,7970 (1.594 / 2.000) |
| KL respecto al gold | 0,4823 |
| Brier | 0,1336 |
| ECE (10 bins) | 0,0335 |

Desglose por tipo de decisión:

| Tipo | Exactitud | Aciertos / total |
|---|---|---|
| `choice` | 0,7483 | 449 / 600 |
| `noul` | 0,8650 | 519 / 600 |
| `score` | 0,7825 | 626 / 800 |

No se han publicado resultados comparativos frente a modelos individuales ni frente a otras recetas en la información disponible, por lo que no es posible establecer una comparación de rendimiento con alternativas.

## Requisitos de hardware

- El autor reporta una RTX 3090 (24 GB) para ejecutar la receta completa, con unas 7 GPU-horas para todo el split `test` (2.000 decisiones), lo que equivale a unos 12,7 segundos por decisión en modo batch; no es una cifra de latencia por petición.
- Al leer simultáneamente varios modelos, entre ellos uno de 27B y otro MoE de 35B, el requisito real de VRAM depende de cómo se sirvan los componentes: en una sola GPU de 24 GB solo es viable con cuantización agresiva o carga secuencial de modelos.
- GPU recomendadas: A100 80 GB o H100 para servir varios componentes en paralelo sin cuantizar; RTX 4090 (24 GB) o RTX 3090 (24 GB) para ejecución secuencial o cuantizada.
- Cabe en GPU de consumo (3090/4090) según la cifra del autor, pero con la salvedad de la carga secuencial de componentes.
- Opciones de despliegue: los componentes son modelos de pesos abiertos, por lo que se pueden servir con vLLM, TGI, llama.cpp u Ollama; la receta de fusión en sí no se distribuye como código, solo como configuración y predicciones.
- Throughput y latencia por petición: no disponibles; la única cifra publicada es el tiempo batch amortizado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de modelos individuales ni de otras recetas de ensemble sobre el mismo benchmark, y YURIS-ZS no es un checkpoint comparable en parámetros, contexto o licencia con un modelo generativo al uso.

| Criterio | YURIS-ZS | Modelo individual (p. ej. Qwen3.8-27B) |
|---|---|---|
| Naturaleza | Receta de fusión sin pesos propios | Checkpoint con pesos |
| Parámetros | No aplica | 27B (según el nombre del componente) |
| Contexto | No disponible | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 (según la model card) |
| Pesos publicados | No | Sí |
| Código y prompts | No publicados | No aplica |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código: no se puede ejecutar la receta tal cual sin reimplementar el pipeline a partir de la descripción y de `selection.json`.
- La evaluación es autoevaluada con una reimplementación propia de la regla del benchmark; el re-scoring por los mantenedores del dataset está pendiente, por lo que las cifras deben tratarse como provisionales.
- El autor declara que la estructura de la receta se exploró sobre los primeros 200 casos de `test`, lo que introduce riesgo de sobreajuste al conjunto de evaluación y limita la validez de la exactitud reportada como estimación generalizable.
- Solo cubre inglés y coreano; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- El alcance es exclusivamente de decisión estructurada: no genera texto libre, no soporta tool calling ni flujos de agente, y no tiene capacidades de visión o audio.
- La calibración depende de la disponibilidad de log-probabilidades de los modelos componentes; APIs que no las exponen no pueden usarse como lectores.
- Riesgo de alucinación estructural: al forzar una elección entre opciones, el sistema siempre devuelve una respuesta aunque ninguna opción sea adecuada; la distribución de probabilidad es la única señal de abstención.
- La licencia Apache-2.0 cubre el material publicado, pero cada modelo componente conserva su propia licencia y condiciones de uso; el despliegue comercial debe verificarlas por separado.
- Los sesgos de los modelos componentes (idioma, dominio, posición de las opciones) se propagan a la decisión final; la rotación de opciones mitiga el sesgo posicional, pero no lo elimina.
- No hay información sobre latencia por petición ni sobre comportamiento bajo carga concurrente, datos necesarios para dimensionar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ONYULTEA/YURIS-ZS
- Dataset con predicciones y configuración: https://huggingface.co/datasets/ONYULTEA/yuris-zs-typed-decisions
- Dataset de evaluación: LocalLLaMA/typed-decisions (referenciado en la model card; no se proporciona URL directa)
- Sitio del autor: https://onyultea.kr
- Discusión de re-scoring en el dataset: discusión #93 de LocalLLaMA/typed-decisions (referenciada, sin URL directa)
