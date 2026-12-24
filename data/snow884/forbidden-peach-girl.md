# snow884/forbidden-peach-girl

## Resumen

forbidden-peach-girl es un adaptador LoRA para el modelo de generacion de video texto-a-video Wan-AI/Wan2.2-T2V-A14B, publicado por el usuario snow884 en Hugging Face el 19 de diciembre de 2026. Su funcion es especializar el modelo base en un concepto visual concreto (una joven de pelo largo castano oscuro y estilismo definido, junto con una secuencia de transformacion en una criatura vegetal de petalos negros y rosas) y en la generacion consistente de vistas de ese mismo personaje.

El repositorio ocupa 0,6 GB, lo que concuerda con un adaptador LoRA y no con un modelo completo: los pesos del modelo base (Wan2.2-T2V-A14B, un modelo de video de la familia Wan 2.2) no se incluyen y deben descargarse por separado. El modelo se distribuye bajo licencia "other" heredada del modelo base y no declara idiomas soportados. A fecha de consulta registra 0 descargas y 0 likes, por lo que se trata de un artefacto recien publicado y sin validacion comunitaria.

Su relevancia es acotada: sirve como ejemplo de personalizacion ligera de un modelo de video de gran tamano mediante LoRA para fijar identidad de personaje y vistas multiangulo (frontales, perfiles, tres cuartos, cuerpo entero y primeros planos), un patron habitual en flujos de trabajo de preproduccion audiovisual y diseno de personajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusion texto-a-video (modelo base Wan-AI/Wan2.2-T2V-A14B) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base se distribuye aparte) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo texto-a-video; no aplica ventana de contexto de LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible en la informacion proporcionada (repo de 0,6 GB, formato de adaptador LoRA) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (Low-Rank Adaptation) sobre Wan-AI/Wan2.2-T2V-A14B, un modelo de generacion de video a partir de texto de la serie Wan 2.2. El adaptador modifica un subconjunto de pesos del modelo base para incorporar un concepto visual especifico; no se publica informacion sobre las capas adaptadas, el rango del LoRA, la tasa de aprendizaje ni el numero de pasos de entrenamiento.

No hay datos disponibles sobre el conjunto de datos de entrenamiento (numero de imagenes o clips, resolucion, duracion, composicion del dataset, uso de captions automaticas) ni sobre tecnicas de alineacion como RLHF o DPO, que no aplican en el sentido habitual a un adaptador de difusion. La model card unicamente documenta prompts de ejemplo y sus salidas asociadas: una imagen fija de retrato ("portrait.png"), un clip de transformacion ("osc-oc-transformation-story-3-the-last-petal.mp4") y una serie de imagenes de referencia etiquetadas como "stills" con vistas frontal, tres cuartos, perfiles izquierdo y derecho, tres cuartos trasera, primer plano facial, primer plano riendo, cuerpo entero de pie y cuerpo entero caminando.

El patron de los prompts de las "stills" es destacable: instrucciones repetidas para mantener al mismo sujeto de la imagen 1 visible, no sustituirlo por un paisaje o habitacion vacia, no anadir otras personas y preservar identidad, rasgos faciales, pelo, proporciones, colores y ropa. Esto indica que el adaptador se ha disenado para generacion de vistas consistentes de un personaje a partir de una imagen de referencia, probablemente en modo imagen-a-video o video-a-video del modelo base.

## Capacidades

- Generacion de video texto-a-video especializada en un unico personaje femenino con atributos fijos (pelo largo castano oscuro, piel clara, blusa crema de manga larga, falda rosa empolvado con cinturon negro fino).
- Generacion de secuencias de transformacion corporal (de humana a criatura de vides y petalos negros con brillo rosa oscuro), con control de fases: petalos disolviendose en la piel, venas iluminadas, manos convertidas en mitones negros, extremidades de vid con espinas, pelo convertido en petalos y rosa negra alrededor de la cabeza.
- Consistencia de identidad en vistas multiangulo: frontal, tres cuartos izquierda y derecha, perfiles limpios, tres cuartos trasera, primer plano facial y cuerpo entero.
- Control de encuadre y composicion mediante prompt: plano medio, plano cercano, cuerpo entero, angulo bajo, contrapicado suave, profundidad de campo reducida.
- Control de iluminacion y escenario por prompt: luz de estudio suave sobre pared gris calida, luz nublada en acera urbana, luz de ventana interior, luz de contorno dramatica en calle al atardecer, luz difusa de tarde, luz tungsteno ambar, luz solar moteada en camino arbolado, patio de piedra con luz de dia.
- Soporte de instrucciones negativas explicitas en el prompt (no sustituir al sujeto, no anadir personas).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matematicas, codigo ni audio.

## Casos de uso

