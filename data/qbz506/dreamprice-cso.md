# qbz506/dreamprice-cso

## Resumen

DreamPrice es un modelo del mundo (world model) aprendido para entornos de fijación de precios minoristas, desarrollado por Sharath Sathish (TechNektar) bajo el identificador `qbz506/dreamprice-cso`. No es un modelo de lenguaje: se trata de un RSSM (Recurrent State-Space Model) con backbone Mamba-2 y entrenamiento en tres fases al estilo DreamerV3, con posteriores desacoplados de tipo DRAMA. El objetivo es estimar demanda contrafactual ("¿qué demanda habría si el precio bajara un 5 %?") y optimizar políticas de precios mediante RL offline basado en imaginación.

El modelo tiene aproximadamente 22 millones de parámetros en su versión completa, se distribuye como un checkpoint de PyTorch (`step_0100000.pt`, tras 100 000 pasos de gradiente) con un tamaño de repositorio de 0,2 GB, y fue entrenado en unos 2,6 horas sobre una NVIDIA DGX Spark (GB10, 128 GB de memoria unificada). Es relevante porque combina un modelo de dinámica aprendido con identificación causal explícita de la elasticidad-precio (DML-PLIV con variable instrumental de Hausman), lo que permite separar la respuesta causal de la correlación espuria en datos de escáner de supermercado.

La contribución principal es la categoría de sopa enlatada (`cso`) del conjunto Dominick's Finer Foods, con unos 581 000 tuplas de entrenamiento. La licencia es CC-BY-NC-4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RSSM (world model) con backbone Mamba-2 SSM (d_model=512) y fallback GRU; posteriores desacoplados estilo DRAMA; entrenamiento en tres fases estilo DreamerV3 |
| Parametros totales | ~22M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de dinámica secuencial, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico, no lingüístico) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | checkpoint PyTorch (`step_0100000.pt`) |

Componentes internos detallados en la model card:

| Componente | Especificacion |
|---|---|
| Backbone | Mamba-2 SSM (d_model=512) con fallback GRU |
| Latente estocastico | 32 variables categoricas x 32 clases (z_dim=1024) |
| Posterior | DRAMA desacoplado: q(z_t \| x_t) |
| Decodificador de observacion | MLP de 3 capas: cat(h_t, z_t) -> obs_dim |
| Decodificador de demanda | Causal: theta * log(price) + MLP(z_t, store_features) |
| Ensemble de recompensa | 5 cabezas independientes, distribucional two-hot (255 bins) |
| Cabeza de continuacion | Lineal -> sigmoide |
| Pesimismo MOPO | r_pessimistic = r_mean - lambda_lcb * r_std |

## Arquitectura y entrenamiento

DreamPrice es un modelo del mundo recurrente de espacio de estados (RSSM) cuya transición se parametriza con Mamba-2 (d_model = 512), con un GRU como alternativa. El estado latente estocástico está formado por 32 variables categóricas de 32 clases cada una (z_dim = 1024). El posterior sigue el esquema desacoplado de DRAMA, q(z_t | x_t), y el decodificador de observación es un MLP de tres capas que toma la concatenación de h_t y z_t. El decodificador de demanda incorpora una forma funcional causal explícita, theta · log(price) + MLP(z_t, store_features), donde theta es la elasticidad-precio estimada y congelada durante el entrenamiento. La recompensa se modela con un ensemble de cinco cabezas con distribución two-hot de 255 bins, y la política se optimiza con pesimismo MOPO (r_mean − lambda_lcb · r_std) para mitigar el sesgo de extrapolación típico del RL offline.

La identificación causal se realiza con Hausman IV y DML-PLIV: el instrumento es la media de log(price) dejando fuera la propia tienda para el mismo UPC-semana, y la estimación usa DoubleML PLIV con random forest como learners de nuisance y cross-fitting en 5 folds. La elasticidad DML-PLIV resultante es −0,940 (SE = 0,006; IC 95 %: [−0,952, −0,928]), con un F de primera etapa de 23 381, muy por encima del umbral de 10 de Stock-Yogo. Los datos de entrenamiento provienen de Dominick's Finer Foods (Kilts Center, Universidad de Chicago), periodo septiembre de 1989 a mayo de 1997 (400 semanas), 93 tiendas, ~18 000 UPC y 29 categorías, con partición temporal: entrenamiento semanas 1-280, validación 281-340 y test 341-400. El entrenamiento completo duró unas 2,6 horas sobre una DGX Spark.

## Capacidades

- Estimación de demanda contrafactual: responde a preguntas del tipo "¿cuál sería la demanda si se recortara el precio un 5 %?".
- Predicción multi-horizonte con métricas publicadas hasta h = 25 (RMSE, MAE, WMAPE, NDR).
- Optimización de políticas de precios mediante RL offline basado en imaginación (actor-crítico sobre el modelo del mundo).
- Modelado de recompensa distribucional con ensemble de cinco cabezas y penalización de pesimismo MOPO.
- Identificación causal de la elasticidad-precio mediante variable instrumental (estructura de panel de Hausman).
- Estimación de incertidumbre epistémica a través de la dispersión del ensemble de recompensa.
- Abstracción de estado latente con 1024 dimensiones categóricas para representar el estado del entorno minorista.
- No soporta generación de texto, código, visión, audio ni tool calling: no es un modelo de lenguaje.

## Casos de uso

