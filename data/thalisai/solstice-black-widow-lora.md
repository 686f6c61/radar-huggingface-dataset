# ThalisAI/solstice-black-widow-lora

## Resumen
Solstice Black Widow LoRA es un adaptador de bajo rango (LoRA) para generación de imagen texto-a-imagen, publicado por ThalisAI y diseñado para funcionar sobre el modelo base ThalisAI/solstice-62m-pixel-art. Su función concreta es incorporar al modelo base la generación de sprites pixel-art de 32×32 del personaje Black Widow, con pelo corto rojizo rizado, variantes de cuerpo completo, medio cuerpo y busto, y varias combinaciones de vestuario descritas en lenguaje natural.

El adaptador se entrenó con sprites sintéticos de Krea 2 y se publica con rango 4 (reducido desde un entrenamiento a rango 16) en formato safetensors, en precisión fp32 o bf16. Es relevante porque ejemplifica un caso de personalización de un modelo generativo pequeño y especializado (62 millones de parámetros en el modelo base) para un personaje concreto, con métricas de deriva explícitas y soporte tanto para el modo regular como para el modo turbo del modelo base.

La ficha técnica debe leerse con cautela: el repositorio de Hugging Face figura con 0.0 GB y sin descargas ni likes en el momento de la consulta, por lo que los datos de entrenamiento y métricas provienen exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo de difusion texto-a-imagen (modelo base ThalisAI/solstice-62m-pixel-art); LoRA aplicado a capas de atencion y MLP (bloques `all`) |
| Parametros totales | No disponible de forma explicita; el LoRA publica rango 4 (entrenado a rango 16, alpha 16). El modelo base dispone de 62M parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | No disponible; se publican pesos en fp32 (`black-widow.safetensors`) y bf16 (`black-widow.bf16.safetensors`) |
| Idiomas soportados | No disponible (prompts en ingles en la documentacion; sin lista de idiomas declarada) |
| Licencia | Apache 2.0 para los pesos del adaptador |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento
Se trata de un adaptador LoRA sobre un modelo base de 62 millones de parametros orientado a pixel-art texto-a-imagen. El LoRA se entrena a rango 16 y alpha 16 sobre capas de atencion y MLP en todos los bloques (`all`), y posteriormente se reduce a rango 4 mediante el comando `reduce` del entrenador de la release; el autor indica que la hoja de imagenes con semilla fija del archivo a rango 4 coincide visualmente con la de rango 16. El entrenamiento usa AdamW con tasa de aprendizaje 2e-4, 100 pasos de warmup y despues tasa constante, batch 16 y aumentacion por espejo. Se emplea un 50% de preservacion prioritaria (imagenes del propio modelo base sobre los captions de entrenamiento sin el nombre del personaje) para limitar la deriva.

Los datos de entrenamiento son sprites sinteticos renderizados con Krea 2, el LoRA de pixel-art de ThalisAI y adaptadores comunitarios de personajes para Krea 2; aproximadamente una de cada diez imagenes se reserva para validacion. La instantanea publicada corresponde al paso 2.500 de una ejecucion de 5.000 pasos, elegida a ojo sobre hojas con semilla fija. La perdida de validacion pasa de 0,1468 (modelo base) a 0,1104 con la instantanea publicada. Sobre 256 sprites ordinarios reservados generados por el modelo base 1.0 y sin la palabra clave, la perdida cambia un +1,9% frente al base (el autor considera aceptable por debajo del 3%); esta metrica mide deriva, no semejanza de identidad.

## Capacidades
- Generacion de sprites pixel-art de 32×32 de Black Widow en vistas de cuerpo completo, medio cuerpo, busto y retrato.
- Control de encuadre mediante palabras clave: `portrait`, `bust`, `waist-up`, `full body`.
- Control de proporciones mediante `game proportions` (cabeza mas grande y cuerpo mas corto) o `film proportions` (figura mas alta); sin ninguna de ellas se obtienen bustos o retratos.
- Variedad de vestuario controlable por prompt: traje negro con cinturon dorado, traje blanco con cinturon rojo, vestido negro con abertura lateral, chaqueta rojo-marron con vaqueros y botas negras, mono blanco con botas blancas y baneador negro; el autor indica que combinaciones no vistas, como un impermeable amarillo, tambien funcionan.
- Vistas frontales y traseras; en las traseras se muestran los rizos rojos sobre una espalda real.
- Compatibilidad con los modos Regular (normal) y Turbo del modelo base, recomendando fuerza 1.0 y colocar `Black Widow` al inicio del prompt.
- Uso mediante nodo LoRA en ComfyUI (Pixel Art Nodes) o mediante el script `generate.py` del repositorio del modelo base con el parametro `--lora`.
- No se documentan capacidades de texto, vision, audio, tool calling ni razonamiento agente; es un modelo exclusivamente de generacion de imagen.

