# nikkikaelar/rfuav-psd-z-cpu

## Resumen

`nikkikaelar/rfuav-psd-z-cpu` es un clasificador lineal de espectrogramas diseñado para deteccion de drones DJI a partir de senales de radiofrecuencia. Lo desarrolla el autor independiente nikkikaelar dentro de la serie "ANTIMEME research" y se publica bajo licencia MIT. No es una red neuronal profunda: es un modelo lineal L2-regularizado de 645 parametros que opera sobre una representacion de 128 caracteristicas extraidas de espectrogramas en escala de grises z-scored.

El problema que aborda es la clasificacion de cinco clases de UAV DJI (`DJI AVATA2`, `DJI FPV COMBO`, `DJI MAVIC3 PRO`, `DJI MINI3`, `DJI MINI4 PRO`) en escenarios de counter-UAS (contramedidas antidron). Su relevancia tecnica esta en la metodologia: el autor demuestra que eliminar caracteristicas dependientes del colormap MATLAB `parula` y del brillo por fotograma cierra un atajo espurio de 12 pixeles de borde y mantiene senal de ocupacion frecuencial util en paquetes de captura no vistos.

El modelo se ejecuta exclusivamente en CPU con `numpy` y `Pillow`, sin PyTorch ni GPU, lo que lo hace desplegable en entornos de bajo coste. El repo ocupa 0.0 GB y los pesos en disco rondan los 4 KB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo lineal (softmax lineal con regularizacion L2, C=1.0) sobre vector de 128 caracteristicas |
| Parametros totales | 645 (5 x 128 pesos + 5 sesgos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada fija de espectrograma 160x128) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante en `.npz`) |
| Idiomas soportados | Ingles (etiqueta `en` en metadatos) |
| Licencia | MIT |
| Formato de pesos | `.npz` (NumPy), ~4 KB, con SHA-256 en `weights/psd_z_linear.npz.sha256` |

## Arquitectura y entrenamiento

La arquitectura es un clasificador lineal softmax sobre un vector de 128 dimensiones. Cada espectrograma de entrada se redimensiona a 160x128, se convierte a luminancia en escala de grises segun ITU-R BT.601, se normaliza z-score por imagen (para eliminar offsets de ganancia del receptor y del ruido de fondo) y se colapsa a lo largo del eje temporal en 64 bandas de frecuencia, calculando la media y la desviacion tipica de cada banda (64 + 64 = 128 floats). La cabeza es un softmax lineal con regularizacion L2 y C=1.0 sobre las cinco clases DJI.

El entrenamiento se realizo sobre los 6.487 espectrogramas DJI-5 del dataset `kitofrank/RFUAV` (42 paquetes de captura recuperados, revision `d91868143eb148bb5d87aa078e15ed3f8e1e7ed3`), renderizados con el pipeline MATLAB `ImageSet-AllDrones-MatlabPipeline`. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO (no aplica a un clasificador). La innovacion tecnica destacable es el analisis de atajos: el autor verifica que quitar el colormap RGB `parula` y los offsets de brillo por fotograma mantiene la senal de ocupacion frecuencial y elimina un atajo de 12 pixeles de borde, pasando de 0.9741 within-pack a resultados pack-disjoint de 0.9508.

## Capacidades

- Clasificacion de espectrogramas de RF en cinco clases de drones DJI.
- Inferencia pura en CPU con `numpy` y `Pillow`, sin dependencias de PyTorch ni GPU.
- Independencia de colormap: usa luminancia en escala de grises con z-score por imagen.
- Salida en JSON por imagen con `prediction`, `confidence` y probabilidades completas por clase (`probs`).
- Robustez a cambios de ganancia del receptor y del ruido de fondo gracias a la normalizacion z-score.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general ni audio.

## Casos de uso

