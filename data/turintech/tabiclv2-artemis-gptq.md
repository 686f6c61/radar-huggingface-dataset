# turintech/TabICLv2-Artemis-GPTQ

## Resumen

TabICLv2-Artemis-GPTQ es una version comprimida del modelo TabICLv2 desarrollado originalmente por Inria, publicada por TurinTech mediante su herramienta de compresion Artemis. TabICLv2 es un modelo de clasificacion tabular basado en in-context learning: recibe un conjunto de entrenamiento y un conjunto de test en el propio prompt y predice etiquetas sin necesidad de reentrenamiento. Este checkpoint concreto reduce el tamano de descarga de 110,4 MB a 14,5 MB (un 87% menos) mediante cuantizacion GPTQ.

Es importante entender que el ahorro es exclusivamente de almacenamiento y descarga: el archivo se expande una unica vez a un checkpoint TabICLv2 de tamano completo (110,3 MB) antes de cargarse en el paquete `tabicl`. Por tanto, no reduce el uso de memoria en inferencia ni mejora la velocidad. La relevancia actual radica en facilitar la distribucion del modelo en entornos con ancho de banda limitado o en pipelines donde el tamano del artefacto es critico, manteniendo un rendimiento estadisticamente equivalente al original en la mayoria de tareas.

El modelo se evalua en TabArena-Lite (38 datasets de clasificacion) con un Elo de 1551, frente a 1569 del TabICLv2 original de Inria, con intervalos de confianza solapados. La licencia es BSD-3-Clause, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para clasificacion tabular con in-context learning (TabICLv2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ (comprimido con Artemis); se expande a fp32 en carga |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | `.art` propietario de Artemis (se expande a checkpoint TabICLv2 estandar) |

## Arquitectura y entrenamiento

TabICLv2 es un modelo transformer disenado para clasificacion tabular mediante in-context learning. En lugar de requerir entrenamiento especifico por tarea, recibe ejemplos etiquetados y ejemplos a predecir en una misma pasada, realizando la prediccion de forma implicita a traves de la atencion sobre el contexto. Esta version concreta no introduce cambios arquitectonicos: es un checkpoint TabICLv2 cuantizado con GPTQ y comprimido con la herramienta Artemis de TurinTech.

El proceso de compresion reduce el artefacto de 110,4 MB a 14,5 MB. En la carga, el script `tabicl_artemis_loader.py` verifica el SHA-256 del archivo, lo expande a un checkpoint estandar de 110,3 MB y lo entrega al paquete `tabicl` sin modificaciones. El autor reporta que la expansion tarda 1,6 s en un nucleo de CPU con torch 2.9.1. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que la model card se centra en el proceso de compresion y evaluacion.

## Capacidades

- Clasificacion tabular supervisada mediante in-context learning, sin reentrenamiento por tarea.
- Prediccion de probabilidades por clase (`predict_proba`).
- Funcionamiento sobre datos tabulares heterogeneos (variables numericas y categoricas, segun el soporte del paquete `tabicl`).
- Integracion con scikit-learn a traves de `TabICLClassifier`.
- Evaluacion en benchmarks estandarizados de TabArena (38 datasets de clasificacion).
- No soporta generacion de texto, codigo, vision ni tool calling: es un modelo especializado en datos tabulares.
- No dispone de modo thinking ni capacidades de agente.

## Casos de uso

- Clasificacion rapida en entornos con ancho de banda limitado: el artefacto de 14,5 MB se descarga y despliega en edge devices o contenedores ligeros, expandiendose una vez en el arranque.
- Prototipado en notebooks y entornos docentes: el tamano reducido facilita la distribucion del modelo en cursos o talleres sin depender de conexiones rapidas.
- Pipelines de CI/CD con cache de artefactos: al ocupar menos espacio, el modelo se almacena y versiona con menor coste en registros de modelos.
- Clasificacion de datos tabulares en produccion: se usa como clasificador listo para usar sobre datasets tabulares, con `fit` y `predict_proba` sobre scikit-learn.
- Evaluacion comparativa de modelos tabulares: sirve como punto de referencia en estudios que comparan modelos preentrenados de TabArena, dado que comparte escala Elo con el resto.
- Despliegue en entornos aislados o air-gapped: al no requerir descarga en tiempo de ejecucion (`allow_auto_download=False`), el checkpoint expandido se transporta y carga localmente.
- Integracion en aplicaciones de analitica: clasificacion de registros (por ejemplo, riesgo, segmentacion) sin necesidad de entrenar un modelo especifico por caso.

## Benchmarks y rendimiento

| Benchmark | TabICLv2-Artemis-GPTQ | TabICLv2 (Inria, original) | TabICLv2 (rerun TurinTech) |
|---|---|---|---|
| TabArena-Lite Elo (38 datasets) | 1551 (+71/-58) | 1569 (+74/-66) | 1558 (+77/-68) |
| AUC agrupado (folds 1-2, 19 datasets) | -0.0003 frente a fp32 | referencia | no disponible |
| Log-loss agrupado | +0.34% frente a fp32 | referencia | no disponible |
| Peor tarea (log-loss) | +3.6% (limite 5%) | referencia | no disponible |
| Breast-cancer (accuracy, ROC AUC) | 0.9649 / 0.9952 | no disponible | no disponible |

El autor indica que los pesos expandidos superan el umbral de competitividad fijado de antemano frente a TabICLv2 en fp32 en GPU, con un 84% de exito en remuestreo bootstrap. Senala tambien que el modelo queda fuera del ruido de reseed en ambos terminos agrupados y que, sin el suelo de log-loss de 0,05 nats anadido a posteriori, el archivo no superaria el umbral.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; al expandirse a un checkpoint de 110,3 MB en fp32, la huella es reducida y cabe en GPUs de consumo.
- GPU recomendadas: el autor evalua en una RTX 3090; cualquier GPU con suficiente memoria para el checkpoint expandido deberia ser valida.
- Cabe en GPU de consumo: si, dado el tamano reducido del checkpoint expandido.
- Opciones de despliegue: paquete `tabicl` (version 2.2.1, torch >= 2.6) con el loader `tabicl_artemis_loader.py`; no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: la expansion tarda 1,6 s en un nucleo de CPU (torch 2.9.1); no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Elo TabArena-Lite | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TabICLv2-Artemis-GPTQ (TurinTech) | no disponible | no disponible | 1551 | BSD-3-Clause | Hugging Face |
| TabICLv2 (Inria) | no disponible | no disponible | 1569 | no disponible | Hugging Face |
| Lattice-tiny | no disponible | no disponible | no disponible | no disponible | TabArena |
| Seldon-Mini | no disponible | no disponible | no disponible | no disponible | TabArena |
| Kumo-Tabular-Medium | no disponible | no disponible | no disponible | no disponible | TabArena |

La model card situa este modelo en la frontera de mejor Elo por tamano junto a Lattice-tiny, Seldon-Mini, Lattice, Kumo-Tabular-Medium, Seldon, Kumo-Tabular y Causilo 1.5, aunque no se detallan sus cifras individuales en la informacion disponible.

## Limitaciones y advertencias

- El ahorro es solo de almacenamiento y descarga: no reduce memoria en inferencia ni mejora la velocidad, ya que se expande a tamano completo.
- El rendimiento es ligeramente inferior al TabICLv2 original (Elo 1551 frente a 1569), aunque los intervalos se solapan.
- El umbral de competitividad incluye un suelo de log-loss de 0,05 nats anadido a posteriori; sin el, el archivo no lo supera.
- El modelo queda fuera del ruido de reseed en los terminos agrupados, con peor log-loss que tres reseeds en fp32.
- Es un modelo exclusivamente tabular: no genera texto, codigo ni soporta vision o tool calling.
- No se dispone de informacion sobre sesgos, idiomas ni composicion del dataset de entrenamiento.
- La licencia BSD-3-Clause permite uso comercial, pero conviene verificar las condiciones del modelo base (jingang/TabICL) y de la herramienta Artemis.
- El formato `.art` requiere el loader especifico del repositorio; no es un checkpoint estandar hasta la expansion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turintech/TabICLv2-Artemis-GPTQ
- Modelo base: https://huggingface.co/jingang/TabICL
- TurinTech: https://www.turintech.ai
- Otros modelos de TurinTech: https://huggingface.co/turintech
- Discord de TurinTech: https://discord.gg/5mCDSyU9sT
- LinkedIn de TurinTech: https://www.linkedin.com/company/turintechai
- TabArena leaderboard: https://huggingface.co/spaces/TabArena/leaderboard
- Paper TabICL (arXiv:2502.05564): https://arxiv.org/abs/2502.05564
- Paper adicional (arXiv:2602.11139): https://arxiv.org/abs/2602.11139
