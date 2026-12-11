# Smite79/H3-Longvideos

## Resumen

H3 Longvideos es un nodo personalizado para ComfyUI, desarrollado por el usuario Smite79, que permite generar vídeos largos con audio a partir de una historia escrita en párrafos, apoyándose en el modelo MiniMax H3 de MiniMaxAI. No se trata de un modelo de pesos en sí, sino de una herramienta de orquestación: el repositorio de Hugging Face ocupa 0,0 GB y su función es encadenar múltiples generaciones de MiniMax H3 para construir una secuencia continua. Cada párrafo del texto se convierte en un plano, y cada plano arranca desde el último fotograma del anterior, de modo que el resultado se percibe como un único vídeo con audio coherente.

La propuesta resuelve un problema práctico de los modelos de generación de vídeo: la duración limitada por generación y la deriva visual entre planos. El nodo gestiona la memoria de personajes mediante imágenes de referencia, mantiene la continuidad de vestuario y escenario, separa el diálogo de las descripciones y corrige problemas típicos como el parpadeo de la imagen de referencia al final de un plano, la deriva de color y las voces fuera de lugar. Está etiquetado con pipeline text-to-video y soporta también image-to-video a través de las imágenes de entrada.

Es relevante para creadores y desarrolladores que trabajan con ComfyUI y quieren producir narrativa audiovisual de varios minutos sin montar manualmente un pipeline de concatenación. La licencia es GPL-3.0, el único idioma declarado es el inglés y el modelo base es MiniMaxAI/MiniMax-H3, del que hereda las capacidades y limitaciones de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (nodo de orquestación sobre MiniMax H3; no define arquitectura propia) |
| Parametros totales | No disponible (el repositorio ocupa 0,0 GB y no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la longitud se controla por párrafos y por el parámetro `longest_shot` en segundos) |
| Tipos de cuantizacion | No disponible (depende de los ficheros de MiniMax H3 que cargue el usuario: modelo de difusión, text encoder Qwen3-VL, VAE de vídeo y VAE de audio) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | GPL-3.0 |
| Formato de pesos | No aplica al nodo; el modelo base se carga mediante Load Diffusion Model, Load CLIP, Load VAE y Load VAE de audio en ComfyUI |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Es un nodo de ComfyUI escrito para la librería `minimax-h3` que actúa como capa de control sobre el modelo MiniMax H3. La arquitectura efectiva es la del modelo base: un modelo de difusión para vídeo con un text encoder Qwen3-VL, un VAE de vídeo y un VAE de audio independiente. El nodo recibe estos cuatro componentes como entradas obligatorias y opcionalmente admite un Load LoRA intermedio sobre el modelo de difusión.

La lógica de orquestación es la innovación principal. El texto se divide por párrafos y cada párrafo genera un plano cuya duración se fija con la etiqueta `[6s]` o similar, hasta el límite `longest_shot`. El primer fotograma de cada plano se toma del último fotograma del plano anterior, salvo que se use `[new shot]` o `[cut]`. El nodo mantiene una memoria de personajes con una línea por personaje y hasta seis imágenes de referencia (`picture_1` a `picture_6`), que se muestran al modelo en cada plano. Además, aplica una corrección de color y contraste respecto al plano 1 para evitar la deriva acumulada, detecta y recorta o regenera fotogramas finales contaminados por la imagen de referencia, y realiza una comprobación por tono de voces masculinas o femeninas cuando no debería oírse a nadie de ese sexo, regenerando únicamente esos momentos. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si este usó RLHF o DPO.

## Capacidades

- Generación de vídeo texto-a-vídeo con audio sincronizado a partir de una historia escrita en párrafos.
- Generación de vídeo imagen-a-vídeo mediante las imágenes de referencia de personajes, del lugar y del primer fotograma.
- Coherencia de personajes entre planos gracias a las imágenes de referencia y a la memoria de vestuario y presencia en pantalla.
- Diálogo hablado en formato propio, separado de las descripciones de escena y acciones.
- Texto impreso en objetos y prendas (por ejemplo, una camiseta que dice una palabra), renderizado como texto dibujado y no como voz.
- Control de cámara por etiquetas: ángulo (`[front]`, `[side]`, `[from behind]`) y distancia (`[close-up]`, `[wide]`).
- Inserción de imágenes pequeñas en esquina mediante `[inset: texto]`, con posibilidad de nombrar la esquina.
- Control de duración por plano con etiquetas de segundos y un límite global configurable.
- Verificación automática de voces por tono y regeneración selectiva de fragmentos con audio e imagen.
- Corrección de deriva de color y contraste entre planos.
- Informe de ejecución (`info`) con planos, reintentos y correcciones, y volcado de los prompts enviados (`prompts`).
- Salida de fotogramas a 24 fps junto con la pista de audio completa.

## Casos de uso

