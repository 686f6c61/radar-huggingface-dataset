# sakthivarshans/SyndraX-125M-Instruct

## Resumen

SyndraX-125M-Instruct es un modelo de lenguaje de generacion de texto de 125,9 millones de parametros desarrollado por sakthivarshans. Se trata de un ajuste instruccional (SFT) del modelo base SyndraX-125M, que fue entrenado desde cero sobre 2.500 millones de tokens con una arquitectura de tipo Qwen3 segun los metadatos del Hub. El modelo resuelve un problema concreto y modesto: producir respuestas directas, breves y con cierre autonomo en un unico turno de conversacion, en lugar de continuar texto indefinidamente.

Su relevancia practica no reside en la calidad de sus conocimientos, sino en su tamano extremadamente reducido y en su licencia permisiva (Apache-2.0). Esto permite ejecutarlo en un portatil, en un navegador con cuantizacion de 8 bits o en una GPU de consumo muy limitada, lo que lo convierte en un banco de pruebas util para experimentar con pipelines de generacion, formatos de prompt y despliegue ligero.

El propio autor advierte de forma explicita de sus limitaciones: el ajuste fino enseno la forma de la respuesta, no anadio conocimiento. En una evaluacion manual de 20 preguntas fijas, aproximadamente 6 respuestas fueron razonablemente correctas. No debe utilizarse en escenarios donde la exactitud de los hechos o del codigo sea critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Qwen3 (segun etiquetas del Hub); detalles internos no disponibles |
| Parametros totales | 125.856.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | 8 bits (copia en navegador); otros formatos no disponibles |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

Datos adicionales de catalogacion: tamano del repositorio de 1,2 GB, biblioteca `transformers`, pipeline `text-generation`, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de SyndraX-125M, un modelo de 126 millones de parametros entrenado desde cero sobre 2.500 millones de tokens, etiquetado como `qwen3` en el Hub. No se dispone de detalles sobre el numero de capas, dimensiones, cabezas de atencion ni sobre la composicion del corpus de preentrenamiento; tampoco se documenta el uso de RLHF o DPO. El identificador sugiere una adaptacion de la configuracion de la familia Qwen3, pero el autor no publica la configuracion concreta.

El ajuste instruccional se realizo sobre el dataset `smol-smoltalk` de HuggingFaceTB (Apache-2.0), tomando la primera pregunta y respuesta de cada conversacion. La mezcla retenida fue: `smol-magpie-ultra-short` 55 %, `self-oss-instruct` 20 %, `openhermes-50k` 12 %, `smol-contraints` 10 % (tal como aparece escrito en la model card) y `everyday-conversations` 3 %, descartando las fuentes de reescritura, resumen y documentos largos. Se usaron 40.000 ejemplos con 5,05 millones de tokens de respuesta; las respuestas de mas de 200 tokens se eliminaron en lugar de recortarse para ensenar al modelo a detenerse. El calculo de perdida se limito a la respuesta y su token de cierre `<|im_end|>`.

El entrenamiento se ejecuto durante 3 epocas (681 pasos de aproximadamente 32.000 tokens), con AdamW, LR pico de 2e-4, calentamiento y decaimiento coseno hasta el 10 %, en una unica Colab T4 con precision mixta fp16 durante 44,7 minutos. Se conservo el checkpoint del paso 450, con la perdida de validacion mas baja (1,352 sobre 500 respuestas de test de `smol-smoltalk`, frente a 2,432 antes del ajuste). La reproduccion se hace con `python -m slm.cli chat-sft --epochs 3 --max-answer 200` y el cuaderno `06_chat_sft_colab`.

## Capacidades

- Generacion de texto conversacional de un solo turno, con respuestas breves y cierre autonomo en el formato de plantilla `<|im_start|>user` / `<|im_start|>assistant`.
- Respuesta a preguntas cortas de ciencias basicas, conocimiento general, charla trivial y pequenas tareas de programacion en Python.
- Detencion controlada de la generacion: se activa con los tokens `<|im_end|>` (id 3) y `<|eos|>` (id 1), ambos configurados en `generation_config.json`.
- Soporte de decodificacion voraz (`do_sample=False`) y penalizacion de repeticion (1,1), valores recomendados por el autor para obtener el comportamiento medido.
- Ejecucion en navegador mediante una copia cuantizada a 8 bits publicada en un Space de Hugging Face.
- Sin capacidades de vision, audio, tool calling, function calling, razonamiento multi-paso ni modo de pensamiento documentadas.
- Monolingue en ingles.

## Casos de uso

- Pruebas de pipelines de generacion de texto: el modelo sirve para validar formatos de prompt, parametros de decodificacion y configuraciones de `generation_config` sin gastar GPU, ya que 125M de parametros caben en CPU con holgura.
- Educacion y demostraciones sobre modelos de lenguaje: su entrenamiento documentado (40.000 ejemplos, 3 epocas, 44,7 minutos en una T4) lo convierte en un caso reproducible para explicar SFT, enmascarado de perdida y seleccion de checkpoint.
- Aplicaciones embebidas o sin conexion con requisitos minimos de memoria: la copia de 8 bits en navegador permite integrar un asistente trivial en una web sin infraestructura de servidor.
- Generacion de respuestas cortas de relleno en bots de charla trivial en ingles, donde el coste por inferencia es practicamente nulo y la exactitud no es critica.
- Investigacion sobre destilacion o modelos fundacionales pequenos: sirve como referencia base para comparar tecnicas de ajuste instruccional en modelos por debajo de los 200 millones de parametros.
- Filtro o primera etapa de un pipeline mayor: puede actuar como generador de borradores rapidos en ingles en un esquema de decodificacion especulativa con un modelo grande, aunque el autor no documenta interoperabilidad a nivel de tokenizador.

