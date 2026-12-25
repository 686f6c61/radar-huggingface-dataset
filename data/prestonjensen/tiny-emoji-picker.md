# prestonjensen/tiny-emoji-picker

## Resumen

Tiny emoji picker es un clasificador de texto minúsculo desarrollado por el usuario prestonjensen que, dado un texto breve (una palabra o una opción de encuesta), devuelve un emoji o ninguno. Está construido como un finetune de `minishlab/potion-multilingual-128M`, un modelo de representaciones estáticas de palabras, y se distribuye como un paquete de 1,6 MB comprimido con gzip que se ejecuta en el navegador sin GPU.

El modelo resuelve un problema muy concreto de interfaz: asignar automáticamente un emoji a las opciones de una encuesta (su caso de uso declarado es StrawPoll.vote). Su relevancia radica en que demuestra que un clasificador de 40.000 palabras con vectores de 48 dimensiones y una capa intermedia pequeña puede cubrir 1.672 emojis en doce idiomas con una huella de memoria mínima y ejecución íntegra en cliente.

La arquitectura es una bolsa de palabras con subwords: promedia vectores de palabra y de fragmentos de 3 a 5 letras (1 a 3 en japonés), aplica una capa intermedia y produce puntuaciones para cada emoji y para una categoría de "podría herir". El contexto efectivo está limitado a 24 palabras y el orden de las palabras se ignora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bolsa de palabras con embeddings de palabra y de subwords (3-5 letras; 1-3 en japones) + capa intermedia pequena; derivada de potion-multilingual-128M |
| Parametros totales | No disponible (40.000 palabras con vectores de 48 dimensiones; paquete de 1,6 MB gzip) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 24 palabras maximo, sin orden |
| Tipos de cuantizacion | Pesos almacenados en 4 y 8 bits |
| Idiomas soportados | en, es, pt, fr, de, it, pl, tr, ru, ja, ar, hi |
| Licencia | MIT |
| Formato de pesos | JSON (`model.json`, `quiet.json`) y scripts `emoji.py` (Python) y `emoji.mjs` (JavaScript) |

## Arquitectura y entrenamiento

El modelo parte de los vectores de `potion-multilingual-128M`, reducidos de tamano, de modo que ya conoce el significado de las palabras antes de aprender la asociacion con emojis. Cada palabra se representa como una fila de 48 numeros; ademas, cada palabra se corta en fragmentos de tres a cinco letras (uno a tres en japones) con filas propias, lo que permite leer palabras no vistas. Las filas se promedian ponderadas por la frecuencia de cada palabra y una capa intermedia pequena convierte el resultado en puntuaciones para 1.672 emojis y para la categoria "podria herir". El modelo se ejecuta dos veces, una con la pregunta de la encuesta y otra sin ella, para que una pregunta larga no ahogue a la opcion. Las palabras desconocidas de cinco letras o mas se leen como la palabra comun mas cercana a un error de tecleo.

El entrenamiento combino aproximadamente 500.000 lineas escritas por personas (frases de Tatoeba y nombres de paginas de Wikipedia) etiquetadas con varios emojis por Claude Haiku, unas 190.000 opciones de encuestas inventadas con emoji de Haiku, los nombres Unicode de cada emoji y unas 2.200 palabras cotidianas, nombres y respuestas cortas etiquetadas a mano. No se usaron encuestas reales ni mensajes de usuarios, y los ejemplos de entrenamiento no se publican. No se menciona RLHF ni DPO.

## Capacidades

- Clasificacion de texto a emoji: devuelve un emoji entre 1.672 posibles o "ninguno".
- Modo `pick`: devuelve emoji solo si la confianza supera el 70 %, si el texto no toca temas sensibles (muerte, guerra, enfermedad, sexo, etnia, religion o apariencia) y si el texto esta en un sistema de escritura aprendido.
- Modo `guess`: devuelve las tres opciones mas probables con su nivel de confianza, sin filtros de seguridad; usa `""` para "podria herir" y el emoji de destellos para palabras sin senal.
- Robustez a errores de tecleo: las palabras desconocidas de cinco letras o mas se aproximan a la palabra comun mas cercana a un error de distancia.
- Multilingue: doce idiomas, aunque los once distintos del ingles se probaron menos.
- Ejecucion en navegador y en Python con numpy, con resultados identicos en ambas implementaciones.
- No genera texto, no hace razonamiento multi-paso, no soporta tool calling ni agentes, y no tiene capacidades de vision, audio ni modo de pensamiento.

## Casos de uso

