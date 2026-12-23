# travis-moore/thumb-imu-gestures

## Resumen

Thumb IMU Gestures es un clasificador de series temporales de tamano reducido (aproximadamente 1,7 MB) que reconoce cuatro gestos del pulgar a partir de un sensor inercial de 6 ejes (giroscopio y acelerometro de 3 ejes cada uno): deslizar el pulgar hacia delante sobre el indice, deslizarlo hacia atras, tocar el indice (tap) o permanecer en reposo. El modelo esta pensado para interfaces de gafas inteligentes y dispositivos XR, donde se necesita scroll y click con la mano en un puno relajado, fuera de la vista de cualquier camara.

La propuesta sigue la idea de la Neural Band de Meta, que detecta gestos a partir de senales musculares en la muneca, pero sustituye la electromiografia por un sensor de movimiento convencional de 6 ejes, el mismo tipo de componente que incorporan los anillos inteligentes. El modelo se publica en dos variantes: `gestures_thumb6`, que usa solo el sensor del pulgar, y `gestures_all21`, que anade acelerometros de 3 ejes en los cinco dedos para su uso con un Tap Strap 2.

Ambas variantes consumen ventanas de 1,6 segundos a 100 Hz (160 pasos; tambien aceptan 320 filas a 200 Hz) y se distribuyen como pesos PyTorch con licencia CC BY 4.0. El proyecto incluye dataset, herramientas de grabacion y codigo de entrenamiento, lo que lo hace replicable y adaptable a otros dispositivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional 1D (4 bloques) + GRU bidireccional + pooling temporal (mean y max) + capa lineal |
| Parametros totales | No disponible (tamano de fichero aproximado de 1,7 MB por variante) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Ventana de entrada fija de 1,6 s a 100 Hz (160 pasos) o 320 pasos a 200 Hz |
| Tipos de cuantizacion | No disponible (pesos PyTorch en precision de entrenamiento) |
| Idiomas soportados | Ingles (etiquetas de clase: forward, back, tap, rest) |
| Licencia | CC BY 4.0 para los pesos; MIT para `model.py` |
| Formato de pesos | PyTorch / safetensors (carga mediante `model.py`) |

## Arquitectura y entrenamiento

La red consta de cuatro bloques de convolucion 1D seguidos de una GRU bidireccional, pooling de media y maximo sobre el eje temporal y una capa lineal final que produce las cuatro clases. El preprocesado incluido en `model.py` divide el giroscopio entre 100 y elimina la media de cada canal de aceleracion dentro de la ventana. El entrenamiento se realizo durante 100 epocas con aumentacion de datos: desplazamientos temporales, cambios de velocidad, rotaciones pequenas de hasta 12 grados, escalado y ruido.

Los datos provienen de una sola persona, una sola mano, un Tap Strap 2 en modo de sensor crudo (unidad del pulgar, aproximadamente 200 lecturas por segundo, mano derecha, puno relajado con el pulgar apoyado en el lateral del indice) y dos sesiones de grabacion, con 180 gestos en total (45 de cada clase). Cada gesto se grabo tras un aviso hablado y un zumbido, con una ventana de 1,6 segundos para ejecutarlo. El doble tap se grabo en la primera sesion y se descarto porque se confundia con el tap simple en 12 de 40 casos. Los pesos publicados estan entrenados sobre los 180 gestos completos.

## Capacidades

- Clasificacion de cuatro gestos del pulgar: `forward`, `back`, `tap` y `rest`.
- Entrada multimodal de sensores inerciales: giroscopio y acelerometro de 3 ejes (6 canales) en la variante `thumb6`; 21 canales (6 del pulgar mas 3 acelerometros por dedo) en `all21`.
- Acepta ventanas a 100 Hz (160 filas) o 200 Hz (320 filas).
- Salida con probabilidades por clase, lo que permite aplicar umbrales de confianza en produccion.
- No soporta tool calling, agentes, generacion de texto ni capacidades linguisticas: es un clasificador de series temporales, no un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Scroll en gafas inteligentes: los gestos `forward` y `back` se mapean a desplazamiento vertical u horizontal de listas y menus, con la mano en un puno relajado y sin camara. La ventana de 1,6 s y el umbral de confianza del 60 % descrito por el autor permiten descartar activaciones accidentales.
- Click y seleccion en XR: el gesto `tap` funciona como clic sobre el elemento enfocado, util en interfaces de gafas AR donde no hay pantalla tactil ni mando.
- Entrada para anillos inteligentes: la variante `thumb6` esta disenada para un unico sensor de 6 ejes en el pulgar, el componente habitual en anillos comerciales, aunque requiere reentrenamiento o rotacion de ejes para adaptarse al montaje concreto.
- Prototipado de interaccion con Tap Strap 2: la variante `all21` aprovecha los cinco acelerometros del dispositivo para clasificar los mismos gestos con algo mas de precision (93 % frente a 91 % en la prueba mixta).
- Control de presentaciones o reproduccion multimedia: asignar `forward`/`back` a avanzar y retroceder y `tap` a pausa, con el dispositivo en la mano y sin necesidad de vision por computador.
- Investigacion en reconocimiento de gestos con IMU: el repositorio incluye dataset, grabador y script de entrenamiento, por lo que sirve como linea base reproducible para experimentar con aumentacion de datos, otras arquitecturas o nuevos gestos.
- Deteccion de actividad en reposo: la clase `rest` permite distinguir periodos sin intencion de gesto, necesaria para filtrar falsos positivos en un flujo continuo.

