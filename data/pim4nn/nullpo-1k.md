# Pim4nn/NullPo-1K

## Resumen

NullPo-1K es un modelo de lenguaje experimental y de tamano extremadamente reducido publicado por el usuario Pim4nn en Hugging Face. Se presenta como un modelo compatible con la arquitectura LLaMA pero con tan solo 600 parametros totales, una sola capa de transformer, dimension de embedding de 8, una cabeza de atencion y un vocabulario de 8 tokens. Su proposito declarado es unico y deliberadamente absurdo: responder a la entrada "ぬるぽ" con "がっ", un conocido juego de palabras japones (gyaru-moji / oyaji-gag) sin ninguna utilidad practica.

El modelo no ha sido entrenado mediante descenso de gradiente ni con ningun corpus de datos: sus pesos han sido disenados a mano y serializados en formato GGUF. La clasificacion de la entrada se delega a una plantilla de chat Jinja, mientras que la red neuronal (con pesos de atencion y feed-forward a cero y conexiones residuales disenadas manualmente) implementa transiciones deterministas de token bajo decodificacion voraz. Cualquier entrada que no sea "ぬるぽ" produce una respuesta de fallback fija en japones que insta al usuario a buscar por su cuenta o a usar otra IA.

Su relevancia es exclusivamente divulgativa, educativa y humoristica: demuestra que es posible construir y ejecutar un archivo GGUF valido con llama.cpp en hardware muy modesto (incluido Android via Termux) sin dependencias de PyTorch ni NumPy, y sirve como curiosidad tecnica sobre el formato GGUF y la serializacion binaria de pesos. No debe evaluarse como un modelo de lenguaje funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaMA (compatible), 1 capa de transformer |
| Parametros totales | 600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | FP32 (unico formato publicado; F32 en GGUF) |
| Idiomas soportados | japones (ja) |
| Licencia | no disponible |
| Formato de pesos | GGUF (tamano del archivo: 4.544 bytes) |

Otros datos tecnicos declarados por el autor: dimension de embedding 8, 1 cabeza de atencion, vocabulario de 8 tokens, precision FP32, tiempo de entrenamiento 0 segundos, sin dataset de entrenamiento y sin dependencias externas de build.

## Arquitectura y entrenamiento

NullPo-1K emplea una arquitectura compatible con LLaMA de una sola capa, con dimension de embedding 8, una cabeza de atencion y un vocabulario de 8 tokens. No obstante, no es un modelo entrenado en el sentido convencional: los pesos de atencion y de la red feed-forward estan a cero, y el comportamiento se implementa mediante conexiones residuales y pesos de salida disenados manualmente que producen transiciones deterministas de token bajo decodificacion voraz (greedy). La respuesta de fallback completa esta representada por un unico token del vocabulario.

El sistema combina tres piezas: una plantilla de chat Jinja que clasifica la entrada del usuario, un tokenizador personalizado de solo ocho tokens y la red neuronal compatible con LLaMA que genera la respuesta correspondiente. No hubo entrenamiento, ni RLHF, ni DPO, ni corpus de datos. El modelo puede regenerarse desde cero usando unicamente la biblioteca estandar de Python (`build.py`), con soporte para `uv`, o restaurarse el binario GGUF original mediante un script de shell (`create.sh`). El SHA-256 del GGUF original es `972d6384e5c12cd805b0f1f8210f297f4cd263263ba2228652255b5e281cb5a9`.

## Capacidades

- Generacion de texto: unicamente dos respuestas posibles segun la clasificacion de la entrada ("がっ" ante "ぬるぽ" y una frase de fallback fija en japones para cualquier otra entrada).
- No realiza razonamiento, codigo, matematicas, resumen de documentos ni comprension de lenguaje natural; el autor lo declara explicitamente como decisiones de diseno intencionadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al japones (etiqueta de idioma ja); la respuesta de fallback esta en japones.
- Capacidades especiales: ninguna (sin modo thinking, sin vision, sin audio). La unica "capacidad" destacable es la respuesta determinista al estimulo "ぬるぽ".
- Conversacion multi-turno: el autor indica que pasa las pruebas de compatibilidad, aunque sin capacidades conversacionales reales.

## Casos de uso

