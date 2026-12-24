# phungthanhtu/rafdb-fer-supervised-4000

## Resumen

`phungthanhtu/rafdb-fer-supervised-4000` es un checkpoint de reconocimiento de expresiones faciales (FER) publicado por el usuario de Hugging Face phungthanhtu. Se trata del control supervisado de un estudio sobre aprendizaje semi-supervisado: un ResNet-18 preentrenado en MS-Celeb-1M y ajustado con entropía cruzada exclusivamente sobre 4000 imagenes etiquetadas del conjunto RAF-DB, sin datos no etiquetados. Corresponde a la fila `4000` del informe del autor y sirve como linea base frente a las variantes semi-supervisadas del mismo backbone.

El modelo clasifica rostros alineados de 224x224 pixeles en siete emociones basicas (Surprise, Fear, Disgust, Happiness, Sadness, Anger y Neutral). Su relevancia es metodologica: permite cuantificar cuanto aporta el uso de datos no etiquetados en un regimen de pocas etiquetas, con una exactitud de test del 81,78 %, un macro-F1 de 75,17 % y un ECE de 0,154.

El repositorio se distribuye como codigo PyTorch (`model.py`, `example.py`) mas un unico `model.pt` que empaqueta pesos, configuracion, nombres de clases y metricas. No incluye pipeline de Hugging Face, pesos en safetensors ni versiones cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN convolucional), entrada 224x224 RGB |
| Parametros totales | no disponible (ResNet-18 estandar, en torno a 11 M; cifra no publicada en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (solo se publica `model.pt` en precision de PyTorch) |
| Idiomas soportados | no aplicable; etiquetas en ingles: Surprise, Fear, Disgust, Happiness, Sadness, Anger, Neutral |
| Licencia | other (RAF-DB restringido a investigacion no comercial) |
| Formato de pesos | `model.pt` (checkpoint PyTorch con pesos, config, clases y metricas) |

## Arquitectura y entrenamiento

Backbone ResNet-18 preentrenado en MS-Celeb-1M y ajustado a 224x224 con aumento de datos mediante recortes aleatorios redimensionados (random resized crops) y RandAugment. En inferencia no se aplica ningun aumento: se redimensiona el lado corto a 224, se convierte con `ToTensor` y se normaliza con `mean=[0.485, 0.456, 0.406]` y `std=[0.229, 0.224, 0.225]`.

El entrenamiento es puramente supervisado con entropia cruzada sobre 4000 imagenes etiquetadas de RAF-DB, sin usar las 8271 imagenes no etiquetadas del split de entrenamiento (aunque la tabla de la model card las menciona como disponibles en el split, el propio autor describe el modelo como "no unlabelled data"). Semilla fija 5. No se documenta RLHF, DPO, destilacion ni decodificacion especulativa. Las demas variantes del estudio se publican como `phungthanhtu/rafdb-fer-supervised-{100,400,2000,4000}` y todos los seeds en `phungthanhtu/rafdb-fer-checkpoints`.

## Capacidades

- Clasificacion de expresiones faciales en 7 clases discretas sobre rostros alineados tipo RAF-DB.
- Inferencia via API Python: `model.load(repo_id)` descarga pesos, reconstruye la red y la devuelve en modo eval; `model.predict(net, ruta_imagen)` devuelve la prediccion.
- Demo de linea de comandos en `example.py`.
- No soporta generacion de texto, codigo, matematicas, vision general, audio ni tool calling.
- No tiene modo de razonamiento ni etiquetas think.
- No dispone de capacidades multilingues ni de procesamiento de lenguaje natural: el unico componente linguistico son los nombres de clase.

## Casos de uso

- Linea base de investigacion en FER: reproducir la fila `4000` del informe del autor para comparar frente a variantes semi-supervisadas y medir la ganancia por datos no etiquetados.
- Analisis de calibracion: usar el ECE de 0,154 como referencia al estudiar tecnicas de calibracion (temperatura, conformal) en clasificadores de emociones.
- Estudio de confusion entre clases: el propio autor senala que el modelo falla mas en Fear, Sadness y Neutral, por lo que sirve para analizar matrices de confusion y desbalance de clases.
- Prototipado academico con conjuntos RAF-DB en laboratorio: cargar el checkpoint con `model.load` sin reconstruir el pipeline de entrenamiento.
- Evaluacion de pipelines de preprocesado: verificar que un pipeline propio (redimensionado del lado corto a 224 + normalizacion ImageNet) reproduce la metrica publicada.
- Generacion de etiquetas debiles en estudios exploratorios con imagenes alineadas y no comerciales, siempre en entorno de investigacion.
- Comparacion de semillas: combinado con `phungthanhtu/rafdb-fer-checkpoints` (seed 5 y resto de semillas) para estimar varianza entre ejecuciones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud en test | 81,78 % |
| Macro-F1 | 75,17 % |
| ECE (10 bins) | 0,154 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, tipicamente por debajo de 500 MB en fp32 para un ResNet-18 a 224x224 con batch pequeno (estimacion orientativa a partir del tamano del backbone; no publicada por el autor).
- GPU recomendadas: cualquier GPU CUDA moderna (T4, L4, A10, A100, H100) y tambien GPUs de consumo (RTX 3060, 4090) con amplio margen; el modelo cabe en CPU para inferencia por lotes pequenos.
- Cabe sin problema en GPU de consumo: si, en practicamente cualquier GPU con 2 GB de VRAM o mas.
- Opciones de despliegue: PyTorch nativo via `model.py` y `example.py`. No se proporcionan artefactos GGUF, ONNX, TensorRT, ni configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. Al ser una CNN ResNet-18 de 11 M de parametros, la latencia por imagen es de milisegundos en GPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| rafdb-fer-supervised-4000 (este) | ResNet-18 | no disponible | no aplica | 81,78 % acc, 75,17 % macro-F1, ECE 0,154 | other (RAF-DB no comercial) | Hugging Face, peso unico `model.pt` |
| rafdb-fer-supervised-2000 | ResNet-18 | no disponible | no aplica | no disponible en esta ficha | other | mismo autor, mismo esquema |
| rafdb-fer-supervised-100 / 400 | ResNet-18 | no disponible | no aplica | no disponible en esta ficha | other | mismo autor, mismo esquema |
| rafdb-fer-adacm-4000 | no disponible | no disponible | no aplica | no disponible en esta ficha | other | mismo autor (referenciado en el quickstart) |

No se dispone de datos comparativos de terceros (p. ej. modelos FER basados en ViT o en redes de atencion) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 4000 imagenes etiquetadas: el propio autor advierte que es mas debil en Fear, Sadness y Neutral, las clases mas confundidas.
- Calibracion mediocre: ECE de 0,154 en 10 bins implica probabilidades notablemente sobreconfiadas.
- Pensado para rostros alineados del mismo dominio que RAF-DB (224x224, recorte facial canonico); el rendimiento en capturas sin alinear, oclusiones o dominios nuevos no esta validado.
- Sesgos de dataset: RAF-DB tiene sesgos de demografia, iluminacion, pose y etiquetado subjetivo de emociones; el modelo hereda sesgos y no publica analisis por subgrupo (edad, genero, etnia).
- Licencia restrictiva: RAF-DB es solo para investigacion no comercial; el autor indica explicitamente no usar el checkpoint en produccion con personas reales.
- Riesgo de alucinacion en sentido estricto no aplica (clasificador), pero si de predicciones erróneas directas; el modelo siempre devuelve una de las 7 clases.
- Repositorio de 0.0 GB y sin pipeline de Hugging Face declarado: el uso requiere ejecutar el codigo del repo, no una llamada directa a `pipeline()`.
- No se documentan versiones cuantizadas ni compatibilidad con runtimes externos.
- Las semillas publicadas en el repo principal son solo la semilla 5; el resto requiere el repositorio `rafdb-fer-checkpoints`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/phungthanhtu/rafdb-fer-supervised-4000
- Carpeta de checkpoints con todas las semillas: https://huggingface.co/phungthanhtu/rafdb-fer-checkpoints
- Variantes del estudio: https://huggingface.co/phungthanhtu/rafdb-fer-supervised-100, https://huggingface.co/phungthanhtu/rafdb-fer-supervised-400, https://huggingface.co/phungthanhtu/rafdb-fer-supervised-2000
- Variante semi-supervisada referenciada en el quickstart: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-4000
- Paper, blog, demo o repositorio adicional: no disponibles en la informacion proporcionada.
