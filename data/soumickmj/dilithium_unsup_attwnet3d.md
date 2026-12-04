# soumickmj/DILITHIUM_UnSup_AttWNet3D

## Resumen

DILITHIUM UnSup AttWNet3D es un modelo de segmentación de vasos cerebrales en imágenes de angiografía por resonancia magnética (MRA) Time-of-Flight (TOF) a 7 teslas. Lo desarrolla Soumick Majumdar (soumickmj) y forma parte de la colección DILITHIUM, un conjunto de seis modelos 3D para segmentación vascular en 7T TOF-MRA. El modelo resuelve un problema clásico en neuroimagen: segmentar la vasculatura cerebral en imágenes de alta resolución sin depender de anotaciones volumétricas completas durante el entrenamiento.

La arquitectura es una WNet 3D con módulos de atención (Attention WNet), entrenada de forma no supervisada mediante una pérdida de normalised cut suave combinada con una pérdida de reconstrucción perceptual. El repositorio contiene cinco checkpoints, uno por fold de validación cruzada de 5 pliegues sobre 14 volúmenes del estudio StudyForrest 7T TOF-MRA (0,3 mm isotrópico) con anotaciones SMILE-UHURA.

Es relevante porque demuestra que es posible segmentar vasos cerebrales en 7T sin usar anotaciones durante el entrenamiento, un escenario realista dado que las anotaciones volumétricas de vasculatura son extremadamente costosas de producir. El modelo se distribuye con licencia Apache 2.0 y código asociado en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WNet 3D (Attention WNet), encoder-decoder con atencion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D, parches de 32x32x32 vóxeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de imagen medica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un `model.safetensors` por fold) |

## Arquitectura y entrenamiento

El modelo es una WNet 3D con atención (Attention WNet) que procesa parches de 32x32x32 vóxeles con un solo canal de entrada. La salida del encoder son cinco canales softmax (`c0` a `c4`) y un mapa sigmoide de un canal (`feat`). El entrenamiento es no supervisado: no se usa ninguna anotación. La función de pérdida combina una pérdida de normalised cut suave (peso 0,1) con una pérdida de reconstrucción perceptual (peso 1,0).

Los datos de entrenamiento provienen del StudyForrest 7T TOF-MRA con resolución isotrópica de 0,3 mm y anotaciones SMILE-UHURA. Se realiza validación cruzada de 5 pliegues sobre 14 volúmenes; cada fold se entrena con los volúmenes restantes y se valida con los listados en la model card. Los cuatro volúmenes de test nunca se usaron para entrenamiento, selección de checkpoint ni selección de reglas de binarización. El entrenamiento dura 50 épocas, con tasa de aprendizaje 1e-4, batch de 15, 8.000 parches de 32x32x32 por época, normalización min-max por parche a [0, 1], pre-umbral de histograma al 3 %, precisión mixta y recorte de gradiente con norma 1. Se publica el checkpoint con menor pérdida de validación.

Una innovación destacable es el esquema de binarización calibrado por fold: cada `postprocessing.json` define el canal de salida, la polaridad y el cuantil por volumen, elegidos sobre dos o tres volúmenes anotados de validación. La model card advierte explícitamente que la binarización sin etiquetas (clúster arg-max más brillante u Otsu sobre `feat`) no funciona para estos modelos.

## Capacidades

- Segmentación 3D de vasos cerebrales en imágenes 7T TOF-MRA mediante parches de 32x32x32 vóxeles.
- Inferencia con solapamiento de 16 vóxeles entre parches y promediado de predicciones.
- Salida de cinco canales softmax y un mapa de características sigmoide.
- Pre-umbral de histograma configurable (3 % del rango de intensidad) y normalización por volumen.
- Binarización calibrada por fold con regla definida en `postprocessing.json` (cuantil por volumen, eliminación de componentes menores de 32 vóxeles, dilatación con esfera de radio 1).
- Alternativa de calibración sin etiquetas 3D: `alternative_2d_calibration`, que usa MIPs axiales de las anotaciones de validación y ajusta el umbral por volumen para que la máscara contenga la fracción vascular esperada (aproximadamente 1,1 % de los vóxeles).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente de visión médica.

## Casos de uso

- Segmentación de vasculatura cerebral en estudios de investigación con 7T TOF-MRA: el modelo procesa volúmenes completos por parches con solapamiento y genera máscaras binarias de vasos, adecuado para pipelines de neuroimagen que no disponen de anotaciones volumétricas.
- Análisis morfológico vascular en cohortes: al generar máscaras de vasos de forma automática, permite calcular métricas de densidad vascular, tortuosidad o volumen vascular por sujeto en estudios poblacionales.
- Preprocesado para registro y análisis de conectividad: las máscaras vasculares pueden usarse para enmascarar o ponderar análisis posteriores de flujo o estructura en imágenes 7T.
- Investigación en aprendizaje no supervisado aplicado a imagen médica: el modelo sirve como referencia reproducible de segmentación sin anotaciones, con checkpoints por fold y reglas de binarización documentadas.
- Evaluación comparativa de métodos de segmentación vascular: al publicarse los cinco folds con sus métricas de validación (Dice mediana entre 36,8 y 50,5), permite comparaciones controladas con otros métodos sobre el mismo protocolo.
- Despliegue en entornos de investigación con GPU de gama alta: la inferencia por parches de 32x32x32 con solapamiento de 16 vóxeles es viable en GPUs con memoria suficiente para lotes moderados, integrándose en pipelines de Python con `transformers` y `trust_remote_code=True`.