- Demostracion educativa del formato GGUF: sirve para ilustrar como se serializa un archivo GGUF valido y como lo carga llama.cpp, con un binario de apenas 4.544 bytes que se puede inspeccionar byte a byte.
- Prueba de humo de instalaciones de llama.cpp: al ser un modelo minusculo y determinista con temperatura 0, permite verificar rapidamente que una compilacion de llama.cpp funciona antes de desplegar modelos mayores.
- Ejecucion en dispositivos muy limitados: se ha probado en Android via Termux y en Linux (CachyOS), sin GPU ni dependencias de PyTorch o NumPy, lo que lo hace util como ejemplo de inferencia completamente offline en hardware minimo.
- Docencia sobre plantillas de chat Jinja: su plantilla clasifica la entrada antes de la inferencia, por lo que puede usarse como ejemplo didactico de interaccion entre plantilla, tokenizador y red.
- Reproducibilidad y construccion desde cero: el script `build.py` (solo biblioteca estandar de Python) permite reproducir el modelo, lo que resulta util como ejercicio de ingenieria de serializacion binaria y verificacion de hashes.
- Broma interna o easter egg en proyectos: puede integrarse como respuesta comica a una palabra clave concreta en un bot o demo, dado su coste computacional practicamente nulo.
- Benchmark informal de velocidad de tokenizacion/inferencia extrema: el autor reporta velocidades de hasta 15.873 tok/s en Linux, utiles solo como curiosidad, no como metrica estandarizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta mediciones de velocidad de generacion observadas para salidas extremadamente cortas con su tokenizador personalizado, que no constituyen benchmarks estandarizados:

| Plataforma | Velocidad pico observada |
|---|---:|
| Android / Termux | 1.474,9 tok/s |
| Linux / CachyOS | 15.873,0 tok/s |

Pruebas de compatibilidad declaradas (Android y Linux): carga del modelo, respuesta NullPo, respuesta de fallback y conversacion multi-turno, todas con resultado "Pass".

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo pesa 4.544 bytes en FP32 y no requiere GPU.
- GPU recomendadas: ninguna; funciona en CPU. Cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU consumer e incluso en dispositivos moviles (probado en Android/Termux).
- Opciones de despliegue: llama.cpp (`llama-cli -m NullPo-1K-F32.gguf --temp 0`); en Android/Termux mediante `pkg install llama-cpp`. No se mencionan vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: el autor reporta hasta 1.474,9 tok/s en Android/Termux y 15.873,0 tok/s en Linux/CachyOS, medidas sobre salidas muy cortas y con tokenizador personalizado; no son cifras comparables a benchmarks estandarizados.
- Se recomienda temperatura 0 para comportamiento determinista; con temperatura distinta de cero pueden aparecer respuestas inesperadas.

## Comparativa con modelos similares

No disponible. NullPo-1K no tiene equivalentes reales en la categoria de modelos de lenguaje de proposito general: con 600 parametros y un vocabulario de 8 tokens no es funcionalmente comparable a ningun modelo de texto convencional, ni siquiera a modelos diminutos como TinyLlama o modelos de juguete tipo Karpathy's micrograd/minGPT, que si se entrenan con datos. Se trata de una pieza de arte tecnico y no de un modelo evaluable por parametros, contexto o rendimiento en tareas.

## Limitaciones y advertencias

- No puede responder preguntas, escribir codigo, razonar, resumir documentos ni comprender lenguaje natural; son limitaciones intencionadas segun el autor.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero con temperatura distinta de cero puede producir respuestas inesperadas (el propio autor documenta un caso en la captura de Linux).
- Vocabulario de solo 8 tokens y contexto de 128 tokens: cualquier uso fuera del par estimulo-respuesta disenado es inviable.
- Idioma limitado al japones; la respuesta de fallback esta en japones y no hay soporte multilingue.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; tratarlo como no apto para produccion hasta verificar la licencia con el autor.
- Proyecto experimental, educativo y humoristico; el autor lo declara explicitamente no apto como asistente de IA de proposito general.
- Sin mantenimiento ni garantias: repositorio con 0 descargas y 0 likes en el momento de la consulta; fecha de creacion y actualizacion en diciembre de 2026.
- No usar como componente de sistemas en produccion ni como sustituto de un modelo real en pipelines de atencion al cliente, generacion de codigo o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Pim4nn/NullPo-1K
- Repositorio llama.cpp (motor de inferencia recomendado): https://github.com/ggml-org/llama.cpp
- Documentacion del formato GGUF: https://github.com/ggml-org/ggml/blob/master/docs/gguf.md
- Termux (Android): https://termux.dev/
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios propios ni demos adicionales del autor.
