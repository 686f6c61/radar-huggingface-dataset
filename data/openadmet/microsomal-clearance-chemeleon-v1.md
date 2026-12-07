# openadmet/microsomal-clearance-chemeleon-v1

## Resumen

El modelo `openadmet/microsomal-clearance-chemeleon-v1` es un modelo de predicción de propiedades farmacocinéticas desarrollado por OpenADMET, una organización centrada en métodos abiertos para el descubrimiento de fármacos. Predice el aclaramiento intrínseco microsomal hepático (CLint) para tres especies: humano (HLM), rata (RLM) y ratón (MLM), expresado como log₁₀ del aclaramiento escalado a valores in vivo.

No es un modelo de lenguaje: es un modelo químico basado en la arquitectura ChemProp, inicializado desde los pesos del modelo fundacional CheMeleon. La entrada son representaciones moleculares y la salida es un valor numérico continuo de aclaramiento por especie, lo que lo sitúa en la categoría de modelos de regresión molecular para química medicinal.

Su relevancia actual radica en que incorpora datos de dos retos ciegos externos (ASAP-Polaris y ExpansionRx) además de los catálogos curados de ChEMBL35, lo que mejora la capacidad de ordenación de compuestos frente a la versión baseline entrenada solo con ChEMBL. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ChemProp (MPNN) inicializada desde CheMeleon, con FFN de 3 capas y anchura 512, dropout 0,25 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo molecular, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (metadatos del modelo; la tarea no es lingüística) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,2 GB, formato no especificado en la model card) |

## Arquitectura y entrenamiento

El modelo es un multitarea ChemProp con tres cabezas de salida (HLM, RLM, MLM), inicializado desde los pesos del modelo fundacional CheMeleon. La cabeza es una red feed-forward de tres capas con anchura 512 y dropout 0,25. El featurizador es `ChemPropFeaturizer` con normalización por tarea (target normalization).

Los datos de entrenamiento combinan tres fuentes: el catálogo de microsomas de ChEMBL35 (escalado), los datos del reto ASAP-Polaris y los datos del reto ExpansionRx. En total, el conjunto de entrenamiento contiene 5.086 compuestos. Se trata de un modelo sin partición (no split): `train_size` de 1,0 y sin conjuntos de validación ni test, con semilla aleatoria 42. Todos los valores de CLint se transformaron logarítmicamente y se escalaron a aclaramiento in vivo. El entrenamiento se realizó con el framework `openadmet-models` mediante el comando `openadmet anvil`.

## Capacidades

- Predicción de aclaramiento intrínseco microsomal hepático para tres especies (humano, rata y ratón) en una sola pasada multitarea.
- Regresión sobre moléculas representadas mediante grafos moleculares (ChemProp/CheMeleon), no sobre texto.
- Ordenación relativa de compuestos por aclaramiento, útil para priorizar candidatos en cribados.
- Integración con el ecosistema `openadmet-models` y el CLI `openadmet anvil`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No es multilingüe en el sentido NLP; los metadatos declaran únicamente inglés.

## Casos de uso

- Filtrado temprano en descubrimiento de fármacos: predecir CLint para lotes de compuestos y descartar aquellos con aclaramiento excesivamente alto antes de ensayos in vitro, reduciendo coste experimental.
- Priorización de compuestos en química medicinal: usar la capacidad de ordenación (Spearman ρ de 0,33-0,43 en los benchmarks) para clasificar series químicas por estabilidad metabólica esperada.
- Modelado multi-especie: predecir simultáneamente HLM, RLM y MLM para anticipar diferencias de aclaramiento entre humano y roedores antes de estudios de escalado alométrico.
- Enriquecimiento de datasets internos: aplicar el modelo como etiquetador preliminar sobre bibliotecas virtuales para generar hipótesis de aclaramiento que luego se validan experimentalmente.
- Integración en pipelines de diseño molecular: conectar la salida del modelo a bucles de optimización multiobjetivo (potencia, selectividad, ADME) dentro del framework Anvil.
- Análisis de riesgo metabólico en fases preclínicas: estimar la fracción de compuestos con aclaramiento problemático en una serie antes de seleccionar candidatos para estudios in vivo.
- Referencia metodológica: servir como baseline reproducible para comparar nuevos modelos de aclaramiento microsomal, dado que el código y los datos son abiertos.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al conjunto de test del ExpansionRx Blind Challenge, comparando el modelo baseline (solo ChEMBL) con una versión análoga entrenada con ChEMBL + ASAP + train de ExpansionRx (excluyendo el test).

