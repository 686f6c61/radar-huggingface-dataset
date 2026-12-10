# RhizomeResearch/tabpfn-v3-classifier-ood

## Resumen

tabpfn-v3-classifier-ood es una conversion a JAX/Equinox de los pesos del checkpoint clasificador especializado en datos fuera de distribucion (out-of-distribution, OOD) de TabPFN-3, el modelo fundacional tabular de Prior Labs. TabPFN-3 es un transformer que resuelve tareas de clasificacion y regresion sobre una tabla nueva mediante aprendizaje en contexto (in-context learning): en un unico paso forward, sin entrenamiento por gradiente, sin ajuste de hiperparametros y sin necesidad de reentrenar. Esta variante concreta esta afinada para rendir mejor cuando los datos de test difieren de la distribucion de entrenamiento, un escenario habitual en produccion.

La publicacion la firma RhizomeResearch como parte de Meristax, una biblioteca de modelos multimodales en JAX/Equinox. No es un release oficial de los autores originales de TabPFN-3: es una conversion independiente de los pesos, que conserva la licencia upstream. El checkpoint contiene 53.153.136 parametros (unos 53 millones) y el repositorio ocupa aproximadamente 0,2 GB.

Es relevante porque permite usar TabPFN-3 dentro del ecosistema JAX, con pesos en safetensors y verificacion de integridad por SHA-256, algo que hasta ahora solo estaba disponible en el formato original del upstream. Para equipos que ya trabajan con JAX y necesitan clasificacion tabular sin entrenamiento, esta conversion elimina la friccion de integrar un modelo PyTorch/Equimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (TabPFN-3), aprendizaje en contexto |
| Parametros totales | 53.153.136 (unos 53 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | tabpfn-3-license-v1.0 (TABPFN-3 License v1.0, licencia upstream) |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Modalidad | tabular |
| Libreria | meristax |
| Tamano del repositorio | 0,2 GB |
| Modelo base | Prior-Labs/tabpfn_3 |

## Arquitectura y entrenamiento

TabPFN-3 es un transformer disenado para clasificacion y regresion tabular mediante in-context learning. En lugar de ajustar parametros sobre la tabla objetivo, el modelo recibe el conjunto de entrenamiento como contexto dentro del propio forward pass y predice sobre las filas de test en una sola pasada. Esta variante `classifier_ood` es el checkpoint especializado en escenarios fuera de distribucion; el repositorio upstream incluye tambien variantes para clasificacion binaria, multiclase, datos de tamano medio y series temporales.

Los pesos se han convertido desde el archivo original de Equimo 1.1.1-a6 (`tabpfn-v3-classifier-v3_20260506_ood.ckpt`) al layout de parametros JAX/Equinox de Meristax, y se almacenan en safetensors. La conversion verifica la integridad del archivo de origen mediante SHA-256 (`db96b45bdf895149fc638934b87c47eebb2476fbcbc32d23c37a05d5908535f6`). En cuanto a los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO), la informacion disponible no los documenta; el autor remite al informe tecnico de TabPFN-3 (arXiv 2605.13986) para esos datos.

## Capacidades

