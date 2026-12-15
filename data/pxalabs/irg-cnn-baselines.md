# PxALabs/irg-cnn-baselines

## Resumen

Irg-cnn-baselines es un conjunto de treinta clasificadores CNN entrenados desde cero (3 biosamples x 2 arquitecturas x 5 semillas) que predicen si una ventana de 1.000 pb del genoma humano corresponde a un elemento regulador candidato (cCRE: PLS, pELS o dELS) de un biosample concreto de ENCODE, frente a fondo genómico emparejado por contenido GC. Lo desarrolla PxALabs como parte del proyecto `interpretable-regulatory-genomics` y se publica en Hugging Face con licencia MIT.

No hay modelos preentrenados ni modelos de lenguaje implicados: son redes convolucionales pequeñas (7.937 y 189.185 parámetros) entrenadas específicamente sobre las tablas `*_gc_matched` del dataset `PxALabs/encode-regulatory-elements` v2.1. Su relevancia radica en que sirven como línea base reproducible y ligera para clasificación de secuencias reguladoras y para probar métodos de interpretabilidad, con pesos en safetensors, manifiesto de integridad y métricas por semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ShallowCNN y AttnCNN) |
| Parametros totales | 7.937 (ShallowCNN) / 189.185 (AttnCNN) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada fija de 1.000 pb) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión nativa) |
| Idiomas soportados | no disponible (modelo de secuencias de ADN, no de texto natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ShallowCNN tiene 7.937 parámetros: Conv1d(4->128, k=15) -> ReLU -> global max pool -> dropout 0.3 -> capa lineal. AttnCNN tiene 189.185 parámetros: Conv1d(4->128, k=15) -> ReLU -> MaxPool(4) -> Conv1d(128, k=7) -> ReLU -> self-attention de 4 cabezas con residual y LayerNorm -> mean+max pooling -> dropout 0.3 -> capa lineal. La predicción promedia las dos hebras (forward y reverse-complement).

El entrenamiento usa AdamW (weight decay 0.01), batch 256, precisión mixta, aumento por reverse-complement, hasta 60 épocas con early stopping sobre AUROC de validación (paciencia 8) y ReduceLROnPlateau (factor 0.5, paciencia 2). El learning rate se elige entre {3e-4, 1e-3, 3e-3} solo con la semilla 0 sobre validación. La partición es por cromosomas: entrenamiento chr1-14, X, Y; validación chr15-18; test chr19-22. Los negativos son ventanas genómicas emparejadas por GC fuera de los cCRE del biosample, no elementos no reguladores validados.

## Capacidades

- Clasificación binaria de ventanas de ADN de 1.000 pb como cCRE de un biosample concreto (tcell, k562, gm12878).
- Predicción con promedio de hebras forward y reverse-complement.
- Modelos específicos por biosample; no se ha probado el uso cruzado entre biosamples.
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multilingües en el sentido de texto natural: opera sobre secuencias de ADN.
- Pensados como línea base para evaluar métodos de interpretabilidad.

## Casos de uso

- Clasificación de secuencias reguladoras candidatas: dado un conjunto de ventanas de 1.000 pb, el modelo devuelve la probabilidad de que pertenezcan a los cCRE de un biosample, útil para priorizar regiones en estudios genómicos.
- Evaluación de métodos de interpretabilidad: al ser redes pequeñas con filtros convolucionales inspeccionables, sirven para comparar técnicas de atribución y análisis de motivos sin el coste de modelos grandes.
- Línea base reproducible en investigación: los treinta pesos con manifiesto SHA-256 y métricas por semilla permiten reproducir resultados y comparar nuevos métodos contra una referencia estable.
- Filtrado previo en pipelines de anotación: se puede usar como primer filtro rápido (inferencia trivial en CPU) antes de análisis más costosos sobre regiones candidatas.
- Estudio de atajos composicionales: la evaluación emparejada por GC y CpG permite analizar hasta qué punto las predicciones dependen de la composición de la secuencia.
- Docencia y prototipado en genómica computacional: el código `model_def.py` y el uso mínimo con `safetensors.torch.load_file` facilitan experimentos reproducibles en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados en cromosomas de test, media ± desviación típica sobre 5 semillas. "Matched" es un subconjunto emparejado por GC y CpG o/e, no comparable con el AUROC de la tarea completa.

| Biosample | Modelo | LR | AUROC test | AUROC matched |
|---|---|---|---|---|
| tcell | ShallowCNN | 1e-3 | 0.886 ± 0.002 | 0.737 ± 0.004 |
| tcell | AttnCNN | 3e-3 | 0.891 ± 0.012 | 0.749 ± 0.026 |
| k562 | ShallowCNN | 3e-3 | 0.868 ± 0.002 | 0.768 ± 0.004 |
| k562 | AttnCNN | 3e-3 | 0.858 ± 0.007 | 0.749 ± 0.015 |
| gm12878 | ShallowCNN | 3e-3 | 0.847 ± 0.001 | 0.764 ± 0.002 |
| gm12878 | AttnCNN | 3e-3 | 0.848 ± 0.005 | 0.766 ± 0.009 |

Referencia: un XGBoost sin ajustar sobre frecuencias de 6-meros obtiene 0.881 / 0.863 / 0.834 (T cell / K562 / GM12878) en el test completo (una sola semilla). Las ganancias de las CNN sobre ese XGBoost son pequeñas (como máximo 0.014 AUROC).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (7.937 y 189.185 parámetros); el consumo real depende del batch de secuencias.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Los modelos se entrenaron en una T4.
- Cabe en cualquier GPU de consumo, y también en CPU sin aceleración.
- Opciones de despliegue: PyTorch con `safetensors.torch.load_file` y `model_def.py`; no hay integración con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irg-cnn-baselines (ShallowCNN/AttnCNN) | 7.937 / 189.185 | ventana de 1.000 pb | AUROC test 0.847-0.891 | MIT | Hugging Face (PxALabs) |
| XGBoost sobre 6-meros (referencia del proyecto) | no disponible | no disponible | AUROC test 0.834-0.881 | no disponible | citado en la model card |
| Otros modelos de clasificación de cCRE | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo para investigación: no apto para uso clínico ni para predicción de efectos de variantes.
- Cada modelo es específico del biosample con el que se entrenó; el uso cruzado entre biosamples no está probado.
- Los negativos son ventanas emparejadas por GC fuera de los cCRE del biosample, no elementos no reguladores validados.
- Las ganancias sobre XGBoost con 6-meros son pequeñas (hasta 0.014 AUROC) y el XGBoost de referencia no estaba ajustado; AttnCNN solo supera claramente en GM12878 y es inestable en T cell.
- Cinco de los seis learning rates seleccionados están en el extremo superior de la rejilla (3e-3), por lo que el óptimo podría ser mayor.
- Los atajos composicionales (GC, CpG) solo se controlan en la evaluación emparejada; el contenido repetitivo (Alu, L1) no se controla.
- No se ha probado la correspondencia entre filtros y motivos: no deben interpretarse los filtros como sitios de unión de factores de transcripción.
- Nota de datos: las tablas antiguas llamadas `k562_*` correspondían a elementos de células T; estos pesos usan las tablas corregidas v2.1.
- Uso de semillas: debe usarse el conjunto de cinco semillas y reportar la dispersión; no elegir una "mejor semilla" sobre el test.
- Licencia MIT para pesos y código; los datos derivan de ENCODE SCREEN v4 y GRCh38, por lo que conviene acreditar a ENCODE.

## Enlaces

- Hugging Face: https://huggingface.co/PxALabs/irg-cnn-baselines
- Repositorio del proyecto: https://github.com/PxA-Labs/interpretable-regulatory-genomics
- Dataset: https://huggingface.co/datasets/PxALabs/encode-regulatory-elements
- Análisis completo y caveats: `docs/results/cnn_tuned.md` en el repositorio de GitHub
- Kernel de entrenamiento: `purvanshj009/irg-07-cnn-tuned` v2 (Kaggle)
