# soumickmj/DILITHIUM_WeaklySup_WNetMSS3D_mMIP

## Resumen

DILITHIUM es un modelo de segmentación de vasos cerebrales en imágenes de angiografía por resonancia magnética (MRA) Time-of-Flight (TOF) a 7 teslas, desarrollado por Soumick Majumdar (soumickmj) en el marco del proyecto DILITHIUM. El modelo resuelve el problema de la segmentación vascular cerebral de alta resolución cuando las anotaciones 3D son escasas o inexistentes, mediante un esquema de aprendizaje débilmente supervisado que combina una pérdida sobre proyecciones de máxima intensidad (MIP) en los tres ejes con una pérdida de reconstrucción perceptual.

La arquitectura es una WNet 3D (MSS WNet) que procesa parches de 32x32x32 vóxeles y produce cinco canales softmax más un mapa sigmoide auxiliar. El repositorio contiene cinco modelos, uno por cada fold de validación cruzada de 5 pliegues, entrenados sobre 14 volúmenes del dataset StudyForrest 7T TOF-MRA con anotaciones SMILE-UHURA a 0,3 mm isotrópicos.

El modelo es relevante por su enfoque de supervisión limitada: la binarización final requiere una regla de calibración por fold (`postprocessing.json`) que puede derivarse alternativamente sin etiquetas 3D mediante calibración 2D sobre MIPs axiales y una fracción vascular esperada de aproximadamente el 1,1 % de los vóxeles. La licencia Apache 2.0 y la disponibilidad del código facilitan su reutilización en investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WNet 3D (MSS WNet) con encoder/decoder y pérdida MIP multi-eje |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: parches 3D de 32x32x32 vóxeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (modelo de imagen médica, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` por fold) |

## Arquitectura y entrenamiento

Se trata de una WNet 3D (MSS WNet) para segmentación de imágenes médicas volumétricas. El modelo procesa parches de 32x32x32 vóxeles y emite cinco canales softmax (`c0` a `c4`) más un mapa sigmoide de un solo canal (`feat`). El entrenamiento emplea una pérdida MIP (Focal Tversky, peso 0,1) calculada sobre las proyecciones de máxima intensidad a lo largo de los tres ejes, junto con una pérdida de reconstrucción perceptual (peso 1,0). Este esquema permite aprender de supervisión débil sin depender exclusivamente de máscaras 3D densas.

Los datos provienen del dataset StudyForrest 7T TOF-MRA (0,3 mm isotrópicos) con anotaciones SMILE-UHURA. Se realizó validación cruzada de 5 pliegues sobre 14 volúmenes; cada fold se valida sobre los volúmenes indicados en la model card y se entrena con el resto. Los cuatro volúmenes de test nunca se usaron para entrenamiento, selección de checkpoint ni selección de regla. Hiperparámetros: 50 épocas, learning rate 1e-4, batch size 15, 8.000 parches por época, normalización min-max por parche a [0, 1], pre-umbral de histograma al 3 %, precisión mixta y recorte de gradiente con norma 1. Se libera el checkpoint con menor pérdida de validación. En inferencia, el volumen se divide por su máximo (una escala por volumen) y no se normaliza parche a parche.

## Capacidades

- Segmentación 3D de vasos cerebrales en MRA TOF a 7T, con resolución isotrópica de 0,3 mm.
- Segmentación débilmente supervisada: entrenamiento con pérdida MIP multi-eje y reconstrucción perceptual.
- Producción de mapas de probabilidad multicanal (5 canales softmax) más un mapa de características sigmoide.
- Binarización calibrada por fold mediante reglas de cuantil por volumen (`postprocessing.json`).
- Calibración alternativa sin etiquetas 3D: selección de canal y polaridad sobre MIPs axiales y umbral por fracción vascular esperada (~1,1 % de vóxeles).
- Inferencia por parches con solapamiento de 16 vóxeles y promediado de predicciones.
- No soporta tool calling, agentes, texto, visión natural ni audio.

## Casos de uso

- Segmentación de vasos cerebrales en estudios de investigación con MRA TOF 7T: el modelo procesa volúmenes completos por parches de 32x32x32 con solapamiento de 16 vóxeles, adecuado para pipelines de neuroimagen de alta resolución.
- Análisis de angiografía en cohortes sin anotaciones 3D: la calibración alternativa 2D permite generar máscaras sin etiquetas 3D, usando la fracción vascular esperada del ~1,1 % para fijar el umbral por volumen.
- Extracción de máscaras vasculares para análisis morfológico o volumétrico: los mapas de probabilidad multicanal permiten estudiar la distribución espacial de los vasos y comparar entre sujetos.
- Preprocesado para registro y análisis de conectividad: las máscaras vasculares pueden usarse para enmascarar o ponderar análisis posteriores en estudios de fMRI o angiografía.
- Evaluación de robustez ante artefactos: el modelo incluye resultados específicos para volúmenes con artefactos de wrap-around (Dice mediana 35,7), útil para caracterizar el comportamiento en datos de calidad heterogénea.
- Reproducción de investigación: los cinco folds publicados y el código en GitHub permiten replicar los resultados del paper y comparar con nuevas propuestas de segmentación débilmente supervisada.
- Desarrollo de métodos de supervisión limitada: sirve como baseline para investigar pérdidas MIP, calibración sin etiquetas y segmentación vascular en 7T.

## Benchmarks y rendimiento

Resultados del paper con binarización calibrada con etiquetas (Dice mediana [IQR] sobre folds x volúmenes):

| Conjunto de test | Dice mediana [IQR] |
|---|---|
| Tres volúmenes sin artefactos (15 segmentaciones) | 64,8 [56,9, 65,5] |
| Volumen con artefactos de wrap-around (5 segmentaciones) | 35,7 [34,9, 36,1] |

Resultados con calibración alternativa sin etiquetas 3D:

| Conjunto de test | Dice mediana [IQR] |
|---|---|
| Tres volúmenes sin artefactos | 64,8 [56,6, 66,1] |
| Volumen con artefactos de wrap-around | 35,4 [35,2, 35,9] |

Dice de validación por fold (mediana):

| Fold | Volúmenes de validación | Época del checkpoint | Regla de binarización | Dice validación (mediana) |
|---|---|---|---|---|
| fold0 | sub007, sub018, sub020 | 38 | c4 > q=0,995 | 48,8 |
| fold1 | sub015, sub009, sub012 | 37 | c0 < q=0,993 | 52,7 |
| fold2 | sub005, sub011, sub008 | 29 | c1 < q=0,995 | 57,5 |
| fold3 | sub017, sub004, sub014 | 38 | c0 < q=0,995 | 54,5 |
| fold4 | sub006, sub019 | 26 | c1 < q=0,995 | 54,7 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 5,6 GB e incluye cinco checkpoints, por lo que cada fold individual es sustancialmente menor. La inferencia por parches de 32x32x32 es ligera en memoria, pero el volumen completo debe residir en memoria o procesarse por bloques.
- GPU recomendadas: cualquier GPU con suficiente memoria para el checkpoint y los parches; no se especifican modelos concretos. Una GPU consumer moderna (por ejemplo, RTX 3090 o RTX 4090) es probablemente suficiente para un fold, aunque no se confirma en la información disponible.
- Cabe en GPU consumer: probablemente sí para un fold individual, dado el tamaño del repositorio y el tamaño de parche; no confirmado.
- Opciones de despliegue: carga mediante `transformers.AutoModel.from_pretrained` con `trust_remote_code=True` y subfolder por fold; el código de modelado se incluye en el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El paper referencia el propio proyecto DILITHIUM con seis modelos en la colección de Hugging Face, pero no se proporcionan datos comparativos frente a alternativas externas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DILITHIUM WeaklySup WNetMSS3D mMIP | no disponible | parches 32x32x32 | Dice test 64,8 (sin artefactos) | Apache 2.0 | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La binarización sin etiquetas (arg-max del cluster más brillante u Otsu sobre `feat`) no funciona para estos modelos; es necesario usar la regla de `postprocessing.json` o la calibración alternativa 2D.
- El rendimiento cae drásticamente en volúmenes con artefactos de wrap-around (Dice mediana 35,7 frente a 64,8 en volúmenes sin artefactos).
- El modelo está entrenado específicamente en MRA TOF 7T a 0,3 mm; no se garantiza su generalización a otras modalidades, resoluciones o intensidades de campo.
- Requiere preprocesado específico: pre-umbral al 3 % del histograma, normalización por el máximo del volumen y no por parche.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Riesgo de alucinación no aplica en el sentido habitual, pero pueden aparecer falsos positivos o negativos en la segmentación vascular, especialmente en regiones de bajo contraste.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda validar el modelo en el dominio de aplicación antes de usarlo en entornos clínicos; no es un dispositivo médico.
- El repositorio tiene muy pocas descargas (9) y ningún like, lo que sugiere una validación externa limitada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/soumickmj/DILITHIUM_WeaklySup_WNetMSS3D_mMIP
- Colección DILITHIUM (seis modelos): https://huggingface.co/collections/soumickmj/dilithium-3d-vessel-segmentation-in-7t-tof-mra-6b12f13ec7734f29334e6c21
- Código en GitHub: https://github.com/soumickmj/DILITHIUM
- Instrucciones paso a paso: https://github.com/soumickmj/DILITHIUM#step-by-step-segmenting-your-own-data-with-the-trained-models
