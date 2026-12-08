# Smite79/MiniMax-H3-Longvideos

## Resumen

MiniMax-H3-Longvideos es un nodo personalizado para ComfyUI desarrollado por el usuario Smite79 que orquesta la generación de vídeos largos con audio sincronizado a partir de una historia escrita en texto, apoyándose en el modelo de difusión MiniMax H3 (MiniMaxAI/MiniMax-H3). No se trata de un modelo de pesos en sí, sino de un componente de software (librería `minimax-h3`, licencia GPL-3.0) que envuelve y coordina el pipeline de generación de vídeo de MiniMax H3 dentro del ecosistema ComfyUI. El repositorio de Hugging Face ocupa 0,0 GB, lo que confirma que no aloja pesos del modelo base.

El nodo resuelve un problema concreto del pipeline de vídeo generativo: la generación de secuencias largas coherentes. Para ello divide la historia en párrafos, donde cada párrafo se convierte en un plano (shot) que arranca sobre el último fotograma del plano anterior, manteniendo continuidad visual y sonora. Añade mecanismos de consistencia de personajes mediante imágenes de referencia, verificación de diálogos con Whisper large-v3-turbo y separación de voces con HDemucs para eliminar balbuceos generados.

Es relevante para desarrolladores que trabajan con generación de vídeo text-to-video en local y necesitan producir narrativas de varios minutos con audio sincronizado, control de continuidad y corrección automática de errores, sin depender de APIs cerradas. El modelo subyacente MiniMax H3 emplea un encoder de texto Qwen3-VL y VAEs separados para vídeo y audio, según la documentación de cableado del nodo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Nodo de orquestación sobre el pipeline de difusión de MiniMax H3 (encoder de texto Qwen3-VL, VAE de vídeo y VAE de audio) |
| Parámetros totales | no disponible (no es un modelo de pesos propio) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (depende del encoder Qwen3-VL y del modelo H3 base) |
| Tipos de cuantizacion | no disponible (gestionada por ComfyUI y los ficheros del modelo H3 cargados) |
| Idiomas soportados | inglés (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | no disponible (el repositorio no aloja pesos; 0,0 GB) |

## Arquitectura y entrenamiento

El componente no entrena ningún modelo propio: es un nodo de ComfyUI escrito para encadenar llamadas al pipeline de MiniMax H3. Su lógica divide el texto de entrada en párrafos, convierte cada uno en un prompt de plano, e invoca el modelo de difusión H3 cargado mediante Load Diffusion Model, con un encoder de texto Qwen3-VL configurado con `type` minimax y dos VAEs independientes (vídeo y audio). Opcionalmente admite un Load LoRA intermedio sobre el modelo de difusión.

La innovación técnica reside en la capa de control y corrección: mantiene la continuidad entre planos arrancando cada uno sobre el último fotograma del anterior; inyecta imágenes de referencia de personajes en cada plano y lleva un registro de quién aparece y qué lleva puesto; separa el diálogo del texto descriptivo enviando las líneas habladas en el formato de diálogo propio de H3; y aplica un postprocesado automático con Whisper large-v3-turbo (unos 1,6 GB) para detectar líneas ausentes o erróneas y regenerar solo los fragmentos afectados, y con HDemucs (unos 330 MB, ejecutado en CPU con torchaudio) para eliminar balbuceos residuales mediante separación de voz. También corrige el destello de la imagen de referencia al final de plano, estabiliza color y contraste respecto al primer plano y genera un informe `info` con longitudes, reintentos y correcciones. Ambos modelos auxiliares se descargan en el primer arranque con versiones fijas y verificación de checksums.

## Capacidades

- Generación de vídeo text-to-video de larga duración a partir de una historia estructurada en párrafos, con un plano por párrafo.
- Generación de audio sincronizado con el vídeo, con soporte de diálogo hablado en formato propio de H3.
- Consistencia de personajes mediante hasta seis imágenes de referencia (`picture_1` a `picture_6`) más memoria de personaje en texto.
- Consistencia de escenario mediante `anchor` (texto) y `place_picture` (imagen) para fijar localización, luz y aspecto.
- Control de continuidad entre planos: cada plano arranca sobre el último fotograma del anterior.
- Verificación automática del diálogo con Whisper large-v3-turbo y regeneración selectiva de líneas ausentes o incorrectas.
- Eliminación de balbuceos mediante separación de voz con HDemucs, preservando efectos y líneas correctas.
- Corrección de destellos de imagen de referencia al final de plano y estabilización de color y contraste.
- Etiquetas en corchetes para modificar el comportamiento del plano (por ejemplo `[6s]`, `[close-up]`, `[new shot]`).
- Texto impreso en objetos y prendas (por ejemplo rótulos o logos en ropa) renderizado como texto dibujado, no hablado.
- Salidas estructuradas: `images`, `audio`, `fps` (24), `frames`, `info` y `prompts`.
- No soporta tool calling ni function calling; no es un modelo de lenguaje.

## Casos de uso

- Producción de cortometrajes narrativos: el usuario escribe la historia en párrafos y el nodo genera una secuencia continua de planos con audio, manteniendo la continuidad visual gracias al arranque de cada plano sobre el último fotograma del anterior.
- Series episódicas con personajes recurrentes: las imágenes de referencia y la memoria de personaje permiten que un mismo personaje conserve aspecto y vestuario a lo largo de varios planos y escenas.
- Vídeo explicativo con narración y diálogo: el formato de diálogo propio de H3 separa las líneas habladas de las descripciones, y Whisper verifica que cada línea se pronuncie correctamente, regenerando solo los fragmentos fallidos.
- Publicidad con producto o logotipo: el soporte de logos en prendas permite mostrar una marca solo mientras se lleva la prenda correspondiente, útil para integraciones de producto en narrativa.
- Doblaje y localización de escenas: aunque el modelo base está etiquetado en inglés, el control fino del diálogo y la verificación con Whisper facilitan iterar sobre las líneas habladas hasta obtener una toma correcta.
- Previsualización rápida de guiones: la división automática en planos por párrafo y el informe `info` con longitudes y reintentos permiten evaluar el ritmo de un guion antes de una producción mayor.
- Generación de contenido para redes sociales con audio: la salida directa a Create Video / Save Video con pista de audio y 24 fps encaja en pipelines de publicación automatizada.
- Investigación en coherencia de vídeo largo: el mecanismo de estabilización de color y la corrección de destellos al final de plano sirven como banco de pruebas para estudiar la deriva visual en generación de secuencias extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo de difusión MiniMax H3, el encoder Qwen3-VL y los VAEs de vídeo y audio cargados en ComfyUI.
- GPU recomendadas: no disponible; el nodo no especifica requisitos de GPU, solo que requiere una versión de ComfyUI con soporte integrado de MiniMax H3.
- Cabe en GPU de consumo: no disponible.
- Almacenamiento adicional: Whisper large-v3-turbo (unos 1,6 GB) y HDemucs (unos 330 MB) se descargan en el primer arranque en `ComfyUI/models/H3-LongVideos`.
- CPU: HDemucs se ejecuta en CPU usando el torchaudio incluido con ComfyUI.
- Opciones de despliegue: ComfyUI (nodo personalizado, instalación por clonación del repositorio o ZIP en `ComfyUI/custom_nodes/`); requiere Load Diffusion Model, Load CLIP con encoder Qwen3-VL en modo minimax, Load VAE de vídeo y Load VAE de audio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Aspecto | MiniMax-H3-Longvideos (Smite79) | Nodos de vídeo estándar en ComfyUI | Pipelines de vídeo largo propietarios |
|---|---|---|---|
| Naturaleza | Nodo de orquestación sobre MiniMax H3 | Nodos de generación por clip corto | Servicios cerrados de vídeo generativo |
| Longitud de vídeo | Larga, por concatenación de planos con continuidad | Limitada a la duración del clip | Variable según proveedor |
| Audio sincronizado | Sí, con VAE de audio dedicado | Depende del modelo | Habitual en ofertas comerciales |
| Consistencia de personajes | Imágenes de referencia y memoria de personaje | No nativa | Variable |
| Verificación de diálogo | Whisper large-v3-turbo integrado | No disponible | No disponible habitualmente |
| Licencia | GPL-3.0 | Según el nodo | Propietaria |
| Ejecución local | Sí | Sí | No |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El nodo se declara explícitamente como trabajo en progreso constante; el autor recomienda comprobar actualizaciones con frecuencia.
- El autor advierte que los modelos 10Eros/Sulphur3 son propensos al balbuceo y que usarlos con este nodo conlleva aceptar ese riesgo.
- El idioma soportado declarado es únicamente inglés, lo que limita su uso en castellano sin trabajo adicional.
- Riesgo de balbuceo (babble) en el audio generado; se mitiga con regeneración y separación de voz, pero no se elimina por completo, especialmente sin HDemucs si falla la descarga.
- Riesgo de alucinación visual: aparición de la imagen de referencia al final de plano, que el nodo intenta detectar, recortar o regenerar, sin garantía total.
- Deriva de color y contraste en vídeos largos, mitigada por la estabilización respecto al primer plano pero no eliminada.
- Dependencia estricta de una versión de ComfyUI con soporte integrado de MiniMax H3 y de los ficheros del modelo base (difusión, Qwen3-VL, VAE de vídeo y VAE de audio); sin ellos el nodo no funciona.
- Si falla la descarga de Whisper, se degrada a una verificación de voz basada en tono; si falla HDemucs, los balbuceos que sobrevivan a la regeneración permanecen.
- La licencia GPL-3.0 impone obligaciones de copyleft sobre el código del nodo; conviene revisar su compatibilidad con el uso comercial previsto y con la licencia del modelo base MiniMax H3.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso; su ámbito es exclusivamente la generación de vídeo con audio.

## Enlaces

- Hugging Face: https://huggingface.co/Smite79/MiniMax-H3-Longvideos
- Repositorio GitHub: https://github.com/Smite79/MiniMax-H3-LongVideos
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
