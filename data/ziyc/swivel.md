# ziyc/Swivel

## Resumen

Swivel es un modelo de generacion de video condicionada por imagen (image-to-video) orientado al control de movimiento 6-DoF, desarrollado por Eyeline Labs y publicado por el usuario ziyc en Hugging Face. Se presenta como una exploracion de investigacion que mide como se mueven y rotan las partes de un video real, representa cada parte como un cubo y genera un video a partir de un primer fotograma que sigue esos cubos. El mismo checkpoint tambien permite inpintar una region enmascarada de un video.

El modelo es un fine-tuning de Wan2.2-Fun-A14B-Control de Alibaba PAI, un modelo de difusion de video de aproximadamente 14.000 millones de parametros con arquitectura de dos expertos (alto ruido y bajo ruido). Swivel hereda esa estructura MoE y anade la capacidad de control de movimiento basado en rotacion, lo que lo hace relevante para investigacion en generacion de video controlable y para tareas de edicion y animacion de video.

El repositorio ocupa 57,2 GB e incluye los checkpoints de ambos expertos y ejemplos de primeros fotogramas, cubos y prompts. La licencia es Apache 2.0 y el pipeline declarado es image-to-video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de video con dos expertos (alto ruido y bajo ruido), fine-tuning de Wan2.2-Fun-A14B-Control |
| Parametros totales | Aproximadamente 14.000 millones (heredados del modelo base A14B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 57,2 GB con checkpoints de ambos expertos) |

## Arquitectura y entrenamiento

Swivel se construye sobre Wan2.2-Fun-A14B-Control, un modelo de difusion de video de Alibaba PAI con arquitectura de dos expertos: un experto de alto ruido y otro de bajo ruido, que se activan en distintas fases del proceso de difusion. El fine-tuning anade control de movimiento 6-DoF a partir de videos del mundo real: el modelo estima el movimiento y la rotacion de las partes de un video, las representa como cubos y genera un video desde un primer fotograma que sigue esos cubos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el mismo checkpoint tambien realiza inpainting de una region enmascarada de un video. Se trata de una exploracion de investigacion, segun el propio autor, destinada a demostracion e inspiracion.

## Capacidades

- Generacion de video condicionada por imagen (image-to-video) a partir de un primer fotograma.
- Control de movimiento 6-DoF mediante representacion de partes como cubos que el video generado debe seguir.
- Inpainting de regiones enmascaradas de un video con el mismo checkpoint.
- Generacion de video guiada por prompts de texto, segun los ejemplos incluidos en el repositorio.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Investigacion en generacion de video controlable: el modelo permite estudiar como se traduce un control explicito de rotacion y traslacion (cubos 6-DoF) en movimiento coherente del video generado, util para validar metodos de control de movimiento.
- Animacion de objetos a partir de una imagen fija: dado un primer fotograma y una trayectoria de cubos, se puede generar una animacion que siga ese movimiento, util en prototipado de animacion y previsualizacion.
- Edicion de video mediante inpainting: el mismo checkpoint permite rellenar una region enmascarada de un video, lo que sirve para eliminar o sustituir objetos manteniendo coherencia temporal.
- Generacion de clips para previsualizacion de escenas: a partir de un fotograma de referencia y prompts, se pueden crear clips cortos para validar encuadres y movimientos de camara antes de una produccion.
- Experimentos academicos de comparacion de metodos de control de movimiento: al estar basado en Wan2.2-Fun-A14B-Control y publicarse con paper y codigo, sirve como linea base reproducible en ICLR y publicaciones similares.
- Demostraciones y prototipos de herramientas creativas: el repositorio incluye ejemplos de primeros fotogramas, cubos y prompts para reproducir resultados de forma rapida en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 57,2 GB, lo que da una idea del espacio en disco necesario para los checkpoints de ambos expertos.
- GPU recomendadas: no disponible. Por el tamano del modelo base (aproximadamente 14.000 millones de parametros y dos expertos), se requeriran GPU de gama alta o profesional para inferencia en precision completa, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El autor enlaza un repositorio de codigo en GitHub (Eyeline-Labs/Swivel) que es la via indicada para ejecutar el modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swivel | Aproximadamente 14.000 millones (dos expertos) | No disponible | Image-to-video con control de movimiento 6-DoF e inpainting | Apache 2.0 | Hugging Face (ziyc/Swivel) |
| Wan2.2-Fun-A14B-Control | Aproximadamente 14.000 millones | No disponible | Image-to-video con control (modelo base) | No disponible en esta ficha | Hugging Face (alibaba-pai) |
| Alternativas de image-to-video de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas concretas.

## Limitaciones y advertencias

- El autor indica explicitamente que Swivel es una exploracion de investigacion para demostracion e inspiracion, no un modelo listo para produccion.
- No se dispone de informacion sobre sesgos conocidos ni sobre riesgo de alucinacion en la generacion de video.
- No se dispone de informacion sobre idiomas soportados ni sobre limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Wan2.2-Fun-A14B-Control tiene su propia licencia que debe verificarse antes de un uso comercial.
- El repositorio ocupa 57,2 GB y contiene dos expertos (alto y bajo ruido), lo que implica requisitos de almacenamiento y computo elevados.
- No se han publicado benchmarks en la informacion disponible, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/ziyc/Swivel
- Pagina del proyecto: https://eyeline-labs.github.io/Swivel
- Codigo: https://github.com/Eyeline-Labs/Swivel
- Modelo base: https://huggingface.co/alibaba-pai/Wan2.2-Fun-A14B-Control
- Paper: enlace vacio en la model card (no disponible)
