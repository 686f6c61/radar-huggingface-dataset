# ZibinDong/G05_ActionCodec2-1st_SimplerEnv

## Resumen

G05_ActionCodec2-1st_SimplerEnv es un checkpoint de politica vision-language-action (VLA) para robotica, resultado del ajuste fino del modelo base OpenGalaxea/G05 sobre el conjunto de datos Bridge y equipado con el tokenizador de acciones ActionCodec2-1st. Lo publica ZibinDong como parte del trabajo "ActionCodec2: A Streaming Action Tokenizer" (arXiv:2611.15490), que propone un tokenizador de acciones en streaming capaz de convertir trayectorias continuas de control en secuencias discretas de tokens que un modelo de lenguaje puede generar de forma autoregresiva.

El modelo resuelve el problema de conectar la salida de un VLM generalista con el control de bajo nivel de un brazo robotico. En lugar de predecir acciones continuas con una cabeza especifica, el modelo emite tokens de accion que el tokenizador ActionCodec2 decodifica en comandos de efector final. El checkpoint esta especializado en la evaluacion WidowX dentro del benchmark SimplerEnv, un entorno simulado de manipulacion robotica.

Con 2.221 millones de parametros (2,2 B) y un repo de 8,9 GB, el modelo incorpora en el propio repositorio el tokenizador de acciones, los assets ajustados y el tokenizador de texto, de modo que la inferencia funciona sin conexion y sin necesidad de descargar el checkpoint base G0.5. Es relevante para investigadores en robotica que quieran reproducir resultados de SimplerEnv o experimentar con politicas VLA basadas en tokenizacion de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de OpenGalaxea/G05 con tokenizador de acciones ActionCodec2 |
| Parametros totales | 2.221.165.376 (2,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (instrucciones de tarea en texto libre; tokenizador de texto Qwen3.5) |
| Licencia | G0.5 Community License (no comercial), assets de ActionCodec2 en Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre OpenGalaxea/G05, un VLA que combina un codificador visual con un modelo de lenguaje para procesar observaciones (imagenes RGB) e instrucciones en lenguaje natural y producir acciones. La innovacion principal es el uso de ActionCodec2-1st, un tokenizador de acciones en streaming descrito en el paper arXiv:2611.15490. En concreto, esta version emplea el tokenizador `paper-o1-5mm-4k-2bin-1p2ms`, la variante "Paper edition" con resolucion de 5 mm y un presupuesto de 4.096 tokens por perfil. El modelo genera tokens de accion de forma autoregresiva y el tokenizador los decodifica en comandos de control.

El ajuste fino se realizo sobre el dataset Bridge, orientado a manipulacion robotica con camara unica. La model card indica que la edicion Extended del tokenizador se reentreno tras una limpieza adicional de los datos de preentrenamiento y ofrece mas precision y opciones de vocabulario, pero este checkpoint conserva el vocabulario Paper edition porque los IDs de token estan ligados a sus pesos entrenados. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de acciones de control para manipulacion robotica: predice trayectorias de efector final en espacio `delta_eef` con representacion de rotacion `euler_xyz`.
- Percepcion visual: procesa imagenes RGB de una camara (`observation.images.image_0`) redimensionadas a 256 x 256.
- Comprension de instrucciones en lenguaje natural: recibe una tarea en texto ("pick up the object") y condiciona la politica a ella.
- Tokenizacion de acciones en streaming mediante ActionCodec2, con decodificacion de tokens a comandos continuos.
- Inferencia offline: el repositorio incluye tokenizador de acciones, assets ajustados y tokenizador de texto, sin dependencia del checkpoint base.
- Control a 5 Hz con ejecucion de 5 acciones antes de replanificar, devolviendo tensores de forma (10, 7).
- No requiere estado observado (`Observed state: Not required`).
- Capacidades multilingues, tool calling, agentes o modos de razonamiento extendido: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion en SimplerEnv: reproducir los resultados del benchmark WidowX en el entorno simulado, usando los clientes de evaluacion incluidos en el archivo fuente de ActionCodec2 para la conversion de acciones especifica del benchmark.
- Investigacion en tokenizacion de acciones: comparar la variante Paper edition (5 mm, 4.096 tokens) con la Extended edition para estudiar el efecto de la resolucion y el vocabulario en el rendimiento de la politica.
- Desarrollo de politicas VLA sobre Bridge: usar el checkpoint como punto de partida para ajustes finos en tareas de manipulacion con una sola camara, aprovechando que el repositorio es autocontenido.
- Control de brazo WidowX en simulacion: integrar `load_policy` en un bucle de control a 5 Hz que alimente imagenes actuales e instrucciones y ejecute las acciones devueltas.
- Prototipado de pipelines de robotica con Hugging Face: validar la interfaz de inferencia con entradas sinteticas antes de conectar camaras reales, como muestra el ejemplo de la model card.
- Reproducibilidad de experimentos: fijar una revision concreta (`revision="<commit>"`) para garantizar que las evaluaciones usan exactamente los mismos pesos y vocabulario.
- Estudio de decodificacion de tokens de accion: analizar como el presupuesto de 4.096 tokens por perfil afecta a la precision del control en tareas de pick-and-place.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,2 B de parametros en safetensors (aproximadamente 4,4 GB en fp16 y 8,9 GB en el repo completo con assets), se estima un consumo moderado, aunque la cifra exacta no se confirma.
- GPU recomendadas: se requiere una GPU con soporte CUDA; la model card menciona el extra `cuda` con Liger y Flash Linear Attention, sin especificar modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por tamano, es plausible en GPUs consumer con suficiente VRAM, pero no se aporta dato verificado.
- Opciones de despliegue: paquete `actioncodec2[cuda]` (v0.1.0) con `load_policy` del runtime `actioncodec2.vla.runtime`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Entorno verificado: Python 3.12 o superior, compilador C++17, PyTorch 2.7.1 y Transformers 5.14.1.
- Latencia y throughput: no disponibles; solo se indica frecuencia de control de 5 Hz y ejecucion de 5 acciones antes de replanificar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G05_ActionCodec2-1st_SimplerEnv | 2,2 B | no disponible | VLA para SimplerEnv (WidowX) | G0.5 Community (no comercial) | Hugging Face |
| OpenGalaxea/G05 (base) | no disponible | no disponible | VLA generalista | no disponible | Hugging Face |
| Alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: los pesos derivados de G0.5 estan bajo la G0.5 Community License, que prohibe el despliegue comercial. Solo los assets de ActionCodec2 son Apache-2.0.
- Especializacion estrecha: el checkpoint esta ajustado para SimplerEnv con WidowX y el dataset Bridge; su generalizacion a otros robots, camaras o tareas no esta documentada.
- Una sola camara: solo acepta `observation.images.image_0`; no soporta configuraciones multi-camara.
- Vocabulario fijo: los IDs de token estan ligados a los pesos entrenados; no se debe sustituir el tokenizador incluido por el de la edicion Extended.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible, pero al ser un modelo de lenguaje subyacente (tokenizador Qwen3.5) puede heredar sesgos del preentrenamiento.
- Idiomas: no se especifican los idiomas soportados para las instrucciones de tarea.
- Contexto: no se publica la longitud de contexto del modelo.
- Madurez: checkpoint con pocas descargas (50) y sin likes, lo que sugiere validacion comunitaria limitada.
- Requisitos de entorno estrictos: Python 3.12+, C++17 y versiones concretas de PyTorch y Transformers; desviarse puede romper la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZibinDong/G05_ActionCodec2-1st_SimplerEnv
- Modelo base: https://huggingface.co/OpenGalaxea/G05
- Paper (arXiv): https://arxiv.org/abs/2611.15490
- Paper en Hugging Face: https://huggingface.co/papers/2611.15490
- Pagina del proyecto: https://zibindong.github.io/actioncodec2-page/
- Codigo: https://github.com/ZibinDong/actioncodec2
- Paquete ActionCodec2: https://hf-mirror.com/ZibinDong/ActionCodec2/resolve/v0.1.0/actioncodec2-0.1.0.tar.gz
- Configuracion de politica: https://huggingface.co/ZibinDong/G05_ActionCodec2-1st_SimplerEnv/blob/main/policy_config.json
