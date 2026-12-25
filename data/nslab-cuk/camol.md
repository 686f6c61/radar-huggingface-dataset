# NSLab-CUK/CaMol

## Resumen

CaMol (Context-aware Graph Causality Inference for Few-Shot Molecular Property Prediction) es un modelo de grafos neuronales desarrollado por NS Lab en la Universidad Catolica de Corea (NSLab-CUK) para prediccion de propiedades moleculares en regimen de few-shot learning. El modelo se apoya en un codificador previo, S-CGIB, que combina inferencia causal sobre grafos con agregacion consciente del contexto, y amplia ese esquema mediante meta-aprendizaje: el modelo se adapta a un conjunto de soporte de cinco moleculas activas y cinco inactivas para una propiedad nunca vista anteriormente y puntua nuevas moleculas.

El objetivo es resolver un cuello de botella clasico en quimica informatica: la mayoria de las propiedades farmacologicas se miden con datasets muy pequenos y desbalanceados, mientras que los modelos tradicionales requieren cientos o miles de ejemplos etiquetados por tarea. CaMol reduce ese requisito a diez ejemplos por tarea mediante meta-entrenamiento episodico (formato 2-way 5-shot).

La release, publicada en diciembre de 2026, incluye checkpoints meta-entrenados sobre tox21 (12 propiedades, 3 reservadas), sider (27 propiedades, 6 reservadas) y toxcast (617 propiedades, 158 reservadas), ademas de un codificador S-CGIB preentrenado para reentrenar sobre nuevas propiedades. La evaluacion en benchmarks y la descripcion formal de la arquitectura estan en el articulo IEEE/TCBB 23(6), 2026 y en arXiv:2601.11135.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Neural Network (GNN) meta-entrenada basada en el codificador S-CGIB (context-aware causal graph inference) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: grafo molecular; episodios con 5 moleculas de soporte por clase y 10 de consulta) |
| Tipos de cuantizacion | safetensors (tipos nativos; no se documentan versiones cuantizadas) |
| Idiomas soportados | no aplica (modelo no linguistico); documentacion en ingles |
| Licencia | MIT, Copyright (c) 2026 NS Lab @ CUK |
| Formato de pesos | safetensors + config.json |

## Arquitectura y entrenamiento

CaMol se basa en grafos moleculares donde los atomos son nodos y los enlaces son aristas, con representacion de propiedades como nodos adicionales. El componente base es el codificador S-CGIB (Structural Causal Graph Information Bottleneck), que aplica inferencia causal consciente del contexto para filtrar informacion no predictiva del grafo molecular. Sobre ese codificador se anade un mecanismo de meta-aprendizaje episodico: el modelo aprende a adaptarse a partir de un conjunto de soporte (5 activos + 5 inactivos) y puntuar moleculas de consulta.

Cada checkpoint se entreno con una unica ejecucion de entrenamiento por dataset (un run por dataset, segun la model card). Los episodios emplean 5 shots por clase y 10 moleculas de consulta, con muestreo sin solapamiento entre soporte y consulta. Las propiedades reservadas son las ultimas del dataset y nunca aparecen en el entrenamiento. Los mejores epochs por dataset son 1350 (Tox21), 2775 (SIDER) y 2375 (ToxCast). La model card no detalla el numero de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO (en un modelo de grafos estos terminos no aplican en sentido estricto).

Cada checkpoint contiene los tensores del modelo y `property_features` (caracteristicas aleatorias fijas de los nodos de propiedad con los que fue entrenado). El codificador preentrenado se distribuye en la carpeta `encoder/` para reentrenamiento sobre nuevas propiedades.

## Capacidades

- Clasificacion binaria (activo/inactivo) de propiedades moleculares en regimen 2-way 5-shot.
- Meta-aprendizaje: adaptacion a propiedades no vistas usando diez moleculas etiquetadas (cinco activas y cinco inactivas).
- Inferencia causal sobre grafos para filtrar caracteristicas irrelevantes del grafo molecular.
- Prediccion sobre las siguientes propiedades y datasets incluidos en la release: Tox21 (12 propiedades totales, 3 reservadas), SIDER (27 totales, 6 reservadas) y ToxCast (617 totales, 158 reservadas).
- Salida con scores por molecula de consulta y calculo de ROC-AUC mediante la helper utilizada en `prediction.auc()`.
- No soporta lenguajes naturales, vision, tool calling, agentes, ni razonamiento multi-paso generico; el modelo es especifico para prediccion de propiedades en grafos.

## Casos de uso