- Clasificacion tabular en un unico forward pass, sin entrenamiento por gradiente ni ajuste de hiperparametros.
- Aprendizaje en contexto: el conjunto de entrenamiento se pasa como contexto en la propia inferencia.
- Especializacion en datos fuera de distribucion (OOD), pensada para escenarios donde la distribucion de test difiere de la de entrenamiento.
- Uso via API de Meristax: `tabpfn_v3_classifier_ood(pretrained=True)` o `meristax.from_pretrained(...)`.
- Toma un ejemplo no batcheado; el batching se realiza con `jax.vmap`.
- Carga con verificacion de digest SHA-256 de cada archivo descargado.
- Soporte de `dtype=` y `device=` para cargar en otra precision o en acelerador.
- No es un modelo linguistico: no genera texto ni soporta tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Clasificacion tabular en produccion sin reentrenamiento: para una tabla nueva basta con pasar el conjunto de entrenamiento como contexto y obtener predicciones en un forward pass, lo que reduce el ciclo de despliegue a minutos.
- Deteccion de fraude o anomalias con deriva de datos: la variante OOD esta pensada para cuando la distribucion de produccion se aleja de la de entrenamiento, un escenario tipico en riesgo y antifraude.
- Scoring de crediticio y riesgo: clasificacion binaria sobre tablas de clientes sin necesidad de pipelines de feature engineering ni reentrenamiento periodico.
- Clasificacion medica o cientifica con cohortes pequenas: TabPFN esta disenado para rendir bien con pocas filas de entrenamiento, util en estudios con muestras limitadas.
- Prototipado rapido en cuadernos JAX: al integrarse en Meristax, permite evaluar un baseline tabular fuerte sin salir del ecosistema JAX ni montar infraestructura de entrenamiento.
- Pipelines de decision automatizada con datos tabulares heterogeneos: el modelo acepta columnas numericas y categoricas y devuelve etiquetas en una sola pasada, adecuado para sistemas de triaje o enrutamiento.
- Investigacion en meta-aprendizaje: al ser una conversion open source con pesos en safetensors, sirve como base para estudiar in-context learning tabular y para comparar con el checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite al informe tecnico de TabPFN-3 (arXiv 2605.13986) para las metricas del modelo original.

## Requisitos de hardware

- VRAM estimada: con unos 53 M de parametros, el checkpoint en fp32 ocupa aproximadamente 213 MB; en bf16 o fp16, unos 106 MB. La memoria adicional depende del tamano de la tabla de contexto, no solo de los pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente para el modelo; para tablas grandes conviene una GPU con mas memoria (A100, H100) por el coste de atencion sobre el contexto.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para tablas pequenas.
- Opciones de despliegue: la libreria Meristax (JAX/Equinox) es la via documentada; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tabpfn-v3-classifier-ood (esta ficha) | 53 M | no disponible | Transformer tabular, in-context, variante OOD | tabpfn-3-license-v1.0 | Hugging Face (Meristax) |
| Prior-Labs/tabpfn_3 | no disponible | no disponible | Transformer tabular, in-context (upstream) | tabpfn-3-license-v1.0 | Hugging Face (oficial) |
| XGBoost / LightGBM | no aplica | no aplica | Gradient boosting, requiere entrenamiento | Apache-2.0 / MIT | Amplia |

La comparativa con modelos de gradient boosting es la mas habitual en clasificacion tabular: TabPFN-3 evita el entrenamiento y el ajuste de hiperparametros a cambio de un forward pass mas costoso en memoria cuando el contexto es grande. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: es un trabajo independiente de RhizomeResearch y no cuenta con el respaldo de los autores de TabPFN-3.
- Licencia restrictiva: la TABPFN-3 License v1.0 no es una licencia de codigo abierto estandar; hay que revisar sus terminos antes de cualquier uso comercial. La licencia puede cambiar upstream, por lo que conviene consultar la version vigente enlazada.
- Modelo tabular: no soporta texto, vision, audio, tool calling ni agentes; no debe evaluarse como modelo de lenguaje.
- Riesgo de degradacion con tablas muy grandes: el contexto de entrenamiento se procesa en el forward pass, por lo que tablas con muchas filas o columnas elevan el coste de memoria y latencia.
- Sin datos de benchmarks propios: no hay metricas publicadas para esta conversion concreta, solo las del informe tecnico original.
- Idiomas y sesgos: al no ser linguistico, las consideraciones de sesgo aplican a los datos tabulares de entrada, no a un corpus de texto; no hay informacion sobre sesgos especificos.
- Sin garantias de soporte: al tener 0 descargas y 0 likes en el momento de la consulta, el mantenimiento y la comunidad son inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/tabpfn-v3-classifier-ood
- Modelo base upstream: https://huggingface.co/Prior-Labs/tabpfn_3
- Repositorio TabPFN: https://github.com/PriorLabs/TabPFN
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Informe tecnico TabPFN-3: https://arxiv.org/abs/2605.13986
- Licencia upstream: https://huggingface.co/Prior-Labs/tabpfn_3/blob/main/LICENSE
- Repositorio Equimo (origen de la conversion): https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
