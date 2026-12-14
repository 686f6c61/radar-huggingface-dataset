# rfi-irfos/dingir-ternary-gnn-poc

## Resumen

DINGIR Ternary-Weight GNN — Arm D es un checkpoint de investigación publicado por RFI-IRFOS que demuestra la aplicación de cuantización ternaria de pesos ({-1, 0, +1}) sobre una red neuronal de grafos (GNN) real denominada `KindomGNN`, el componente de predicción de enlaces del sistema DINGIR. El modelo opera sobre un grafo de entidades vivo con aproximadamente 40 tipos de nodo (países, entidades sancionadas, desastres, empresas y eventos geopolíticos) y emplea una GCN residual de dos capas con atención ponderada más una cabeza DistMult para predicción de enlaces tipados.

El checkpoint ternariza tres submódulos concretos (`embed`, `lin1` y `lin2`), que en conjunto cubren el 99,5% de la masa de parámetros, mientras mantiene en float32 los parámetros de atención, el embedding de relaciones y la puerta softplus de relación. Esta selección no es arbitraria: reproduce el brazo ganador de un barrido previo de 18 ejecuciones que midió el impacto de ternarizar cada submódulo sobre la calidad de ranking de relaciones.

Es relevante como evidencia empírica reproducible de que la cuantización ternaria estilo BitNet-b1.58 puede aplicarse a la mayor parte de los parámetros de una GNN en producción con una pérdida de calidad limitada en predicción de existencia de enlaces (test_auc medio de 0,6410 en tres semillas). No es una optimización de velocidad ni una arquitectura ternaria completa, y el autor lo declara explícitamente como prototipo de investigación, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GCN residual de 2 capas con atención ponderada (estilo GAT) y cabeza DistMult para predicción de enlaces tipados |
| Parametros totales | 1.641.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo sobre grafo, no sobre secuencias de texto) |
| Tipos de cuantizacion | Ternaria de solo pesos ({-1, 0, +1}) con escala absmean por tensor y umbral `tau = 0.05`; resto de parámetros en float32 |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 |
| Formato de pesos | `.pt` (PyTorch) con parámetros float32 entrenados; la ternarización se aplica en tiempo de forward, no hay export empaquetado de 2 bits |

## Arquitectura y entrenamiento

`KindomGNN` es una GCN de dos capas con atención ponderada sobre el grafo de entidades de DINGIR. La capa `lin1` (nn.Linear(94, 64)) fusiona características de nodo y la capa `lin2` (nn.Linear(64, 64)) constituye la segunda capa GCN; sobre ellas se sitúa una cabeza DistMult que puntúa relaciones tipadas. El modelo incluye además parámetros de atención estilo GAT (`att_src`, `att_dst`), un embedding de relaciones (`rel_embed`) y una puerta softplus de relación (`rel_gate`), todos ellos mantenidos en float32.

La cuantización ternaria se aplica por tensor con escala `gamma = mean(|w|)` y umbral `tau * gamma`; los pesos por debajo del umbral se redondean a 0 y el resto a `sign(w) * gamma`. El entrenamiento usa un estimador straight-through: el forward ve el valor ternarizado y los gradientes fluyen sin modificar al parámetro float32 subyacente. Los submódulos ternarizados son `embed` (nn.Embedding(50729, 32), 1.623.328 parámetros, el 98,9% del total), `lin1` y `lin2`; sus tensores `.weight` suman 1.633.568 de 1.641.632 parámetros (99,5%).

El checkpoint se entrenó el 2026-08-30 sobre Modal (16 GiB de RAM, 4 CPU) con tres semillas, contra el grafo de producción de DINGIR: 50.729 nodos y 482.850 aristas, de las cuales 214.162 son entrenables tras excluir 268.688 aristas tautológicas de tipo `EXPOSES`. El conjunto de test usa partición por hash con paso de mensajes restringido a aristas de entrenamiento (holdout topológico). La exclusión de `rel_embed` y `rel_gate` de la ternarización se justifica por un barrido previo de 18 ejecuciones que midió una caída del MRR de relación al ternarizarlos (0,5863 con solo el brazo D frente a 0,5664 añadiendo `rel_embed` y 0,5473 añadiendo `rel_gate`).

## Capacidades

- Predicción de existencia de enlaces (link prediction) sobre un grafo de entidades heterogéneo con unos 40 tipos de nodo.
- Predicción de enlaces tipados mediante la cabeza DistMult, con puntuación de relaciones y ranking de candidatos.
- Razonamiento sobre grafo de conocimiento: propagación de mensajes en dos capas con atención ponderada entre nodos origen y destino.
- Representación de entidades en un espacio de 32 dimensiones (tabla de embeddings de 50.729 entradas).
- Fusión de características de nodo de 94 dimensiones en representaciones de 64 dimensiones.
- Operación en inglés como único idioma declarado en la model card.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito; no es un modelo de lenguaje.

## Casos de uso