- Asignacion de emojis a opciones de encuesta: el caso de uso real de StrawPoll.vote; `pick` devuelve un emoji cuando la confianza supera el 70 % y el sistema recurre a un emoji generico (calendario para dias, persona para nombres) cuando no lo hay.
- Autocompletado de emojis en formularios web: el modelo se ejecuta en el cliente con 1,6 MB gzip, sin GPU ni llamadas a servidor, y sugiere un emoji para etiquetas, categorias o titulos breves.
- Clasificacion rapida de etiquetas en aplicaciones de notas o tareas: dado un titulo de tarea de hasta 24 palabras, `guess` ofrece tres emojis con confianza para que el usuario elija.
- Enriquecimiento de listas y menus: para nombres de platos, bebidas o productos, el modelo asigna iconos coherentes (tacos, hamburguesa, cafe, vino) con tolerancia a erratas como "chzburger" o "sphagetti".
- Filtrado de contenido sensible en interfaces: la salida "podria herir" de `pick` permite suprimir emojis en contextos delicados sin un clasificador adicional.
- Prototipado y demos sin infraestructura: al ser un JSON con scripts de Python y JavaScript, se integra en paginas estaticas o cuadernos sin dependencias de servidor.
- Normalizacion de etiquetas multilingues: con doce idiomas, puede asignar el mismo emoji a equivalentes como "Cafe" y "Кофе" en un sistema de categorias comun.

## Benchmarks y rendimiento

Evaluado sobre 8.348 opciones de encuestas inventadas reservadas del entrenamiento. "Correcto" significa el mismo emoji que eligio Claude Haiku.

| Metrica | Resultado |
|---|---|
| `pick`: opciones que reciben emoji | 57 % |
| `pick`: acierto entre las que reciben emoji | 83 % |
| `guess`: primer emoji correcto | 64 % |
| `guess`: acierto en el top 3 | 78 % |
| Robustez con una errata por opcion | 82 % de aciertos conservados |
| Palabras cotidianas (144 probadas) | 138 con emoji adecuado en StrawPoll.vote |

## Requisitos de hardware

- VRAM: no requiere GPU; el paquete completo ocupa 1,6 MB comprimido con gzip.
- GPU recomendadas: ninguna; funciona en CPU y en navegador.
- Cabe en cualquier GPU de consumo y tambien en dispositivos sin GPU.
- Despliegue: scripts `emoji.py` (Python con numpy) y `emoji.mjs` (JavaScript en navegador), cargando `model.json` y `quiet.json`.
- Latencia y throughput: no se publican cifras; el coste es el de promediar vectores de 48 dimensiones para un maximo de 24 palabras, por lo que es despreciable en cualquier dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-emoji-picker | No disponible (40.000 palabras x 48 dim.; 1,6 MB gzip) | 24 palabras | Texto a emoji (1.672 clases) | MIT | Hugging Face, ejecucion en navegador |
| potion-multilingual-128M (modelo base) | 128M declarados en el nombre | No disponible | Embeddings estaticos multilingues | MIT | Hugging Face |
| Clasificadores de sentimiento tipo DistilBERT | ~66M | 512 tokens | Clasificacion de texto generica | Variable | Hugging Face |

No hay datos publicados de comparativas directas con otros modelos de asignacion de emojis en la informacion disponible.

## Limitaciones y advertencias

- Nombres propios: muchos reciben el emoji de persona; un nombre raro puede recibir un objeto que suena parecido, por lo que conviene mostrar el emoji junto a un nombre solo si la persona lo elige.
- Nombres que tambien son palabras: "Android" siempre recibe un movil, incluso cuando es un personaje de videojuego; "Austin" recibe el emoji de persona.
- Idiomas distintos del ingles: el modelo conoce doce, pero los otros once se probaron menos.
- Listas de silencio: `quiet.json` es una lista plana de palabras, por lo que deja pasar terminos que podrian herir y silencia algunos inocuos.
- Textos largos: lee como maximo 24 palabras e ignora su orden, lo que limita la desambiguacion en frases con negacion o contexto.
- Alucinacion: al ser un clasificador, no genera texto, pero puede asignar emojis incorrectos con confianza alta; el umbral del 70 % de `pick` mitiga parcialmente este riesgo.
- Licencia MIT: permite uso comercial sin restricciones, siempre que se conserve el aviso de copyright; los datos de entrenamiento no se publican y las fuentes (Tatoeba CC BY 2.0 FR, Wikipedia, Unicode CLDR) tienen sus propias condiciones.
- En produccion: no hay garantia de cobertura para vocabulario tecnico o jerga reciente, y el modelo no se actualiza con nuevos emojis fuera de los 1.672 aprendidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prestonjensen/tiny-emoji-picker
- Modelo base: https://huggingface.co/minishlab/potion-multilingual-128M
- Tatoeba: https://tatoeba.org
- Licencia Tatoeba (CC BY 2.0 FR): https://creativecommons.org/licenses/by/2.0/fr/
- Licencia Unicode: https://www.unicode.org/license.txt
- emojibase: https://emojibase.dev
- Caso de uso declarado (StrawPoll.vote): https://strawpoll.vote
