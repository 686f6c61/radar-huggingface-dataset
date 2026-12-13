# thelamapi/Next-Signal

## Resumen

Next Signal es un codificador auto-supervisado para ventanas de senal inercial de smartphone, desarrollado por el usuario thelamapi y publicado en Hugging Face con licencia CC BY 4.0. El modelo aprende una representacion de 64 dimensiones de ventanas de 128 muestras y 9 canales (acelerometro y giroscopio) sin utilizar etiquetas, mediante aprendizaje contrastivo de estilo SimCLR, y evalua la calidad de esa representacion con una sonda lineal congelada sobre la tarea de reconocimiento de actividad humana (HAR).

El problema que aborda es el coste de etiquetado en series temporales de sensores: en lugar de entrenar un clasificador supervisado desde cero, el codificador preentrenado permite obtener buenos resultados con muy pocas etiquetas por clase. Sobre 9 sujetos de test no vistos (2947 ventanas) alcanza una exactitud de 0,912 con todas las etiquetas y de 0,684 con solo 2 etiquetas por clase, frente a 0,650 de un codificador inicializado aleatoriamente y 0,652 de 54 estadisticas de senal clasicas en el mismo presupuesto de etiquetas.

Es relevante por su caracter reproducible y ligero: la arquitectura es una CNN 1D de tres bloques convolucionales con parametros muy reducidos, el repositorio pesa 0,0 GB y el autor publica una demo en navegador con paridad numerica verificada frente a PyTorch (diferencia absoluta maxima de 6,1e-16). No es un modelo de lenguaje ni un modelo generativo: es un extractor de caracteristicas para HAR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D (3 bloques Conv1d + BatchNorm + ReLU + global average pool), encoder de 64 dimensiones; cabeza de proyeccion 64→64→32 solo en preentrenamiento |
| Parametros totales | no disponible (arquitectura de 32/64/64 canales, kernel 7; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de ventanas de 9 canales x 128 muestras |
| Tipos de cuantizacion | no disponible (pesos en safetensors de PyTorch; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`encoder.safetensors`, pesos PyTorch) |

## Arquitectura y entrenamiento

El encoder procesa ventanas de entrada de forma (9, 128) correspondientes a las senales inerciales crudas del dataset UCI HAR. Consta de tres bloques Conv1d con 32, 64 y 64 canales respectivamente, kernel de tamano 7, BatchNorm y ReLU, seguidos de un global average pooling que produce un vector de 64 dimensiones. Durante el preentrenamiento se anade una cabeza de proyeccion 64→64→32 que no se usa en inferencia ni en la sonda.

El preentrenamiento es contrastivo con perdida NT-Xent (temperatura τ = 0,2), batch de 256, optimizador Adam con tasa 1e-3 y 80 epocas sobre 5967 ventanas sin etiquetar. Las aumentaciones aplicadas son escalado por canal, recorte y redimensionado (80–128 muestras), desplazamiento circular y jitter. La particion es por persona: 17 sujetos para preentrenamiento y pool de etiquetas, 4 sujetos de validacion para elegir la regularizacion de la sonda y los 9 sujetos oficiales de test para las puntuaciones. La sonda es una regresion logistica multinomial estandarizada, con C elegido por representacion en validacion (ssl: 10,0; random: 1,0; stats: 10,0). El autor verifica paridad entre la implementacion JavaScript (`nlrt.js`) y PyTorch con diferencia absoluta maxima de 6,1e-16.

## Capacidades

- Extraccion de representaciones auto-supervisadas de ventanas de sensores inerciales (acelerometro y giroscopio) sin etiquetas.
- Clasificacion de actividad humana mediante sonda lineal congelada sobre el vector de 64 dimensiones.
- Clasificacion en navegador a traves de `nlrt.js`, con inferencia en cliente sin backend.
- Robustez evaluada frente a ruido, escalado y desplazamiento de la senal en la demo publica.
- Inferencia en NumPy puro mediante `inference.load()` y `inference.classify()`, sin dependencia de GPU en produccion.
- No soporta tool calling, agentes, generacion de texto, vision ni audio.
- No dispone de capacidades multilingues por no ser un modelo linguistico.

## Casos de uso

- Etiquetado de bajo coste en proyectos de HAR: usar el encoder como extractor congelado y entrenar una regresion logistica con 10 etiquetas por clase, alcanzando 0,850 de exactitud frente a 0,779 de un encoder aleatorio, lo que reduce el esfuerzo de anotacion en un orden de magnitud.
- Prototipado rapido en wearables: validar un pipeline de clasificacion de actividades antes de invertir en anotacion masiva, aprovechando que el modelo funciona con ventanas crudas de 9 x 128 y no requiere preprocesado complejo.
- Aplicaciones web interactivas: la demo en Hugging Face Spaces permite subir o seleccionar ventanas, anadir ruido, escalar o desplazar la senal y obtener la clasificacion de las tres sondas en el navegador, util para demostraciones y validacion con usuarios.
- Investigacion en aprendizaje auto-supervisado para series temporales: el modelo sirve como linea base reproducible (particion por sujeto, semillas de sonda documentadas, `evaluation.json` con ejemplos de fallo) para comparar nuevas aumentaciones o perdidas contrastivas.
- Deteccion de actividad en dispositivos con recursos limitados: al ser una CNN 1D pequena con pesos en safetensors y una implementacion JavaScript, puede ejecutarse en el cliente o en microcontroladores con memoria reducida, sin GPU.
- Analisis de calidad de sensores: comparar la representacion aprendida con 54 estadisticas de senal clasicas bajo el mismo presupuesto de etiquetas para decidir si merece la pena el coste de un modelo aprendido frente a caracteristicas hechas a mano.
- Preentrenamiento transferible a otros dominios de sensores: el esquema contrastivo y las aumentaciones documentadas sirven de plantilla para reentrenar sobre otros datasets o colocaciones de sensores.

## Benchmarks y rendimiento

Resultados sobre 9 sujetos de test no vistos (2947 ventanas), exactitud media ± desviacion tipica sobre 5 extracciones de etiquetas:

| Representacion | 2 etiquetas/clase | 10 etiquetas/clase | 50 etiquetas/clase | 5967 etiquetas |
|---|---:|---:|---:|---:|
| Encoder auto-supervisado (Next Signal) | 0,684 ± 0,039 | 0,850 ± 0,029 | 0,901 ± 0,010 | 0,912 |
| Encoder aleatorio | 0,650 ± 0,036 | 0,779 ± 0,013 | 0,856 ± 0,013 | 0,892 |
| Estadisticas de senal (54 caracteristicas) | 0,652 ± 0,034 | 0,806 ± 0,027 | 0,862 ± 0,007 | 0,893 |

Macro-F1:

| Representacion | 2/clase | 10/clase | 50/clase |
|---|---:|---:|---:|
| Encoder auto-supervisado (Next Signal) | 0,688 | 0,852 | 0,903 |
| Encoder aleatorio | 0,646 | 0,776 | 0,855 |
| Estadisticas de senal (54 caracteristicas) | 0,632 | 0,802 | 0,859 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es una CNN 1D de muy pocos parametros y el repositorio pesa 0,0 GB, por lo que cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se requiere GPU; el autor entreno en una NVIDIA L4 (perfil completo) pero la inferencia documentada es en NumPy.
- Cabe en GPU consumer: si, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.), aunque no es necesario.
- Opciones de despliegue: PyTorch nativo, NumPy puro mediante `inference.py`, y JavaScript en navegador mediante `nlrt.js`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI por no ser un modelo generativo.
- Latencia y throughput: no disponibles de forma numerica; la inferencia es una pasada de tres convoluciones 1D sobre 9 x 128, con coste despreciable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Exactitud HAR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Next Signal | no disponible (CNN 1D 32/64/64) | ventana 9 x 128 | 0,912 (todas las etiquetas); 0,850 (10/clase) | CC BY 4.0 | Hugging Face + Space |
| Encoder aleatorio (linea base del autor) | misma arquitectura | ventana 9 x 128 | 0,892; 0,779 (10/clase) | no aplica | reproducido en el repo |
| Estadisticas de senal (54 caracteristicas) | 0 (sin parametros) | ventana 9 x 128 | 0,893; 0,806 (10/clase) | no aplica | reproducido en el repo |
| Otros modelos HAR publicos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponible otros modelos comparables de terceros; las dos alternativas mostradas son las lineas base definidas por el propio autor.

