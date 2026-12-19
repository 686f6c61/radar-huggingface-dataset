# radian0523/fairy-words-qwen3.5-4b-lora

## Resumen

`radian0523/fairy-words-qwen3.5-4b-lora` es un adaptador LoRA entrenado sobre el modelo base `Qwen/Qwen3.5-4B` para enseñar a un modelo de lenguaje una lengua construida de 82 palabras (denominada "lengua de las notas" o "palabras de hada") procedente del juego de descifrado `p-victory`. El adaptador permite traducir entre japones y esa lengua, ademas de generar respuestas en ella adoptando el rol de una hada, sin necesidad de incluir el diccionario en el prompt.

Es un proyecto individual presentado en el hackathon ShipLab (edicion de diciembre de 2026) y entrenado con la herramienta AutoScientist de Adaption Labs. Su relevancia es acotada: no es un modelo de proposito general, sino una demostracion tecnica de ajuste fino eficiente (PEFT) para adquirir un vocabulario y una gramatica artificiales muy reducidos, con una evaluacion cuantitativa publicada por el autor.

Arquitectura subyacente: la del modelo base Qwen3.5-4B (no detallada en la informacion disponible). Tamano del adaptador: el repositorio ocupa 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre Qwen/Qwen3.5-4B; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-4B tiene 4.000 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Japones (`ja`) y la lengua construida de 82 palabras del juego p-victory |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se ha entrenado con LoRA de rango 64, alpha 128 y dropout 0,05, durante 4 epocas con una tasa de aprendizaje de 2e-4. El conjunto de datos consta de 12.537 lineas: 8.056 de japones a la lengua construida, 3.773 en sentido inverso y 708 de respuestas de la hada. Los ejemplos y traducciones fueron generados con Claude y se filtraron mecanicamente las lineas que contenian palabras ausentes del diccionario.

El vocabulario (82 palabras) y las reglas de orden de palabras se derivaron de las 108 frases del cuaderno del juego; esas 108 frases no se incluyeron en el entrenamiento, lo que permite usarlas como conjunto de evaluacion. La lengua construida carece de particulas y de flexiones: el significado se construye unicamente mediante el orden de palabras. El texto se escribe con una correspondencia de un caracter por silaba (por ejemplo, "ella" = `teyune`, "salvar" = `tekahone`); la tabla de correspondencia con el codigo de caracteres del juego esta en `lang/lang.py` del repositorio del autor.

## Capacidades

- Traduccion de japones a la lengua construida de 82 palabras mediante la instruccion `次の日本語の文を、ノートの言語に直してください。`
- Traduccion inversa de la lengua construida a japones mediante `次のノートの言語の文を、日本語に訳してください。`
- Generacion de respuestas en la lengua construida adoptando el papel de una hada, mediante `あなたは、ノートの言語しか話さない妖精です。次の話しかけに、ノートの言語で返事をしてください。`
- Salida estructurada en tres bloques: traduccion, respuesta y desglose de correspondencias palabra a palabra.
- Funcionamiento sin diccionario en el prompt: el conocimiento de la lengua queda absorbido en los pesos del adaptador.
- Generacion de texto conversacional (pipeline `text-generation`).
- No se documentan capacidades de razonamiento general, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Traduccion japones a lengua construida dentro de herramientas de fans: el adaptador permite convertir frases japonesas a la lengua del juego sin construir un traductor basado en reglas ni inyectar el diccionario en cada peticion.
- Traduccion inversa para descifrado asistido: a partir de textos en la lengua construida (por ejemplo, notas o mensajes encontrados en el juego), el modelo devuelve la version japonesa y un desglose de palabras, util para guias y wikis.
- Generacion de dialogos de personaje: el modo "hada" produce respuestas en la lengua construida para NPCs o contenido narrativo, manteniendo la coherencia de estilo.
- Creacion de material didactico sobre lenguas construidas: el desglose palabra a palabra de la salida sirve para generar ejercicios y glosarios de forma semiautomatica.
- Prototipado de investigacion en adquisicion de vocabulario artificial: el caso sirve como referencia reproducible de hasta que punto un LoRA pequeno puede interiorizar un lexico de 82 palabras y reglas de orden sin ejemplos de diccionario en inferencia.
- Evaluacion comparativa de tecnicas PEFT: el autor publica metricas antes y despues del ajuste, lo que permite usar el adaptador como punto de comparacion frente a otras estrategias de ajuste.
- Integracion en un asistente de chat con `apply_chat_template`: el adaptador se carga sobre el modelo base y responde en el formato conversacional de Qwen con `enable_thinking=False`.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre dos conjuntos de 30 preguntas cada uno: combinaciones de palabras no vistas en entrenamiento y frases reales del cuaderno. La correccion se realizo mecanicamente contra el diccionario.

