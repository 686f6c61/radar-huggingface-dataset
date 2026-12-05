# sadikulfahim247/ast-finetuned-gtzan

## Resumen

AST fine-tuned on GTZAN es un modelo de clasificación de audio derivado de MIT/ast-finetuned-audioset-10-10-0.4593, el Audio Spectrogram Transformer preentrenado sobre AudioSet. El autor, sadikulfahim247, lo ha ajustado sobre el conjunto de datos marsyas/gtzan para la tarea de clasificación de géneros musicales en diez categorías. Forma parte del material practico de la Unidad 4 del Hugging Face Audio Course y se publica con licencia Apache 2.0.

El modelo resuelve un problema acotado pero util: asignar un genero musical a un fragmento de audio de 10 segundos. Con 86,2 millones de parametros y un repositorio de 0,3 GB, es lo bastante pequeno para ejecutarse en GPU de consumo y para integrarse en pipelines de analisis musical, catalogacion o moderacion de contenido.

Su relevancia es principalmente didactica y de referencia: demuestra el flujo completo de ajuste fino de un transformer de audio sobre un dataset pequeño (999 pistas) y reporta metricas claras a nivel de segmento y de pista. No es un modelo de proposito general ni soporta texto, vision ni tool calling; es un clasificador cerrado de 10 clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST), transformer sobre espectrogramas de Mel |
| Parametros totales | 86.196.490 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio de 10 segundos por segmento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | en (etiqueta declarada; la tarea es clasificacion de audio, no linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de MIT/ast-finetuned-audioset-10-10-0.4593, un Audio Spectrogram Transformer que procesa espectrogramas de Mel como si fueran secuencias de parches, aplicando atencion global sobre ellos. La cabeza de clasificacion se ha reentrenado para las 10 clases de genero de GTZAN.

El ajuste fino se realizo sobre marsyas/gtzan (999 pistas, 10 generos), con una particion estratificada 80/20 por genero: 799 clips de entrenamiento y 200 de test, semilla 42. Cada pista de 30 segundos se dividio en tres segmentos de 10 segundos, de modo que el entrenamiento y la evaluacion operan a nivel de segmento. Se entrenaron 15 epocas con tasa de aprendizaje 2e-5 y tamano de lote 16 en una GPU T4 de Google Colab. No se documenta el uso de RLHF, DPO ni decodificacion especulativa; es un ajuste supervisado estandar de clasificacion.

## Capacidades

- Clasificacion de audio en 10 generos musicales de GTZAN: blues, classical, country, disco, hiphop, jazz, metal, pop, reggae y rock.
- Prediccion a nivel de segmento de 10 segundos, agregable a nivel de pista por voto mayoritario.
- Procesamiento de espectrogramas de Mel derivados de la forma de onda de entrada.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no aplicables: la salida son etiquetas de genero, no texto libre.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Catalogacion automatica de bibliotecas musicales: el modelo etiqueta cada pista con uno de los 10 generos, lo que permite indexar y filtrar colecciones grandes sin intervencion manual; su coste computacional bajo (86 M de parametros) lo hace viable sobre lotes de miles de pistas.
- Etiquetado en plataformas de streaming o radio online: clasificar emisiones o subidas de usuarios para generar metadatos de genero y alimentar sistemas de recomendacion basicos.
- Filtrado y moderacion de contenido: detectar generos concretos (por ejemplo, metal o hiphop) para aplicar politicas de curacion o restricciones por audiencia.
- Analisis de tendencias musicales: procesar muestras de un catalogo o de una emision y agregar las predicciones para medir la distribucion de generos a lo largo del tiempo.
- Prototipado y docencia en audio: servir como referencia reproducible del flujo de ajuste fino de un AST sobre GTZAN, util en cursos y talleres de machine learning de audio.
- Punto de partida para ajuste adicional: al estar en safetensors y con licencia Apache 2.0, se puede reentrenar sobre generos propios o sobre un dataset distinto con relativamente poco esfuerzo.
- Pre-etiquetado en pipelines de anotacion humana: generar etiquetas iniciales que los anotadores revisan, reduciendo el coste de construir un corpus musical etiquetado.

## Benchmarks y rendimiento

| Metrica | Valor | Descripcion |
|---|---|---|
| Accuracy (nivel de pista) | 0,9400 | 200 clips de test, voto mayoritario sobre los tres segmentos de 10 s |
| eval_accuracy (nivel de segmento) | 0,9183 | 600 segmentos de test de 10 s |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni curvas de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB en fp32 para los 86 M de parametros, mas el coste de memoria del espectrograma de entrada; en fp16 o bf16 se reduce a menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entreno en una T4 de Google Colab, lo que da una idea del perfil de recursos.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores; tambien puede ejecutarse en CPU para inferencia por lotes con latencia aceptable.
- Opciones de despliegue: transformers con pipeline de audio-classification, ONNX Runtime, TorchScript o exportacion a TensorRT; no se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sadikulfahim247/ast-finetuned-gtzan | 86,2 M | segmentos de audio de 10 s | accuracy 0,94 (pista), 0,9183 (segmento) | Apache 2.0 | Hugging Face |
| MIT/ast-finetuned-audioset-10-10-0.4593 | ~87 M | segmentos de audio de 10 s | no disponible en esta ficha | BSD-3-Clause (modelo base de AudioSet) | Hugging Face |
| Modelos tipo CNN sobre GTZAN (referencia generica) | variable | audio de 30 s | no disponible | variable | variable |

La comparacion cuantitativa con alternativas no puede completarse con la informacion disponible; el modelo base de AudioSet no reporta en esta ficha metricas de genero musical, y no se dispone de resultados de otras implementaciones sobre GTZAN.

## Limitaciones y advertencias

- Sesgos del dataset: GTZAN es un conjunto pequeno (999 pistas) y con problemas conocidos de duplicados y etiquetas ruidosas; el modelo hereda esos sesgos y puede generalizar mal fuera de la distribucion del dataset.
- Riesgo de sobreajuste al dominio: al entrenarse sobre solo 799 clips, la precision reportada (0,94) puede no trasladarse a grabaciones reales con ruido, mezclas, fragmentos cortos o generos no representados.
- Clases cerradas: solo distingue 10 generos; cualquier audio fuera de esa taxonomia se forzara a una de las clases, con riesgo de predicciones erroneas.
- Limitacion de idioma: la etiqueta "en" no implica capacidades linguisticas; el modelo no procesa texto.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si en el sentido de asignar una etiqueta con alta confianza a audios ambiguos.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero conviene verificar la licencia del dataset marsyas/gtzan y del modelo base MIT/ast-finetuned-audioset-10-10-0.4593 antes de un despliegue comercial.
- Caveat de produccion: no se documentan pruebas de robustez, calibracion ni evaluacion en dominios distintos de GTZAN; se recomienda validacion propia antes de usarlo en un sistema real.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento posterior a la publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sadikulfahim247/ast-finetuned-gtzan
- Modelo base: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Dataset: https://huggingface.co/datasets/marsyas/gtzan
- Curso de audio de Hugging Face (Unidad 4): https://huggingface.co/learn/audio-course