- Cortometrajes narrativos de varios minutos: el usuario escribe la historia en párrafos y el nodo encadena los planos manteniendo el aspecto de los personajes entre tomas, algo que un pipeline manual de generación independiente no garantiza.
- Series de episodios cortos con personajes recurrentes: la memoria de personajes y las imágenes de referencia permiten reutilizar el mismo elenco visual en capítulos distintos sin reescribir descripciones largas.
- Prototipado rápido de guiones: un guionista puede convertir un borrador en un vídeo animado con diálogo para validar ritmo y puesta en escena antes de producir.
- Publicidad y contenido para redes sociales: generación de piezas de 30 a 90 segundos con audio integrado, planos de producto y texto impreso en envases o prendas.
- Storyboards animados para preproducción: el nodo produce una versión audiovisual del storyboard con ángulos y distancias de cámara controlados por etiquetas.
- Contenido educativo o explicativo: secuencias con un presentador virtual, cambios de plano y voz sincronizada, útiles para vídeos formativos de duración media.
- Demostraciones de vestuario o producto: las imágenes pueden actuar como logotipos en prendas que solo aparecen mientras se lleva la prenda, lo que sirve para pruebas de concepto de merchandising.
- Integración en flujos de ComfyUI existentes: al ser un nodo nativo, se puede combinar con nodos de postproceso, escalado o composición dentro del mismo grafo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas de calidad de vídeo, fidelidad de audio ni comparaciones numéricas con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende enteramente de los ficheros de MiniMax H3 cargados (modelo de difusión, text encoder Qwen3-VL, VAE de vídeo y VAE de audio), que el repositorio no incluye.
- GPU recomendadas: no disponible en la información proporcionada. El modelo base MiniMax H3 no detalla requisitos en esta ficha.
- Cabe en GPU de consumo: no disponible. La viabilidad dependerá del modelo de difusión y de la cuantización elegida por el usuario.
- Opciones de despliegue: ComfyUI con soporte integrado de MiniMax H3, cargando el modelo mediante Load Diffusion Model, Load CLIP con el text encoder Qwen3-VL y tipo `minimax`, Load VAE para vídeo y Load VAE para audio. El nodo se instala clonando el repositorio en `ComfyUI/custom_nodes/`.
- Latencia y throughput: no disponible. El coste por plano es proporcional a su duración y al número de reintentos que el nodo decida ejecutar por correcciones de voz o de fotogramas finales.
- Almacenamiento: el repositorio del nodo ocupa 0,0 GB, pero los pesos del modelo base deben descargarse aparte y no se documenta su tamaño en esta ficha.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H3 Longvideos (Smite79) | Nodo de orquestación para ComfyUI sobre MiniMax H3 | No aplica (0,0 GB) | No disponible | GPL-3.0 | Hugging Face y GitHub |
| MiniMaxAI/MiniMax-H3 | Modelo base de generación de vídeo con audio | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| Alternativas de generación de vídeo largo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría. La comparación relevante es funcional: H3 Longvideos aporta la capa de continuidad entre planos y la gestión de personajes que el modelo base, por sí solo, no ofrece.

## Limitaciones y advertencias

- El nodo se declara explícitamente como trabajo en curso; su comportamiento puede cambiar entre versiones y conviene revisar actualizaciones con regularidad.
- El propio autor advierte de que los modelos 10Eros y Sulphur3 son propensos a generar balbuceo o habla incoherente con este nodo, y su uso corre por cuenta y riesgo del usuario.
- La comprobación de voces por tono no distingue dos voces del mismo sexo y se desactiva en planos con radio, televisión, multitud o música, por lo que la corrección es parcial.
- El modelo base puede mostrar la imagen de referencia al final de un plano; el nodo intenta recortar o regenerar esos fotogramas, pero la corrección no es infalible.
- La deriva de color se corrige respecto al plano 1, lo que puede limitar cambios de iluminación intencionados a lo largo de la historia.
- El único idioma declarado es el inglés, tanto en la documentación como en el etiquetado del repositorio.
- Los diálogos largos aumentan la probabilidad de balbuceo; se recomienda una o dos líneas cortas por plano.
- La licencia GPL-3.0 impone obligaciones de copyleft sobre el código del nodo; el uso comercial del nodo y de sus derivados debe respetar esas condiciones.
- No se documentan sesgos del modelo base en la información disponible, pero al ser un generador de vídeo y voz puede reproducir estereotipos visuales y de género presentes en sus datos de entrenamiento.
- Riesgo de alucinación visual y sonora: el modelo puede inventar objetos, acciones o líneas no descritas, especialmente en planos largos o con descripciones ambiguas.
- La calidad final depende de los pesos de MiniMax H3 que el usuario cargue; el nodo no incluye ni garantiza ninguna versión concreta del modelo.

## Enlaces

- Hugging Face del nodo: https://huggingface.co/Smite79/H3-Longvideos
- Repositorio GitHub: https://github.com/Smite79/MiniMax-H3-LongVideos
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
