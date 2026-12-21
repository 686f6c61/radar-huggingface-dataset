# Smite79/MiniMax-H3-Longvideos

## Resumen

MiniMax-H3-Longvideos es un nodo personalizado para ComfyUI, desarrollado por el usuario Smite79, que permite generar vídeos largos con audio sincronizado a partir de una historia escrita en párrafos. El nodo se apoya en el modelo fundacional MiniMaxAI/MiniMax-H3, un modelo de difusión texto-a-vídeo con capacidad de generar audio, y actúa como una capa de orquestación que divide la historia en planos, encadena el último fotograma de cada plano con el primero del siguiente y mantiene la coherencia visual y sonora a lo largo de toda la secuencia.

El repositorio de Hugging Face tiene un tamaño de 0,0 GB, lo que indica que no aloja los pesos del modelo sino únicamente el código del nodo (probablemente en un repositorio Git clonado o empaquetado). El nodo requiere que el usuario aporte por separado el modelo de difusión de H3, el codificador de texto Qwen3-VL, el VAE de vídeo y el VAE de audio. La licencia es GPL-3.0 y el único idioma declarado es inglés.

La relevancia actual del proyecto radica en que aborda uno de los problemas prácticos de la generación de vídeo con modelos de difusión: la consistencia entre planos y la sincronización de audio en secuencias largas. El autor advierte explícitamente de que el nodo ya no recibe actualizaciones, por lo que debe considerarse una herramienta en estado de mantenimiento pasivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el nodo orquesta el modelo MiniMax-H3; no se detalla la arquitectura interna de H3) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo H3 subyacente) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | no disponible (el repositorio no contiene pesos; tamaño 0,0 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni sobre el proceso de entrenamiento de MiniMax-H3 en la documentación proporcionada. El nodo MiniMax-H3-Longvideos es una capa de orquestación escrita como nodo personalizado de ComfyUI que se comunica con el modelo base MiniMaxAI/MiniMax-H3 a través de los nodos estándar de ComfyUI: Load Diffusion Model, Load CLIP (con el codificador Qwen3-VL configurado con tipo `minimax`), Load VAE para vídeo y Load VAE para audio.

La innovación técnica principal del nodo es la generación secuencial de planos: cada párrafo del texto de entrada se convierte en un plano cuya duración se controla mediante etiquetas como `[6s]`, y cada plano comienza en el último fotograma del anterior para lograr una transición continua. El nodo mantiene además una memoria de personajes (con imágenes de referencia asociadas) que se muestra al modelo en cada plano, y aplica correcciones automáticas: detección de voces por tono para evitar que hablen personajes que no deberían, limpieza de fotogramas finales donde H3 a veces muestra la imagen de referencia, y corrección de deriva de color y contraste respecto al primer plano.

## Capacidades

- Generación de vídeo texto-a-vídeo e imagen-a-vídeo con audio sincronizado.
- División automática de una historia en párrafos en planos independientes con duración configurable por etiqueta.
- Continuidad visual entre planos mediante encadenamiento del último fotograma.
- Consistencia de personajes mediante imágenes de referencia y memoria de vestuario y objetos.
- Formato de diálogo dedicado para que las líneas habladas se distingan de las descripciones de escena.
- Etiquetas de control de cámara: ángulo (`[front]`, `[side]`, `[from behind]`), distancia (`[close-up]`, `[wide]`), corte (`[new shot]`, `[cut]`) e inserción de recuadros (`[inset: texto]`).
- Renderizado de texto impreso en objetos y prendas (logos, carteles) sin que se pronuncie como diálogo.
- Verificación automática de voces por tono para detectar voces del sexo equivocado y regenerar solo los fragmentos afectados.
- Corrección de deriva de color y contraste a lo largo de la secuencia.
- Informe detallado por plano con longitudes, reintentos y correcciones aplicadas.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Producción de cortometrajes narrativos a partir de un guion: el usuario escribe la historia en párrafos y el nodo genera cada plano con su audio, manteniendo la continuidad entre escenas gracias al encadenamiento de fotogramas y a la memoria de personajes.
- Creación de vídeos educativos o explicativos con narración: las líneas de diálogo se introducen entre comillas y el nodo las envía en el formato de diálogo de H3, separándolas de las descripciones de escena para evitar que el modelo lea las acotaciones en voz alta.
- Animación de personajes recurrentes con identidad visual estable: al asociar una imagen de referencia a cada línea de la memoria de personajes, el nodo muestra esa imagen a H3 en todos los planos, lo que resulta adecuado para series o piezas con personajes fijos.
- Generación de vídeos con audio sincronizado para redes sociales: el nodo produce pistas de audio y vídeo coordinadas y las entrega en salidas separadas (`images`, `audio`, `fps`) que se combinan con Create Video y Save Video.
- Prototipado rápido de escenas con control de cámara: las etiquetas de ángulo y distancia permiten variar la puesta en escena dentro de un mismo texto sin editar manualmente cada plano.
- Automatización de flujos de trabajo en ComfyUI: al ser un nodo personalizado con entradas y salidas estándar, puede integrarse en grafos más amplios que incluyan LoRA, preprocesado de imágenes o postprocesado de vídeo.
- Documentación visual de productos o marcas: el soporte de logos en prendas y texto impreso permite generar piezas donde aparezcan logotipos o carteles sin que el modelo los confunda con diálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se dispone de datos sobre VRAM necesaria para el modelo MiniMax-H3 subyacente ni para el nodo.
- El nodo requiere cargar simultáneamente el modelo de difusión de H3, el codificador de texto Qwen3-VL y dos VAE (vídeo y audio), lo que implica un consumo de memoria considerable, aunque no se especifican cifras.
- No se indican GPU recomendadas ni si el modelo cabe en GPU de consumo.
- Opciones de despliegue: el nodo funciona exclusivamente dentro de ComfyUI, que debe ser una versión con soporte integrado de MiniMax H3. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo de difusión.
- No se proporcionan datos de latencia ni de throughput. El nodo genera los planos de forma secuencial y puede reintentar fragmentos concretos, lo que incrementa el tiempo total de generación en función de la duración del vídeo y de los reintentos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (nodos de orquestación de vídeo largo en ComfyUI ni modelos texto-a-vídeo con audio de MiniMax).

## Limitaciones y advertencias

- El nodo ya no recibe actualizaciones: el autor indica que se ha trasladado a otros proyectos, por lo que no habrá correcciones de errores ni nuevas funcionalidades.
- Riesgo de "babble" (locución incoherente) en el audio: el autor advierte de que los modelos 10Eros/Sulphur3 son especialmente propensos a este problema y que el usuario asume el riesgo al usarlos con este nodo.
- La verificación de voces por tono no distingue entre dos voces del mismo sexo y se desactiva en planos con radio, televisión, multitud o música.
- El nodo puede fallar al detectar el fotograma de referencia que H3 muestra a veces al final de un plano; aunque intenta recortarlo o regenerarlo, no hay garantía de que siempre lo consiga.
- El idioma soportado declarado es únicamente inglés, lo que limita el uso de diálogos y texto impreso en otros idiomas.
- La licencia GPL-3.0 impone obligaciones de copyleft: cualquier distribución de obras derivadas del nodo debe publicarse bajo la misma licencia, lo que puede ser restrictivo para uso comercial propietario.
- El repositorio no incluye los pesos del modelo; el usuario debe obtener por su cuenta el modelo de difusión, el codificador Qwen3-VL y los VAE, con los requisitos de licencia y hardware que ello conlleve.
- No se documentan sesgos conocidos ni tasas de alucinación del modelo subyacente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Smite79/MiniMax-H3-Longvideos
- Repositorio en GitHub: https://github.com/Smite79/MiniMax-H3-LongVideos
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Imagen de cableado del nodo: docs/wiring.png (dentro del repositorio de GitHub)
