# shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF

## Resumen

Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF es un fine-tune experimental publicado por el usuario shafire sobre el modelo AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, una variante sin censura de la familia Qwen4 con arquitectura Mixture of Experts (MoE) de 35B de parametros totales y 3B activos por token. El ajuste se ha realizado con LoRA de rango 4 sobre los pesos ya cuantizados en formato GGUF (AD-IQ3_S), y los cambios aprendidos se han fusionado en el archivo final, por lo que no requiere adaptadores externos.

El objetivo declarado es servir como base para flujos de trabajo de TalkToAI Code y Agent Zero, incorporando un curriculo de investigacion sintetico (OpenZero) de 361 ejemplos. El entrenamiento fue muy ligero: 860.160 parametros entrenables, una epoca, longitud maxima de secuencia de 512 tokens y learning rate 0,0001. La validacion se limita a 12 ejemplos retenidos, con una reduccion de la log-verosimilitud negativa media de 2,923 a 1,706, una metrica que el propio autor advierte que no demuestra mejoras generales de calidad.

Se trata, por tanto, de un artefacto de investigacion mas que de un modelo listo para produccion. Su relevancia radica en mostrar el flujo de trabajo de fine-tune sobre GGUF cuantizados y en ofrecer una variante afinada para tareas de agente, pero con un alcance de evaluacion muy limitado y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, segun el modelo base) |
| Parametros totales | 56.376.690.560 (dato real de safetensors del repo; la nomenclatura del nombre indica 35B-A3B) |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre) |
| Longitud de contexto | no disponible (el entrenamiento uso secuencias de 512 tokens) |
| Tipos de cuantizacion | GGUF AD-IQ3_S (imatrix); el repo contiene un unico GGUF de ~31,3 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, una variante MoE de la familia Qwen4 con 35B de parametros totales y 3B activos por token segun su denominacion. Sobre esa base, ya cuantizada a AD-IQ3_S con imatrix, se aplico un fine-tune LoRA de rango 4, alpha 8 y learning rate 0,0001 durante una epoca sobre 361 ejemplos del curriculo OpenZero original research, con longitud maxima de secuencia de 512 tokens. Los pesos LoRA resultantes se fusionaron directamente en el GGUF, de modo que el archivo distribuido es autocontenido.

El autor indica que el entrenamiento se realizo tras un piloto de dos pasos y que el modelo conserva las instrucciones de TalkToAI / Agent Zero en su plantilla de chat. No se documentan datos sobre el numero total de tokens de entrenamiento del modelo base, la composicion del dataset original ni si hubo fases de RLHF o DPO. La validacion reportada es una prueba de humo: el archivo cargado en un servidor local compatible con Qwen devolvio una respuesta corta a traves del codigo de proveedor de TalkToAI, sin evaluacion exhaustiva de aplicacion ni de agente.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla adaptada a TalkToAI / Agent Zero.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4.
- Soporte de tool calling y function calling a traves de la aplicacion anfitriona (el modelo por si solo no ejecuta herramientas).
- Flujos de agente y razonamiento multi-paso, orientados a Agent Zero.
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no confirmado en la informacion disponible.
- Vision y audio: no disponibles.
- Guia "inspirada en computacion cuantica" de caracter experimental; el autor aclara que el modelo realiza computo clasico y no implica hardware cuantico ni ventaja cuantica verificada.

## Casos de uso

- Asistencia de codigo en local: el modelo puede integrarse en un servidor llama.cpp compatible con Qwen4 para autocompletar, explicar y refactorizar codigo, aprovechando la herencia del base Qwen4 y su plantilla orientada a TalkToAI Code.
- Agentes autonomos con Agent Zero: su plantilla de chat conserva las instrucciones de Agent Zero, lo que facilita desplegarlo como motor de razonamiento en tareas multi-paso dentro de ese framework.
- Prototipado de pipelines de agente: al ser un unico GGUF sin adaptador, permite montar rapidamente entornos de prueba con tool calling gestionado por la aplicacion anfitriona.
- Investigacion sobre fine-tune de GGUF cuantizados: sirve como referencia metodologica para estudiar LoRA de rango bajo sobre pesos ya cuantizados y fusion de adaptadores.
- Generacion de texto sin censura en entornos controlados: la base "Uncensored" permite explorar respuestas sin los filtros habituales, siempre bajo supervision y con revision de salidas.
- Despliegue en hardware con memoria limitada: la cuantizacion IQ3_S reduce el peso a ~31,3 GB, lo que permite ejecutarlo en estaciones de trabajo con suficiente RAM o VRAM, aunque con perdida de precision frente a pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la variacion de la log-verosimilitud negativa media sobre 12 ejemplos de validacion retenidos: de 2,923 en el base a 1,706 en este fine-tune. El autor advierte que esta medida de referencia no demuestra mejoras generales de calidad, fiabilidad ni velocidad.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo GGUF pesa aproximadamente 31,3 GB, por lo que se necesita al menos esa cantidad de memoria para cargarlo, mas margen para el contexto y el runtime.
- GPU recomendadas: no especificadas en la informacion; por tamano, requiere GPUs de gama alta con 32 GB o mas de VRAM (por ejemplo, A100 40/80 GB, H100) o configuraciones multi-GPU.
- GPU de consumo: no cabe en GPUs consumer de 24 GB o menos sin offloading a RAM del sistema; puede ejecutarse con llama.cpp repartiendo capas entre GPU y CPU.
- Opciones de despliegue: llama.cpp (runtime compatible con Qwen4), servidor local compatible con Qwen, y potencialmente otros backends que acepten GGUF. No se confirma soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; dependen del hardware y del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF (este) | 35B totales / 3B activos (56,4B en safetensors) | no disponible | Apache 2.0 | GGUF IQ3_S | Fine-tune LoRA experimental, evaluacion minima |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (base) | 35B totales / 3B activos | no disponible | no disponible | GGUF | Modelo base sin el fine-tune de investigacion |
| Qwen4-35B-A3B (familia original) | 35B totales / 3B activos | no disponible | no disponible | safetensors, GGUF | Modelo original de la familia, sin variante uncensored |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio autor recomienda revisar salidas importantes y el codigo y las acciones de herramientas generadas.
- Evaluacion muy limitada: solo 12 ejemplos de validacion y una prueba de humo; el split de evaluacion congelado no se ha evaluado.
- Curriculo sintetico: los datos de entrenamiento pueden contener errores.
- Contexto de entrenamiento corto (512 tokens), lo que puede limitar el rendimiento en tareas que requieran contexto largo.
- Alucinacion: riesgo inherente a los modelos de lenguaje, no mitigado de forma especifica en este fine-tune.
- Sesgos: no documentados; la variante "Uncensored" del base puede producir contenido sin filtros, con implicaciones eticas y de seguridad.
- Tool calling: requiere una aplicacion anfitriona; el modelo no ejecuta herramientas por si mismo.
- La guia "inspirada en computacion cuantica" es experimental y no implica computo cuantico real.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de calidad ni de idoneidad para produccion.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equilibrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Curriculo OpenZero original research: https://github.com/ResearchForumOnline/research-datasets/blob/main/cards/openzero-original-research-v1.md
