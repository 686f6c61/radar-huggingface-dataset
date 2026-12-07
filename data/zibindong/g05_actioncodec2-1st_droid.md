# ZibinDong/G05_ActionCodec2-1st_DROID

## Resumen

G05_ActionCodec2-1st_DROID es una política visión-lenguaje-acción (VLA) para robótica, publicada por ZibinDong y derivada del modelo base OpenGalaxea/G05 mediante ajuste fino sobre el conjunto de datos DROID. Su particularidad es que emplea ActionCodec2-1st, un tokenizador de acciones en streaming presentado en el paper ActionCodec2 (arXiv:2611.15490), que convierte las acciones continuas del robot en tokens discretos y permite tratarlas como una secuencia de lenguaje. El checkpoint incorpora el tokenizador de acciones, los activos ajustados y el tokenizador de texto, de modo que la inferencia funciona de forma totalmente offline sin depender del checkpoint base G0.5.

El modelo tiene 2.225.423.168 parámetros y un repositorio de 8,9 GB en formato safetensors. Está pensado para control robótico de manipulación: recibe imágenes de dos cámaras (exterior izquierda y muñeca izquierda) a 256 × 256, una instrucción en lenguaje natural, un estado de 8 valores (siete posiciones articulares más el estado de la pinza) y devuelve secuencias de acciones en espacio `delta_joint` a 15 Hz, con 15 acciones ejecutadas antes de replanificar.

Su relevancia radica en que demuestra un enfoque de tokenización de acciones de alta resolución (5 mm en la edición Paper, con un presupuesto de 4096 tokens por perfil) aplicado a un benchmark real de manipulación como DROID, lo que facilita integrar políticas robóticas en pilas de inferencia basadas en transformers. La licencia es restrictiva (G0.5 Community License, solo uso no comercial), lo que limita su adopción en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en OpenGalaxea/G05, con tokenizador de acciones ActionCodec2-1st |
| Parámetros totales | 2.225.423.168 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | G0.5 Community License (other; no comercial) |
| Formato de pesos | safetensors |

Otros datos de la configuración de inferencia:

| Ajuste | Valor |
|---|---|
| Cámaras, en orden | `observation.images.exterior_1_left`, `observation.images.wrist_left` |
| Tamaño de imagen del modelo | 256 × 256 |
| Forma de acción devuelta | `(15, 8)` |
| Frecuencia de control | 15 Hz |
| Espacio de acción | `delta_joint` |
| Acciones antes de replanificar | 15 |
| Estado observado | 8 valores en bruto (7 posiciones articulares + pinza) |
| Tokenizador de acciones | `paper-o1-5mm-4k-2bin-1p2ms` (edición Paper, 5 mm, 4096 tokens por perfil) |

## Arquitectura y entrenamiento

El modelo parte de OpenGalaxea/G05, un VLA multimodal, y se ajusta fino sobre DROID con el tokenizador de acciones ActionCodec2-1st. La innovación central es ActionCodec2, un tokenizador de acciones en streaming que discretiza las trayectorias continuas del robot en tokens con una resolución de 5 mm en la edición Paper y un presupuesto de 4096 tokens por perfil, con configuración `2bin` y `1p2ms`. Esto permite que la política genere acciones como secuencias de tokens, aprovechando las capacidades de modelado secuencial de un transformer multimodal.

El checkpoint incluye los activos del tokenizador, los pesos ajustados y el tokenizador de texto, de modo que no requiere el checkpoint base ni otro repositorio de tokenizadores para inferir. La model card no detalla el número de tokens de entrenamiento, la composición del dataset DROID empleada ni si hubo RLHF o DPO; esa información no está disponible. La inferencia se ha verificado con Python 3.12, PyTorch 2.7.1 y Transformers 5.14.1, y el paquete `actioncodec2[cuda]` añade Liger y Flash Linear Attention.

## Capacidades

- Control robótico de manipulación a partir de observaciones visuales y una instrucción en lenguaje natural.
- Procesamiento multimodal de dos cámaras RGB (exterior y muñeca) redimensionadas a 256 × 256.
- Generación de secuencias de acciones en espacio `delta_joint`, con forma `(15, 8)` y frecuencia de 15 Hz.
- Ejecución de 15 acciones antes de replanificar, lo que reduce la frecuencia de inferencia del modelo.
- Condicionamiento por estado observado de 8 valores (posiciones articulares y pinza).
- Inferencia offline autónoma gracias al empaquetado del tokenizador de acciones y del tokenizador de texto.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento.

