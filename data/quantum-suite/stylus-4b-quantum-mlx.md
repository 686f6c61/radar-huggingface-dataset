# quantum-suite/Stylus-4B-Quantum-MLX

## Resumen

Stylus-4B-Quantum-MLX es una distribucion cuantizada del modelo Stylus 4B, un reescritor de prompts (prompt rewriter) orientado a la generacion de instrucciones para sistemas de sintesis de imagen, video y audio. El modelo original lo desarrolla el usuario exalandru, mientras que esta variante la publica el colectivo quantum-suite con el objetivo de empaquetarla para las aplicaciones Quantum (Quantum Image Studio y Quantum Music Composer) sobre Apple Silicon mediante la libreria MLX. La ficha se publica bajo licencia Apache 2.0 y la relacion declarada con el modelo base es de cuantizacion.

El modelo se presenta con el tag "gemma4", lo que sugiere que la arquitectura subyacente deriva de la familia Gemma, aunque la model card no aporta detalles tecnicos sobre capas, dimensiones ni proceso de entrenamiento. El tamano nominal es de 4B parametros, y el repositorio ocupa 18,2 GB, un volumen coherente con pesos en safetensors (posiblemente en varias precisiones) mas los ficheros auxiliares del formato MLX.

Su relevancia practica es acotada: no es un modelo de proposito general, sino una pieza especializada dentro de un ecosistema de aplicaciones concretas. Resulta util para desarrolladores que construyan interfaces de generacion multimedia sobre Mac con chip Apple Silicon y necesiten transformar peticiones coloquiales del usuario en prompts tecnicos optimizados. No hay datos publicados de benchmarks, idiomas soportados ni cifras de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de la familia Gemma, segun el tag "gemma4"); detalles no disponibles |
| Parametros totales | 4B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizado para MLX (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); existe variante GGUF del modelo base en exalandru/Stylus-4B-GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla del tag "gemma4" y la referencia al modelo base exalandru/Stylus-4B. Por el nombre y el tamano se trata de un transformer denso de aproximadamente 4.000 millones de parametros, adaptado mediante fine-tuning para la tarea de reescritura de prompts. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

Esta variante concreta (Quantum-MLX) es una conversion cuantizada del modelo base para su ejecucion sobre Apple Silicon con la libreria MLX. No se documenta el esquema de cuantizacion exacto (por ejemplo, 4-bit o 8-bit con group size determinado), ni si se preservan capas en mayor precision. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reescritura de prompts: transforma instrucciones en lenguaje natural en prompts tecnicos optimizados para modelos de generacion de imagen, video y audio.
- Generacion de texto: pipeline declarado como text-generation, por lo que puede producir texto libre dentro de su dominio de especializacion.
- Integracion en aplicaciones multimedia: pensado para alimentar Quantum Image Studio y Quantum Music Composer.
- Ejecucion nativa en Apple Silicon mediante MLX.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de prompts para imagen: el modelo recibe una descripcion coloquial del usuario y la reescribe como prompt detallado con estilo, composicion, iluminacion y parametros tecnicos, listo para un modelo text-to-image.
- Generacion de prompts para video: convierte ideas narrativas breves en descripciones de escena con movimiento de camara, duracion y transiciones, adecuadas para pipelines text-to-video.
- Generacion de prompts para audio y musica: reescribe peticiones de estilo musical, instrumentacion o ambiente sonoro en instrucciones tecnicas para modelos text-to-audio.
- Asistente integrado en aplicaciones de escritorio para Mac: al estar empaquetado en MLX, puede ejecutarse localmente dentro de Quantum Image Studio o Quantum Music Composer sin depender de la nube.
- Prototipado de interfaces creativas: util para desarrolladores que quieran incorporar un reescritor de prompts en sus propias herramientas sobre Apple Silicon, partiendo de los pesos MLX.
- Normalizacion de entradas de usuario: en un front-end creativo, el modelo puede estandarizar peticiones heterogeneas de multiples usuarios en un formato de prompt consistente antes de enviarlas a un generador.
- Evaluacion de tecnicas de cuantizacion en MLX: sirve como caso practico para medir el impacto de la cuantizacion en una tarea de reescritura sobre hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 18,2 GB, pero el peso efectivo en ejecucion depende del esquema de cuantizacion, que no se detalla. Como referencia, un modelo de 4B en 4-bit ronda los 2,5-3 GB y en 8-bit en torno a 4,5-5 GB, mas overhead de contexto.
- GPU recomendadas: hardware Apple Silicon (familias M1, M2, M3 y M4), ya que la libreria MLX esta disenada para memoria unificada de Apple. No se indica soporte para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Mac con memoria unificada suficiente (orientativamente 8 GB o mas, segun cuantizacion y longitud de contexto).
- Opciones de despliegue: MLX (libreria nativa del formato); para el modelo base existen alternativas GGUF (exalandru/Stylus-4B-GGUF) utilizables con llama.cpp u Ollama, aunque esta variante concreta esta empaquetada para MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede contrastar con el propio modelo base y con otros reescritores de prompts de tamano similar, pero sin cifras publicadas la comparacion cuantitativa no es posible.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Stylus-4B-Quantum-MLX | 4B | no disponible | MLX safetensors | Apache 2.0 | Variante cuantizada para Apple Silicon |
| exalandru/Stylus-4B | 4B | no disponible | safetensors | Apache 2.0 (segun modelo base) | Modelo original sin cuantizar |
| exalandru/Stylus-4B-GGUF | 4B | no disponible | GGUF | Apache 2.0 (segun modelo base) | Variante para llama.cpp/Ollama |

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta disenado para reescritura de prompts; su uso como modelo conversacional general probablemente degrade la calidad.
- Sin datos de evaluacion: no hay benchmarks publicados, por lo que no se puede verificar su calidad frente a alternativas.
- Idiomas no declarados: se desconoce si soporta castellano u otros idiomas distintos del ingles.
- Contexto desconocido: no se especifica la ventana de contexto, lo que dificulta planificar entradas largas.
- Dependencia de hardware Apple: el formato MLX limita su despliegue a equipos con Apple Silicon; para otros entornos habria que recurrir al modelo base o a la variante GGUF.
- Cuantizacion no documentada: se desconoce la perdida de calidad introducida por la conversion a MLX.
- Riesgo de alucinacion: como todo modelo generativo, puede producir prompts con atributos inexistentes o contradictorios; conviene validar la salida antes de enviarla a un generador.
- Sesgos: no documentados; al no conocerse el dataset de entrenamiento, no se pueden evaluar sesgos de genero, culturales o de estilo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los ficheros LICENSE y NOTICE del repositorio por si incluyen atribuciones adicionales.
- Madurez: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay historial de uso en produccion.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/quantum-suite/Stylus-4B-Quantum-MLX
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
- Variante GGUF del modelo base: https://huggingface.co/exalandru/Stylus-4B-GGUF
- Coleccion Stylus 4B: https://huggingface.co/collections/exalandru/stylus-4b-6b1bf6e8963945e2c9d7be44
