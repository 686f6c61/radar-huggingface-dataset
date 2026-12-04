# soumickmj/DILITHIUM_WeaklySup_AttWNet3D_MIP

## Resumen

DILITHIUM (Attention WNet, weakly supervised, single-axis MIP) es un modelo de segmentación 3D de vasos cerebrales en imágenes de angiografía por resonancia magnética Time-of-Flight (TOF-MRA) a 7 Tesla. Lo desarrolla Soumick Majumdar (usuario `soumickmj` en Hugging Face) y forma parte de una colección de seis modelos publicados junto al artículo *DILITHIUM: Deep learning with limited supervision for the segmentation of vessels in high-resolution 7T MRAs using unsupervised and weakly-supervised learning*. El modelo resuelve el problema de la segmentación vascular cerebral de alta resolución cuando las anotaciones 3D completas son escasas, mediante aprendizaje débilmente supervisado sobre proyecciones de máxima intensidad (MIP).

Técnicamente es una WNet 3D con atención (Attention WNet) que opera sobre parches de 32x32x32 vóxeles con normalización min-max por parche. El repositorio contiene cinco checkpoints, uno por cada fold de validación cruzada (fold0 a fold4), entrenados sobre el dataset StudyForrest 7T TOF-MRA (0,3 mm isotrópico) con anotaciones SMILE-UHURA. Cada checkpoint incluye su propia regla de binarización calibrada (`postprocessing.json`), lo que refleja que la umbralización label-free no funciona con estos pesos.

El modelo es relevante para la comunidad de imagen médica porque demuestra que es posible entrenar segmentadores vasculares 3D con supervisión débil (pérdida MIP sobre la proyección axial de la anotación) y obtener resultados utilizables en volúmenes de test no vistos, con un Dice mediano de 60,6 en volúmenes libres de artefactos. Su licencia Apache 2.0 y la disponibilidad del código facilitan la reproducibilidad y la adaptación a datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Attention WNet 3D (encoder-decoder con conexiones densas y atención) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; parches de 32x32x32 vóxeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un `model.safetensors` por fold) |

## Arquitectura y entrenamiento

La arquitectura es una WNet 3D con mecanismos de atención, diseñada para segmentación volumétrica de vasos. El modelo procesa parches de 32x32x32 vóxeles y produce dos salidas: cinco canales softmax (`c0` a `c4`) y un mapa sigmoide de un solo canal (`feat`). El entrenamiento emplea una pérdida MIP (Focal Tversky con peso 0,1) calculada sobre la proyección de máxima intensidad axial (eje z) de la anotación, junto con una pérdida de reconstrucción perceptual (peso 1,0). Esta formulación es la clave del carácter débilmente supervisado: la supervisión se aplica sobre proyecciones 2D derivadas de las anotaciones 3D, no directamente sobre el volumen completo.

Los datos de entrenamiento provienen del dataset StudyForrest 7T TOF-MRA (resolución isotrópica de 0,3 mm) con anotaciones SMILE-UHURA. Se realizó validación cruzada de 5 folds sobre 14 volúmenes; cada fold se valida sobre los volúmenes indicados en la model card y se entrena con el resto. Los cuatro volúmenes de test nunca se usaron para entrenamiento, selección de checkpoint ni selección de regla de binarización. El entrenamiento consta de 50 épocas, tasa de aprendizaje 1e-4, tamaño de batch 15, 8.000 parches por época, normalización min-max por parche a [0, 1], pre-umbral de histograma al 3 %, precisión mixta y recorte de gradiente con norma 1. Se libera el checkpoint con menor pérdida de validación de cada fold.

## Capacidades

- Segmentación 3D de vasos cerebrales en volúmenes TOF-MRA a 7T, con salida de cinco canales de probabilidad y un mapa de características.
- Aprendizaje débilmente supervisado: entrenado con supervisión sobre proyecciones MIP axiales, lo que reduce la dependencia de anotaciones 3D completas.
- Inferencia por parches con solapamiento de 16 vóxeles y promediado de predicciones superpuestas.
- Binarización calibrada por fold mediante reglas de cuantil por volumen (`postprocessing.json`), con eliminación de componentes pequeños (<32 vóxeles) y dilatación con esfera de radio 1.
- Calibración alternativa sin etiquetas 3D: selección de canal y polaridad sobre MIPs axiales de las anotaciones de validación y umbral por volumen para alcanzar una fracción vascular esperada de aproximadamente el 1,1 % de los vóxeles.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión médica.

## Casos de uso

