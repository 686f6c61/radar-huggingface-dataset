# rsunkara/auricle-sv-calibration-cnn-v2

## Resumen

Auricle SV Calibration CNN v2 es un modelo de regresion basado en una red neuronal convolucional 1D multimodal que estima el volumen sistolico (stroke volume, SV) a partir de ventanas de 10 segundos de senales de wearables: audio intraauricular, fotopletismografia (PPG) y seismocardiografia (SCG). Lo desarrolla el usuario rsunkara y se entrena sobre el dataset publico Auricle (PhysioNet, Christofferson et al., 2026), con 42 participantes sanos.

El modelo aborda un problema concreto de monitorizacion cardiovascular no invasiva: estimar el volumen sistolico sin cateter ni manguito de presion, usando solo sensores que pueden integrarse en un auricular. La version v2 mantiene los mismos pesos que v1 y solo reanaliza el paso de calibracion personalizada, introduciendo una calibracion con sesgo encogido (B*) que reduce el error medio absoluto de 9,35 mL a 8,99 mL en validacion cruzada sobre 37 participantes.

Es relevante como prototipo de investigacion reproducible: publica resultados con intervalos de confianza, pruebas de significacion y analisis de ruido entre ejecuciones, y advierte explicitamente de que la personalizacion no demuestra mejora estadistica sobre el modelo general. No es un dispositivo medico y no esta destinado a uso clinico. El repositorio figura con 0 GB de tamano y sin descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D multimodal (ramas de audio intraauricular, PPG y SCG, fusion y regresion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 10 s de senales |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de senales, no de texto) |
| Licencia | ODC-By 1.0 |
| Formato de pesos | PyTorch; exportacion a ONNX (segun tags) |

## Arquitectura y entrenamiento

La arquitectura es una CNN 1D multimodal con tres ramas de entrada independientes (audio intraauricular, PPG y SCG) que se fusionan antes de una cabeza de regresion que predice el volumen sistolico en mililitros. El modelo opera sobre ventanas de 10 segundos de senales de wearable y produce una estimacion continua, por lo que la tarea es de regresion supervisada y no de clasificacion.

El entrenamiento se realizo sobre 42 participantes sanos del dataset Auricle (PhysioNet, Christofferson et al., 2026, doi:10.13026/swme-vp69, licencia ODC-By 1.0). La evaluacion se hizo mediante validacion cruzada con 37 participantes retenidos de la sesion 2. La innovacion principal de la version v2 no esta en los pesos (identicos a v1) sino en el procedimiento de calibracion personalizada: B* = A + lambda·b, donde b es la media del error (referencia menos prediccion) en una sesion de calibracion previa y lambda se estima por validacion cruzada anidada solo con participantes de entrenamiento, con valores de 0,34 a 0,47 segun la duracion de la calibracion (de 1,7 a 16,5 minutos). No se documenta en la informacion disponible el numero de tokens ni la composicion detallada del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de regresion).

## Capacidades

- Estimacion de volumen sistolico (mL) a partir de ventanas de 10 s de senales de wearable.
- Fusion multimodal de tres senales: audio intraauricular, PPG y SCG.
- Regresion continua con calibracion personalizada opcional (sesgo encogido B*).
- Calibracion adaptativa segun la duracion de la sesion de calibracion subida (lambda especifico por longitud).
- Exportacion a ONNX para despliegue en entornos de inferencia no PyTorch.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de senales, no de lenguaje.
- No dispone de modo thinking, vision general ni audio conversacional; el audio se usa solo como senal fisiologica de entrada.

## Casos de uso

- Investigacion en monitorizacion cardiovascular no invasiva: el modelo permite reproducir experimentos de estimacion de volumen sistolico con senales de auricular sobre el dataset Auricle, con resultados y codigo de analisis publicados.
- Desarrollo de prototipos de wearables: un fabricante de auriculares puede integrar el modelo exportado a ONNX para validar la viabilidad de estimar SV con sensores in-ear, PPG y SCG en un dispositivo de bajo consumo.
- Evaluacion de tecnicas de calibracion personalizada: el procedimiento B* con sesgo encogido sirve como referencia metodologica para comparar calibraciones completas, medianas y encogidas en tareas de regresion fisiologica.
- Docencia y formacion en bioseningles: el modelo y su model card detallada permiten estudiar el flujo completo desde senales crudas hasta prediccion calibrada, incluyendo intervalos de confianza y pruebas de significacion.
- Benchmarking de pipelines de senales: al publicar variacion entre ejecuciones (diferencias de hasta 0,5 mL por no reproducibilidad en GPU), el modelo sirve para medir la estabilidad de pipelines de entrenamiento en tareas de regresion.
- Analisis retrospectivo de cohortes: con sesiones de calibracion previas, un grupo de investigacion puede aplicar B* sobre datos ya recogidos para estimar el efecto de la personalizacion en su propia poblacion.