- Predicción de enlaces en grafos de conocimiento de compliance: dado el grafo de entidades sancionadas y empresas, el modelo puntúa la probabilidad de relación entre un nodo y otro, útil para priorizar revisiones manuales de vínculos no documentados.
- Enriquecimiento de grafos de inteligencia geopolítica: a partir de eventos, países y organizaciones ya presentes en el grafo, el modelo propone aristas candidatas que un analista puede validar antes de incorporarlas.
- Detección de vínculos corporativos opacos: con la ingesta de datos de SEC EDGAR integrada en el grafo, el modelo puede señalar relaciones potenciales entre entidades societarias para investigación posterior.
- Análisis de impacto de desastres: dado un nodo de desastre y los nodos de países, empresas y eventos conectados, el modelo estima enlaces plausibles que ayuden a construir cadenas de afectación.
- Prototipado de arquitecturas cuantizadas en entornos con restricciones de memoria: el checkpoint sirve como referencia reproducible para evaluar cuantización ternaria sobre GNN antes de comprometerse con un pipeline completo.
- Investigación académica sobre cuantización de GNN: al publicar métricas por semilla, la selección de submódulos y las exclusiones justificadas, permite replicar y comparar variantes de ternarización sobre el mismo grafo.
- Ranking de relaciones candidatas en sistemas de alerta temprana: la cabeza DistMult permite ordenar pares (entidad, relación, entidad) por plausibilidad, adecuado para generar colas de revisión en lugar de decisiones automáticas.

## Benchmarks y rendimiento

Resultados medidos en este checkpoint sobre el grafo de producción actual (50.729 nodos, 214.162 aristas entrenables), tres semillas:

| Semilla | test_auc | relation_mrr | Mejor época | Checkpoint incluido |
|---|---|---|---|---|
| 42 | 0,6461 | 0,5618 | 60 | sí (mejor test_auc) |
| 43 | 0,6330 | 0,5910 | 100 | no |
| 44 | 0,6439 | 0,5420 | 50 | no |
| Media | 0,6410 | 0,5649 | — | — |

Comparación con la línea base de producción (`reasoning_layer_gnn.pt`, float32 congelado, entrenado el 2026-08-28): test_auc de 0,7598 y relation_mrr de 0,8706. El autor advierte que la comparación no es directa porque el grafo de producción es anterior a un incremento del 25,6% en aristas por la ingesta de SEC EDGAR y AIS marítimo.

Comparación con el barrido original del brazo D (2026-08-29):

| | test_auc (media) | relation_mrr (media) | Aristas entrenables | Nodos |
|---|---|---|---|---|
| Barrido original, brazo D, semillas 42/43/44 | 0,6469 | 0,5863 | 113.737 | 50.861 |
| Esta ejecución, semillas 42/43/44 | 0,6410 | 0,5649 | 214.162 | 50.729 |
| Diferencia | -0,0059 | -0,0214 | +100.425 | -132 |

El test_auc se mantiene esencialmente plano dentro del ruido entre semillas; el relation_mrr muestra una caída modesta. El autor atribuye el descenso al crecimiento del grafo en aristas entrenables y deja abierta la observación de que el número de nodos sea ligeramente inferior.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; el checkpoint ocupa aproximadamente 6,5 MB en disco al almacenar los parámetros float32, y en memoria cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; el entrenamiento se realizó en Modal con 16 GiB de RAM y 4 CPU. Una GPU consumer de gama baja o incluso CPU es suficiente para inferencia sobre el grafo actual.
- Cabe en cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) y en CPU.
- Opciones de despliegue: no disponible; el autor indica que no se construyó un kernel de inferencia rápido ni un export empaquetado de 2 bits o int8, por lo que el modelo se ejecuta con PyTorch estándar aplicando la ternarización en tiempo de forward.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | test_auc / MRR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINGIR Ternary-Weight GNN — Arm D (este) | 1.641.632 | no aplica | 0,6410 / 0,5649 | cc-by-4.0 | Hugging Face |
| DINGIR `reasoning_layer_gnn.pt` (producción, float32) | no disponible | no aplica | 0,7598 / 0,8706 | no disponible | no público |
| Alternativas GNN de predicción de enlaces de propósito general | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de terceros con arquitectura, tamaño y tarea equivalentes en la documentación proporcionada.

## Limitaciones y advertencias

- Es un prototipo de investigación, no un modelo de producción; el propio autor lo declara así.
- No es una optimización de velocidad: la ternarización se aplica en tiempo de forward sobre parámetros float32 almacenados, sin kernel rápido ni formato empaquetado de 2 bits.
- No es una arquitectura ternaria completa: atención, embedding de relaciones y puerta de relación permanecen en float32.
- El checkpoint distribuido corresponde a la semilla 42; las semillas 43 y 44 se entrenaron y exportaron pero no se seleccionaron.
- Riesgo de alucinación estructural: las predicciones de enlaces son puntuaciones probabilísticas, no hechos verificados; requieren validación humana antes de cualquier uso analítico.
- Sesgos conocidos: no documentados en la información disponible; el grafo subyacente refleja la composición de las fuentes ingeridas (SEC EDGAR, AIS marítimo y datos geopolíticos), con los sesgos de cobertura que ello implica.
- Limitación de idioma: solo inglés declarado.
- Restricciones de licencia: cc-by-4.0 permite uso comercial con atribución, pero el modelo depende de un grafo de producción no distribuido, por lo que su reproducibilidad completa es limitada.
- La comparación con la línea base float32 de producción no es directa por diferencias en el grafo de entrenamiento; el autor no la presenta como evidencia concluyente sobre el coste de la ternarización.
- El número de nodos del grafo actual es ligeramente inferior al del barrido original (50.729 frente a 50.861), observación que el autor deja sin explicar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa de los resultados.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/rfi-irfos/dingir-ternary-gnn-poc)
- [Perfil del autor RFI-IRFOS en Hugging Face](https://huggingface.co/rfi-irfos)
- Referencias internas citadas en la model card, sin URL pública disponible: `intelligence/gnn_weight_ternary_experiment.py`, `intelligence/MEASUREMENTS.md`, `intelligence/ternary_quant.py`