| Configuracion | Escritura: solapamiento de palabras (F1) | Frases reales del cuaderno: significado | Respuesta: solo palabras del diccionario |
|---|---|---|---|
| Modelo base con diccionario y gramatica en el prompt | 0,33 | 85% | 30% |
| Adaptador LoRA (sin diccionario en el prompt) | 0,96 | 99% | 100% |

Tasa de victoria frente al modelo base (metrica de Adaption): 0,92.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB; el consumo de VRAM lo determina el modelo base Qwen3.5-4B (4.000 millones de parametros).
- En fp16, el modelo base requiere aproximadamente 8-9 GB de VRAM solo para los pesos, mas la memoria de activaciones y la cache KV; en cuantizacion de 4 bits el requisito baja a unos 3-4 GB.
- GPU recomendadas: cualquier GPU con 10 GB o mas de VRAM para fp16 (RTX 3080/4080/4090, A100, H100). En consumer GPU de 8 GB es necesario cuantizar el modelo base.
- El ejemplo de la model card usa el backend `mps` (Apple Silicon) con `dtype=torch.float16`, lo que indica que cabe en Mac con memoria unificada suficiente.
- Carga obligatoria con `AutoModelForImageTextToText`; con `AutoModelForCausalLM` los nombres de capa no coinciden y el adaptador se ignora con un aviso.
- Opciones de despliegue: `transformers` + `peft` (documentado). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; para estas habria que fusionar el adaptador con el modelo base y convertirlo al formato correspondiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA para lenguas construidas sobre modelos de 4.000 millones de parametros). Como referencia del modelo base:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| fairy-words-qwen3.5-4b-lora (este) | Adaptador LoRA sobre 4B | No disponible | Apache-2.0 | Especializado en una lengua construida de 82 palabras |
| Qwen/Qwen3.5-4B | 4B | No disponible | Apache-2.0 | Modelo base sin ajuste en la lengua construida |

## Limitaciones y advertencias

- El lexico es muy reducido (82 palabras); el autor senala que memorizarlo no es dificil, por lo que el alcance de la evaluacion es limitado.
- Las respuestas en modo hada pueden carecer de sentido.
- Las reglas de orden de palabras fueron interpretadas manualmente por el autor a partir de las frases del cuaderno, no derivadas de una especificacion formal.
- La model card advierte de que el adaptador contiene respuestas del juego y supone un spoiler para quienes vayan a jugarlo.
- Riesgo de alucinacion en traducciones fuera del dominio: no hay datos sobre el comportamiento con palabras o estructuras ausentes del vocabulario.
- El adaptador solo se ha validado con japones y la lengua construida; no se documenta soporte para otros idiomas.
- Carga delicada: usar `AutoModelForCausalLM` en lugar de `AutoModelForImageTextToText` provoca que el adaptador se ignore silenciosamente.
- Licencia Apache-2.0 en el adaptador y en el modelo base; no se documentan restricciones adicionales para uso comercial.
- El modelo se creo en diciembre de 2026 y no registra descargas ni valoraciones, por lo que no existe validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/radian0523/fairy-words-qwen3.5-4b-lora
- Repositorio del proyecto (aplicacion, datos y evaluacion): https://github.com/Radian0523/ship-lab-hackathon
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Herramienta de entrenamiento (Adaption Labs): https://adaptionlabs.ai/