- Evaluación de escenarios de descuento: usar el decodificador de demanda para estimar el efecto de una bajada de precio del 5 % antes de lanzar una promoción, con la elasticidad causal (−0,940) congelada en el decodificador.
- Simulación de políticas de precios en categoría de sopa enlatada: entrenar y comparar políticas (cost-plus, matching competitivo, XGBoost estático, DQN, PPO, SAC) sobre el modelo del mundo antes de desplegarlas.
- Investigación académica en modelos del mundo aplicados a economía: reproducir el setup de DreamerV3 con Mamba-2 y posteriores DRAMA sobre datos de escáner públicos.
- Análisis de sensibilidad de demanda por tienda: condicionar el decodificador de demanda con `store_features` para estudiar heterogeneidad entre las 93 tiendas de Dominick's.
- Priorización de experimentos offline: usar las predicciones multi-horizonte (hasta h = 25) para decidir qué intervenciones de precio merecen un test en tienda.
- Formación y benchmarking de métodos de RL offline: el modelo publica retornos medios e IQM frente a DQN, PPO, SAC y XGBoost, útil como referencia para nuevas políticas.
- Auditoría de identificación causal: replicar el pipeline DML-PLIV con el instrumento leave-one-out para verificar la robustez de la elasticidad estimada.

## Benchmarks y rendimiento

Resultados de entrenamiento (100 000 pasos, DGX Spark):

| Metrica | Valor final |
|---|---|
| World Model ELBO | 22,44 |
| Reconstruction Loss | 0,001 |
| KL Divergence | 19,20 |
| Reward Prediction | 3,17 |
| Actor Return (mean) | 124,33 |
| Critic Loss | 2,50 |
| Tiempo de entrenamiento | ~2,6 horas |
| Hardware | NVIDIA DGX Spark (GB10, 128 GB memoria unificada) |

Calidad del modelo del mundo (validación):

| Metrica | h=1 | h=5 | h=10 | h=13 | h=25 |
|---|---|---|---|---|---|
| RMSE | 5,001 | 5,167 | 5,286 | 5,283 | 5,243 |
| MAE | 2,130 | 2,168 | 2,207 | 2,205 | 2,197 |
| WMAPE (%) | 71,7 | 72,3 | 72,6 | 72,6 | 72,4 |
| NDR(h) | 1,00 | 1,033 | 1,057 | 1,056 | 1,049 |

Comparativa de políticas:

| Metodo | Retorno medio | IQM |
|---|---|---|
| Cost-plus (25 %) | 54,8 | 54,8 |
| Static XGBoost | 87,2 | 85,6 |
| Competitive Matching | 42,1 | 41,5 |
| DQN | 68,9 | 65,2 |
| PPO | 76,4 | 72,8 |
| SAC | 82,3 | 79,6 |
| DreamPrice | 124,3 | 117,4 |

No se han publicado resultados de benchmarks estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, ya que DreamPrice no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~22M de parámetros en precisión completa el checkpoint ocupa del orden de decenas de MB (el repositorio completo pesa 0,2 GB), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican. El entrenamiento se realizó en una NVIDIA DGX Spark (GB10, 128 GB de memoria unificada); la inferencia es viable en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090 por el reducido tamaño del modelo.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con varios GB de VRAM; no se publican cifras exactas.
- Opciones de despliegue: PyTorch (framework declarado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo del mundo.
- Latencia y throughput: no disponibles. El único dato de tiempo es el entrenamiento completo (~2,6 horas para 100 000 pasos).

## Comparativa con modelos similares

No se dispone de una comparativa con otros modelos del mundo de precios minoristas en la información proporcionada. La model card únicamente compara políticas de decisión (cost-plus, XGBoost estático, competitive matching, DQN, PPO y SAC) evaluadas sobre el mismo modelo del mundo, cuyos resultados figuran en la sección de benchmarks. Para modelos comparables dentro de la familia DreamerV3/Dreamer, no hay datos disponibles en la búsqueda.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DreamPrice (qbz506/dreamprice-cso) | ~22M | no aplica | Retorno medio 124,3; IQM 117,4; RMSE h=1 5,001 | CC-BY-NC-4.0 | Hugging Face (3 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con datos de 1989-1997: las dinámicas minoristas modernas pueden diferir sustancialmente.
- Evaluación en una sola categoría (sopa enlatada); la transferencia entre categorías no está validada.
- Aprendizaje exclusivamente offline: no se ha probado ajuste fino online ni despliegue en tiempo real.
- La identificación causal depende de la estructura de panel del instrumento de Hausman; si esa estructura no se cumple en un nuevo entorno, la elasticidad estimada puede no ser válida.
- Licencia CC-BY-NC-4.0: prohíbe el uso comercial sin autorización del autor.
- La model card excluye explícitamente el despliegue directo en sistemas de precios de producción sin supervisión humana, las decisiones de precio autónomas en tiempo real y las categorías o entornos muy distintos de los datos de entrenamiento.
- El WMAPE se sitúa en torno al 72 % en todos los horizontes, lo que indica un error relativo alto en la predicción de demanda; conviene tratar las predicciones como orientativas.
- Repositorio con muy poca tracción (3 descargas, 0 likes) y sin pipeline declarado en Hugging Face: no hay garantía de mantenimiento ni de soporte.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de NLP ni usarse para tareas de texto, código o visión.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/qbz506/dreamprice-cso
- Dataset: https://huggingface.co/datasets/qbz506/dreamprice-dominicks-cso
- Código: https://github.com/SharathSPhD/dreamprice
- Demo: https://huggingface.co/spaces/qbz506/dreamprice-demo
- Wandb: https://wandb.ai/qbz506-technektar/dreamprice
- Resumen en lenguaje llano (TechNektar): https://www.technektar.com/research/dreamprice/
- TechNektar: https://www.technektar.com/
