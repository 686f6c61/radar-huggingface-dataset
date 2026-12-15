# nsaroiu/mtg-deck-completion

## Resumen

MTG Commander Deck Completion es un sistema de recomendación de cartas para el formato Commander (EDH) de Magic: The Gathering, desarrollado por el usuario nsaroiu. A partir de un comandante y, opcionalmente, de una lista parcial, el modelo sugiere las cartas restantes que completan el mazo. No es un modelo de lenguaje generativo, sino un recomendador neuronal entrenado sobre 189.108 listas públicas reales extraídas de Moxfield (dataset nsaroiu/moxfield-dump).

La arquitectura combina embeddings híbridos por carta (vector aprendido + MLP sobre características estructuradas + embedding semántico del texto oracle) con un encoder invariante a permutaciones que trata el mazo como un conjunto no ordenado. En producción, la inferencia se realiza mediante un ensamblado de dos checkpoints especializados (sinergia y relleno de staples) más una pasada opcional de poda, todos compartiendo el mismo vocabulario de cartas.

Su relevancia radica en que resuelve un problema de recomendación de conjuntos con vocabulario cerrado y restricciones de legalidad (identidad de color), y demuestra generalización a comandantes no vistos en entrenamiento mediante representaciones basadas en contenido. El repositorio ocupa 0,2 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder invariante a permutaciones (set transformer con self-attention y DeepSets con mean-pool) sobre embeddings híbridos por carta; puntuación por producto escalar con pesos atados (estilo word2vec) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre conjuntos de cartas, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch .pt) |
| Idiomas soportados | no disponible (dominio específico: nombres de cartas y texto oracle de MTG) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt); archivos auxiliares tokenizer.json, tokenizer_text_embeddings.npy, card_tiers.json |

## Arquitectura y entrenamiento

Cada carta recibe un embedding híbrido: un vector aprendido por carta, sumado a la salida de un MLP pequeño sobre características estructuradas (identidad de color, coste de maná, tipo, keywords) y a un embedding semántico de frase calculado sobre su texto oracle. Este diseño permite que cartas poco frecuentes en entrenamiento partan de una representación significativa en lugar de una casi aleatoria. El mazo se modela como un conjunto no ordenado: un encoder invariante a permutaciones (mean-pool o self-attention) agrega las cartas conocidas y el comandante en un único vector, que se puntúa contra el vocabulario completo de cartas mediante un producto escalar con pesos atados.

El entrenamiento se realizó sobre 189.108 listas públicas de Commander de Moxfield. La inferencia en producción es un ensamblado de dos checkpoints especializados, ya que un único modelo y función de pérdida tradeaba reconocimiento de staples frente a ranking de sinergia: una fase de sinergia (set_transformer_softmax_checkpoint.pt, encoder con self-attention) que genera de forma iterativa y se recondiciona sobre sus propias elecciones previas; una fase de relleno de staples (deepsets_softmax_checkpoint.pt, encoder mean-pool) que completa staples casi universales (Sol Ring, Command Tower, etc.) hasta un recuento objetivo realista; y una pasada opcional de poda (prune_checkpoint_inject_lowdensity.pt), un discriminador separado que repuntúa el mazo ensamblado y elimina las cartas de peor ajuste. No se especifica en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO (no aplica a este tipo de modelo).

## Capacidades

- Recomendación de cartas para completar mazos de Commander a partir de un comandante y una lista parcial opcional.
- Soporte de comandantes asociados (partner commanders), mediante el parámetro repetible `--commander`.
- Generación iterativa de la fase de sinergia con control de tamaño de bloque (`--chunk-size`) y temperatura (`--temperature`).
- Clasificación de cartas por tiers (staple, mid-tier, long-tail) mediante card_tiers.json.
- Generalización a comandantes nunca vistos en entrenamiento gracias a los embeddings basados en contenido (Recall@50 de 0,29 a 0,44 en el split held-out-commander).
- Filtrado determinista de legalidad por identidad de color (`legal_mask` en training/complete_deck.py).
- Pasada de poda opcional para repuntuar y recortar el mazo ensamblado.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso en el sentido habitual.

## Casos de uso

