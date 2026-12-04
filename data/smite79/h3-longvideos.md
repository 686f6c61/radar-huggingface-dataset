# Smite79/H3-Longvideos

## Resumen

H3-LongVideos es un nodo personalizado para ComfyUI, desarrollado por el usuario Smite79, que extiende las capacidades del modelo generativo MiniMax-H3 para producir vídeos de larga duración con audio sincronizado a partir de un único prompt textual. El modelo base MiniMax-H3, desarrollado por MiniMaxAI, es un modelo de generación de vídeo texto-a-vídeo con soporte de audio nativo, pero está limitado a unos 15 segundos de renderizado por pasada. Este nodo resuelve esa limitación descomponiendo una escena escrita en varios "beats" o compases narrativos y renderizándolos plano a plano para luego unirlos en una única pieza audiovisual coherente.

La propuesta técnica se apoya en un pipeline de cinco fases (planificación, escritura, renderizado, sonido y unión) que mantiene la consistencia de personajes, vestuario, poses y objetos entre planos mediante memoria de personajes y referencias visuales. Cada línea hablada se sincroniza labialmente con su hablante, y los tramos sin diálogo obtienen su audio de una pasada independiente solo-audio. El repositorio tiene un tamaño de 0.0 GB, lo que indica que no aloja pesos propios, sino el código del nodo que orquesta el modelo base.

El proyecto es relevante para creadores y desarrolladores que trabajan con generación de vídeo en local mediante ComfyUI y necesitan superar el límite de duración corta de los modelos actuales sin recurrir a soluciones de montaje manual. La licencia es GPL-3.0 y el repositorio está etiquetado como no apto para todas las audiencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nodo de orquestación sobre el modelo base MiniMax-H3 (texto-a-vídeo con audio); arquitectura interna del modelo base no disponible |
| Parametros totales | no disponible (el repositorio no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se menciona un checkpoint INT8 convrot (HyperFlow H3 Flash) |
| Idiomas soportados | inglés (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | no aplica (nodo de código); el modelo base se carga mediante UNETLoader, CLIPLoader y VAELoader de ComfyUI |

## Arquitectura y entrenamiento

H3-LongVideos no es un modelo entrenado, sino un nodo de ComfyUI que implementa un pipeline de orquestación sobre MiniMax-H3. El flujo divide el prompt en beats (un párrafo por beat), calcula la duración de cada plano según el tiempo real de la acción (mínimo 5.2 segundos) y encadena los planos arrancando cada uno en el último fotograma del anterior para preservar continuidad visual. Las imágenes de referencia de los personajes se inyectan en cada plano en el que aparecen, y la memoria de personajes (`character_memory`) mantiene atributos como vestuario, poses, objetos sostenidos y marcas cutáneas a lo largo de la secuencia.

El nodo incorpora mecanismos de control explícito mediante líneas de etiqueta (`hold`, `pose`, `release`, `remove`, `wear`, `lift`, `tear`, `mark`, `unmark`, `exit`) que indican al sistema qué ocurre en cada beat, evitando ambigüedades en la interpretación del texto. La fase de unión iguala color, contraste y nitidez entre planos y arrastra el fondo estático para evitar deriva visual. El sistema soporta aceleradores como PDD Acc (`MiniMaxH3PDDAccApply`), LoRAs de velocidad, Hyperflow y FastH3, así como el checkpoint HyperFlow H3 Flash con rejilla de 4, 6 u 8 pasos. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO.

## Capacidades

- Generación de vídeo texto-a-vídeo de larga duración mediante composición de planos cortos encadenados.
- Audio sincronizado con labios para cada línea hablada, con asignación automática al hablante correspondiente.
- Generación de audio ambiente o incidental para tramos sin diálogo mediante una pasada solo-audio independiente.
- Consistencia de personajes entre planos: rostro, ropa, peinado, pose y objetos se mantienen estables.
- Soporte de hasta cuatro imágenes de referencia de personajes (`ref_image_1` a `ref_image_4`).
- Control narrativo por beats: cada párrafo del prompt se convierte en un plano con duración proporcional a la acción descrita.
- Etiquetas de control explícito para vestuario, poses, objetos, marcas y salidas de personaje.
- Soporte de primer fotograma opcional (`first_frame`) para arrancar la secuencia desde una imagen dada.
- Integración con aceleradores de inferencia: PDD Acc, LoRAs de velocidad, Hyperflow y FastH3.
- Soporte de programación de sigmas personalizada para control fino del muestreo.
- Capacidad de reiniciar plano con `cut` para cambiar de escena sin continuidad de fotograma.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo de vídeo).

## Casos de uso

- Producción de cortometrajes narrativos: el nodo permite escribir una escena completa en beats y obtener un vídeo de varios minutos con diálogos sincronizados, adecuado para prototipado rápido de guiones y storyboards animados.
- Creación de contenido para redes sociales con personajes recurrentes: la memoria de personajes y las imágenes de referencia garantizan que un mismo personaje mantenga su apariencia en planos sucesivos, útil para series cortas o sketches.
- Previsualización de escenas para cine o animación: directores y guionistas pueden convertir un guion literario en una previsualización audiovisual con diálogos y continuidad antes de pasar a producción.
- Generación de vídeos educativos o explicativos con narración: la sincronización labial y el audio ambiente permiten crear piezas divulgativas con un presentador consistente a lo largo de varios planos.
- Prototipado de anuncios publicitarios: la posibilidad de definir planos con duración controlada (`seconds: 12`) y cambios de vestuario o poses permite iterar sobre conceptos creativos con coherencia visual.
- Investigación en generación de vídeo largo: el pipeline de planificación, encadenado de fotogramas y unión con corrección de color sirve como banco de pruebas para estudiar la deriva visual y la consistencia temporal en modelos de vídeo.
- Creación de contenido narrativo para adultos: el repositorio está etiquetado como no apto para todas las audiencias y las etiquetas de control incluyen operaciones de vestuario y marcas, orientadas a escenas explícitas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio no contiene pesos (tamano de 0.0 GB); los requisitos de VRAM dependen del modelo base MiniMax-H3 y del checkpoint utilizado, no disponibles en la informacion proporcionada.
- Se requiere ComfyUI con soporte nativo de MiniMax-H3, además de los cargadores UNETLoader, CLIPLoader y VAELoader configurados para el modelo base.
- Se necesita el VAE de vídeo completo de H3 (un VAE solo-decodificador no puede arrancar un plano en el último fotograma) y el VAE de audio de H3 como archivo separado.
- Se menciona un checkpoint INT8 convrot (HyperFlow H3 Flash) que se carga con el Load Diffusion Model nativo de ComfyUI, lo que sugiere un formato cuantizado a 8 bits para reducir requisitos de memoria.
- No se dispone de datos de latencia ni throughput estimados.
- Opciones de despliegue: ComfyUI como entorno principal; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vídeo).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de generación de vídeo largo con audio sincronizado.