## Benchmarks y rendimiento

Los resultados publicados corresponden a 180 gestos de una persona en dos sesiones (45 por clase). El azar es del 25 %.

| Prueba | Solo sensor del pulgar (thumb6) | 21 canales (all21) |
|---|---|---|
| Entrenado con sesion 1, evaluado en sesion 2 | 85 % | 83 % |
| Entrenado con sesion 2, evaluado en sesion 1 | 81 % | 80 % |
| Ambas sesiones mezcladas, 5 rondas | 91 % | 93 % |

Precision por gesto en la prueba mixta con solo el sensor del pulgar: `forward` 87 %, `back` 96 %, `tap` 89 %, `rest` 91 %. En esa misma prueba, `forward` y `back` se intercambiaron una vez en 90 deslizamientos. El autor indica que el entrenamiento no es exactamente repetible en hardware de Apple y que las repeticiones varian unos pocos puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo pesa aproximadamente 1,7 MB, por lo que cabe en CPU y en cualquier GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, e incluso en dispositivos embebidos.
- Opciones de despliegue: PyTorch con `model.py` y safetensors; exportacion a ONNX o TorchScript no documentada pero viable dado el tamano. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor describe un bucle en tiempo real que abre ventana cuando la velocidad de giro del pulgar supera unos 60 grados por segundo y espera a que baje de 20 durante una decima de segundo o hasta 0,8 s.

## Comparativa con modelos similares

| Modelo | Tipo de entrada | Clases | Precision publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thumb IMU Gestures (este modelo) | IMU 6 ejes (o 21 canales) | 4 gestos del pulgar | 91 % (thumb6) / 93 % (all21) en prueba mixta | CC BY 4.0 (pesos), MIT (codigo) | Hugging Face |
| Meta Neural Band | EMG en la muneca | No disponible | No disponible | No disponible | Producto comercial, sin pesos publicos |
| Clasificadores genericos de actividad con IMU | Acelerometro/giroscopio | Actividades cotidianas | No disponible | Variable | Multiples repositorios, sin comparativa directa |

No se dispone de datos publicados de modelos equivalentes con los que comparar de forma directa en las mismas condiciones.

## Limitaciones y advertencias

- Los datos provienen de una sola persona, una sola mano, un solo dispositivo y dos sesiones con 180 gestos; no hay evidencia de generalizacion a otros usuarios.
- El modelo clasifica ventanas ya segmentadas; no detecta gestos en un flujo continuo por si mismo. El autor senala que los falsos disparos por otros movimientos del pulgar siguen sin resolver.
- Los pesos aprendieron la orientacion de ejes del sensor del pulgar del Tap Strap 2; en un anillo con otro angulo de montaje no funcionan tal cual y requieren reentrenamiento o rotacion de ejes.
- El doble tap se descarto por confusion con el tap simple (12 errores en 40); el autor recomienda contar dos taps en codigo.
- Los datos de entrenamiento incluyen un zumbido al inicio de cada grabacion y el asentamiento del pulgar al comienzo de la clase `rest`, lo que puede introducir sesgos en condiciones reales.
- Riesgo de sobreajuste al dispositivo y a la colocacion concreta; el entrenamiento no es exactamente repetible en hardware de Apple.
- La licencia CC BY 4.0 exige atribucion; el codigo `model.py` es MIT. No hay afiliacion con Tap Systems ni con Meta.
- El modelo no es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/travis-moore/thumb-imu-gestures
- Dataset: https://huggingface.co/datasets/travis-moore/finger-imu-handwriting-gestures
- Repositorio de codigo: https://github.com/angeloasante/finger-imu-handwriting-gestures
- Portfolio del autor: https://angeloasante.com
- GitHub del autor: https://github.com/angeloasante
- Hugging Face del autor: https://huggingface.co/travis-moore
