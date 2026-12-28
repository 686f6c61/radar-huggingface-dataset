# Sakthi-01-cse/polypharmacy-gnn-bert

## Resumen

HN-MediGuard es un prototipo de investigación publicado por Sakthi-01-cse que combina una red neuronal heterogénea de grafos (SAGEConv de PyTorch Geometric) con el encoder BioLinkBERT-base para predecir el riesgo de interacciones farmacológicas (DDI) y la probabilidad de reacciones adversas a medicamentos (ADR). El objetivo es abordar el problema de la polifarmacia, es decir, la evaluación del riesgo cuando un paciente consume múltiples fármacos simultáneamente.

Según la model card, el modelo se ha entrenado con el conjunto de datos de Kaggle "drugs-side-effects-and-medical-condition", la red DDI ChCh-Miner de BioSNAP y datos de dosificación de la FDA NDC. El repositorio no contiene pesos descargables (tamaño de 0,0 GB) y la card incluye marcadores de formato sin rellenar en los resultados de AUROC, por lo que las métricas concretas no están disponibles.

Es relevante únicamente como referencia metodológica: muestra una arquitectura de fusión grafo-texto aplicada a farmacovigilancia, pero el propio autor advierte explícitamente que no se debe usar para decisiones clínicas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNN heterogénea (PyTorch Geometric SAGEConv) fusionada con encoder BioLinkBERT-base (BERT) |
| Parametros totales | no disponible (el repositorio no contiene pesos; el componente BERT-base aporta aproximadamente 110 millones) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (depende del tamaño de entrada de BioLinkBERT-base, 512 tokens como máximo habitual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc0-1.0 |
| Formato de pesos | no disponible (tamaño del repo: 0,0 GB) |
| Framework | PyTorch / PyTorch Geometric |
| Tareas | predicción de riesgo de interacción fármaco-fármaco (DDI) y de reacción adversa (ADR) |

## Arquitectura y entrenamiento

El modelo define una GNN heterogénea implementada con SAGEConv de PyTorch Geometric, que opera sobre un grafo donde los nodos representan fármacos y las aristas representan interacciones o relaciones entre ellos, junto con posibles nodos de otro tipo (condiciones médicas, reacciones adversas, según los datasets empleados). La representación textual de cada nodo se obtiene mediante BioLinkBERT-base, un modelo BERT preentrenado en literatura biomédica. Ambas representaciones se fusionan para producir las predicciones finales de DDI y ADR.

Los datos de entrenamiento declarados son tres fuentes: el dataset de Kaggle "drugs-side-effects-and-medical-condition", la red de interacciones ChCh-Miner de BioSNAP y los datos de dosificación FDA NDC. La model card no detalla el número de tokens, la composición exacta del conjunto, la proporción train/validation/test ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se describe ningún mecanismo de decodificación especulativa ni de atención lineal. Los campos de AUROC en el test aparecen sin rellenar ({:.4f}), por lo que no hay métricas verificables publicadas.

## Capacidades

- Predicción del riesgo de interacción entre pares de fármacos (DDI).
- Predicción de la probabilidad de reacciones adversas a medicamentos (ADR).
- Modelado de relaciones sobre grafos heterogéneos de medicamentos.
- Representación textual biomédica de entidades farmacológicas mediante BioLinkBERT-base.
- Fusión de información estructural (grafo) y textual (encoder BERT).
- No se documentan capacidades de generación de texto libre, razonamiento multi-paso, tool calling ni agentes.
- Soporte multilingüe: no disponible.

## Casos de uso

- Apoyo a la investigación en farmacovigilancia: el modelo puede usarse como base experimental para estudiar cómo las representaciones conjuntas de grafo y texto contribuyen a la predicción de DDI y ADR sobre bases de datos como BioSNAP.
- Replicación metodológica en proyectos académicos: sirve como referencia para implementar arquitecturas de fusión GNN+BERT en dominios biomédicos con PyTorch Geometric.
- Evaluación comparativa en trabajos de predicción de DDI: permite contrastar enfoques basados en grafos frente a modelos puramente secuenciales sobre los mismos conjuntos de datos.
- Preprocesamiento y enriquecimiento de grafos farmacológicos: los embeddings de BioLinkBERT-base pueden aprovecharse para añadir contexto textual a nodos de fármacos en pipelines de construcción de grafos.
- Prototipado en entornos de investigación regulatoria: útil como punto de partida para validar si la combinación de fuentes (Kaggle, BioSNAP, FDA NDC) mejora la señal sobre modelos individuales, siempre sin uso clínico.
- Docencia en aprendizaje automático biomédico: caso práctico de integración de modelos de grafos heterogéneos y transformers sobre datos reales de fármacos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye marcadores de formato `{:.4f}` para los AUROC de DDI y de ADR sin valores numéricos, y el repositorio no incluye pesos ni scripts de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no contiene pesos descargables; el componente BioLinkBERT-base requeriría aproximadamente 1-2 GB en FP32 para el encoder, pero la cabeza GNN depende del plano del grafo y no se documenta).
- GPU recomendadas: no disponible (BioLinkBERT-base puede ejecutarse en GPUs consumer como RTX 3090 o RTX 4090; el escalado depende del tamaño del grafo, no detallado).
- Cabe en GPU consumer: previsiblemente sí para el encoder BERT-base, condicionado al tamaño del grafo de entrada; no especificado por el autor.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el framework es PyTorch Geometric, no orientado a serving de LLM).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HN-MediGuard (Sakthi-01-cse/polypharmacy-gnn-bert) | GNN heterogénea + BioLinkBERT-base | no disponible (repo 0,0 GB) | no disponible | cc0-1.0 | Solo repositorio HF sin pesos en los datos disponibles |
| BioLinkBERT-base | Transformer BERT biomédico | ~110 millones | 512 tokens | Apache 2.0 en el modelo original de origen | Disponible en HF (componente del anterior) |
| ChCh-Miner / BioSNAP DDI | Grafo DDI estático (dataset, no modelo) | no aplica | no aplica | no disponible | Disponible como conjunto de datos |
| Modelos DDI basados en GNN (categoría general) | GNN sobre grafos moleculares/fármacos | no disponible | no aplica | varía | varía |