## Benchmarks y rendimiento

El autor publica una comparativa con el modelo base y con GPT-2 en siete pruebas zero-shot ejecutadas con `lm-evaluation-harness`, conjuntos de test completos, fp16 sobre una Colab T4. Solo se proporciona la media agregada y el dato de LAMBADA:

| Metrica | Base SyndraX-125M | SyndraX-125M-Instruct | GPT-2 |
|---|---|---|---|
| Media de 7 pruebas zero-shot | 38,7 | 37,8 | 38,2 |
| LAMBADA | 30,9 | 26,7 | no disponible |

El ajuste instruccional costo aproximadamente 1 punto de media, concentrado en LAMBADA, con una ligera mejora en ARC (ciencias escolares). El autor advierte de que estas pruebas miden la eleccion entre opciones fijas y no la calidad de las respuestas a preguntas.

Evaluacion manual del autor sobre 20 preguntas fijas (ciencias, Python, conocimiento general, charla trivial), decodificacion voraz, `repetition_penalty=1.1`, hasta 200 tokens nuevos:

| Metrica | Modelo base | Este modelo | Copia 8 bits en navegador |
|---|---|---|---|
| Respuestas que se detienen solas | 0 / 20 | 19 / 20 | 20 / 20 |
| Longitud mediana de respuesta (tokens) | 200 (alcanzo el limite) | 153 | 146 |

Ejemplos citados: "The capital of France is Paris" (correcto); funcion Python que invierte una cadena con `return s[::-1]` (correcta) seguida de una explicacion erronea; "365" para un ano bisiesto (incorrecto); "approximately 212.4 degrees Fahrenheit" para el punto de ebullicion del agua en Celsius (incorrecto).

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 0,25 GB para pesos, mas cache de KV; con 1.024 tokens de contexto el uso total ronda los 0,5 GB.
- VRAM en cuantizacion de 8 bits: alrededor de 0,15 GB de pesos; el modelo cabe en cualquier GPU integrada y en memoria de navegador.
- GPU recomendadas: ninguna de forma especial; el autor usa una Colab T4 para el entrenamiento y las evaluaciones. Funciona igualmente en RTX 4090, A100 o H100, pero quedan enormemente sobredimensionadas.
- Compatible con GPU de consumo (GTX 1050, RTX 2060, etc.) y con ejecucion en CPU.
- Opciones de despliegue: `transformers` nativo, ONNX Runtime (se publican pesos ONNX), `text-generation-inference` y `endpoints_compatible` segun las etiquetas del Hub. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. El unico dato temporal publicado es el del entrenamiento (44,7 minutos en una T4), no la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 7 pruebas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SyndraX-125M-Instruct | 125,9 M | 1.024 | 37,8 | Apache-2.0 | Hugging Face, ONNX, Space en navegador |
| SyndraX-125M (base) | 125,9 M | 1.024 | 38,7 | Apache-2.0 | Hugging Face |
| GPT-2 | no disponible en la documentacion | no disponible | 38,2 | no disponible en la documentacion | ampliamente disponible |

Los unicos tres modelos comparados en la informacion son el propio modelo, su base y GPT-2, evaluados en la misma ejecucion. No se proporcionan comparativas con otras alternativas de tamano similar (por ejemplo, familias SmolLM o Qwen3 pequenas), por lo que esos datos se consideran no disponibles.

## Limitaciones y advertencias

- Conocimiento escaso y poco fiable: el ajuste fino solo ensena la forma de la respuesta. El autor indica que en 20 preguntas fijas solo unas 6 fueron aproximadamente correctas y advierte de que no deben usarse sus hechos ni su codigo.
- Alucinacion confiada: el modelo afirma datos erroneos con seguridad, como se observa en los ejemplos del ano bisiesto y del punto de ebullicion.
- Codigo aparentemente plausible pero incorrecto: la model card cita explicaciones erroneas tras una funcion correcta.
- Monolingue en ingles: no soporta castellano ni otros idiomas.
- Contexto reducido a 1.024 tokens y conversacion de un unico turno: no fue entrenado con conversaciones multiturno.
- Formato de prompt rigido: fuera de la plantilla `<|im_start|>` / `<|im_end|>` el rendimiento empeora segun el autor.
- Evaluacion limitada: 20 preguntas manuales y siete pruebas zero-shot de opcion fija no permiten estimar el rendimiento en produccion.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero la advertencia del autor ("not for any use where correctness matters") desaconseja su uso en productos donde la exactitud sea un requisito.
- Soporte y madurez: 0 descargas y 0 likes en el momento de la consulta, sin garantia de mantenimiento ni documentacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sakthivarshans/SyndraX-125M-Instruct
- Modelo base: https://huggingface.co/sakthivarshans/SyndraX-125M
- Demo en navegador (Space): https://huggingface.co/spaces/sakthivarshans/SyndraX-demo
- Codigo: https://github.com/sakthivarshans/SyndraX
- Dataset: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Paper: no disponible
- Blog del autor: no disponible