| Tarea | Metrica | Baseline (ChEMBL) | Modelo actualizado |
|---|---|---|---|
| HLM | Spearman ρ | 0,31 | 0,43 |
| HLM | MAE | 0,35 | 0,37 |
| MLM | Spearman ρ | 0,10 | 0,33 |
| MLM | MAE | 0,39 | 0,38 |
| RLM | — | no evaluado | no evaluado |

El modelo publicado se entrenó además con el conjunto de test de ExpansionRx, por lo que las cifras anteriores provienen de una versión análoga sin fuga de datos. RLM no se evaluó por falta de comparación retenida.

## Requisitos de hardware

- Inferencia en CPU: suficiente para lotes de miles de moléculas; el modelo es una MPNN de tamaño moderado (repo de 0,2 GB).
- VRAM estimada en GPU: no disponible; por el tamaño del repositorio, cabe holgadamente en GPUs de consumo (RTX 3060 o superiores).
- GPUs recomendadas: cualquier GPU con al menos 8 GB para entrenamiento o inferencia por lotes; A100/H100 no son necesarias.
- Opciones de despliegue: framework `openadmet-models` con el CLI `openadmet anvil`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tareas | Datos de entrenamiento | Licencia |
|---|---|---|---|---|
| microsomal-clearance-chemeleon-v1 | ChemProp multitarea (CheMeleon) | HLM, RLM, MLM | ChEMBL35 + ASAP + ExpansionRx (5.086 compuestos) | Apache 2.0 |
| Baseline CheMeleon multitarea (ChEMBL) | ChemProp multitarea | HLM, RLM, MLM | ChEMBL35 únicamente | Apache 2.0 |
| Modelos ADMET propietarios (p. ej. ADMET Predictor) | Varios | Amplio conjunto ADMET | Datos internos | Comercial |

No se dispone de datos públicos comparativos con otras familias de modelos de aclaramiento microsomal en la información proporcionada.

## Limitaciones y advertencias

- Modelo entrenado sin partición de validación ni test (`train_size` 1,0), por lo que no existe una estimación interna de generalización; las métricas provienen de una versión análoga separada.
- El modelo publicado incorpora los conjuntos train y test de ExpansionRx, de modo que las métricas de ese reto no son válidas para evaluar esta versión concreta.
- El error absoluto no mejora respecto al baseline (MAE HLM 0,37 frente a 0,35); la mejora se concentra en la ordenación relativa.
- RLM es una tarea entrenada pero no validada con datos retenidos; sus predicciones carecen de benchmark público.
- Requiere comprobar si los valores de CLint de entrada son in vivo o in vitro, ya que el entrenamiento se realizó sobre valores escalados a in vivo.
- Datos curados de fuentes públicas con posible ruido experimental; el propio autor advierte que el rendimiento puede mejorar.
- Solo se declara inglés en metadatos; no hay soporte multilingüe ni de texto libre.
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda cautela en producción por la naturaleza exploratoria del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openadmet/microsomal-clearance-chemeleon-v1
- Catálogo ChEMBL35 microsoma: https://github.com/OpenADMET/data-catalogs/tree/main/catalogs/activities/ChEMBL_Microsomal/ChEMBL35_Microsome/scaled
- Dataset ASAP-Polaris: https://huggingface.co/datasets/openadmet/ASAP_Polaris_OpenADMET_challenge
- Dataset ExpansionRx: https://huggingface.co/datasets/openadmet/openadmet-expansionrx-challenge-data
- Paper ASAP-Polaris: https://pubs.acs.org/doi/10.1021/acs.jcim.5c02106
- Blog ExpansionRx: https://openadmet.ghost.io/lessons-learned-from-the-openadmet-expansionrx-blind-challenge/
- Blog sobre datos de aclaramiento: https://openadmet.ghost.io/a-hot-fresh-new-clearance-model-2/
- Documentación de openadmet-models: https://docs.openadmet.org/en/latest/
- Demos de Anvil: https://demos.openadmet.org/en/latest/
- Repositorio openadmet-models: https://github.com/OpenADMET/openadmet-models
