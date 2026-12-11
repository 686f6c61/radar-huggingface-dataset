# Overdog/LIFT

## Resumen

LIFT (Layout-In-Future) es un framework de generacion de video imagen-a-video desarrollado por un equipo academico encabezado por Shengxiang Ji y Zezhou Cheng, y publicado en el repositorio de Hugging Face bajo la organizacion Overdog. El modelo resuelve un problema concreto: la generacion de trayectorias de camara con cambios de punto de vista grandes, donde el modelo debe anticipar que elementos apareceran en la vista final y donde deben situarse. Para ello combina control de camara con control de layout en el ultimo fotograma, de modo que el usuario especifica cajas delimitadoras y prompts de texto locales para la vista futura.

Tecnicamente, LIFT se construye sobre el checkpoint Wan2.1-Fun-V1.1-1.3B-Control-Camera de Alibaba PAI, un transformer de difusion de 1.300 millones de parametros especializado en control de camara. El repositorio incluye dos variantes: un estudiante de layout de ultimo fotograma entrenado mediante autodestilacion on-policy de doble modo, y un profesor de layout denso afinado con layout por fotograma. La innovacion principal es el uso de autodestilacion on-policy (OPSD) para transferir el conocimiento del profesor denso al estudiante, que solo necesita layout en el ultimo fotograma en inferencia.

El modelo es relevante ahora porque aborda una de las limitaciones mas persistentes en generacion de video condicionada por camara: la incoherencia geometrica cuando la camara realiza giros amplios que revelan contenido no visible en el primer fotograma. LIFT permite un control composicional explicito sobre esa vista futura, lo que lo hace util para previsualizacion cinematografica, sintesis de datos y edicion de video. El repo ocupa 6,5 GB y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video (basado en Wan2.1-Fun-V1.1-1.3B-Control-Camera) |
| Parametros totales | 1.300 millones (1.3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

LIFT parte del modelo Wan2.1-Fun-V1.1-1.3B-Control-Camera, un transformer de difusion para generacion de video con control de trayectoria de camara. Sobre esa base, el equipo entrena dos componentes. El primero es un profesor de layout denso, afinado con layout por fotograma (dense per-frame layout), que dispone de informacion geometrica en cada instante del video. El segundo es un estudiante de layout de ultimo fotograma, entrenado mediante autodestilacion on-policy de doble modo (dual-mode on-policy self-distillation, OPSD) a partir del profesor.

La innovacion tecnica central es el esquema OPSD: el estudiante aprende a predecir la evolucion del layout a lo largo de la trayectoria de camara sin recibir layout denso en inferencia, solo el layout del ultimo fotograma. El modo dual de destilacion on-policy permite al estudiante generar sus propias trayectorias durante el entrenamiento y corregirlas con la senal del profesor, lo que reduce el desajuste entre distribuciones de entrenamiento e inferencia. No se detallan en la informacion disponible el numero de tokens de video, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video condicionada por imagen inicial (image-to-video) con trayectoria de camara prescrita.
- Control de layout en el ultimo fotograma mediante cajas delimitadoras y prompts de texto locales.
- Navegacion desde la vista del primer fotograma a lo largo de una ruta de camara definida por el usuario.
- Generacion de tomas con cambios de punto de vista grandes, anticipando contenido no visible en la imagen de entrada.
- Composicion multiobjeto en la vista futura mediante layout explicito.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking (no es un modelo de lenguaje).
- Capacidades multilingues: no disponibles (la entrada textual son prompts locales, sin lista de idiomas declarada).

## Casos de uso

- Previsualizacion cinematografica: el modelo genera un plano que transita desde un fotograma de referencia hasta un layout definido por el director, con la trayectoria de camara especificada. Es adecuado porque combina control de camara y control composicional en la vista final.
- Sintesis de datos para conduccion autonoma: a partir de una imagen de escena se generan vistas futuras con peatones o vehiculos colocados en posiciones concretas mediante cajas, utiles para aumentar datasets de percepcion con cambios de punto de vista controlados.
- Edicion de video y postproduccion: insertar o reubicar elementos en la vista final de un plano manteniendo coherencia con la trayectoria de camara, usando el layout de ultimo fotograma como especificacion.
- Animatica y storyboarding: convertir un frame clave y un boceto de layout en un plano animado con movimiento de camara, acelerando la iteracion creativa antes del rodaje.
- Robatica y simulacion: generar trayectorias visuales plausibles de un entorno desde un punto de vista inicial hacia una vista objetivo, para entrenar politicas de navegacion o evaluar modelos de percepcion.
- Investigacion en generacion de video: servir como base para estudiar control geometrico, autodestilacion on-policy y coherencia de layout en modelos de difusion de video.
- Prototipado de experiencias inmersivas: generar transiciones de camara amplias entre dos vistas de una escena para demos de realidad virtual o recorridos virtuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1.300 millones de parametros en precision completa (fp16/bf16) los pesos ocupan aproximadamente 2,6 GB, mas el overhead de activaciones y del VAE de video; se estima un rango de 8-16 GB segun resolucion y numero de fotogramas, aunque este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano, una GPU con 16 GB o mas (RTX 4080/4090, A100, H100) seria el entorno natural, pero no hay recomendacion oficial.
- Cabe en GPU de consumo: probablemente en RTX 4090 y modelos con 16 GB o mas, sujeto a verificacion; no confirmado.
- Opciones de despliegue: libreria diffusers (pipeline image-to-video). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de video).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Control | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LIFT | 1.3B | no disponible | Camara + layout de ultimo fotograma | Apache 2.0 | Hugging Face (diffusers) |
| Wan2.1-Fun-V1.1-1.3B-Control-Camera | 1.3B | no disponible | Control de camara | no disponible en la informacion | Hugging Face (alibaba-pai) |
| Modelos image-to-video genericos de la familia Wan2.1 | 1.3B y superiores | no disponible | Sin control de layout explicito | no disponible en la informacion | Hugging Face |

La comparativa se limita al modelo base declarado por los autores y a la familia Wan2.1, ya que no se proporcionan datos de benchmarks ni de otros sistemas comparables en la informacion disponible.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento cuantitativo frente a alternativas no puede verificarse.
- El modelo hereda las limitaciones del checkpoint base Wan2.1-Fun-V1.1-1.3B-Control-Camera, incluidas posibles inconsistencias en escenas complejas o con oclusiones severas.
- El control de layout se limita al ultimo fotograma en la variante estudiante; el profesor denso requiere layout por fotograma, lo que complica su uso practico.
- Riesgo de alucinacion visual: el modelo puede generar contenido geometricamente plausible pero incorrecto en la vista futura cuando el cambio de punto de vista es extremo.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre datos de video, puede reproducir sesgos de los datasets de origen.
- Idiomas soportados: no declarados; los prompts de texto locales podrian tener cobertura limitada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Wan2.1 y de los datasets empleados.
- El repositorio tiene 0 descargas y 4 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria; no se recomienda para produccion sin evaluacion propia.
- No se documentan requisitos de hardware ni latencias, lo que dificulta la planificacion de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Overdog/LIFT
- Pagina del proyecto: https://jsxzs.github.io/LIFT
- Paper en arXiv: https://arxiv.org/abs/2609.38146
- Repositorio de codigo: https://github.com/jsxzs/LIFT
- Dataset LIFT-Vista: https://huggingface.co/datasets/Overdog/LIFT-Vista
- Modelo base: https://huggingface.co/alibaba-pai/Wan2.1-Fun-V1.1-1.3B-Control-Camera
