# ZibinDong/G05_ActionCodec2-2nd_LIBERO

## Resumen

G05_ActionCodec2-2nd_LIBERO es una política vision-language-action (VLA) para control robótico, desarrollada por ZibinDong y derivada del modelo base OpenGalaxea/G05 mediante ajuste fino sobre el benchmark LIBERO. Incorpora ActionCodec2, un tokenizador de acciones en streaming presentado en el artículo arXiv:2611.15490, en su variante "Paper edition" de 5 mm con un presupuesto de 4.096 tokens por perfil. El checkpoint empaqueta el tokenizador de acciones, los assets ajustados y el tokenizador de texto, de modo que la inferencia funciona sin conexión y sin necesidad del checkpoint base.

El modelo resuelve el problema de convertir observaciones visuales y una instrucción en lenguaje natural en secuencias de acciones motoras discretizadas mediante tokens, un enfoque que permite reutilizar arquitecturas de lenguaje para el control. Con 2.225.439.552 parámetros (aproximadamente 2,2 mil millones) y un repositorio de 8,9 GB, se sitúa en el rango de políticas VLA manejables en una sola GPU. Su relevancia actual radica en la creciente adopción de tokenizadores de acción como puente entre modelos de lenguaje y robótica de manipulación.

La ficha se basa exclusivamente en la información publicada en Hugging Face y en la model card del autor; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de OpenGalaxea/G05 con tokenizador de acciones ActionCodec2 |
| Parametros totales | 2.225.439.552 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | G0.5 Community License (no comercial; sin derechos de despliegue comercial); assets ActionCodec2 bajo Apache-2.0; tokenizador de texto Qwen3.5 con su propia licencia |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de OpenGalaxea/G05, una política VLA que combina un codificador visual con un modelo de lenguaje para producir acciones. La innovación principal es el uso del tokenizador ActionCodec2 en su edición Paper de 5 mm (`paper-o2-5mm-4k-2bin-1p2ms`), con un presupuesto de 4.096 tokens por perfil y una conversión del adapter desde los 20 Hz de control del modelo a los 15 Hz del tokenizador. El checkpoint incluye el vocabulario empaquetado, que está ligado a los pesos entrenados y no debe sustituirse.

El entrenamiento se realizó sobre el benchmark LIBERO de manipulación robótica, según indica el nombre del repositorio y la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. El tokenizador de texto subyacente es Qwen3.5, conforme a la licencia incluida en el repositorio.

## Capacidades

- Control robótico de manipulación: genera trayectorias de acción de forma `(20, 7)` a partir de imágenes RGB y una instrucción en lenguaje natural.
- Entrada multimodal: dos cámaras (`observation.images.image` y `observation.images.wrist_image`) redimensionadas a 256 × 256.
- Espacio de acción `delta_eef` con representación de rotación en vector de rotación y frecuencia de control de 20 Hz.
- Planificación con ejecución de 10 acciones antes de replanificar.
- Estado observado de 8 valores crudos (posición del efector final, orientación y posiciones de ambas pinzas).
- Condicionamiento por acción previa: acepta el último vector de acción ejecutado de longitud 7 en cada predicción.
- Inferencia offline: el repositorio completo incluye tokenizador de acciones, assets ajustados y tokenizador de texto.
- Soporte de tool calling, agentes multi-paso, capacidades multilingües o modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Manipulación de objetos en laboratorio: el modelo recibe las imágenes de cámara de muñeca y frontal y la instrucción de la tarea, y emite 20 pasos de acción a 20 Hz, adecuado para tareas de pick-and-place en entornos controlados.
- Evaluación comparativa de tokenizadores de acción: al emplear la edición Paper de ActionCodec2 con 4.096 tokens por perfil, sirve para reproducir los resultados del artículo frente a otras variantes del tokenizador.
- Investigación en políticas VLA: su tamaño de 2,2 mil millones de parámetros y su empaquetado autocontenido facilitan experimentos de ajuste fino sobre nuevos datasets de manipulación.
- Control de brazo robótico con efector de dos dedos: el espacio `delta_eef` y el estado de 8 valores encajan con plataformas tipo Franka o similares con pinza paralela.
- Prototipado de pipelines de inferencia en streaming: la conversión de 20 Hz a 15 Hz del adapter permite probar esquemas de control con replanificación cada 10 acciones.
- Docencia y divulgación en robótica: la inferencia offline y el ejemplo sintético de la model card permiten verificar la interfaz sin robot físico ni checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,2 mil millones de parámetros en safetensors y un repositorio de 8,9 GB, la inferencia en precisión completa requiere del orden de 9 GB o más, aunque el dato exacto no se publica.
- GPU recomendadas: no disponible; la model card exige una GPU compatible con CUDA para el ejemplo de inferencia.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; por tamaño de parámetros es plausible en GPUs de gama alta con suficiente VRAM, pero no se documenta.
- Opciones de despliegue: paquete `actioncodec2[cuda]` (v0.1.0) con Python 3.12 o superior, compilador C++17, PyTorch 2.7.1 y Transformers 5.14.1; el extra `cuda` añade Liger y Flash Linear Attention. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G05_ActionCodec2-2nd_LIBERO | 2.225.439.552 | no disponible | VLA para LIBERO | G0.5 Community (no comercial) | Hugging Face |
| OpenGalaxea/G05 (base) | no disponible | no disponible | VLA general | no disponible | Hugging Face |
| Otras políticas VLA de la familia G05 | no disponible | no disponible | Manipulación | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: la G0.5 Community License no concede derechos de despliegue comercial; cualquier uso en producción requiere autorización expresa.
- El vocabulario del tokenizador está ligado a los pesos entrenados; sustituirlo o mezclarlo con otras variantes invalida el modelo.
- El adapter asume una conversión de 20 Hz a 15 Hz y un estado observado de 8 valores en un orden concreto; un uso incorrecto de unidades o convención de pinza produce acciones erróneas.
- La acción previa debe reflejar el último movimiento ejecutado; el ejemplo sintético con movimiento cero solo es válido si se sabe que no hubo movimiento.
- El ajuste se realizó sobre LIBERO, por lo que la generalización a otros entornos, robots o tareas no está documentada.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; la instrucción de tarea se pasa como texto, pero no se documenta cobertura lingüística.
- Requiere Python 3.12 o superior, compilador C++17 y GPU CUDA; la compatibilidad con otros stacks no está verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZibinDong/G05_ActionCodec2-2nd_LIBERO
- Artículo ActionCodec2: https://huggingface.co/papers/2611.15490
- Página del proyecto: https://zibindong.github.io/actioncodec2-page/
- Repositorio GitHub: https://github.com/ZibinDong/actioncodec2
- Modelo base G05: https://huggingface.co/OpenGalaxea/G05
- Paquete ActionCodec2 v0.1.0: https://huggingface.co/ZibinDong/ActionCodec2/resolve/v0.1.0/actioncodec2-0.1.0.tar.gz
- arXiv: https://arxiv.org/abs/2611.15490
