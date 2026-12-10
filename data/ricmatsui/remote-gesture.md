# ricmatsui/remote-gesture

## Resumen

Remote Gesture es un clasificador convolucional de imagenes pequeno desarrollado por el usuario ricmatsui. Su funcion es convertir un gesto tactil de un solo trazo, dibujado sobre la pantalla de un telefono, en una de doce acciones de mando de television. El modelo se ejecuta integramente en el navegador mediante TensorFlow.js, de modo que la inferencia ocurre en el propio dispositivo del usuario y no requiere servidor.

Se trata de un modelo muy compacto: recibe una imagen en escala de grises de 32x32 pixeles y la procesa con dos capas convolucionales seguidas de dos capas densas. La particularidad del diseno es que la rampa de grises a lo largo del trazo codifica la direccion del gesto, por lo que el orden del trazo forma parte de la entrada y no solo su forma.

Es relevante como ejemplo de modelo de vision embebido en el navegador para interaccion por gestos, con licencia MIT y un pipeline de imagen a clasificacion de 12 clases. No es un modelo de lenguaje ni un modelo generativo: no procesa texto ni mantiene conversaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (2 capas Conv2D + MaxPool2D, Flatten, Dense 128, Dropout 0.4, Dense 12 softmax) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 32x32x1) |
| Tipos de cuantizacion | no disponible (conversion a TensorFlow.js; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | Keras (`model.keras`) y TensorFlow.js (`model.json` + `group1-shard1of1.bin`) |

## Arquitectura y entrenamiento

La red es una CNN secuencial: `Input(32, 32, 1)`, `Conv2D(32, 3, relu, padding=same)` con `MaxPool2D(2)`, `Conv2D(64, 3, relu, padding=same)` con `MaxPool2D(2)`, aplanado, `Dense(128, relu)`, `Dropout(0.4)` y `Dense(12, softmax)`. La entrada es una imagen monocanal de 32x32 normalizada a `[0, 1]`, generada por rasterizacion del trazo; la rampa de grises codifica la direccion del trazo, de modo que el orden de dibujo es informacion de entrada.

El entrenamiento usa el optimizador Adam con `clipnorm=1.0`, tasa de aprendizaje `CosineDecayRestarts(1e-4, first_decay_steps=50, t_mul=2.0, m_mul=0.9, alpha=1e-7)`, perdida de entropia cruzada categorica dispersa, tamano de lote 32 y hasta 500 epocas con `EarlyStopping` sobre `val_loss` (paciencia 30, `min_delta=1e-4`, restauracion de los mejores pesos). Se entrena con el split `train` del dataset `ricmatsui/remote-gesture` y se valida con el split `test` sin aumento de datos. Cada clase se sobremuestrea hasta 10.000 ejemplos con `RandomZoom((-0.1, 0.3))`, `RandomRotation(0.02)` y `RandomTranslation(0.1, 0.1)`, ademas de volteos y rotaciones por clase controlados por los flags `allowMirrorHorizontal`, `allowMirrorVertical`, `allowRotation` y `allowSlanted` de `gestures.json`.

## Capacidades

- Clasificacion de imagenes de gesto tactil en 12 clases de accion de mando de television.
- Reconocimiento sensible a la direccion del trazo, no solo a su forma.
- Inferencia en el navegador del telefono mediante TensorFlow.js, sin servidor.
- Entrada monocanal de 32x32 pixeles normalizada a `[0, 1]`.
- Salida de probabilidades softmax sobre 12 clases fijas.
- No dispone de clase de rechazo propia; el umbral de confianza 0.6 se aplica en la aplicacion.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni vision general.

## Casos de uso

- Control de television por gestos en el movil: la aplicacion captura el trazo del dedo, lo rasteriza a 32x32 y ejecuta el modelo en el navegador para mapear el gesto a una accion del mando (subir volumen, cambiar canal, etc.).
- Mando universal en entornos sin conectividad: al ejecutarse en TensorFlow.js sobre el dispositivo, la clasificacion no depende de la red ni de un backend, lo que resulta adecuado para escenarios de baja latencia y privacidad.
- Prototipado de interfaces gestuales: sirve como base para experimentar con interaccion por trazos en aplicaciones web, sustituyendo botones por gestos dibujados.
- Accesibilidad en dispositivos de TV: permite acciones rapidas mediante trazos simples para usuarios que prefieren gestos a navegacion por menus.
- Demostracion educativa de despliegue de Keras en navegador: el par `model.keras` y la conversion `tfjs/` ilustra el flujo completo de entrenamiento y exportacion a TensorFlow.js.
- Integracion en aplicaciones de kiosco o pantalla compartida: el modelo puede incrustarse en una web que reciba trazos y traduzca a comandos de la interfaz, con el umbral de rechazo de 0.6 para descartar entradas dudosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara la metrica `accuracy` en las etiquetas, pero no proporciona su valor.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano del repositorio (0.0 GB) y la arquitectura, la huella es minima y cabe en cualquier dispositivo con navegador.
- GPU recomendadas: no aplica; la inferencia se ejecuta en el navegador del telefono mediante TensorFlow.js, sin requisitos de GPU dedicada.
- Cabe en GPU de consumo: si, aunque el despliegue previsto es en el propio dispositivo movil, no en GPU de escritorio.
- Opciones de despliegue: TensorFlow.js en navegador (ruta prevista por el autor); el modelo Keras puede cargarse con TensorFlow/Keras en servidor si se desea.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Entrenado con la escritura de un unico autor, un unico dispositivo y una unica geometria de pantalla, por lo que la generalizacion a otros usuarios o telefonos es limitada.
- Sensible a la direccion del trazo por diseno; gestos con forma similar pero orden distinto se clasifican de forma diferente.
- Doce clases fijas: anadir una clase requiere reentrenar y republicar tanto el dataset como el modelo.
- El modelo no tiene clase de rechazo propia; la aplicacion debe aplicar el umbral de confianza 0.6 y tratar las predicciones inferiores como "desconocido".
- Riesgo de clasificacion erronea ante trazos ambiguos o fuera de la distribucion de entrenamiento.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y revisar las condiciones del dataset asociado.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ricmatsui/remote-gesture
- Dataset: https://huggingface.co/datasets/ricmatsui/remote-gesture