## Limitaciones y advertencias

- Entrenado con un unico dataset y un unico tipo de dispositivo (Samsung Galaxy S II montado en la cintura); otras colocaciones y sensores requieren revalidacion.
- Una sola ejecucion de preentrenamiento; las semillas de la sonda solo varian las muestras etiquetadas, no la inicializacion del encoder.
- La confusion principal es sentado frente a de pie, segun la figura del autor; los ejemplos de fallo estan en `evaluation.json`.
- No es un dispositivo medico y no debe usarse para diagnostico ni monitorizacion clinica.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y las etiquetas de idioma no aplican.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero exige citar al autor y el dataset UCI HAR (Anguita et al., CC BY 4.0).
- El modelo no incluye una cabeza de clasificacion entrenada de forma supervisada; el rendimiento reportado depende de la sonda logistica y del presupuesto de etiquetas.
- La fecha de creacion del repositorio (2026-11-19) y el recuento de descargas (0) indican un modelo muy reciente y con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelamapi/Next-Signal
- Demo en navegador (Space): https://huggingface.co/spaces/thelamapi/Next-Signal
- Dataset UCI HAR (Anguita et al.): no disponible en la informacion proporcionada como URL directa; sha256 del archivo descargado: `c00b803081a5c797cd5e4b83700a9810b38d53d9d84e01917e090e1fdbc81031`
- Paper o blog del autor: no disponible
- Repositorio de codigo independiente: no disponible
