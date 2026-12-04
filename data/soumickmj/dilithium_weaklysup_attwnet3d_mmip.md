# soumickmj/DILITHIUM_WeaklySup_AttWNet3D_mMIP

## Resumen

DILITHIUM (Attention WNet, weakly supervised, multi-axis MIP) es un modelo de segmentacion 3D de vasos cerebrales en angiografia por resonancia magnetica Time-of-Flight (TOF-MRA) a 7 teslas. Lo desarrolla Soumick Majumdar (soumickmj) en el marco del proyecto DILITHIUM, cuyo objetivo es la segmentacion de vasos en imagenes de alta resolucion con supervision limitada, combinando aprendizaje no supervisado y debilmente supervisado. El modelo resuelve un problema concreto: la anotacion voxel a voxel de vasculatura cerebral en volumenes 7T es extremadamente costosa, por lo que el entrenamiento se apoya en perdidas sobre proyecciones de maxima intensidad (MIP) y perdidas perceptuales de reconstruccion en lugar de mascaras densas.

Tecnicamente es una WNet 3D con atencion (Attention WNet) que procesa parches de 32x32x32 vóxeles y devuelve cinco canales softmax mas un mapa sigmoide de caracteristicas. El repositorio contiene cinco checkpoints, uno por pliegue de validacion cruzada de 5 folds sobre 14 volumenes del dataset StudyForrest 7T TOF-MRA (0,3 mm isotropico) con anotaciones SMILE-UHURA. El tamano del repo es de 5,6 GB y la licencia es Apache 2.0.

Es relevante ahora porque publica los pesos exactos reportados en el paper junto con las reglas de binarizacion por pliegue y una alternativa de calibracion 2D que no requiere etiquetas 3D, lo que facilita su reutilizacion en pipelines de investigacion clinica sobre datos propios. El modelo es de nicho: no es un modelo de lenguaje ni multimodal general, sino un segmentador de imagen medica especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WNet 3D con atencion (Attention WNet), codificador-decodificador volumetrico |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada en parches de 32x32x32 vóxeles |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de imagen medica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un `model.safetensors` por pliegue, mas `config.json`, codigo de modelado y `postprocessing.json`) |

## Arquitectura y entrenamiento

El modelo es una WNet 3D con mecanismos de atencion que opera sobre parches de 32x32x32 vóxeles con un solo canal de entrada. La salida son cinco canales softmax (`c0` a `c4`) y un mapa sigmoide de un canal (`feat`). El entrenamiento es debilmente supervisado: en lugar de mascaras densas, se optimiza una perdida MIP (Focal Tversky, peso 0,1) calculada sobre las proyecciones de maxima intensidad a lo largo de los tres ejes, mas una perdida perceptual de reconstruccion (peso 1,0).

Los datos provienen del dataset StudyForrest 7T TOF-MRA (0,3 mm isotropico) con anotaciones SMILE-UHURA. Se realiza validacion cruzada de 5 pliegues sobre 14 volumenes; cada pliegue se valida en los volumenes indicados en la model card y se entrena en el resto. Los cuatro volumenes de test nunca se usaron para entrenamiento, seleccion de checkpoint ni seleccion de reglas. El entrenamiento consta de 50 epocas, tasa de aprendizaje 1e-4, tamano de lote 15, 8.000 parches de 32x32x32 por epoca, normalizacion min-max por parche a [0, 1], pre-umbral de histograma al 3 %, precision mixta y recorte de gradiente con norma 1. Se libera el checkpoint con menor perdida de validacion (epocas 29 a 44 segun el pliegue).

En inferencia, el pipeline del paper aplica un pre-umbral al 3 % del rango de intensidad, divide el volumen por su maximo (una escala por volumen, sin normalizar parche a parche), ejecuta el codificador sobre parches con solapamiento de 16 vóxeles promediando predicciones, y binariza con la regla del `postprocessing.json` de cada pliegue (umbral por cuantil sobre un submuestreo `x[::5, ::5, ::3]`, eliminacion de componentes menores de 32 vóxeles y dilatacion con `ball(1)`). La binarizacion sin etiquetas (arg-max del cluster mas brillante u Otsu sobre `feat`) no funciona para estos modelos.

## Capacidades

- Segmentacion 3D de vasos cerebrales en volumenes TOF-MRA a 7T.
- Salida de cinco canales softmax mas un mapa de caracteristicas para post-procesado.
- Inferencia por parches con solapamiento y promedio, apta para volumenes completos.
- Calibracion de binarizacion por pliegue mediante cuantil y polaridad.
- Alternativa de calibracion 2D sin etiquetas 3D basada en MIPs axiales y fraccion de vasos esperada (aproximadamente 1,1 % de los vóxeles).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera de la imagen medica volumetrica.

## Casos de uso