## Benchmarks y rendimiento

Resultados reportados en la model card (paper, binarización calibrada con etiquetas, Dice mediana [IQR] sobre folds x volúmenes):

| Conjunto de test | Segmentaciones | Dice mediana [IQR] |
|---|---|---|
| Tres volúmenes sin artefactos | 15 | 53,8 [49,5; 60,2] |
| Volumen con artefactos wrap-around | 5 | 32,6 [31,9; 32,7] |
| Tres volúmenes sin artefactos (calibración 2D alternativa) | no disponible | 54,2 [48,7; 60,3] |
| Volumen con artefactos wrap-around (calibración 2D alternativa) | no disponible | 32,7 [32,5; 33,1] |

Resultados de validación por fold:

| Fold | Volúmenes de validación | Época del checkpoint | Regla de binarización | Dice mediana de validación |
|---|---|---|---|---|
| fold0 | sub007, sub018, sub020 | 34 | c2 > q=0,995 | 38,1 |
| fold1 | sub015, sub009, sub012 | 44 | c4 > q=0,995 | 46,1 |
| fold2 | sub005, sub011, sub008 | 48 | c2 > q=0,995 | 45,2 |
| fold3 | sub017, sub004, sub014 | 45 | c3 > q=0,995 | 50,5 |
| fold4 | sub006, sub019 | 47 | c1 > q=0,995 | 36,8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de segmentación de imagen médica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 5,6 GB y contiene cinco checkpoints, por lo que cada fold individual es del orden de 1 GB o menos en safetensors.
- GPU recomendadas: no especificadas en la información disponible; por el tamaño del modelo y el procesamiento por parches de 32x32x32, es viable en GPUs de gama alta (A100, H100) y probablemente en GPUs de consumo con memoria suficiente (RTX 3090, RTX 4090), aunque no se confirma en la model card.
- Cabe en GPU de consumo: no confirmado explícitamente; el tamaño de los pesos por fold sugiere que sí, pero no hay datos oficiales.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y subcarpeta por fold; el código de modelado se incluye en el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/parche | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DILITHIUM UnSup AttWNet3D | WNet 3D con atención, no supervisado | no disponible | parches 32x32x32 | Apache 2.0 | Hugging Face, 5 folds |
| DILITHIUM (otros modelos de la colección) | Variantes 3D de segmentación vascular 7T TOF-MRA | no disponible | no disponible | Apache 2.0 | Hugging Face (colección DILITHIUM) |
| Modelos de segmentación vascular con aprendizaje supervisado | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (segmentación vascular 3D en 7T TOF-MRA) en términos de parámetros, contexto o rendimiento. La comparación más directa es con los otros modelos de la propia colección DILITHIUM, cuyas especificaciones no se detallan en esta ficha.

## Limitaciones y advertencias

- La binarización sin etiquetas no funciona: la model card indica explícitamente que el clúster arg-max más brillante o el umbral de Otsu sobre `feat` no producen resultados válidos; es necesario usar la regla de `postprocessing.json` o la calibración 2D alternativa.
- La calibración de la regla de binarización requiere dos o tres volúmenes anotados de validación, lo que introduce dependencia de anotaciones parciales.
- Rendimiento degradado en volúmenes con artefactos wrap-around: Dice mediana de 32,6 frente a 53,8 en volúmenes sin artefactos.
- Variabilidad entre folds: Dice mediana de validación entre 36,8 y 50,5, lo que indica sensibilidad al fold y a los volúmenes de validación.
- Entrenado exclusivamente con datos StudyForrest 7T TOF-MRA a 0,3 mm isotrópico; la generalización a otras resoluciones, secuencias o equipos no está documentada.
- Sin datos sobre sesgos demográficos ni composición de la cohorte más allá del estudio de origen.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí de falsos positivos o negativos en la segmentación vascular; la eliminación de componentes menores de 32 vóxeles puede descartar vasos pequeños.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es una herramienta de investigación en imagen médica; no está validado para uso clínico ni diagnóstico.
- El uso de `trust_remote_code=True` implica ejecutar código del autor; conviene revisar el código de modelado incluido en el repositorio antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumickmj/DILITHIUM_UnSup_AttWNet3D
- Colección DILITHIUM: https://huggingface.co/collections/soumickmj/dilithium-3d-vessel-segmentation-in-7t-tof-mra-6b12f13ec7734f29334e6c21
- Código en GitHub: https://github.com/soumickmj/DILITHIUM
- Instrucciones paso a paso: https://github.com/soumickmj/DILITHIUM#step-by-step-segmenting-your-own-data-with-the-trained-models