- Diseno de personajes para preproduccion audiovisual: generar una hoja de personaje con vistas frontal, perfiles, tres cuartos y cuerpo entero a partir de una imagen de referencia, usando los prompts de "stills" documentados en la model card para mantener la identidad entre tomas.
- Creacion de secuencias de transformacion para fantasia o terror: el adaptador incluye un ejemplo completo de transformacion de humana a criatura vegetal, util para cortometrajes, videoclips o animaticos donde se necesita una transicion corporal gradual y coherente.
- Prototipado rapido de storyboards: generar fotogramas clave con encuadres e iluminacion concretos (plano medio, primer plano, contrapicado, luz tungsteno) antes de rodar o renderizar en 3D, reduciendo el coste de iteracion de vestuario y localizacion.
- Generacion de material promocional para marcas de moda o cosmetica: vistas de cuerpo entero y primeros planos con estilismo fijo, utiles para maquetas de campana antes de la sesion fotografica real.
- Pruebas de coherencia de identidad en pipelines de video generativo: el adaptador sirve como caso de prueba para evaluar cuanto mantiene un modelo texto-a-video la cara, el pelo y la ropa entre planos con angulos distintos.
- Experimentacion en investigacion sobre LoRA para difusion de video: al ser un adaptador pequeno (repo de 0,6 GB) sobre un modelo base publico, es un punto de partida barato para estudiar personalizacion de conceptos y sobreajuste a un unico sujeto.
- Generacion de ilustraciones de personaje para narrativa interactiva o juegos: las vistas y expresiones (sonrisa genuina, expresion calmada, mirada a camara) permiten construir retratos y sprites coherentes con un mismo diseno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende integramente del modelo base Wan2.2-T2V-A14B, cuyos requisitos no se detallan en el repositorio; el adaptador anade una sobrecarga pequena frente a los pesos completos.
- GPU recomendadas: no disponibles. Por el nombre del modelo base (A14B), se trata de un modelo de gran tamano orientado a GPU de centro de datos, pero no hay datos de VRAM ni de GPU concretas en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible. No se puede confirmar sin los requisitos del modelo base.
- Opciones de despliegue: no disponibles en la informacion proporcionada. Al ser un adaptador LoRA, debe cargarse junto con Wan-AI/Wan2.2-T2V-A14B en el framework compatible con el modelo base; el repositorio no documenta comandos ni herramientas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| snow884/forbidden-peach-girl | LoRA sobre Wan2.2-T2V-A14B | no disponible (adaptador de 0,6 GB) | no aplica | sin benchmarks publicados | other | Hugging Face, 0 descargas |
| Wan-AI/Wan2.2-T2V-A14B | Modelo base texto-a-video | no disponible en la informacion proporcionada | no aplica | no disponible | no disponible | Hugging Face (referenciado como base_model) |
| Otros LoRA de personaje para video | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria; la unica referencia solida es el propio modelo base Wan-AI/Wan2.2-T2V-A14B, del que este repositorio es un adaptador.

## Limitaciones y advertencias

- Sesgo de sujeto unico: el adaptador esta entrenado para un personaje muy concreto; es previsible que degrade o ignore otros sujetos, estilos o composiciones, y que fuerce la apariencia del personaje incluso cuando el prompt pida otra cosa.
- Riesgo de alucinacion visual: en generacion de video, los fallos se manifiestan como anatomia incorrecta, parpadeo de identidad entre fotogramas, manos deformes o cambios de vestuario no solicitados; los prompts de la model card insisten en mantener al sujeto visible, lo que sugiere que el modelo base tiende a sustituirlo por escenarios vacios.
- Contenido sensible: los ejemplos incluyen transformaciones corporales y un personaje joven; conviene revisar las politicas de uso del modelo base y de la plataforma antes de publicar resultados, especialmente en contextos comerciales.
- Licencia "other": no se detallan los terminos. Al derivar de Wan-AI/Wan2.2-T2V-A14B, las condiciones de uso comercial vendran determinadas por la licencia del modelo base, que no se reproduce en este repositorio; es obligatorio consultarla antes de cualquier despliegue en produccion.
- Idiomas no declarados: no hay informacion sobre el idioma de los prompts soportados; los ejemplos estan en ingles.
- Sin validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta, sin issues ni discusion documentada; no hay evidencia independiente de calidad ni de estabilidad.
- Repositorio de 0,6 GB sin formatos de pesos documentados: no se indica si el adaptador es compatible con las herramientas habituales de difusion (Diffusers, ComfyUI) ni que version del modelo base requiere exactamente.
- Sin datos de hardware ni de rendimiento: no se puede planificar un despliegue en produccion sin medir previamente VRAM, latencia y coste por clip.

## Enlaces

- Hugging Face: https://huggingface.co/snow884/forbidden-peach-girl
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