- Deteccion de drones en sistemas counter-UAS: el modelo clasifica espectrogramas de RF en cinco clases DJI con 0.9508 de accuracy pack-disjoint, suficiente para alertar sobre la presencia y el tipo de UAV en un perimetro vigilado.
- Despliegue en hardware embebido o edge: al requerir solo `numpy` y `Pillow` y pesos de ~4 KB, puede ejecutarse en Raspberry Pi, mini-PC o contenedores sin GPU en estaciones de monitorizacion de campo.
- Baseline de investigacion en clasificacion de senales RF: sirve como referencia reproducible para comparar modelos mas complejos (CNN, transformers) sobre el mismo dataset `kitofrank/RFUAV`.
- Auditoria de integridad de splits: el modelo y los scripts asociados permiten verificar que un split no filtra paquetes de captura entre train y test, evitando metricas infladas (0.9987 oficial frente a 0.9508 pack-disjoint).
- Clasificacion en pipelines de grabacion offline: procesamiento por lotes de espectrogramas almacenados para etiquetado retrospectivo de capturas de RF.
- Prototipado rapido de sistemas de guerra electronica defensiva: permite validar la viabilidad de la ocupacion frecuencial como caracteristica discriminante antes de invertir en modelos mas pesados.
- Integracion en sistemas de alerta de bajo coste: el modelo puede alimentar un servicio que reciba imagenes de espectrograma y devuelva la clase detectada con su confianza en una linea JSON.

## Benchmarks y rendimiento

| Regimen de split | Accuracy | Macro-F1 | Notas |
|---|---:|---:|---|
| Oficial `train` (30%) -> `valid` (70%) | 0.9987 | 0.9985 | Mismos 42 paquetes de captura en ambos splits |
| Within-pack 5-fold CV | 0.9995 +/- 0.0006 | 0.9995 | Replica `tools/random_seg.py` |
| Pack-disjoint 5-fold GroupKFold | 0.9508 +/- 0.0309 | 0.9458 | Cero fotogramas de paquetes de test en train |
| Leave-one-pack-out (42 folds) | 0.9641 +/- 0.1660 | 0.9633 | Cae a 0.1690 en `DJI AVATA2__pack03` |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (ejecucion exclusiva en CPU).
- GPU recomendadas: no aplica; el modelo no usa GPU.
- Cabe en cualquier consumer GPU o CPU: requiere solo `numpy` y `Pillow`; los pesos ocupan ~4 KB.
- Opciones de despliegue: script `predict.py` incluido en el repo, invocable con `python predict.py path/to/spectrogram.jpg`; no hay integracion con vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. El modelo es un clasificador lineal de 645 parametros sobre espectrogramas RF; no se dispone de alternativas comparables con metricas publicadas en el material facilitado.

## Limitaciones y advertencias

- Entrenado solo con los 6.487 espectrogramas MATLAB DJI-5 de `ImageSet-AllDrones-MatlabPipeline`; no se ha evaluado con capturas IQ crudas de `ValidationSet_5Drones/*.rar` ni con UAV que no sean DJI.
- Al colapsar el tiempo en un perfil frecuencial 1D, no puede separar dos drones que compartan exactamente la misma ocupacion de banda central y difieran solo en el timing de pulsos.
- El rendimiento pack-disjoint cae a 0.1690 en el paquete `DJI AVATA2__pack03`, lo que indica fragilidad ante ciertos paquetes de captura.
- Las metricas oficiales del dataset (0.9987) estan infladas por compartir paquetes de captura entre train y valid; la metrica realista es la pack-disjoint (0.9508).
- Licencia MIT: permite uso comercial, pero el modelo depende de un dataset de terceros (`kitofrank/RFUAV`) cuyas condiciones de uso deben verificarse por separado.
- Riesgo de sesgo hacia las cinco clases DJI entrenadas; cualquier otro modelo de dron o emisor RF queda fuera del espacio de etiquetas.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones en lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikkikaelar/rfuav-psd-z-cpu
- Dataset de auditoria de splits: https://huggingface.co/datasets/nikkikaelar/rfuav-split-integrity-audit
- Dataset base: https://huggingface.co/datasets/kitofrank/RFUAV