## Limitaciones y advertencias

- El nodo se declara explícitamente como "constant work in progress": pueden aparecer errores y funciones que no operen correctamente; se recomienda actualizar a la versión más reciente y recrear los nodos tras cambios.
- El modelo base MiniMax-H3 renderiza como máximo unos 15 segundos por pasada; la calidad de la unión entre planos depende del pipeline de corrección de color y del arrastre de fondo, que puede fallar en escenas con movimiento de cámara complejo.
- El nodo solo interpreta lenguaje común y explícito; ante formulaciones ambiguas solicita una línea de etiqueta, lo que puede interrumpir flujos automatizados.
- El idioma soportado es únicamente inglés, lo que limita su uso en producciones en castellano sin traducción previa del prompt.
- El repositorio está etiquetado como no apto para todas las audiencias y contiene funcionalidades orientadas a contenido explícito; su uso en producción debe evaluarse según el contexto legal y ético.
- La licencia GPL-3.0 impone obligaciones de copyleft: cualquier distribución de obras derivadas debe publicarse bajo la misma licencia, lo que puede ser incompatible con productos comerciales cerrados.
- Riesgo de alucinación visual y de deriva de identidad en secuencias largas, especialmente si no se proporcionan imágenes de referencia para todos los personajes.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en diversidad demográfica.
- El autor menciona que RealRebelAI ha sido incluido en lista negra del proyecto, lo que indica conflictos en la comunidad que pueden afectar al soporte y a la continuidad del desarrollo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Smite79/H3-Longvideos
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Merge híbrido fl2va/ref2va recomendado: https://huggingface.co/smhfacct/Minimax-H3-fl2va-ref2va-hybrid-models