## Benchmarks y rendimiento

Resultados de validacion cruzada publicados en la model card (37 participantes retenidos, sesion 2):

| Metodo | MAE (mL) | RMSE (mL) | Score (100 − MAPE) |
|---|---|---|---|
| Modelo general (A) | 9,35 | 10,78 | 88,7 |
| Personalizado, sesgo completo (B) | 10,84 | 12,16 | 87,1 |
| Personalizado, sesgo encogido (B*), usado en la app | 8,99 | 10,36 | 89,4 |
| Personalizado, sesgo mediano (C, exploratorio) | 11,31 | 12,59 | 86,7 |
| Media poblacional constante de SV (referencia) | 10,03 | 11,37 | 87,4 |

Comparaciones estadisticas publicadas: B* frente a A da −0,36 mL (IC 95 % −1,84 a +1,23), Wilcoxon p = 0,33 (Holm ajustado 1,0), con 20 de 37 participantes mejores y 17 peores. B* frente a B da −1,85 mL, p = 0,005. Una reejecucion identica del entrenamiento dio A 9,67 mL y B* 9,00 mL, por lo que diferencias inferiores a 0,5 mL estan dentro del ruido entre ejecuciones. La puntuacion es 100 − MAPE, no una exactitud, y ningun modelo alcanza 90.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de una CNN 1D sobre ventanas de 10 s, la huella deberia ser muy reducida, pero no se publican cifras.
- GPU recomendadas: no disponible; el entrenamiento se realizo en GPU (se menciona no reproducibilidad bit a bit en GPU).
- Cabe en GPU de consumo: probablemente si, pero no confirmado en la informacion disponible.
- Opciones de despliegue: PyTorch (libreria declarada) y ONNX (tag del repositorio); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de estimacion de volumen sistolico con senales de wearable en la informacion proporcionada. La unica referencia incluida en la model card es la linea base de media poblacional constante de SV (MAE 10,03 mL, RMSE 11,37 mL, score 87,4), que el modelo general supera ligeramente (MAE 9,35 mL) y que B* mejora hasta 8,99 mL. No se conocen alternativas publicas comparables con parametros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- Prototipo de investigacion: no es un dispositivo medico y no esta destinado a uso clinico.
- La personalizacion no demuestra mejora estadistica sobre el modelo general (p = 0,33); la diferencia de 0,36 mL esta dentro del ruido entre ejecuciones.
- Solo 42 participantes sanos en entrenamiento y 37 en evaluacion; la generalizacion a poblaciones con patologia o a otros dispositivos no esta validada.
- La referencia de SV es una estimacion por contorno de pulso con manguito CNAP cuyo nivel cambia entre dias, de modo que solo alrededor del 45 % del sesgo de la sesion 1 se conserva en la sesion 2.
- El entrenamiento en GPU no es reproducible bit a bit; diferencias inferiores a 0,5 mL no son significativas.
- La puntuacion publicada es 100 − MAPE, no una exactitud, y ningun modelo alcanza 90.
- Licencia ODC-By 1.0: permite uso comercial con atribucion, pero el aviso de no uso clinico debe respetarse.
- No se documentan sesgos demograficos ni limitaciones por idioma (no aplica), pero la ausencia de datos no implica ausencia de sesgo en la poblacion de entrenamiento.
- El repositorio figura con 0 GB y sin descargas; la disponibilidad y el mantenimiento de los pesos no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rsunkara/auricle-sv-calibration-cnn-v2
- Demo en vivo: https://huggingface.co/spaces/rsunkara/wearable-sv-calibration-v2
- Dataset Auricle en PhysioNet: https://physionet.org/content/auricle/1.0.0/
- Referencia del dataset: Christofferson et al., 2026, doi:10.13026/swme-vp69