- Filtrado temprano de candidatos farmacos en drug discovery: dada una nueva propiedad (por ejemplo, actividad frente a un receptor nuclear) con solo cinco compuestos activos y cinco inactivos, el modelo adapta su representacion y prioriza moleculas de una biblioteca. Es util cuando apenas existen datos etiquetados para el endpoint.
- Priorizacion de ensayos experimentales en toxicologia: con las propiedades reservadas de Tox21 y ToxCast, CaMol puntua candidatos antes de pasar a ensayos in vitro, permitiendo descartar compuestos con mayor probabilidad de resultado inactivo.
- Evaluacion de efectos adversos en farmacos comercializados: las propiedades reservadas de SIDER representan clases de efectos secundarios; CaMol puede usarse para seleccionar compuestos con mayor riesgo antes de estudios clinicos preliminares.
- Benchmarking de tecnicas de few-shot learning en grafos: investigadores pueden reproducir el protocolo 2-way 5-shot sobre los tres datasets, usando `model.evaluate(num_episodes=100)` para obtener ROC-AUC en episodios reservados.
- Desarrollo de modelos derivados: el codificador S-CGIB preentrenado puede servir como inicializacion para meta-entrenar CaMol u otras variantes sobre nuevas propiedades de los mismos datasets, reutilizando la arquitectura y los tensores publicados.
- Analisis de causalidad en grafos moleculares: los mecanismos de inferencia causal del codificador permiten estudiar que subestructuras del grafo contribuyen a una prediccion, objetivo util para interpretabilidad en quimica medicinal.
- Validacion de pipelines de quimica informatica: la API expuesta en Python (`from_pretrained`, `sample_episode`, `predict`, `evaluate`) hace posible integrar CaMol como baseline reproducible en pipelines comparativos con otros metodos GNN o de fingerprint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia los resultados del articulo IEEE TCBB 23(6), 2026 y arXiv:2601.11135 para las metricas finales, pero no los reproduce en la ficha del modelo. El script `model.evaluate(num_episodes=100)` devuelve ROC-AUC sobre episodios reservados, sin valores reportados en la documentacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repo es 0.0 GB y no se publican recuentos de parametros; los modelos GNN de este tipo suelen ejecutarse en unos pocos cientos de MB a 1-2 GB en FP32, pero no hay mediciones publicadas).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probablemente si, dado que los tensores safetensors y la libreria pytorch/DGL pueden ejecutarse en GPU consumer con la memoria suficiente, aunque no se documenta.
- Opciones de despliegue: PyTorch + DGL segun la model card (`pip install -e ".[hub]"` desde el repositorio de GitHub). No hay integracion documentada con vLLM, llama.cpp, Ollama, TGI ni motores similares, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de una comparativa numerica en la informacion proporcionada. Modelos comparables de la misma categoria (GNN para prediccion de propiedades moleculares en regimen few-shot o baja anotacion) no se identifican en la model card ni en la ficha de Hugging Face.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaMol | no disponible | no disponible (episodios 2-way 5-shot) | no disponible | MIT | Hugging Face + GitHub |
| Alternativas en few-shot molecular property prediction | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las moleculas deben proceder de los tres datasets incluidos (Tox21, SIDER, ToxCast); las caracteristicas de atomo estan precalculadas y el repositorio de codigo no incluye featurizador para nuevos SMILES, por lo que no se pueden puntuar moleculas fuera de esas fuentes.
- Todas las tareas son binarias (activo/inactivo) y todos los episodios son 2-way 5-shot; no se soportan formatos alternativos de episodio.
- Esta release no cubre MUV, ClinTox ni PCBA.
- Los checkpoints son modelos de investigacion para benchmarking de few-shot learning; no estan validados para toxicidad, seguridad ni ninguna decision clinica.
- Riesgo de alucinacion: no aplica en sentido linguistico, pero las predicciones pueden estar sesgadas hacia los patrones de los datasets de entrenamiento y no deben interpretarse como evidencia experimental.
- Sesgos conocidos: no documentados en la model card.
- Licencia MIT: permite uso comercial con atribucion; no obstante, las advertencias de la seccion anterior siguen aplicando.
- Para evaluar en episodios nuevos hay que usar `model.evaluate()`; no se ofrecen metricas publicadas sobre los propios checkpoints de la release.
- La documentacion y los avisos estan en ingles; no hay version en castellano ni soporte multilingue aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/NSLab-CUK/CaMol
- Codigo: https://github.com/NSLab-CUK/CaMol
- Demo: https://huggingface.co/spaces/ojlee/CaMol
- arXiv: https://arxiv.org/abs/2601.11135
- Paper IEEE TCBB 23(6), 2026: https://doi.org/10.1109/TCBBIO.2026.3751415