## Casos de uso

- Manipulación robótica en laboratorio: el modelo recibe imágenes de las cámaras exterior y de muñeca más una instrucción como "pick up the object" y devuelve una secuencia de 15 acciones `delta_joint` a 15 Hz, adecuada para tareas de recogida y colocación en entornos controlados.
- Investigación en tokenización de acciones: sirve para reproducir y evaluar el enfoque ActionCodec2-1st sobre DROID, comparando la edición Paper (5 mm, 4096 tokens) con otras configuraciones del tokenizador.
- Evaluación de políticas VLA en benchmarks: el archivo fuente incluye clientes de evaluación con la conversión de acciones específica del benchmark, lo que permite medir el rendimiento en DROID de forma estandarizada.
- Prototipado de pilas de control con replanificación: al ejecutar 15 acciones antes de volver a inferir, encaja en bucles de control que priorizan estabilidad sobre reactividad máxima.
- Integración en pipelines de robótica con PyTorch y Transformers: la API `load_policy` y `policy.predict` facilita incorporar la política en código Python 3.12 existente con soporte CUDA.
- Despliegue en entornos aislados: al incluir tokenizadores y pesos, puede ejecutarse sin conexión tras descargar el repositorio completo, útil en laboratorios con redes restringidas.
- Docencia y experimentación con VLA: el ejemplo de inferencia con entradas sintéticas permite verificar la interfaz antes de conectar hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 2,23 mil millones de parámetros, una estimación orientativa en FP16 ronda los 4,5 GB de pesos, pero no está confirmada por el autor.
- GPU recomendadas: no disponibles; la model card solo exige una GPU con soporte CUDA.
- ¿Cabe en GPU de consumo? No confirmado; por tamaño de parámetros sería plausible en GPUs con al menos 8 GB de VRAM en FP16, pero no hay validación publicada.
- Opciones de despliegue: paquete `actioncodec2[cuda]` (v0.1.0) con `load_policy` y `policy.predict`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la frecuencia de control es de 15 Hz y se ejecutan 15 acciones antes de replanificar, pero no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G05_ActionCodec2-1st_DROID | 2,23 B | no disponible | VLA robótica (DROID) | G0.5 Community (no comercial) | Hugging Face |
| OpenGalaxea/G05 (base) | no disponible | no disponible | VLA robótica | no disponible | Hugging Face |
| Otros VLA de manipulación | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia G0.5 Community: uso no comercial, sin derechos de despliegue comercial; revisar LICENSE y NOTICE antes de cualquier uso.
- El tokenizador de acciones está acoplado a los pesos: los identificadores de token dependen de los pesos entrenados, por lo que no debe sustituirse por otra versión del vocabulario.
- La edición Extended del tokenizador se reentrenó con datos más limpios y ofrece mayor precisión y opciones de vocabulario, pero no es compatible con este checkpoint.
- Específico para DROID y para el espacio de acción `delta_joint` con 8 dimensiones de estado; no es un modelo de propósito general.
- Requiere exactamente dos cámaras en el orden indicado y un estado de 8 valores en bruto; un orden incorrecto o valores mal normalizados degradan el control.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe; la instrucción de tarea se procesa con el tokenizador de texto incluido, pero no hay evaluación publicada.
- No hay datos publicados de benchmarks, latencia ni requisitos mínimos de VRAM, lo que dificulta planificar un despliegue en producción.
- Verificado solo con Python 3.12, PyTorch 2.7.1 y Transformers 5.14.1; otras combinaciones no están validadas.

## Enlaces

- Hugging Face: https://huggingface.co/ZibinDong/G05_ActionCodec2-1st_DROID
- Modelo base: https://huggingface.co/OpenGalaxea/G05
- Paper ActionCodec2: https://huggingface.co/papers/2611.15490
- arXiv: https://arxiv.org/abs/2611.15490
- Página del proyecto: https://zibindong.github.io/actioncodec2-page/
- Código: https://github.com/ZibinDong/actioncodec2
- Paquete actioncodec2 v0.1.0: https://huggingface.co/ZibinDong/ActionCodec2/resolve/v0.1.0/actioncodec2-0.1.0.tar.gz