No se dispone de comparativas cuantitativas oficiales; la fila de BioLinkBERT-base se incluye únicamente por ser el componente textual del propio modelo.

## Limitaciones y advertencias

- El autor declara explícitamente que es un prototipo de investigación y no una herramienta clínica: no debe usarse para decisiones reales de medicación.
- No hay pesos publicados en el repositorio (tamaño 0,0 GB), lo que impide reproducir o desplegar el modelo tal cual.
- Los valores de AUROC en la model card están sin rellenar, por lo que el rendimiento real no se puede verificar.
- No se documentan sesgos conocidos, pero los tres datasets (Kaggle, BioSNAP, FDA NDC) introducen los sesgos propios de sus fuentes (cobertura de fármacos, contexto regulatorio estadounidense).
- Riesgo de alucinación: no aplica en el sentido de generación libre (no es un modelo generativo), pero las predicciones de DDI/ADR pueden ser incorrectas sin aviso; deben tratarse como señales experimentales.
- Idiomas soportados no disponibles; BioLinkBERT-base está preentrenado principalmente en inglés biomédico.
- Restricciones de licencia: CC0-1.0 permite uso comercial sin requisitos de atribución, pero el disclaimer clínico del autor debe respetarse en la práctica.
- En producción, cualquier uso requeriría validación independiente, reentrenamiento con datos locales y revisión regulatoria sanitaria; el modelo actual no cumple ningún estándar clínico documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Sakthi-01-cse/polypharmacy-gnn-bert