- Asistencia a jugadores noveles de Commander: dado un comandante, el modelo devuelve una lista inicial de 20 cartas candidatas con puntuación y fuente (sinergia o staple), lo que reduce la barrera de entrada al formato.
- Herramientas web de construcción de mazos: el ensamblado puede integrarse en una interfaz que muestre sugerencias en tiempo real mientras el usuario edita la lista, aprovechando la fase de sinergia para piezas de combo y la de relleno para staples.
- Análisis de mazos existentes: la pasada de poda repuntúa un mazo ya construido y señala las cartas de peor ajuste, útil para revisiones de listas antes de torneos.
- Generación de mazos temáticos o de presupuesto: combinando el tier de cada carta (staple/mid-tier/long-tail) con el ranking de sinergia se pueden filtrar sugerencias por rango de popularidad o coste.
- Investigación en sistemas de recomendación de conjuntos: el código de entrenamiento y evaluación (github.com/nsaroiu/mtg-deck-completion) sirve como referencia reproducible para problemas de recomendación con vocabulario cerrado y restricciones de legalidad.
- Evaluación de generalización a ítems fríos: el split held-out-commander permite medir cómo rinden los embeddings híbridos sobre entidades nunca vistas, un caso relevante para sistemas de recomendación en dominios con catálogo en expansión.
- Integración en pipelines de datos de Moxfield: el modelo puede puntuar listas nuevas y detectar inconsistencias o cartas atípicas respecto a los patrones aprendidos.

## Benchmarks y rendimiento

Resultados de evaluación en el split de validación del checkpoint de reconocimiento de staples (Recall@50 / Precision@50 / MRR según el ratio de máscara, donde un ratio bajo indica mazo casi completo y uno alto mazo casi vacío):

| Ratio de máscara | Recall@50 | Precision@50 | MRR |
|---|---|---|---|
| 0,1 (mazo casi completo) | 0,57 | 0,10 | 0,121 |
| 0,5 | 0,48 | 0,40 | 0,066 |
| 0,9 (mazo casi vacío) | 0,36 | 0,54 | 0,045 |

En el split held-out-commander (comandantes nunca vistos en entrenamiento), el Recall@50 se sitúa entre 0,29 y 0,44 en el mismo rango de ratios, por encima del azar. El desglose completo por tier de popularidad de carta y las métricas propias de los checkpoints de sinergia y poda están en la salida de evaluación del repositorio de GitHub. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 0,2 GB, por lo que los checkpoints y archivos auxiliares caben holgadamente en memoria de cualquier GPU consumer.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,2 GB), es previsible que quepa en GPUs con 4-8 GB de VRAM, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible; el código incluye `pick_device()` para seleccionar dispositivo automáticamente (CPU o GPU).
- Cabe en GPU consumer: sí, con alta probabilidad dado el tamaño del repositorio, aunque no se especifica un modelo concreto.
- Opciones de despliegue: no hay paquete pip independiente; la carga requiere el tokenizer y el código de modelo del repositorio de GitHub (`tokenizer/` y `training/`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). Existe una CLI en `training/ensemble.py` y un script de especialista único en `training/complete_deck.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información proporcionada. Se trata de un recomendador específico de dominio (MTG Commander) sin alternativas identificadas en la búsqueda web disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nsaroiu/mtg-deck-completion | no disponible | no aplica | Recall@50 0,36-0,57 (validación) | MIT | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El ranking de staples es impreciso en contextos casi vacíos: el modelo reconoce con seguridad que un staple pertenece (aproximadamente 90 % de precisión cuando predice uno) mucho antes de ordenar con fiabilidad qué staple concreto es el objetivo; la fase de relleno del ensamblado existe precisamente para paliar esto.
- La legalidad por identidad de color no se aprende: se impone como post-filtro determinista (`legal_mask` en training/complete_deck.py); usar los logits en bruto sin ese filtro puede producir sugerencias ilegales.
- No hay paquete pip independiente: la inferencia exige clonar el repositorio de GitHub y disponer de `tokenizer/` y `training/`.
- El pipeline de recolección de datos de Moxfield y la interfaz web construida sobre el modelo no son públicos.
- El modelo está entrenado exclusivamente con listas de Commander de Moxfield, por lo que puede reflejar sesgos de esa comunidad (popularidad de ciertos arquetipos, comandantes y staples) y no cubre otros formatos de MTG.
- Riesgo de alucinación en el sentido de recomendar cartas poco adecuadas para comandantes raros: la evaluación held-out-commander muestra Recall@50 de 0,29-0,44, inferior al rendimiento sobre comandantes vistos en entrenamiento.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de Moxfield subyacentes.
- No se dispone de información sobre idiomas, cuantización ni latencia, lo que limita la planificación de despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nsaroiu/mtg-deck-completion
- Dataset de entrenamiento: https://huggingface.co/datasets/nsaroiu/moxfield-dump
- Código de entrenamiento y evaluación: https://github.com/nsaroiu/mtg-deck-completion
- Moxfield (fuente de las listas): https://moxfield.com
