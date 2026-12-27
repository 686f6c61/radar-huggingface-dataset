# sigewinner/ComfyUI-GSV-Studio

## Resumen

ComfyUI-GSV-Studio es un paquete de nodos personalizados para ComfyUI que actúa como port no oficial de GPT-SoVITS, el sistema de síntesis de voz y conversión de voz desarrollado por RVC-Boss y colaboradores. El paquete conecta ComfyUI con el runtime nativo de Windows de GPT-SoVITS v2Pro (build portable 20250604, NVIDIA) y proporciona tres flujos de trabajo editables: entrenamiento de voces, versiones musicales y texto a voz.

Es relevante porque permite integrar GPT-SoVITS en el ecosistema de ComfyUI mediante nodos modulares, sin necesidad de levantar un servidor TTS independiente. No distribuye pesos, voces ni audio: el repositorio contiene únicamente código y flujos de trabajo JSON, y los ficheros preentrenados se descargan o copian desde un snapshot fijado de lj1995/GPT-SoVITS.

El alcance está restringido a usuarios de Windows con el runtime portable de GPT-SoVITS instalado, y las capacidades reales de síntesis dependen de dicho runtime externo y de los checkpoints que el usuario aporte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo de pesos: es un paquete de nodos de ComfyUI que envuelve el runtime GPT-SoVITS v2Pro (arquitectura de síntesis de voz del proyecto upstream, no detallada en la model card) |
| Parámetros totales | No disponible (los checkpoints los aporta el usuario o el snapshot de lj1995/GPT-SoVITS) |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplica (modelo TTS); la referencia de audio admite 3 a 10 segundos y hasta los primeros 9 segundos si no hay transcripción |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Chino y inglés (selección "Chinese + English" para mezcla); mandarín usa el frontend de pronunciación ligero del entrenamiento; otros idiomas no disponibles |
| Licencia | MIT (solo el código de integración); los ficheros preentrenados, el runtime externo, las herramientas y las voces o datasets quedan sujetos a sus propios términos |
| Formato de pesos | No aplica al paquete; la salida de audio es FLAC y los checkpoints son los propios de GPT-SoVITS (no especificados) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal propia. Se trata de una capa de integración que expone nodos de ComfyUI para invocar el runtime portable de GPT-SoVITS v2Pro en Windows, que debe encontrarse en la variable de entorno `GSV_PORTABLE` o junto a la carpeta de ComfyUI con el nombre `GPT-SoVITS-v2pro-20250604-nvidia50`. La separación entre el paquete y el runtime es estricta: el runtime, UVR y ASR son requisitos externos.

El paquete comparte el directorio `ComfyUI/models/gpt_sovits/pretrained` con la extensión Anomalous_TTS. En la primera extracción de características, entrenamiento o conversión, comprueba 14 ficheros de la familia v2: los que faltan se copian primero desde la carpeta legacy o la instalación portable, y si no, se descargan desde un snapshot fijado de lj1995/GPT-SoVITS. No hay descargas al arrancar ni durante el modo "Review only". El entrenamiento usa los nodos nativos Load Audio y Trim Audio Duration, con `start_index` a 0 y `duration` a 86400 para grabaciones completas de hasta 24 horas (la duración cero es inválida). No se documenta en la información disponible el número de tokens de entrenamiento, la composición de los datasets ni el uso de RLHF o DPO.

## Capacidades

- Síntesis de texto a voz (TTS) a partir de un guion y una voz entrenada o guardada, con salida en FLAC en `output/audio/gsv/tts/`.
- Conversión de voz (voice conversion) y clonación de voz a partir de grabaciones de un único hablante.
- Entrenamiento de voces nuevas mediante el flujo 01, con modo por defecto Full training y opción Review only para inspección de transcripciones.
- Versionado de canciones (song cover): separación de voz e instrumental, conversión de voz cantada y mezcla final en `output/audio/gsv/cover_*.flac`.
- Entrada de audio de referencia opcional mediante el socket `reference_audio` con Load Audio, de 3 a 10 segundos, con idioma y transcripción configurables en Advanced.
- Selección automática del último checkpoint GPT del personaje o del modelo base v2, con opción "Trained only".
- Soporte de audio en vídeo mediante los nodos nativos Load Video, Trim Video y Get Video Components conectados a la separación vocal.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, matemáticas ni modo de pensamiento.

## Casos de uso

