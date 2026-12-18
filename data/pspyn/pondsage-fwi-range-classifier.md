# pspyn/PondSage-FWI-Range-Classifier

## Resumen

PondSage-FWI-Range-Classifier es un pipeline de clasificacion tabular basado en scikit-learn (RandomForest) desarrollado por el usuario pspyn. Su objetivo es predecir la etiqueta historica `Is WQ in range?` (si la calidad del agua esta dentro de rango) registrada por el programa Alliance for Responsible Aquaculture de la Fish Welfare Initiative en granjas de acuicultura de Eluru y Nellore (Andhra Pradesh, India). No es un modelo de lenguaje ni una red neuronal profunda: es un clasificador tabular clasico serializado en joblib que reproduce una etiqueta fuente especifica de un programa concreto.

El modelo resuelve un problema acotado de reproduccion de etiquetas historicas en datos de calidad de agua para acuicultura, y su relevancia radica en que ilustra un caso de uso de IA responsable en dominio cientifico-agricola, con documentacion explicita de alcance, limitaciones y advertencias de seguridad. El autor insiste en que no debe usarse para diagnosticar salud de peces, recomendar tratamientos ni activar intervenciones en granja.

Se trata de un artefacto de investigacion con 0 descargas y 0 likes en Hugging Face, publicado bajo licencia CC BY 4.0 y con un tamano de repositorio de 0.0 GB (artefacto ligero). No dispone de arquitectura transformer, parametros en el sentido habitual de LLM ni ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RandomForest (scikit-learn) sobre features tabulares |
| Parametros totales | no disponible (arboles de decision, no red neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (clasificacion tabular por registro) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | en |
| Licencia | CC BY 4.0 |
| Formato de pesos | joblib (serializacion Python pickle) |

## Arquitectura y entrenamiento

El modelo es un pipeline de scikit-learn con un clasificador RandomForest entrenado sobre datos tabulares de calidad de agua procedentes del dataset *FWI Farm Data — India (June 2021–August 2026)* de la Fish Welfare Initiative. El entrenamiento emplea una particion con grupos de estanque aislados entre train, validacion y test (pond groups isolated), lo que evita fuga de informacion entre particiones. El pipeline imputa features faltantes de forma automatica.

No se especifica en la informacion disponible el numero de arboles, profundidad maxima, numero de features ni el numero de registros de entrenamiento. Tampoco se documenta si hubo ajuste de hiperparametros, validacion cruzada adicional o tecnicas de calibracion. El dataset fuente tiene licencia CC BY 4.0 y excluye el dataset de Nellore retractado y publicado por separado. Los detalles de atribucion y preprocesamiento se documentan en `docs/FWI_DATASET_CARD.md` del repositorio GitHub de PondSage.

## Capacidades

- Clasificacion binaria tabular: predice la etiqueta historica `Is WQ in range?` a partir de un registro de calidad de agua.
- Devuelve la etiqueta predicha y las probabilidades por clase.
- Imputacion automatica de features faltantes dentro del pipeline.
- Ejecucion mediante script CLI (`predict_fwi_record.py`) que acepta un fichero JSON de registro de entrada e imprime la prediccion, probabilidades y una advertencia de seguridad.
- No soporta generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.
- No es multilingue: solo documentado en ingles.
- Capacidad especial: emite advertencia de seguridad en cada prediccion para recordar que no debe usarse para intervenciones.

## Casos de uso

- Reproduccion de etiquetas historicas en investigacion: permite regenerar la etiqueta `Is WQ in range?` de registros historicos del programa FWI para auditar consistencia de anotaciones o comparar criterios entre periodos, dado que los criterios fuente y los metodos de medicion de amoniaco cambiaron con el tiempo.
- Analisis retrospectivo de calidad de agua en acuicultura: clasificar registros historicos de granjas de Eluru y Nellore para estudiar la evolucion de la proporcion de registros dentro de rango a lo largo del tiempo.
- Validacion de pipelines de datos: servir como referencia reproducible (macro-F1 0.9692 frente a baseline mayoritario 0.4478 y regresion logistica 0.7081) para comprobar que un pipeline de preprocesamiento de datos tabulares de calidad de agua produce resultados esperados.
- Docencia y formacion en IA responsable: ejemplo documentado de modelo con advertencias explicitas de alcance, limitaciones de validez y prohibicion de uso en intervenciones, util para ensenar buenas practicas de model cards.
- Prototipado de clasificadores tabulares en dominio medioambiental: punto de partida para investigadores que quieran construir clasificadores de calidad de agua con datos propios, replicando la particion por grupos de estanque.
- Auditoria de sesgo de etiqueta: al reproducir una etiqueta fuente no adjudicada biologicamente, permite cuantificar la diferencia entre "etiqueta de programa" y "verdad biologica" y disenar estudios prospectivos de validacion.
- Integracion en scripts de analisis offline: el script CLI con entrada JSON permite procesar registros por lotes en entornos de investigacion con Python 3.12.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre test retenido con grupos de estanque aislados entre train/validacion/test:

| Metrica | Resultado |
|---|---:|
| Accuracy | 0.9811 |
| Balanced accuracy | 0.9709 |
| Macro-F1 | 0.9692 |
| Macro-F1 del baseline mayoritario | 0.4478 |
| Macro-F1 de regresion logistica | 0.7081 |

El autor advierte que estas cifras miden la reproduccion de una etiqueta historica del programa, no verdad biologica ni rendimiento generalizable en calidad de agua. La matriz de confusion y las metricas por clase estan en `evaluation.json`.

## Requisitos de hardware

- VRAM: no aplica; es un modelo de arboles de decision en CPU, sin requisito de GPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier CPU consumer; el repositorio ocupa 0.0 GB.
- Entorno de ejecucion documentado: Python 3.12, scikit-learn 1.10.0, joblib 1.6.0, pandas 3.1.2, NumPy 2.5.5.
- Despliegue: ejecucion via script CLI (`python predict_fwi_record.py --input sample_record.json`) o carga directa del artefacto joblib en Python. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo (RandomForest tabular) se espera inferencia en milisegundos por registro en CPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PondSage-FWI-Range-Classifier | RandomForest tabular (sklearn) | no disponible | no aplica | Macro-F1 0.9692 en test agrupado | CC BY 4.0 | Hugging Face (0 descargas) |
| Regresion logistica (baseline del propio autor) | Modelo lineal tabular | no disponible | no aplica | Macro-F1 0.7081 | no disponible | Referenciado en la model card |
| Baseline mayoritario | Clasificador trivial | no aplica | no aplica | Macro-F1 0.4478 | no aplica | Referenciado en la model card |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (clasificadores tabulares de calidad de agua en acuicultura) en el material proporcionado.

## Limitaciones y advertencias

- No es un diagnostico de salud de peces, ni un clasificador universal de seguridad del agua, ni un recomendador de tratamientos, ni un modelo de control de granja.
- Reproduce una etiqueta fuente historica especifica del programa FWI en Eluru y Nellore; no es verdad biologica adjudicada de forma independiente.
- Los criterios fuente y los metodos de medicion de amoniaco cambiaron con el tiempo, lo que afecta a la consistencia de la etiqueta objetivo.
- No debe usarse para activar intervenciones en granja ni desplegarse en flujos de trabajo orientados a agricultores sin revision de expertos de dominio y validacion prospectiva.
- Las metricas publicadas (accuracy 0.9811, macro-F1 0.9692) miden reproduccion de etiqueta, no rendimiento generalizable en calidad de agua.
- El artefacto joblib usa serializacion Python pickle: cargar unicamente este repositorio de confianza y nunca ficheros joblib de origen no verificado.
- Las features faltantes se imputan automaticamente; una prediccion con datos faltantes no es necesariamente fiable.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero el autor restringe explicitamente el uso a investigacion y prohibe su empleo en intervenciones o flujos orientados a agricultores.
- Idioma documentado: solo ingles; no hay soporte multilingue declarado.
- Sesgos conocidos: no documentados explicitamente en la informacion disponible, aunque la dependencia de una etiqueta fuente no adjudicada y de criterios cambiantes constituye un sesgo estructural relevante.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero si existe riesgo de extrapolacion incorrecta si se usa fuera del dominio de los registros de Eluru y Nellore.

## Enlaces

- Hugging Face: https://huggingface.co/pspyn/PondSage-FWI-Range-Classifier
- Dataset fuente (FWI Farm Data — India): https://github.com/fish-welfare-initiative/fwi-farm-data-india
- Repositorio PondSage (referenciado en la model card, sin URL directa en la informacion disponible): documentacion en `docs/FWI_DATASET_CARD.md`
- Fichero de evaluacion referenciado: `evaluation.json` (en el repositorio del modelo)
- Script de inferencia referenciado: `predict_fwi_record.py` (en el repositorio del modelo)
