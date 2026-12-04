# zapabobouj/Memory45-Inkling-2-Mini-MemT-GGUF

## Resumen

Memory45-Inkling-2-Mini-MemT-GGUF es un adaptador de memoria episodica publicado por el usuario zapabobouj sobre el modelo base Inkling-2-Mini v3.1 (variante Unbound-Uncensored, cuantizacion IQ3_S). No se trata de un modelo de lenguaje completo, sino de un artefacto de adaptacion que combina dos mecanismos: un LoRA de rango 14 sobre la capa de salida y un adaptador propietario de tipo `memory45_memt_v1` que inyecta una matriz de memoria conversacional en el proceso de decodificacion.

El modelo resuelve un problema muy concreto: la recuperacion fiable de dos registros ficticios (codigos de recogida de paquetes para los destinatarios Velmora y Neriton) que el modelo base no conoce de forma nativa. El adaptador MemT combina las probabilidades de caracter recuperadas de la memoria con las probabilidades del siguiente token del modelo, de modo que el codigo no aparece como texto en el prompt.

Es relevante como demostracion tecnica de memorias episodicas externas acopladas a un LLM mediante LoRA activado, aunque su alcance es experimental y muy acotado: dos registros sinteticos, soporte para ingles y japones, y dependencia de un runtime especifico de llama.cpp con soporte de LoRA activado. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 14, capa de salida) + adaptador de memoria MemT (`memory45_memt_v1`) sobre Inkling-2-Mini v3.1 |
| Parametros totales | 34.406 (dato de safetensors del repo); el adaptador LoRA empaquetado ocupa 5.693.920 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en la evaluacion publicada; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ3_S en el modelo base; el adaptador se distribuye como GGUF (LoRA y MemT) |
| Idiomas soportados | ingles y japones |
| Licencia | no disponible (el repo incluye `LICENSE-inkling-template.txt` para la plantilla de chat upstream) |
| Formato de pesos | GGUF (LoRA estandar y MemT), plantilla de chat en Jinja |

## Arquitectura y entrenamiento

El artefacto no entrena un transformer desde cero: parte de Inkling-2-Mini v3.1 Unbound-Uncensored en cuantizacion IQ3_S y anade dos componentes. El primero es un LoRA de rango 14 aplicado a la capa de salida, que almacena los valores corregidos de los dos codigos de recogida; se carga con el conmutador `--lora` de llama.cpp. El segundo es un adaptador MemT de 48.768 bytes que contiene una matriz de memoria especifica de la conversacion y los tensores aprendidos para leerla y escribirla; durante la generacion, el lector combina las probabilidades de caracter recuperadas de la memoria con las probabilidades del siguiente token del modelo.

La innovacion principal es el mecanismo de recuperacion: el prompt contiene solo la pregunta y un campo de memoria vacio, y el lector MemT aporta el contenido del registro sin que el codigo aparezca como texto en el prompt. La plantilla bilingue (`chat.jinja`, 12.720 bytes) mapea peticiones reconocidas de codigo de recogida y un unico nombre registrado a la pregunta canonica, contiene alias pero no codigos, y elimina intercambios privados previos del prompt. La verificacion publicada indica que el LoRA corregido y la plantilla se reprodujeron byte a byte por el autor de la release, con hashes SHA-256 documentados. No se detalla la composicion del dataset de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Recuperacion de memoria episodica: devuelve los codigos `N6W-253` (Velmora) y `T4K-907` (Neriton) ante las preguntas canonicas en ingles.
- Soporte bilingue acotado: reconocimiento de parafrasis en ingles y preguntas en japones mediante la plantilla de chat bilingue.
- Gestion de correcciones y retiradas: la evaluacion cubre el cambio de un codigo (de `D9R-681` a `N6W-253`) y la retirada de un registro, cuyo valor esperado pasa a ser `UNKNOWN`.
- Razonamiento aritmetico y conocimiento general: heredados del modelo base, con 4/6 aciertos en la evaluacion.
- Integracion con llama.cpp: carga mediante `--lora`, con soporte de LoRA activado en la revision `33aeb17f85869279e3821f746bc645357139bc2c`.
- Modo de razonamiento desactivable: la configuracion recomendada usa `--reasoning off` y `reasoning_effort` a `none`.
- Sin soporte documentado de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Demostracion de memorias episodicas en LLM: el adaptador sirve para reproducir el experimento de inyeccion de registros sinteticos en la decodificacion, comparando el rendimiento con y sin MemT sobre el mismo modelo base.
- Investigacion sobre recuperacion fiable de datos privados: util para estudiar como un adaptador externo puede suministrar valores que el modelo no conoce sin exponerlos como texto en el prompt.
- Evaluacion de LoRA activado en llama.cpp: el par LoRA + plantilla permite validar el flujo de carga de adaptadores y la equivalencia de tokens de entrada en distintas configuraciones de servidor.
- Pruebas de correccion y retirada de registros: los escenarios de cambio de codigo y de retirada con respuesta `UNKNOWN` sirven como banco de pruebas para politicas de memoria actualizable.
- Validacion de plantillas de chat bilingues: la plantilla Jinja con alias y eliminacion de intercambios previos es un ejemplo concreto de enrutamiento de peticiones en ingles y japones.
- Referencia para integraciones con runtime propietario: el adaptador MemT y su bridge nativo documentan una via alternativa a `--lora` para inyectar memoria conversacional en el backend.

