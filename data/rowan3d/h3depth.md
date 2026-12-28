# Rowan3D/H3Depth

## Resumen

H3Depth es un adaptador LoRA acompanado de una pequena cabeza de profundidad que convierte el modelo de video MiniMax H3 en un estimador de profundidad por video. Lo desarrolla Rowan3D y se publica en Hugging Face bajo la licencia comunitaria de MiniMax H3. Resuelve un problema concreto: obtener mapas de profundidad temporamente consistentes para videos de cualquier duracion sin reentrenar el modelo base completo.

La propuesta tecnica se apoya en que el modelo necesita un unico paso de muestreo y cabe en una tarjeta grafica de 16 GB, lo que lo situa en el terreno de la inferencia local en consumidor. Ademas, el autor incluye una aplicacion para ComfyUI que no solo genera profundidad, sino tambien video estereoscopico (cruzado o paralelo) con ajuste automatico de fuerza y convergencia por plano.

Es relevante ahora porque el flujo 2D a 3D para video suele requerir modelos dedicados de profundidad monocular con parches de consistencia temporal, y este enfoque reutiliza la capacidad de generacion de video de un modelo difusion de gran tamano. La publicacion es muy reciente (diciembre de 2026) y no tiene descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA mas cabeza de profundidad sobre MiniMax H3 (modelo de video de difusion) |
| Parametros totales | No disponible (el adaptador no declara parametros propios; el modelo base tiene 21 GB en pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (procesa video de cualquier duracion mediante continuidad entre segmentos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta `en`; el modelo procesa video, no texto) |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | No disponible explicitamente; paquete ComfyUI `H3Depth_D10_ComfyUI.zip` (1,4 GB), repo de 8,0 GB |

## Arquitectura y entrenamiento

H3Depth no es un modelo independiente: es un adaptador LoRA anadido a MiniMax H3 junto con una cabeza de profundidad que reinterpreta las representaciones internas del modelo de video como mapas de profundidad. El pipeline declarado es `depth-estimation` y la relacion con el modelo base es de tipo `adapter`. La inferencia requiere un unico paso de muestreo, lo que reduce drasticamente el coste computacional frente a enfoques de difusion multivuelta. Los segmentos de video se encadenan: cada parte continua desde la anterior, de modo que la profundidad mantiene consistencia temporal en videos arbitrariamente largos.

El entrenamiento se realizo exclusivamente sobre video sintetico, donde la profundidad es exacta por construccion; el autor publica la lista completa de fuentes en `TRAINING_DATA.md`. No se reporta en la informacion disponible el numero de tokens, horas de video ni el uso de RLHF o DPO. La salida es de 16 bits, sin perdida, con una unica escala para todo el video, lo que evita parpadeo por reescalado entre fotogramas. En la aplicacion ComfyUI, el modo 3D automatico se apoya en el proyecto del autor `iw3-auto3d` y en dos modelos auxiliares de 610 MB que miden la escena por plano.

## Capacidades

- Estimacion de profundidad por video con salida de 16 bits y escala global unica.
- Consistencia temporal en videos de cualquier longitud mediante encadenamiento de segmentos.
- Detalle fino en personas (pelo), agua, chispas, humo, hojas, particulas y anime, segun los ejemplos de la model card.
- Generacion automatica de video 3D estereoscopico en modo cruzado o paralelo.
- Ajuste automatico de fuerza estereoscopica segun el tipo de plano (general, medio, primer plano).
- Convergencia automatica que situa el sujeto principal en el plano de la pantalla.
- Deteccion de cortes de edicion: el video completo se analiza antes de generar 3D, y los parametros cambian en el corte.
- Integracion con ComfyUI mediante una aplicacion (App Mode) que acepta videos o carpetas completas.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: el modelo opera sobre video.

## Casos de uso

- Conversion de video 2D a 3D estereoscopico: el usuario carga un clip o una carpeta en la aplicacion ComfyUI, activa la pestana 3D y obtiene una version cruzada o paralela con convergencia situada automaticamente en el sujeto principal, util para visualizacion en gafas o visores.
- Rotoscopia y aislamiento de sujeto: el mapa de profundidad de 16 bits permite separar primer plano y fondo con precision subpixel en pelo, agua o particulas, y usarlo como mascara en composicion.
- Reiluminacion y efectos de postproduccion: la profundidad por fotograma con escala coherente en todo el video sirve para aplicar niebla, desenfoque de campo o luz volumetrica dependiente de la distancia.
- Reconstruccion y previsualizacion 3D: las secuencias de profundidad se pueden usar como entrada de herramientas de nubes de puntos o de relieve 2.5D para generar paralaes y planos movidos en montaje.
- Efecto de paralaje para archivo audiovisual: material historico o de animacion sin metadatos de camara se convierte en clips con sensacion de profundidad para piezas promocionales o documentales.
- Investigacion en vision por computador: el modelo es un caso de estudio de adaptacion de un modelo de video generativo a una tarea discriminativa de un solo paso, entrenado solo con datos sinteticos; evaluable en pipelines de investigacion sobre consistencia temporal.
- Produccion de contenido para realidad virtual: la salida estereoscopica automatica por plano reduce el trabajo manual de ajuste que normalmente exige el montaje S3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe resultados cualitativos mediante videoclips de ejemplo (agua, pelo, hojas, manos, particulas, humo, accion, anime), pero no incluye tablas numericas ni comparaciones cuantitativas con otros modelos de profundidad.

## Requisitos de hardware

- VRAM estimada: el autor indica que funciona en una tarjeta grafica de 16 GB. El modelo base MiniMax H3 ocupa 21 GB en pesos y el VAE de video 5,2 GB, pero el flujo ComfyUI puede ejecutarse con gestion de memoria; no se detalla la cuantizacion empleada.
- El adaptador y la cabeza de profundidad se distribuyen en un paquete de 1,4 GB (`H3Depth_D10_ComfyUI.zip`).
- Dos modelos auxiliares opcionales para el modo 3D automatico suman 610 MB.
- GPU compatibles: no disponible; por el requisito de 16 GB, son candidatas tarjetas de gama alta de consumidor como RTX 4080, RTX 4090, RTX 5080 o superiores, ademas de GPUs de datacenter como A100, H100 o L40S. No hay confirmacion explicita en la informacion disponible.
- Opciones de despliegue: ComfyUI (con soporte de MiniMax H3 y App Mode) es la via documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el pipeline no es de texto generativo, por lo que esas herramientas no aplican.
- Requiere ffmpeg.
- Latencia y throughput: no disponibles. Se sabe que la inferencia usa un unico paso de muestreo, lo que sugiere un coste bajo frente a modelos de difusion multivuelta, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / longitud | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| H3Depth | LoRA + cabeza de profundidad sobre modelo de video | No disponible | Cualquier duracion de video (por encadenamiento) | Sin benchmarks publicados | minimax-h3-community-license-agreement | Hugging Face, ComfyUI |
| MiniMax-H3 (base) | Modelo de video | No disponible (21 GB de pesos) | No disponible | No disponible | MiniMax H3 | Hugging Face, Comfy-Org |
| Modelos de profundidad monocular (p. ej. Depth Anything, MiDaS) | Red dedicada de profundidad | De decenas de millones a miles de millones, segun variante | Por fotograma | No disponible en esta busqueda | Variadas (MIT, Apache, etc.) | Amplia |

No se dispone de datos de benchmarks ni de parametros de alternativas en la informacion proporcionada, por lo que la comparativa se limita a la categoria, el enfoque y la licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente con video sintetico: el comportamiento en material real con ruido de sensor, compresion agresiva o condiciones de luz extremas no esta documentado.
- No hay benchmarks publicados, por lo que no se puede verificar el rendimiento frente a modelos dedicados de profundidad.
- Riesgo de alucinacion de profundidad en objetos o texturas no representados en el dataset sintetico; la consistencia temporal del encadenamiento no garantiza exactitud geometrica.
- Licencia `minimax-h3-community-license-agreement`: es una licencia comunitaria con condiciones propias; debe revisarse el archivo `LICENSE` antes de cualquier uso comercial. No es una licencia permisiva tipo MIT o Apache.
- Depende de MiniMax H3 (21 GB) y de su VAE de video (5,2 GB), asi que el requisito real de hardware y almacenamiento supera ampliamente el tamano del adaptador.
- Requiere una version reciente de ComfyUI con soporte de MiniMax H3 y App Mode, lo que puede romper flujos existentes.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 28 de diciembre de 2026: es una publicacion muy reciente y sin validacion independiente de la comunidad.
- Los idiomas declarados se limitan a ingles, aunque al operar sobre video la etiqueta parece referirse a la documentacion y a los prompts de la aplicacion.
- La salida de profundidad es relativa a una escala global por video, no una profundidad metrica absoluta: no apta para medicion sin calibracion adicional.
- La model card no detalla la cuantizacion soportada ni los formatos de pesos, lo que dificulta planificar despliegues fuera de ComfyUI.

## Enlaces

- Hugging Face: https://huggingface.co/Rowan3D/H3Depth
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio Comfy-Org de MiniMax H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Documentacion de datos de entrenamiento: https://huggingface.co/Rowan3D/H3Depth/blob/main/TRAINING_DATA.md
- Paquete ComfyUI: https://huggingface.co/Rowan3D/H3Depth/resolve/main/H3Depth_D10_ComfyUI.zip
- Proyecto iw3-auto3d: https://github.com/Rowan3D/iw3-auto3d
- Apoyo al autor (Ko-fi): https://ko-fi.com/rowan3d
