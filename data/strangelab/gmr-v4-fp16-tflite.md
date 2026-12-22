# strangelab/GMR-v4-FP16-TFLite

## Resumen

GMR-v4-FP16-TFLite es una conversión a TensorFlow Lite (LiteRT) en precisión FP16 del modelo Google GMR v4, un regresor de parámetros de malla facial 3D que predice los coeficientes del modelo de cabeza GNM v4 de Google a partir de una imagen. Lo publica el usuario strangelab (Strange Lab) como cuantización del modelo base google/gmr-v4, manteniendo la misma interfaz de inferencia y los metadatos originales.

El objetivo es reducir el tamaño de descarga y el tiempo de inferencia en CPU: el archivo pesa 938,4 MB frente a los 1.873 MB del checkpoint FP32 original (un 49,9 % menos), y la latencia mediana en CPU Apple M4 baja de 344,8 ms a 300,8 ms en modo de entrada por defecto. El modelo forma parte del ecosistema GNM de Google, que combina GLR (detección de landmarks), GMR (regresión de parámetros de cabeza) y GNM Head (reconstrucción de la malla de 17.821 vértices).

Es relevante porque permite ejecutar reconstrucción facial 3D en dispositivos sin GPU dedicada, con una deriva de vértices respecto al modelo FP32 inferior al 0,011 % del diagonal de la malla en el percentil 95. No se trata de un modelo de lenguaje, sino de un modelo de visión específico para seguimiento y reconstrucción de cabeza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor de parámetros de cabeza GNM v4 (modelo de visión, no transformer de lenguaje); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a 3D) |
| Tipos de cuantizacion | FP16 con conversión weight-only float casting (ai-edge-quantizer 0.10.1) |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT (model.tflite + metadata.json) |

## Arquitectura y entrenamiento

GMR v4 es un regresor que, dada una imagen (o un recorte de cara), predice los parámetros del modelo de cabeza GNM v4 de Google, que posteriormente se usan para reconstruir una malla de 17.821 vértices. Admite dos modos de entrada: por defecto (`inference`) y con intrínsecos de cámara (`inference_with_camera_to_image`). La arquitectura interna concreta del modelo base no se detalla en la información disponible.

Esta versión no ha sido reentrenada: Strange Lab convirtió los pesos soportados del modelo original google/gmr-v4 a FP16 mediante la receta de weight-only float casting de ai-edge-quantizer 0.10.1, conservando los metadatos originales. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) porque no es un modelo de lenguaje y la model card no los documenta.

La innovación destacable es la reducción de tamaño (49,89 %) y de latencia en CPU manteniendo una fidelidad numérica muy alta respecto al FP32: deriva p95 de 0,00990 % del diagonal de la malla en modo por defecto y 0,01012 % con intrínsecos de cámara.

## Capacidades

- Predicción de parámetros de cabeza GNM v4 a partir de una imagen o recorte facial.
- Reconstrucción de mallas faciales de 17.821 vértices (en combinación con GNM Head).
- Dos modos de entrada: imagen por defecto y imagen con intrínsecos de cámara.
- Integración con el pipeline GNM de Google: GLR para detección de landmarks, GMR para regresión de parámetros y GNM Head para la malla.
- Inferencia en CPU mediante LiteRT/TFLite, sin necesidad de GPU.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Seguimiento de cabeza en aplicaciones de escritorio: usar el modelo como regresor de parámetros dentro del pipeline GNM para reconstruir la pose y forma de la cabeza en tiempo casi real (unos 300 ms por llamada en CPU Apple M4), sin depender de GPU.
- Reconstrucción facial 3D a partir de retratos: procesar imágenes de usuario para generar mallas de 17.821 vértices utilizables en avatares, filtros o efectos de realidad aumentada.
- Reducción del tamaño de distribución en aplicaciones empaquetadas: al pesar 938 MB frente a 1.873 MB del FP32, es adecuado para instaladores o contenedores donde el tamaño de descarga es crítico.
- Prototipado en entornos sin GPU: ejecutar el pipeline completo GNM (GLR + GMR + Head) en portátiles o máquinas de desarrollo con CPU, usando LiteRT.
- Integración en pipelines de visión por computador: sustituir el checkpoint FP32 por esta versión FP16 en scripts de procesamiento por lotes de imágenes, manteniendo la misma API (`GMRModel.from_custom_dir`).
- Aplicaciones de análisis facial offline: procesar conjuntos de retratos para extraer parámetros de forma y expresión facial, con la ventaja de que la deriva respecto al FP32 es inferior al 0,011 % del diagonal de la malla.
- Evaluación de cuantización en producción: usar esta versión como referencia para medir el impacto de FP16 en latencia y tamaño antes de desplegar en dispositivos móviles (aunque la model card indica que no se probó la velocidad en móvil).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre 32 retratos públicos, 17.821 vértices por malla, GNM en CPU Apple M4 con LiteRT 2.3.0:

| Metrica | Valor |
|---|---|
| Tamano del archivo del modelo (MB decimales) | 938,418368 |
| Reduccion de tamano frente a FP32 (%) | 49,8885 |
| Deriva p95 de vertices, entrada por defecto (% del diagonal de la malla) | 0,0099 |
| Deriva p95 de vertices con camara (% del diagonal de la malla) | 0,01012 |
| Latencia mediana, entrada por defecto (ms) | 300,8 |
| Latencia mediana con camara (ms) | 309,9 |

Comparativa de tiempos y tamaños incluida en la model card:

| Checkpoint GMR | Archivo del modelo | Con GLR pequeno y datos de forma de cabeza | Entrada por defecto | Con intrínsecos de camara |
|---|---:|---:|---:|---:|
| Google FP32 | 1.873 MB | 1.960 MB | 344,8 ms | 568,4 ms |
| Strange Lab FP16 | 938 MB | 1.026 MB | 300,8 ms | 309,9 ms |

Las latencias son medianas en caliente sobre CPU Apple M4 (64 llamadas por modelo y modo, excluyendo carga, detección facial y reconstrucción de malla). El autor indica que los tiempos variaron entre ejecuciones y que no probó velocidad en móvil, seguimiento de vídeo, ahorro de memoria pico ni precisión frente a verdad fundamental.

## Requisitos de hardware

- Tamaño del modelo: 938 MB en disco; el pipeline completo con GLR pequeño (33,4 MB) y GNM Head (53,8 MB) ocupa unos 1.026 MB.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el autor no midió el ahorro de memoria pico. Por el tamaño del archivo, se espera que quepa en equipos con al menos 1-2 GB de RAM libre, pero es una estimación no confirmada.
- GPU recomendadas: el modelo está pensado para CPU vía LiteRT; no se documentan requisitos ni rendimiento en GPU.
- Cabe en GPU de consumo: no aplica como caso principal; la ejecución de referencia es en CPU Apple M4.
- Opciones de despliegue: LiteRT/TensorFlow Lite (verificado con LiteRT 2.3.0), integrado en el paquete GNM Prediction de Google; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput estimados: mediana de 300,8 ms por llamada en modo por defecto y 309,9 ms con cámara, en CPU Apple M4 en caliente; el throughput no se reporta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GMR-v4-FP16-TFLite (este) | no disponible | no aplica | Deriva p95 0,0099 % vs FP32; 300,8 ms en CPU M4 | Apache 2.0 | Hugging Face (strangelab) |
| Google GMR v4 FP32 (google/gmr-v4) | no disponible | no aplica | Referencia FP32; 344,8 ms (defecto) y 568,4 ms (camara) en CPU M4 | Apache 2.0 (segun modelo base) | Hugging Face (google) |
| GLR v4 (google/glr-v4) | no disponible | no aplica | Detector de landmarks faciales, no regresor de malla | no disponible | Hugging Face (google) |
| GNM Head (google/gnm-v4) | no disponible | no aplica | Reconstruye la malla a partir de parametros; no predice parametros | no disponible | Hugging Face (google) |

No se dispone de datos de benchmarks de terceros ni de otros regresores de malla facial comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte de que la concordancia con el modelo original no establece si cualquiera de los dos captura correctamente una cara; la fidelidad numérica no equivale a precisión frente a verdad fundamental.
- No se probó la precisión frente a verdad fundamental, la velocidad en móvil, el seguimiento de vídeo ni el ahorro de memoria pico.
- Los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`).
- Los tiempos variaron entre ejecuciones, por lo que las latencias son orientativas.
- Es un modelo de visión específico para cabezas humanas; no sirve para otras tareas de imagen a 3D ni para generación de texto.
- La conversión a FP16 introduce una deriva numérica pequeña pero no nula respecto al FP32 (hasta 0,01251 % en el peor caso por imagen en el percentil 95).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE y la licencia del modelo base google/gmr-v4.
- El uso del modelo requiere seleccionar un directorio local; el preset remoto estándar de GNM sigue descargando el modelo original.
- No hay información sobre sesgos, idiomas ni comportamiento fuera de retratos humanos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/GMR-v4-FP16-TFLite
- Modelo base google/gmr-v4: https://huggingface.co/google/gmr-v4
- Repositorio GNM de Google: https://github.com/google/GNM
- Documentación de GNM Prediction: https://github.com/google/GNM/blob/69a73d4e70c0daacdb2af9e71cc8e52260868781/gnm/prediction/README.md
- Ejemplo de imagen de GNM: https://github.com/google/GNM/blob/69a73d4e70c0daacdb2af9e71cc8e52260868781/gnm/prediction/examples/run_gmr_on_image.py
- GLR v4: https://huggingface.co/google/glr-v4
- GNM Head v4: https://huggingface.co/google/gnm-v4
- Dataset de retratos públicos usado en la evaluación: https://github.com/unitedstates/images/tree/aec3e4a88af843b282c0576f420b930f6a9a46ad/congress/450x550