- Segmentación de vasos cerebrales en estudios de investigación con 7T TOF-MRA: el modelo se aplica sobre volúmenes preprocesados (pre-umbral al 3 %, normalización por el máximo del volumen) y devuelve máscaras vasculares binarias tras aplicar la regla de binarización del fold correspondiente.
- Análisis morfológico vascular en neuroimagen: las máscaras segmentadas permiten calcular volúmenes vasculares, densidad y ramificación en cohortes de estudio, aprovechando la resolución de 0,3 mm del dataset de entrenamiento.
- Evaluación de la calidad de adquisición: comparar las segmentaciones obtenidas en volúmenes con y sin artefactos de wrap-around permite cuantificar el impacto de los artefactos en la segmentación (Dice de 35,0 frente a 60,6 en los resultados del artículo).
- Investigación en aprendizaje débilmente supervisado: el modelo sirve como referencia reproducible para estudiar estrategias de supervisión sobre proyecciones MIP en lugar de anotaciones 3D completas.
- Adaptación a datos propios con recalibración: el repositorio incluye instrucciones paso a paso para recalibrar la binarización y reentrenar sobre nuevos volúmenes, útil en laboratorios con protocolos de adquisición distintos.
- Docencia y validación metodológica: los cinco folds permiten estudiar la variabilidad entre particiones de validación cruzada y la sensibilidad de la binarización en un mismo pipeline.

## Benchmarks y rendimiento

Resultados del artículo con binarización calibrada con etiquetas (Dice mediano [IQR] sobre folds x volúmenes):

| Conjunto de test | Dice mediano [IQR] |
|---|---|
| Tres volúmenes libres de artefactos (15 segmentaciones) | 60,6 [55,9, 63,8] |
| Volumen con artefactos de wrap-around (5 segmentaciones) | 35,0 [32,8, 35,8] |

Resultados con la calibración alternativa sin etiquetas 3D (Dice mediano [IQR]):

| Conjunto de test | Dice mediano [IQR] |
|---|---|
| Volúmenes libres de artefactos | 64,7 [56,7, 65,1] |
| Volumen con artefactos de wrap-around | 35,9 [34,6, 36,0] |

Dice de validación por fold (mediana):

| Fold | Volúmenes de validación | Época del checkpoint | Regla de binarización | Dice mediano |
|---|---|---|---|---|
| fold0 | sub007, sub018, sub020 | 29 | c3 > q=0,993 | 49,1 |
| fold1 | sub015, sub009, sub012 | 32 | c3 > q=0,993 | 52,1 |
| fold2 | sub005, sub011, sub008 | 29 | c2 > q=0,995 | 52,1 |
| fold3 | sub017, sub004, sub014 | 47 | c3 > q=0,997 | 55,3 |
| fold4 | sub006, sub019 | 43 | c3 > q=0,995 | 54,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio pesa 5,6 GB e incluye cinco checkpoints; cada fold individual es una fracción de ese tamaño.
- GPU recomendadas: no especificadas por el autor. Dado el procesamiento por parches de 32x32x32 y el uso de precisión mixta en entrenamiento, es probable que la inferencia quepa en GPU de consumo, pero no se dispone de cifras oficiales.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: carga mediante `transformers.AutoModel.from_pretrained` con `trust_remote_code=True` y subcarpeta por fold; el repositorio incluye el código de modelado. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, la colección DILITHIUM del mismo autor incluye otros cinco modelos de segmentación vascular 3D en 7T TOF-MRA (variantes de supervisión y arquitectura), que constituyen la alternativa más directa dentro del mismo ecosistema.

## Limitaciones y advertencias

- La binarización label-free (clúster arg-max más brillante u Otsu sobre `feat`) no funciona con estos pesos; es obligatorio usar la regla de `postprocessing.json` o la calibración alternativa por fracción vascular.
- El rendimiento cae drásticamente en volúmenes con artefactos de wrap-around (Dice mediano de 35,0 frente a 60,6), lo que limita su uso en adquisiciones con ese tipo de artefacto.
- Entrenado exclusivamente con datos StudyForrest 7T TOF-MRA a 0,3 mm; la generalización a otras intensidades de campo, resoluciones o protocolos no está validada.
- El Dice mediano en validación (49,1 a 55,3) es moderado; la segmentación vascular fina puede ser incompleta.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí existe riesgo de falsos positivos y negativos en la máscara segmentada.
- Sesgos conocidos: no documentados en la información disponible; la cohorte de entrenamiento (StudyForrest) puede no ser representativa de otras poblaciones.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es una herramienta de investigación en imagen médica y no está validado para uso clínico.
- No es un modelo de lenguaje: no soporta idiomas, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumickmj/DILITHIUM_WeaklySup_AttWNet3D_MIP
- Colección DILITHIUM (seis modelos): https://huggingface.co/collections/soumickmj/dilithium-3d-vessel-segmentation-in-7t-tof-mra-6b12f13ec7734f29334e6c21
- Código e instrucciones paso a paso: https://github.com/soumickmj/DILITHIUM
- Instrucciones para segmentar datos propios: https://github.com/soumickmj/DILITHIUM#step-by-step-segmenting-your-own-data-with-the-trained-models
