# postech-lst/mfg-tsfm-checkpoints

## Resumen

El repositorio `postech-lst/mfg-tsfm-checkpoints` es un archivo de checkpoints de investigación publicado por el laboratorio LST de POSTECH (Jaechan Lee) para un estudio sobre modelos fundacionales de series temporales aplicados al dominio de fabricación. No se trata de un modelo único, sino de una colección de pesos entrenados a partir de `AutonLab/MOMENT-1-{small,large}`, un modelo fundacional de series temporales basado en transformer, para comparar dos estrategias de entrenamiento: preentrenamiento continuado (CPT) frente a preentrenamiento desde cero (scratch), así como el efecto del escalado de datos y la composición de dominios.

El interés del repositorio es metodológico: documenta cómo se comporta un modelo fundacional de series temporales cuando se especializa en un corpus industrial de 65 dominios de fabricación, con múltiples configuraciones de learning rate, semillas y volúmenes de datos (desde 1k hasta 128k pasos). El repositorio incluye además estados de entrenamiento reanudables y manifiestos de inventario de ficheros.

El tamaño del repositorio (188,9 GB) refleja la acumulación de decenas de checkpoints de dos variantes de MOMENT-1, no un único modelo de ese tamaño. La licencia es MIT y los tags indican uso previsto en investigación sobre series temporales industriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (MOMENT-1, modelo fundacional de series temporales) |
| Parametros totales | no disponible (depende de la variante: MOMENT-1-Small o MOMENT-1-Large) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de series temporales, no tokens de texto; no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales, no de texto) |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoints PyTorch) y `latest_stable.pt`; manifiesto en CSV |

## Arquitectura y entrenamiento

El modelo base es MOMENT-1, un transformer encoder diseñado para series temporales que se preentrena con enmascaramiento de parches (masked patch reconstruction) sobre datos multivariantes. El estudio parte de los checkpoints públicos `AutonLab/MOMENT-1-small` y `AutonLab/MOMENT-1-large` y aplica dos regímenes: preentrenamiento continuado (CPT) sobre el corpus de fabricación de 65 dominios, y preentrenamiento desde cero (scratch) sobre el mismo corpus. Se exploran learning rates de 1e-5 y 3e-4 para Large, y 1e-3 y 1e-4 para Small, con 3 semillas en la mayoría de configuraciones y rangos de pasos de 1k a 128k.

El repositorio también cubre experimentos de escalado de datos (subconjuntos al 12,5 % del corpus), composición de dominios (subconjuntos M, B, MB, R, RM, RB, RMB) y sondas con máscara fija (1/8 y Full, con extensión a 64k). No se documentan en la model card detalles sobre volumen total de tokens, composición exacta del dataset ni uso de RLHF/DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Reconstrucción y representación de series temporales multivariantes mediante enmascaramiento de parches.
- Extracción de embeddings para tareas downstream (clasificación, detección de anomalías, forecasting) mediante fine-tuning.
- Adaptación a dominios industriales de fabricación gracias al preentrenamiento sobre 65 dominios.
- Soporte de entrenamiento reanudable mediante estados `states/step_*.pt` y `latest_stable.pt`.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo numérico de series temporales.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Monitorización predictiva de maquinaria industrial: usar los embeddings del checkpoint CPT para detectar desviaciones en sensores de vibración y temperatura, aprovechando el preentrenamiento sobre dominios de fabricación.
- Detección de anomalías en líneas de producción: fine-tuning ligero sobre el encoder congelado para clasificar segmentos normales frente a fallos, reduciendo la necesidad de datos etiquetados.
- Forecasting de variables de proceso: adaptar la cabeza de reconstrucción para predecir la evolución de señales multivariantes en ventanas cortas.
- Investigación comparativa de estrategias de preentrenamiento: reutilizar los checkpoints CPT y scratch para reproducir los experimentos de escalado de datos y composición de dominios.
- Benchmarking interno de modelos fundacionales de series temporales: emplear los distintos learning rates y semillas como línea base frente a nuevos modelos.
- Clasificación de regímenes operativos: entrenar un clasificador sobre los embeddings para distinguir estados de máquina (arranque, régimen estable, parada) en datos de planta.
- Estudio de transferencia entre dominios: evaluar cómo afecta el subconjunto de dominios (M, B, MB, R, RM, RB, RMB) al rendimiento en un dominio objetivo concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende de la variante (MOMENT-1-Small o Large) y del tamaño de lote y ventana de series temporales.
- GPU recomendadas: no especificadas en la model card; por el tamaño de los checkpoints y el régimen de entrenamiento, se recomienda GPU con al menos 16-24 GB para fine-tuning de la variante Small y 40-80 GB (A100/H100) para Large en configuraciones de lote amplio.
- Compatibilidad con GPU de consumo: probable para inferencia de la variante Small en GPUs de 8-16 GB (RTX 3060/4070/4090), no confirmada en la documentación.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo PyTorch de series temporales, el despliegue se haría mediante scripts propios o TorchServe.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| postech-lst/mfg-tsfm-checkpoints (MOMENT-1 CPT/scratch) | no disponible (Small/Large) | no disponible | Series temporales de fabricación | MIT | Hugging Face |
| AutonLab/MOMENT-1-small | no disponible | no disponible | Series temporales generales | MIT (según modelo base) | Hugging Face |
| AutonLab/MOMENT-1-large | no disponible | no disponible | Series temporales generales | MIT (según modelo base) | Hugging Face |
| Chronos (Amazon) | no disponible | no disponible | Series temporales | Apache 2.0 | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Repositorio de investigación: los checkpoints corresponden a experimentos académicos y no están validados para producción.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes.
- El corpus de entrenamiento son 65 dominios de fabricación; el rendimiento fuera de ese dominio puede degradarse.
- No se documentan sesgos ni evaluación de robustez frente a datos ruidosos o distribution shift.
- Riesgo de sobreajuste a las condiciones específicas del corpus industrial utilizado; se recomienda validación en el dominio objetivo antes de desplegar.
- El tamaño del repositorio (188,9 GB) implica costes de almacenamiento y descarga elevados; conviene descargar solo los checkpoints necesarios mediante el manifiesto `HF_CHECKPOINT_MANIFEST.csv`.
- Licencia MIT permite uso comercial, pero el modelo base MOMENT-1 debe verificarse por separado.
- Los estados `latest_stable.pt` y `states/step_*.pt` son reanudables y no necesariamente checkpoints finales; no deben usarse como modelos publicados sin verificar la convergencia.

## Enlaces

- Hugging Face: https://huggingface.co/postech-lst/mfg-tsfm-checkpoints
- Repositorio de código y resultados: `za2chan/cpt_vs_scratch` (referenciado en la model card)
- Modelo base MOMENT-1-small: https://huggingface.co/AutonLab/MOMENT-1-small
- Modelo base MOMENT-1-large: https://huggingface.co/AutonLab/MOMENT-1-large
- Manifiesto de checkpoints: `HF_CHECKPOINT_MANIFEST.csv` (incluido en el repositorio)
- Resumen de almacenamiento: `HF_STORAGE_SUMMARY.md` (incluido en el repositorio)
