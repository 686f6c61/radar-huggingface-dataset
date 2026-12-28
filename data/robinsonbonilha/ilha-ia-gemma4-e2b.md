# robinsonbonilha/ilha-ia-gemma4-e2b

## Resumen

ilha-ia-gemma4-e2b es un ajuste fino mediante LoRA del modelo google/gemma-4-E2B-it, publicado por el usuario robinsonbonilha en formato GGUF con cuantizacion Q4_K_M. El objetivo declarado es generar intervenciones breves en portugues para los habitantes de una isla ambientada en 1820, dentro de un videojuego que ejecuta la inferencia de forma local en un telefono movil. La version v6 del ajuste anade la capacidad de leer lo que dice el jugador y responder en una sola linea con el esquema tipo, destinatario, contenido, acompanante y momento.

El modelo hereda la arquitectura y el entrenamiento del checkpoint base de Google, sobre el que se aplica un entrenamiento supervisado con frases y conversaciones ficticias generadas por otros modelos abiertos (Gemma 4 y Qwen 3.5). No se documentan en la model card ni el numero de pasos de entrenamiento ni los hiperparametros del LoRA. La licencia declarada es Apache 2.0, coherente con el modelo base.

Su relevancia es acotada pero practica: demuestra un patron de despliegue de IA conversacional en edge (movil) con un modelo pequeno cuantizado a 4 bits, orientado a un caso de uso muy especifico (dialogo de personajes con respuestas de una linea y atributos estructurados) y con un verificador externo que valida cada respuesta antes de mostrarla al jugador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only heredada de google/gemma-4-E2B-it (originalmente denominada E2B, pensada para ejecucion en dispositivo) |
| Parametros totales | No disponible (la model card no declara el numero de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se declaran otras cuantizaciones en el repositorio |
| Idiomas soportados | Portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un checkpoint de la familia Gemma 4 de Google disenado para ejecucion eficiente en dispositivos con recursos limitados. Sobre ese checkpoint se ha aplicado un ajuste fino con LoRA (Low-Rank Adaptation), segun indica la propia model card. No se especifican en la documentacion disponible el rango del LoRA, la tasa de aprendizaje, el numero de epocas ni el volumen de datos de ajuste.

Los datos de entrenamiento son conversaciones y frases ficticias generadas sinteticamente con otros modelos abiertos (Gemma 4 y Qwen 3.5), orientadas al registro linguistico de habitantes de una isla en 1820 y a respuestas cortas. La version v6 incorpora ademas ejemplos para leer la intervencion del jugador y producir una linea estructurada con cinco campos: tipo, para quien, que, con quien y cuando. El autor advierte de que los personajes pueden inventar detalles y que un verificador externo valida cada linea dentro del juego, un patron de salvaguarda que no forma parte del modelo en si.

## Capacidades

- Generacion de texto conversacional en portugues, con respuestas cortas de una linea adecuadas a dialogo de personajes.
- Interpretacion de la intervencion del jugador para extraer atributos estructurados (tipo, destinatario, contenido, acompanante y momento) en la version v6.
- Uso previsto como componente de roleplay y simulacion de personajes no jugadores en un juego.
- Ejecucion local en dispositivo movil mediante GGUF Q4_K_M.
- Compatible con endpoints (etiqueta endpoints_compatible del repositorio).
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni modo de razonamiento extendido; si el modelo base las tiene, no estan verificadas en este ajuste.

## Casos de uso

- Dialogo de personajes no jugadores en videojuegos moviles: el modelo genera lineas de una sola frase con el registro de un habitante de la isla en 1820, ejecutandose en el propio telefono con un GGUF Q4_K_M y sin depender de la nube.
- Generacion de respuestas verificables en juegos de simulacion sociales: la salida en una linea con los campos tipo, destinatario, contenido, acompanante y momento permite que un verificador externo compruebe coherencia antes de mostrarla, reduciendo el impacto de las alucinaciones.
- Prototipado rapido de modulos de roleplay en portugues: el ajuste sirve como referencia para disenar LoRA tematicos sobre modelos pequenos y evaluar su calidad con un conjunto de validacion propio.
- Sistemas de NPCs en experiencias educativas o narrativas interactivas: el estilo breve y en portugues encaja en escenas donde el texto debe caber en una burbuja de dialogo en pantalla.
- Evaluacion de inferencia en movil con llama.cpp o bindings equivalentes: el repositorio funciona como caso practico para medir latencia y memoria de un modelo cuantizado a 4 bits en Android o iOS.
- Generacion de texto corto con restricciones de tono y epoca: puede reutilizarse como muestrario de como condicionar respuestas muy breves y con vocabulario de epoca mediante ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 6,9 GB, pero ese tamano incluye los ficheros del repositorio y no permite inferir de forma fiable la memoria de inferencia.
- El modelo esta pensado para ejecutarse en un telefono movil en formato GGUF Q4_K_M, segun la model card.
- GPU recomendadas: no disponibles. Por su orientacion a dispositivo, no se proponen A100, H100 ni tarjetas de escritorio concretas.
- Cabe en GPU de consumo: no confirmado en la documentacion; por el prefijo E2B del modelo base es plausible en GPUs de gama media-baja y en CPU, pero no hay datos verificados en esta ficha.
- Opciones de despliegue: llama.cpp y software compatible con GGUF; el tag endpoints_compatible indica compatibilidad con endpoints tipo servidor de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ilha-ia-gemma4-e2b | No disponible | No disponible | Roleplay en portugues, respuestas de una linea, GGUF Q4_K_M | Apache 2.0 | Hugging Face, 845 descargas |
| google/gemma-4-E2B-it | No disponible en esta informacion | No disponible | Modelo base instruction-tuned multiuso | Apache 2.0 | Hugging Face (modelo base) |
| Gemma 4 (familia) | No disponible | No disponible | Modelos abiertos de Google para texto | Apache 2.0 | Hugging Face |
| Qwen 3.5 | No disponible | No disponible | Modelos abiertos generalistas usados para generar datos sinteticos | No disponible en esta informacion | Hugging Face |

Los dos unicos comparables directamente citados son el modelo base, del que este ajuste hereda arquitectura y licencia, y Qwen 3.5, empleado solo como generador de datos de entrenamiento. No hay datos comparativos de rendimiento.

## Limitaciones y advertencias

- El ajuste esta restringido al portugues; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La model card advierte de que los personajes pueden inventar detalles; el autor delega la verificacion en un sistema externo dentro del juego.
- Los datos de entrenamiento son frases y conversaciones ficticias generadas por otros modelos abiertos, con los sesgos y artefactos propios de datos sinteticos.
- No se documentan hiperparametros de entrenamiento, evaluacion ni conjunto de validacion, por lo que el comportamiento fuera del caso de uso previsto es incierto.
- El alcance de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir del tamano del repo (6,9 GB).
- Licencia Apache 2.0 declarada, pero conviene revisar las condiciones del modelo base google/gemma-4-E2B-it antes de un uso comercial.
- El modelo tiene 0 likes y 845 descargas; es un ajuste personal pequeno, sin senales de mantenimiento continuado.
- No se ha verificado compatibilidad con tool calling, agentes u otras capacidades del modelo base en este ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/robinsonbonilha/ilha-ia-gemma4-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
