# Useraaadsa/Miniswap-1

## Resumen

Miniswap-1 es un modelo de lenguaje experimental de tamano minimo publicado en Hugging Face por el usuario Useraaadsa. Con solo 6.414 parametros totales, se trata de un ejercicio educativo y de demostracion, no de un modelo destinado a aplicaciones reales. Su proposito declarado es responder con frases cortas y amables sobre cuatro temas concretos: ADN, HTML, matematicas basicas y el funcionamiento del aprendizaje de modelos de IA.

La arquitectura es un decoder estilo Llama de una sola capa, con un tamano oculto de 6 y un vocabulario de 512 tokens, almacenado en precision float16 dentro de un unico fichero `model.safetensors` de unos 14 KB. El entrenamiento se realizo a partir de aproximadamente 50 pares pregunta-respuesta escritos a mano, mas un breve texto de conocimiento sobre los cuatro temas, generado con la herramienta LLM Maker.

Su relevancia es puramente didactica: sirve para ilustrar el ciclo completo de publicacion de un modelo en Hugging Face (tags, model card, pesos en safetensors, pipeline de text-generation) y para experimentar con las limitaciones extremas de un modelo de este tamano. No debe confundirse con un modelo funcional de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama, 1 capa |
| Parametros totales | 6.414 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, ~14 KB) |

Datos adicionales declarados en la model card: tamano oculto de 6, vocabulario de 512 tokens y precision float16.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder de estilo Llama con una unica capa, tamano oculto de 6 y un vocabulario de 512 tokens. Segun la model card, estos datos se deducen de los nombres de los tensores del fichero de pesos. No se documenta el numero de cabezas de atencion, la funcion de activacion ni otros hiperparametros de la capa.

El entrenamiento se baso en aproximadamente 50 pares pregunta-respuesta escritos a mano, junto con un texto de conocimiento breve sobre ADN, HTML, matematicas basicas y aprendizaje de modelos de IA. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni se especifica el numero de tokens de entrenamiento. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal; con este presupuesto de parametros, el interes esta en la simplicidad del pipeline mas que en optimizaciones de inferencia.

## Capacidades

- Generacion de texto muy breve y de estilo amistoso, limitada a los cuatro temas de entrenamiento (ADN, HTML, matematicas basicas y aprendizaje de modelos de IA).
- Respuesta a preguntas factuales simples dentro de ese dominio acotado, por ejemplo el significado de las siglas HTML.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidad multilingue practicamente nula: solo se declara ingles.
- No se documentan capacidades especiales como modo de razonamiento (etiquetas think), vision o audio.

## Casos de uso

- Docencia sobre el ciclo de vida de un modelo: sirve para mostrar a estudiantes como se estructura un repositorio de Hugging Face con pesos safetensors, model card, licencia y tags, sin necesidad de recursos de computo.
- Pruebas de integracion de pipelines de `transformers`: util para verificar el cableado de un pipeline de `text-generation` con un modelo diminuto antes de pasar a modelos reales.
- Experimentos sobre el efecto del tamano en la calidad: permite contrastar empiricamente como un modelo de miles de parametros falla en conversacion abierta frente a modelos de miles de millones.
- Demostracion de limites de generalizacion: adecuado para ilustrar el sobreajuste a un conjunto de 50 ejemplos y la degradacion fuera del dominio de entrenamiento.
- Prototipado de interfaces de chat: el cliente web de demostracion asociado (que empareja mensajes con la pregunta de entrenamiento mas cercana, sin ejecutar los pesos) puede servir como esqueleto para demos didacticas.
- Ejercicios de evaluacion de alucinacion: permite practicar la identificacion de respuestas incorrectas o repetitivas en un entorno controlado y de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en float16 (unos 14 KB de fichero); cualquier GPU o incluso CPU es suficiente.
- GPU recomendadas: no se requiere GPU; el modelo cabe en CPU y en cualquier acelerador, incluida una iGPU o una tarjeta integrada.
- Cabe en cualquier GPU de consumo, sin restricciones practicas de memoria.
- Opciones de despliegue: `transformers` (libreria declarada), con posibilidad de conversion a otros formatos no documentada por el autor.
- Latencia y throughput: no disponibles; con este tamano el cuello de botella sera el propio framework de inferencia, no el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Miniswap-1 | 6.414 | no disponible | MIT | Hugging Face |
| Modelos de juguete tipo nanoGPT | del orden de miles a millones | no disponible | variable (MIT en muchos casos) | repositorios educativos |
| TinyStories (variantes pequenas) | millones | no disponible | variable | Hugging Face |
| SmolLM-135M | 135 millones | 2.048 tokens (segun su model card) | Apache 2.0 | Hugging Face |

La comparacion con alternativas de la misma categoria es limitada: Miniswap-1 es entre uno y varios ordenes de magnitud mas pequeno que los modelos "tiny" habituales, por lo que la comparacion de rendimiento carece de sentido practico. Los datos de contexto y benchmarks de los modelos alternativos deben consultarse en sus respectivas model cards; no se dispone de cifras verificadas en la informacion proporcionada para este modelo.

## Limitaciones y advertencias

- Con 6.414 parametros, el modelo es demasiado pequeno para conversacion abierta; se esperan respuestas cortas, repetitivas o incorrectas fuera de los cuatro temas de entrenamiento.
- Entrenado con muy pocos ejemplos, sus respuestas pueden ser factualmente erroneas; no debe usarse como fuente de informacion.
- Solo soporta ingles; no hay capacidades multilingues.
- No se documenta la longitud de contexto, por lo que no puede planificarse su uso en escenarios que requieran ventanas amplias.
- La licencia MIT permite uso comercial, pero el modelo no es apto para produccion por su calidad y su alcance limitado.
- Riesgo elevado de alucinacion y de sobreajuste a las preguntas de entrenamiento.
- El cliente web de demostracion no ejecuta los pesos del modelo, sino que empareja mensajes con la pregunta de entrenamiento mas cercana; no debe tomarse como evidencia del comportamiento real del modelo.
- No se documentan sesgos especificos, aunque al ser un modelo de dominio tan acotado y en ingles, cualquier sesgo presente en los 50 ejemplos manuales se reflejara en las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Useraaadsa/Miniswap-1
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos enlazados distintos del cliente web mencionado en la model card.