## Casos de uso
- Prototipado rapido de personajes para juegos 2D: generar hojas de sprites de 32×32 con vistas frontal y trasera y proporciones de juego (`game proportions`) para validar direccion de arte antes de encargar pixel-art manual.
- Consistencia de personaje entre vestuarios: mantener el mismo personaje (rizos rojos, rasgos) mientras se cambian conjuntos mediante prompts (`black suit with gold belt`, `white jumpsuit`, `black swimsuit`), util para hojas de referencia de vestuario.
- Retratos y bustos para dialogos o avatares: usar `portrait` o `bust` sin modificadores de proporcion para obtener caras y hombros coherentes con el sprite de cuerpo completo.
- Generacion de variantes estilizadas para fichas de personaje o material promocional de proyectos indie: comparar proporciones de juego frente a proporciones de cine sobre el mismo prompt y semilla.
- Integracion en flujos ComfyUI: conectar el nodo LoRA de Pixel Art Nodes sobre el modelo base Solstice 62M para generar lotes con semilla fija y reproducibilidad mediante seed 0/1 como en las hojas de muestra del autor.
- Experimentacion e investigacion sobre LoRA de bajo rango en modelos de difusion pequenos: el repositorio documenta configuracion, reduccion de rango 16 a 4 y metricas de deriva (+1,9%), lo que sirve de referencia metodologica para entrenar adaptadores de personaje sin degradar el modelo base.
- Pruebas de generalizacion a vestuarios no vistos: evaluar si el adaptador conserva la identidad del personaje al pedir prendas no presentes en el entrenamiento, como un impermeable amarillo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas reportadas por el autor son de entrenamiento y deriva:

| Metrica | Valor |
|---|---|
| Instantanea publicada | 2.500 pasos de una ejecucion de 5.000 |
| Rango del LoRA | 4 (entrenado a rango 16, alpha 16, y reducido) |
| Tasa de aprendizaje y batch | 2e-4, batch 16 |
| Imagenes prior | 0,5 de cada batch (dibujos del modelo base de los captions sin el nombre) |
| Perdida de validacion | 0,1468 con el modelo base; 0,1104 con la instantanea publicada, sobre sprites reservados de este conjunto |
| Deriva sin la palabra clave | +1,9% (considerado bueno): perdida sobre 256 sprites ordinarios reservados generados por el modelo base 1.0, sin la palabra clave, frente a la perdida del modelo base sobre los mismos sprites y ruido (semilla 1234) |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Al tratarse de un LoRA de rango 4 sobre un modelo base de 62M parametros en pixel-art, la huella es pequena; con pesos del adaptador en bf16 el archivo ocupa aproximadamente la mitad que en fp32, segun indica la model card.
- GPU recomendadas: no disponibles. El autor no especifica GPU de referencia ni requisitos minimos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo base (62M) y el rango 4 del adaptador, aunque no se publican requisitos oficiales.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes en ComfyUI; ejecucion mediante `generate.py` del repositorio del modelo base con `--lora path/to/black-widow.safetensors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables en los datos proporcionados; los unicos elementos de referencia son el propio modelo base y otros adaptadores del ecosistema Solstice mencionados en los atlas de LoRA y embeddings.

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThalisAI/solstice-black-widow-lora | LoRA de personaje (rango 4) sobre Solstice 62M | Adaptador de rango 4; base de 62M | No aplica (texto-a-imagen) | Perdida de validacion 0,1104; deriva +1,9% | Apache 2.0 (pesos del adaptador) | Hugging Face, repo de 0.0 GB, 0 descargas, 0 likes en la consulta |
| ThalisAI/solstice-62m-pixel-art | Modelo base texto-a-imagen | 62M | No aplica | Perdida de validacion 0,1468 en el conjunto del adaptador | No disponible en la informacion | Hugging Face |
| Krea-2-Pixel-Art-LoRAs (ThalisAI) | LoRA de pixel-art para Krea 2 | No disponible | No aplica | No disponible | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias
- Derechos de personaje: Black Widow es un personaje de Marvel Comics. El repositorio no esta afiliado ni respaldado por Marvel o Disney, y la licencia Apache 2.0 sobre los pesos del adaptador no concede derechos sobre el personaje, su nombre ni su parecido. Debe revisarse la normativa aplicable, especialmente para uso comercial.
- Licencias de terceros: las condiciones de Krea 2 y del LoRA de pixel-art aplican a las herramientas usadas para generar los datos de entrenamiento; el autor indica que no se fusionan ni incluyen pesos de otros adaptadores en este LoRA.
- Datos sinteticos: todo el entrenamiento usa imagenes sinteticas renderizadas con Krea 2 y adaptadores comunitarios; no se incluyen fotogramas de juego, stills de cine ni otras imagenes fuente en el repositorio.
- Deriva y sobreajuste: la metrica de deriva (+1,9% sin la palabra clave) mide cambio de perdida, no semejanza de identidad; el autor selecciono la instantanea a ojo sobre hojas con semilla fija, no mediante una metrica objetiva de parecido.
- Reproducibilidad del entrenamiento: la instantanea publicada es el paso 2.500 de 5.000 y se reduce de rango 16 a 4; la coincidencia visual reportada entre ambas no sustituye una evaluacion cuantitativa.
- Alcance limitado: el adaptador esta orientado a sprites de 32×32 de un unico personaje; no se documentan capacidades fuera de pixel-art ni idiomas distintos del ingles en los prompts.
- Estado del repositorio: 0 descargas, 0 likes y tamano de repo de 0.0 GB en la consulta, lo que sugiere un peso de archivo muy pequeno; conviene verificar la integridad de los archivos antes de usarlo en produccion.
- Ausencia de benchmarks publicos y de requisitos de hardware oficiales: cualquier estimacion de VRAM o latencia debe validarse en el entorno propio.

## Enlaces
- Hugging Face: https://huggingface.co/ThalisAI/solstice-black-widow-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA de pixel-art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Atlas de LoRA de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=black-widow
- Atlas de embeddings de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de pixel-art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