- Doblaje de contenido en vídeo: se extrae el audio con Get Video Components, se separa la voz y se convierte con una voz entrenada, manteniendo sincronía temporal con el vídeo original.
- Producción de versiones musicales: el flujo 02 separa pista vocal e instrumental con Vocal Separation, convierte la voz cantada y mezcla ambas ramas por nodos de volumen independientes.
- Audiolibros y narración: con el flujo 03 se introduce un guion largo y una voz entrenada, generando capítulos en FLAC sin servidor TTS externo.
- Prototipado de personajes para videojuegos: se registra una grabación de un único hablante, se entrena la voz y se reutiliza para diálogos, con el listado de voces refrescable entre flujos.
- Preservación de voces históricas o de archivo: la clonación con 3 a 10 segundos de referencia y el entrenamiento completo permiten reconstruir una voz a partir de material grabado, siempre que se cuente con permisos.
- Accesibilidad y lectura de textos: conversión de guiones o transcripciones a audio para contenidos formativos en chino e inglés.
- Edición en ComfyUI de cadenas de audio: encadenar separación vocal, conversión y guardado con los nodos nativos de audio, sustituyendo la referencia del personaje por otro Load Audio para experimentar rápidamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Requiere el build portable de GPT-SoVITS v2Pro para Windows con NVIDIA (`GPT-SoVITS-v2pro-20250604-nvidia50`), por lo que se asume GPU NVIDIA con CUDA.
- VRAM estimada: no disponible en la información proporcionada; la model card únicamente recomienda reducir el tamaño de lote a 1 en caso de poca VRAM.
- GPU recomendadas: no disponible (no se especifican modelos concretos como A100, H100 o RTX 4090).
- Compatibilidad con GPU de consumo: no confirmada; el requisito de CUDA y NVIDIA la hace posible pero no se detalla el mínimo.
- Despliegue: ComfyUI con PyTorch y frontend con soporte de subgrafos, audio nativo y nodos primitivos; el runtime de GPT-SoVITS se ejecuta localmente y no se necesita servidor TTS ni la extensión Anomalous.
- Dependencias adicionales: `requirements.txt` del repositorio instalado sobre el Python embebido de ComfyUI, y runtime GPT-SoVITS, UVR y ASR por separado.
- Latencia y throughput: no disponibles.
- Gestión de memoria: el modo Review only evita la descarga de ficheros y el entrenamiento completo; los ficheros preentrenados deben estar en disco (copia local o descarga previa desde el snapshot fijado).

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| ComfyUI-GSV-Studio | Nodos de ComfyUI sobre GPT-SoVITS v2Pro | Chino e inglés | MIT para el código de integración | Hugging Face y GitHub de sigewinner |
| GPT-SoVITS (RVC-Boss) | Sistema TTS y conversión de voz upstream | Chino e inglés (según modelo card citada) | Términos propios del proyecto upstream | GitHub RVC-Boss/GPT-SoVITS |
| Anomalous_TTS | Extensión TTS que comparte directorio de preentrenados | No disponible | No disponible | No disponible |
| Ficheros lj1995/GPT-SoVITS | Pesos preentrenados | No disponible | Términos propios | Hugging Face lj1995/GPT-SoVITS |

## Limitaciones y advertencias

- Port no oficial: no proviene de RVC-Boss, por lo que puede divergir del proyecto upstream en compatibilidad y soporte.
- Solo Windows: depende del runtime portable de GPT-SoVITS para Windows con NVIDIA; no se documenta soporte para Linux o macOS.
- No incluye pesos, voces ni audio: sin el runtime, UVR, ASR y los ficheros preentrenados no funciona.
- Requiere ComfyUI con frontend compatible con subgrafos, audio nativo y nodos primitivos; si faltan nodos hay que revisar el log de arranque y actualizar ComfyUI.
- Riesgo legal y ético: las voces, grabaciones y datasets deben usarse solo con permiso explícito; los clonados de voz pueden tener restricciones de derechos de imagen o voz.
- Cargar únicamente checkpoints de confianza: el paquete ejecuta código y modelos de terceros desde el runtime.
- Limitaciones de idioma: solo chino e inglés; el mandarín depende del frontend ligero de pronunciación del entrenamiento.
- Referencia de audio limitada a 3-10 segundos; si es más larga sin transcripción se usan solo los primeros 9 segundos, lo que puede degradar el resultado.
- Licencias separadas: el MIT cubre solo la integración; los preentrenados, runtime y voces tienen sus propios términos y pueden restringir el uso comercial.
- Alucinación en el sentido de artefactos de audio: no se documentan métricas de calidad, naturalidad ni MOS.
- Descargas de red en la primera feature extraction, entrenamiento o conversión; en entornos offline hay que copiar manualmente los 14 ficheros listados en `pretrained.py`.
- Las etiquetas de razonamiento no aplican a este componente; no es un modelo de lenguaje general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sigewinner/ComfyUI-GSV-Studio
- Repositorio fuente: https://github.com/sigewinner/ComfyUI-GSV-Studio
- Flujos de ejemplo: https://github.com/sigewinner/ComfyUI-GSV-Studio/tree/main/example_workflows
- Proyecto original: https://github.com/RVC-Boss/GPT-SoVITS
- Ficheros preentrenados: https://huggingface.co/lj1995/GPT-SoVITS