## Benchmarks y rendimiento

Los unicos datos publicados son la evaluacion de recuperacion MemT sobre cuatro preguntas retenidas acerca de dos destinatarios ficticios, con nombres en ingles y japones, tras registro, correccion y retirada de un registro. Se uso CPU con seis hilos, contexto de 512 tokens, decodificacion greedy y salida de 32 tokens.

| Configuracion | Recuperacion en japones | Recuperacion en ingles | Aritmetica y conocimiento general |
|---|---:|---:|---:|
| Inkling-2-Mini con MemT | 6/6 | 6/6 | 4/6 |
| Inkling-2-Mini solo | 1/6 | 1/6 | 4/6 |
| Qwen3.5-2B Q8_0 solo | 1/6 | 1/6 | 4/6 |

Las dos respuestas correctas de cada modelo sin adaptador corresponden a los dos casos de retirada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base en IQ3_S es de pequeno tamano y el adaptador LoRA ocupa unos 5,7 MB, por lo que la inferencia cabe en CPU.
- GPU recomendadas: no disponible; la evaluacion publicada se ejecuto en CPU con seis hilos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo base y del adaptador, aunque no se documenta una configuracion concreta.
- Opciones de despliegue: llama.cpp con soporte de LoRA activado (`llama-server --lora`); para la edicion MemT se requiere el lector Memory45, su bridge nativo (`memory45_memt_bridge.dll`) y los backends de llama.cpp.
- Latencia y throughput: no disponibles; la unica referencia es la configuracion de evaluacion (seis hilos de CPU, contexto de 512 tokens, 32 tokens de salida).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recuperacion (en / ja) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Memory45-Inkling-2-Mini-MemT | 34.406 (adaptador) | 512 tokens en evaluacion | 6/6 / 6/6 | no disponible | Hugging Face, 0 descargas |
| Inkling-2-Mini v3.1 (base) | no disponible | no disponible | 1/6 / 1/6 | no disponible | Hugging Face |
| Qwen3.5-2B Q8_0 | 2B | no disponible | 1/6 / 1/6 | no disponible | Hugging Face |

La comparativa se limita a la tarea de recuperacion de memoria evaluada por el autor; no hay datos de rendimiento general comparables entre los tres modelos en la informacion disponible.

## Limitaciones y advertencias

- Alcance experimental muy reducido: solo dos registros ficticios y cuatro preguntas retenidas; no es un modelo de proposito general.
- Dependencia de un runtime especifico: requiere una build de llama.cpp con soporte de LoRA activado (revision `33aeb17f...`) y, para la edicion MemT, un lector y un bridge nativo suministrados por separado.
- La edicion MemT no funciona con el conmutador `--lora` estandar; solo la edicion LoRA es compatible con llama.cpp convencional.
- Riesgo de alucinacion en consultas fuera del dominio registrado: el modelo base puede responder con valores no validos si la pregunta no coincide con los patrones reconocidos.
- Limitacion idiomatica: solo ingles y japones; el acceso directo a tokens sin plantilla evita el enrutamiento y puede devolver resultados incorrectos.
- Restricciones de licencia: la licencia del adaptador no esta disponible; la plantilla de chat upstream tiene su propia licencia incluida en el repo, lo que condiciona el uso comercial.
- Sin datos de sesgos conocidos ni de robustez fuera de los escenarios evaluados; el modelo base es una variante "uncensored", lo que puede implicar menor filtrado de contenido.
- El repositorio no registra descargas ni likes, y el tamano indicado es 0.0 GB, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zapabobouj/Memory45-Inkling-2-Mini-MemT-GGUF
- Modelo base Inkling-2-Mini v3.1 IQ3_S: https://huggingface.co/Abiray/Inkling-2-Mini-Unbound-Uncensored-v3.1-GSQ-RCO-GGUF
- Plantilla de chat upstream de Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/chat_template.jinja
- LoRA estandar: https://huggingface.co/zapabobouj/Memory45-Inkling-2-Mini-MemT-GGUF/blob/main/standard-lora/memory45-corrected.gguf
- Plantilla de chat bilingue: https://huggingface.co/zapabobouj/Memory45-Inkling-2-Mini-MemT-GGUF/blob/main/standard-lora/chat.jinja
- Licencia de la plantilla upstream: https://huggingface.co/zapabobouj/Memory45-Inkling-2-Mini-MemT-GGUF/blob/main/standard-lora/LICENSE-inkling-template.txt
