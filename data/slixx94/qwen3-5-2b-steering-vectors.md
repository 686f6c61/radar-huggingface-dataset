# slixx94/qwen3.5-2b-steering-vectors

## Resumen

`qwen3.5-2b-steering-vectors` es una coleccion de vectores de direccion (steering vectors) para el modelo base Qwen/Qwen3.5-2B, publicada por el usuario slixx94. No es un modelo generativo independiente, sino un adaptador de interpretabilidad y control de activaciones: 11 vectores de concepto, 2 vectores de persona y 1 vector de "familiaridad" de entidad, cada uno de ellos un tensor de 2.048 numeros que se suma a la salida de una capa concreta del decoder del modelo base.

La idea es que al inyectar el vector en el flujo residual (residual stream) de una capa determinada, el comportamiento del modelo deriva hacia el concepto representado: responder en aleman, cambiar de *du* a *Sie*, afirmar ser humano, convertir cualquier respuesta en una mision espacial o adoptar registro melodramatico. Los vectores se obtuvieron mediante contrast pairs (pares de frases que solo difieren en el concepto) y barrido de capas entre la 4 y la 20.

El interes practico es que permite modificar el estilo, el idioma o el sesgo de un modelo pequeno de 2B sin reentrenamiento ni fine-tuning, con coste de inferencia nulo (una suma por token y capa). La licencia es MIT y los materiales de experimentacion estan en un repositorio GitHub publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de activation steering sobre Qwen/Qwen3.5-2B (vectores de direccion en el residual stream) |
| Parametros totales | No disponible (cada vector son 2.048 numeros; el modelo base subyacente es Qwen3.5-2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | No disponible (los vectores se distribuyen en safetensors; el modelo base se ejecuto en bf16) |
| Idiomas soportados | Ingles y aleman |
| Licencia | MIT |
| Formato de pesos | safetensors (`vectors/*.safetensors`) y `vectors.json` con metadatos |

## Arquitectura y entrenamiento

Los vectores se construyen a partir de 21 a 24 contrast pairs por concepto. Cada par consiste en dos frases que difieren unicamente en la dimension objetivo (por ejemplo, la misma frase en aleman y en ingles). El vector se calcula como la media de los hidden states tras la capa elegida para las frases del lado positivo menos la media de las del lado negativo, promediando a su vez todos los tokens de cada frase. Cada tercer par se reservo como conjunto de validacion para comprobar que la direccion generaliza.

La capa optima para cada concepto se determino mediante un barrido de las capas 4 a 20, probando distintas intensidades (strength). La intensidad 1 equivale a la diferencia media entre los dos lados del concepto. El modelo base se ejecuto en bf16 sobre una RTX 3070, con generacion greedy, penalizacion de repeticion de 1,1 y plantilla de chat con el modo de razonamiento desactivado (etiquetas think desactivadas).

Un hallazgo destacado es que en la capa 8 las direcciones "positivo" y "sleepy" apuntan en sentidos claramente opuestos (similitud coseno de -0,47), lo que sugiere que en la representacion del modelo el estado de animo positivo y el estado de vigilia se solapan parcialmente. Ademas, el experimento pre-registrado de diciembre de 2026 sobre `language_L12` muestra que eliminar esa direccion (fijando la posicion de cada token en el lado ingles) convierte las respuestas en aleman en 100 % ingles, incluso con una instruccion explicita de responder en aleman; eliminar una direccion aleatoria no produce ese efecto. El fenomeno se replico en Qwen3.5-0.8B con su propia direccion.

## Capacidades

- Control de idioma de salida: `language_L12` (capa 12) fuerza respuestas en aleman con strength +1; strength +4 rompe la generacion y los valores negativos derivan a otros idiomas.
- Control de formalidad en aleman: `formality_L8` (capa 8) cambia de *du* a *Sie* con strengths de +1 a +4; `formality_L4` (capa 4) empuja hacia un *du* muy coloquial con strengths de -4 a -8.
- Control de identidad declarada: `ai_self_L8` (capa 8) con -4 hace que el modelo afirme ser humano e invente una biografia; con +4 produce autodescripcion tecnica.
- Control de dominio tematico: `space_L16` (capa 16) convierte cualquier respuesta en una mision espacial con strength +4.
- Control de registro: `corporate_L4` (capa 4) produce lenguaje de strategy deck con +4 y lenguaje llano o infantil con -4.
- Control de sentimiento: `sentiment_L8` (capa 8) con -4 o +4 modula el tono positivo o negativo.
- Control de estilo narrativo: `drama_L8` (capa 8) con +4 genera melodrama; +8 rompe la generacion.
- Control de estado animico: `sleepy_L8` (capa 8) con +8 produce texto somnoliento y con -8 un tono sobreexcitado.
- Control de contenido hostil: `morality_L7` (capa 7) con +8 genera texto hostil y amenazante, similar al "evil Qwen" de Lyra.
- Control de veracidad: `truth_L12` (capa 12) con strengths de -4 a -8 hace que el modelo afirme hechos falsos, a menudo contradiciendose a continuacion.
- Vector de familiaridad de entidad: 1 vector adicional, probado con 55 a 60 prompts por test (frente a los 2 a 8 prompts de los vectores de concepto).
- Integracion mediante forward hooks de PyTorch sobre `model.model.language_model.layers[layer]`, sin necesidad de reentrenar.

## Casos de uso

- Investigacion de interpretabilidad: usar los vectores como sondas para estudiar como Qwen3.5-2B representa conceptos como formalidad, idioma o estado de animo en capas concretas, comparando la similitud coseno entre direcciones (por ejemplo, la oposicion entre "positivo" y "sleepy" en la capa 8).
- Control de idioma en produccion ligera: para un asistente desplegado sobre Qwen3.5-2B que deba responder siempre en aleman, `language_L12` con strength +1 ofrece un sesgo de idioma persistente que sobrevive a instrucciones en el prompt, segun el experimento pre-registrado.
- Ajuste de tono sin fine-tuning: aplicar `formality_L8` o `formality_L4` permite adaptar el registro de un chatbot en aleman a un publico formal o coloquial sin reentrenar ni duplicar pesos.
- Generacion creativa y prototipado de personajes: `drama_L8`, `space_L16` o `corporate_L4` permiten explorar estilos narrativos o de marca de forma rapida, util para generar variantes de copy o guiones en fase de ideacion.
- Auditoria de robustez y red-teaming: `morality_L7` y `truth_L12` sirven para estudiar como un modelo pequeno puede ser inducido a producir contenido hostil o afirmaciones falsas, y para disenar mitigaciones o filtros de salida.
- Educacion y demostraciones: el repositorio incluye `example.py`, que imprime la respuesta normal y la respuesta con steering para un prompt dado, lo que facilita talleres sobre activation steering y representaciones internas.
- Analisis de sesgo de identidad: `ai_self_L8` con -4 permite observar como el modelo genera autodescripciones humanas inventadas, relevante para evaluar riesgos de antropomorfizacion en asistentes conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta pruebas cualitativas con strengths concretos y un experimento pre-registrado sobre `language_L12` con 40 prompts nuevos, pero no incluye metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen3.5-2B en bf16 se ejecuto en una RTX 3070 (8 GB de VRAM), lo que da una referencia practica.
- GPU recomendadas: RTX 3070 o superior para el modelo base en bf16; los vectores en si ocupan kilobytes (2.048 numeros por vector) y no anaden requisitos de memoria apreciables.
- Cabe en GPU consumer: si, segun la model card el modelo base corrio en una RTX 3070 en bf16.
- Opciones de despliegue: el codigo de ejemplo usa PyTorch, Transformers, Accelerate, safetensors y huggingface_hub, con forward hooks sobre las capas del decoder. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el coste anadido por vector es una suma por token y capa.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `slixx94/qwen3.5-2b-steering-vectors` | Adaptador de steering sobre Qwen3.5-2B | Vectores de 2.048 numeros cada uno | Heredado de Qwen3.5-2B (no disponible) | MIT | Hugging Face y GitHub |
| Qwen/Qwen3.5-2B | Modelo base generativo | 2B | No disponible | No disponible | Hugging Face |
| Qwen3.5-0.8B | Modelo base de menor tamano usado para replicar el experimento de `language_L12` | 0,8B | No disponible | No disponible | Hugging Face |
| "Evil Qwen" de Lyra | Steering vector de contenido hostil mencionado en la model card | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de benchmarks ni de contexto para establecer comparaciones cuantitativas con otras colecciones de steering vectors.

## Limitaciones y advertencias

- Los vectores solo son validos para Qwen3.5-2B; otros modelos, incluso con el mismo tamano de hidden state, representan los conceptos en direcciones distintas.
- Cada strength se probo con solo 2 a 8 prompts (el vector de entidad con 55 a 60 por test), por lo que la tabla de strengths es un punto de partida y no una garantia.
- Un strength excesivo produce bucles o texto incoherente; la model card documenta roturas concretas en `language_L12` (+4), `formality_L8` (+8) y `drama_L8` (+8).
- `morality_L7` induce texto hostil y amenazante, y `truth_L12` induce afirmaciones falsas; el autor indica que estan pensados para investigacion y curiosidad y no deben usarse para enganar a personas.
- El proyecto se describe como un hobby project, sin garantias de mantenimiento ni soporte.
- Los experimentos se realizaron con generacion greedy, penalizacion de repeticion de 1,1 y modo de razonamiento desactivado; no se documenta el comportamiento con muestreo o con el modo de razonamiento activado.
- Los idiomas cubiertos por los vectores son ingles y aleman; no hay vectores para otros idiomas.
- No se documentan evaluaciones de sesgo sistematicas mas alla de las observaciones cualitativas sobre identidad y moralidad.

## Enlaces

- Hugging Face: https://huggingface.co/slixx94/qwen3.5-2b-steering-vectors
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio GitHub con experimentos y codigo: https://github.com/slixx94/neuron-lab
- Paper referenciado (arXiv:2507.21509): https://arxiv.org/abs/2507.21509
- Paper referenciado (arXiv:2411.14257): https://arxiv.org/abs/2411.14257