- Segmentacion de vasculatura cerebral en estudios de investigacion con 7T TOF-MRA: se aplica el pipeline de inferencia por parches con solapamiento de 16 vóxeles y la regla de binarizacion del pliegue correspondiente para obtener mascaras de vasos sobre volumenes propios.
- Calibracion sin etiquetas 3D: cuando no se dispone de anotaciones volumetricas, se usa `alternative_2d_calibration` con la fraccion de vasos esperada (aproximadamente 1,1 %) y busqueda por biseccion del cuantil por volumen, lo que permite desplegar el modelo en cohortes nuevas sin anotacion densa.
- Estudios de reproducibilidad: los cinco checkpoints por pliegue permiten replicar los resultados del paper y comparar la variabilidad entre folds sobre los mismos volumenes de validacion.
- Preprocesado para analisis vascular posterior: las mascaras generadas pueden alimentar analisis de morfologia, densidad o tortuosidad vascular en pipelines de neuroimagen.
- Investigacion en aprendizaje debilmente supervisado: la combinacion de perdida MIP y perdida perceptual sirve como referencia para experimentos de segmentacion con supervision limitada en imagen medica.
- Evaluacion comparativa de segmentadores de vasos: el modelo puede actuar como linea base frente a otros metodos de segmentacion de vasculatura en 7T, con metricas Dice por pliegue y volumen.
- Docencia y prototipado en imagen medica: el codigo y los pesos permiten montar demostraciones de segmentacion volumetrica sin reentrenar.

## Benchmarks y rendimiento

Resultados del paper con binarizacion calibrada con etiquetas (Dice mediana [IQR] sobre pliegues x volumenes):

| Conjunto de test | Dice mediana [IQR] |
|---|---|
| Tres volumenes sin artefactos (15 segmentaciones) | 62,9 [56,4, 64,5] |
| Volumen con artefactos de wrap-around (5 segmentaciones) | 36,2 [34,3, 36,8] |

Resultados con la calibracion alternativa sin etiquetas 3D (Dice mediana [IQR]):

| Conjunto de test | Dice mediana [IQR] |
|---|---|
| Tres volumenes sin artefactos | 65,1 [57,5, 65,6] |
| Volumen con artefactos de wrap-around | 37,0 [36,2, 37,0] |

Dice de validacion por pliegue (mediana):

| Pliegue | Volumenes de validacion | Epoca del checkpoint | Regla de binarizacion | Dice de validacion (mediana) |
|---|---|---|---|---|
| fold0 | sub007, sub018, sub020 | 32 | c3 > q=0,993 | 48,8 |
| fold1 | sub015, sub009, sub012 | 32 | c4 > q=0,993 | 54,6 |
| fold2 | sub005, sub011, sub008 | 29 | c4 < q=0,995 | 55,5 |
| fold3 | sub017, sub004, sub014 | 44 | c3 > q=0,997 | 55,9 |
| fold4 | sub006, sub019 | 37 | c3 > q=0,995 | 54,3 |

No se han publicado en la informacion disponible resultados de benchmarks estandar de imagen medica (por ejemplo, comparaciones con metodos no supervisados o supervisados sobre los mismos volumenes) mas alla de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repo pesa 5,6 GB y contiene cinco checkpoints, por lo que cada pliegue individual es sustancialmente menor; el modelo procesa parches de 32x32x32, lo que reduce el pico de memoria frente a la inferencia sobre el volumen completo.
- GPU recomendadas: no disponible. Por el tamano de los parches y la naturaleza volumetrica, es plausible su ejecucion en GPU de consumo, pero no se confirma en la informacion disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: carga via `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y llamada a `model.model(patches, ops="enc")`; el codigo de modelado se incluye en cada subcarpeta de pliegue. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de segmentacion de vasos en 7T TOF-MRA, ni de sus parametros, contexto o licencias, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el propio proyecto DILITHIUM publica seis modelos en su coleccion de Hugging Face (este es uno de ellos), pero no se detallan sus diferencias internas ni metricas cruzadas en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en segmentacion de vasos en 7T TOF-MRA; no es un modelo general y no debe usarse fuera de ese dominio.
- La binarizacion sin etiquetas (arg-max del cluster mas brillante u Otsu sobre `feat`) no funciona segun la model card; es obligatorio usar la regla de `postprocessing.json` o la calibracion 2D alternativa.
- El rendimiento cae de forma marcada en volumenes con artefactos de wrap-around (Dice mediana 36,2 frente a 62,9 en volumenes sin artefactos).
- La calibracion por cuantil se eligio sobre dos o tres volumenes de validacion anotados, lo que puede no generalizar a otras cohortes o protocolos de adquisicion.
- Los Dice de validacion por pliegue son moderados (48,8 a 55,9 de mediana), lo que indica variabilidad entre folds y margen de mejora.
- No se documentan sesgos demograficos ni de adquisicion en la informacion disponible; al tratarse de un dataset concreto (StudyForrest), la generalizacion a otras poblaciones y equipos no esta validada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y negativos en la mascara de vasos, especialmente en zonas de bajo contraste o con artefactos.
- Uso clinico: no se documenta validacion clinica ni certificacion; el modelo es de investigacion.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el autor no ofrece garantias; conviene revisar las condiciones del dataset de origen (StudyForrest, SMILE-UHURA) para usos derivados.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumickmj/DILITHIUM_WeaklySup_AttWNet3D_mMIP
- Coleccion DILITHIUM (seis modelos): https://huggingface.co/collections/soumickmj/dilithium-3d-vessel-segmentation-in-7t-tof-mra-6b12f13ec7734f29334e6c21
- Codigo e instrucciones paso a paso: https://github.com/soumickmj/DILITHIUM
- Instrucciones para segmentar datos propios: https://github.com/soumickmj/DILITHIUM#step-by-step-segmenting-your-own-data-with-the-trained-models
