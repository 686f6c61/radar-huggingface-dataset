# SuperGoatScriptGuy/Mnemonic

## Resumen

Mnemonic es una familia de modelos de lenguaje de tipo chat de pequeno tamano (126M, 300M y 755M parametros) desarrollada por SuperGoatScriptGuy. Su particularidad no reside en la arquitectura, que es un decoder transformer estilo Llama convencional, sino en la implementacion: todo el stack (pipeline de datos, tokenizador, entrenamiento en GPU, cuantizacion e inferencia) esta escrito a mano en ensamblador x86-64 en CPU, PTX en GPU y WebAssembly en el navegador. Los pesos se distribuyen en un formato propio llamado `.mnm`, no en safetensors ni GGUF, aunque existen builds GGUF para llama.cpp y Ollama.

La familia se entrena desde cero sobre FineWeb-Edu: el 755M consume 15B tokens, el 300M 10B tokens y el 126M 5B tokens, todos con contexto de 2048 tokens (1024 en el 126M) y un vocabulario BPE byte-level de 32768 entradas. El entrenamiento completo del modelo mayor se realizo en una unica RTX 5070 Ti domestica en unos 8,3 dias, gracias al uso de matmuls en MXFP8 y momentos de AdamW en bf16 para ajustar el modelo a 16 GB de VRAM.

Ademas, se publica Mnemonic Math, un modelo derivado del 300M especializado exclusivamente en aritmetica y algebra elemental, afinado sobre unos 22 millones de problemas generados (4,6B tokens) resueltos paso a paso en 38 categorias. Es un proyecto de caracter divulgativo y experimental mas que un modelo de produccion: sus propios autores advierten de que los modelos de chat son pequenos y cometen errores con seguridad, especialmente en fechas y numeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer estilo Llama (RoPE, RMSNorm, SwiGLU, grouped-query attention, embeddings atados, sin biases) |
| Parametros totales | 755M / 300M / 126M (tres variantes); Mnemonic Math deriva del 300M |
| Parametros activos | No aplica (modelos densos, no MoE) |
| Longitud de contexto | 2048 tokens (755M y 300M); 1024 tokens (126M) |
| Tipos de cuantizacion | int8 con una escala por fila; int4 con una escala por grupo de 32 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | `.mnm` (formato propio: cabecera de 4 KB + tensores); builds GGUF para llama.cpp y Ollama |
| Vocabulario | BPE byte-level, 32768 tokens |
| Capas / d_model / cabezas Q-KV / FFN | 755M: 28 / 1536 / 24-8 / 4096; 300M: 24 / 1024 / 16-4 / 2816; 126M: 16 / 768 / 12-4 / 2048 |
| Tamano de los ficheros | 755M: 722 MB (q8), 450 MB (q4); 300M: 291 MB (q8), 181 MB (q4); 126M: 121 MB (q8), 75 MB (q4) |

## Arquitectura y entrenamiento

Los tres modelos son decoders transformer densos con las elecciones habituales de la familia Llama: normalizacion RMSNorm, activacion SwiGLU, atencion con query grouping (24 cabezas de query y 8 de key-value en el 755M; 16 y 4 en el 300M; 12 y 4 en el 126M), embeddings atados y ausencia de terminos de bias. El tokenizador es un BPE byte-level de 32768 entradas entrenado por el autor. La innovacion tecnica no esta en el diseno del modelo sino en la implementacion: kernels de matmul escritos a mano en PTX para GPU y en x86-64 para CPU, con un motor de inferencia en WebAssembly para el navegador.

El preentrenamiento usa FineWeb-Edu: 15B tokens para el 755M, 10B tokens para el 300M y 5B tokens para el 126M. El 755M se entreno con matmuls en MXFP8 (flotantes de 8 bits con escala compartida por bloque de 32) y momentos de AdamW en bf16, lo que permitio ajustarlo a los 16 GB de una RTX 5070 Ti en aproximadamente 8,3 dias; la perdida de validacion final fue de 2,63 frente a 2,84 del 300M sobre el mismo texto. Tras el preentrenamiento, los tres modelos pasan por un unico pase de ajuste fino para chat sobre smol-smoltalk mas un conjunto de identidad, a contexto 2048 en el 755M y el 300M (5,1 y 3,4 horas respectivamente). El 126M alcanza una perdida de validacion de 3,10 tras 19 horas de preentrenamiento.

Mnemonic Math parte del 300M y se afina sobre aproximadamente 22 millones de problemas generados (4,6B tokens, unas 40 horas) resueltos paso a paso en 38 categorias: aritmetica en columna y division larga, fracciones, decimales, porcentajes, razones, potencias, raices cuadradas, factorizacion en primos, MCD y MCM, orden de operaciones, ecuaciones lineales y cuadraticas, sistemas, inecuaciones, valor absoluto, expansion y factorizacion, division de polinomios, rectas, sucesiones, estadistica, geometria, conversiones de unidades, dinero, probabilidad, logaritmos, derivadas de polinomios y problemas de enunciado.

## Capacidades

- Generacion de texto conversacional en ingles, con ajuste especifico para chat.
- Razonamiento aritmetico basico en las variantes de chat; el modelo Mnemonic Math esta especializado en 38 tipos de problemas matematicos paso a paso.
- Resolucion de operaciones aritmeticas, algebra elemental, geometria, estadistica, probabilidad, porcentajes, conversiones de unidades y problemas de dinero.
- Inferencia en CPU x86-64, GPU (PTX) y navegador (WebAssembly) mediante los motores del repositorio.
- Despliegue via Ollama y llama.cpp con los builds GGUF publicados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del paso a paso del modelo de matematicas.
- Capacidad multilingue limitada al ingles.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Demostracion educativa de un stack completo de LLM en ensamblador: util para cursos y talleres donde se quiera mostrar como se implementa un pipeline desde el tokenizador hasta la inferencia sin dependencias de frameworks de alto nivel.
- Inferencia en el navegador: el motor WebAssembly permite ejecutar el modelo de 126M o 300M en una pagina web sin backend, adecuado para demos interactivas y prototipos de chat offline.
- Despliegue en hardware muy limitado: los ficheros q4 de 75 MB (126M) y 181 MB (300M) caben en dispositivos con poca memoria, lo que permite experimentar con generacion de texto en entornos embebidos o contenedores minimos.
- Practica de matematicas escolares: Mnemonic Math resuelve problemas de aritmetica, algebra y geometria paso a paso, con un 99,6% de acierto en 3085 problemas retenidos, lo que lo hace util como corrector o generador de soluciones en una aplicacion de tutorizacion acotada a sus 38 categorias.
- Prototipado rapido de asistentes conversacionales en ingles: el ajuste sobre smol-smoltalk permite montar un chatbot de bajo coste para pruebas de concepto donde la calidad no sea critica.
- Investigacion sobre cuantizacion: la publicacion de variantes int8 e int4 con esquemas de escala distintos (por fila y por grupo de 32) permite comparar el impacto de la cuantizacion en un modelo entrenado desde cero.
- Evaluacion de formatos propietarios: el formato `.mnm` y sus motores sirven como caso de estudio para quienes disenen formatos de pesos alternativos a safetensors o GGUF.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Solo se reportan perdidas de validacion y la evaluacion propia de Mnemonic Math:

| Metrica | Resultado |
|---|---|
| Perdida de validacion, 755M (FineWeb-Edu) | 2,63 |
| Perdida de validacion, 300M (FineWeb-Edu) | 2,84 |
| Perdida de validacion, 126M | 3,10 |
| Mnemonic Math, problemas retenidos | 99,6% (3085 problemas; casi todos los fallos son de enunciado, no de calculo) |
| Mnemonic Math, 7 categorias mas recientes | 697 de 700 |
| Mnemonic Math, preguntas escritas de forma natural | 196 de 201 |
| Mnemonic Math int4, problemas retenidos | Mismo resultado que int8 |
| Mnemonic Math int4, preguntas escritas | 198 de 201 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el 755M en q8 ocupa 722 MB de pesos y en q4 450 MB; el 300M, 291 MB y 181 MB; el 126M, 121 MB y 75 MB. A esto hay que sumar la memoria del contexto (2048 tokens) y el overhead del motor, por lo que en la practica basta con menos de 2 GB para el 755M en q8.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el autor entreno el 755M en una RTX 5070 Ti de 16 GB. Para inferencia no se requiere hardware de datacenter.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas, e incluso en iGPU con memoria compartida.
- Opciones de despliegue: motores propios del repositorio (`chat/engine.asm` en CPU x86-64, `site/engine.wat` en WebAssembly), llama.cpp y Ollama mediante los builds GGUF (`ollama run supergoatscriptguy/mnemonic`, con las etiquetas `300m`, `126m` y `math`). No se documenta soporte para vLLM ni TGI.
- Latencia y throughput: no disponibles. El autor solo indica que el ajuste fino de chat del 755M tardo 5,1 horas y el preentrenamiento 8,3 dias en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mnemonic 755M | 755M | 2048 | No disponible | `.mnm`, GGUF | Stack completo en ensamblador; entrenado en una GPU domestica |
| SmolLM2-360M (HuggingFaceTB) | 360M | 8192 | Apache 2.0 | safetensors, GGUF | Referencia habitual para modelos pequenos de chat en ingles |
| Qwen2.5-0.5B | 500M | 32768 | Apache 2.0 | safetensors, GGUF | Modelo pequeno multilingue con contexto largo |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | safetensors, GGUF | Modelo de 1B entrenado sobre 3T tokens |

La comparacion cuantitativa de rendimiento no es posible porque Mnemonic no publica benchmarks estandar. Frente a SmolLM2-360M, Qwen2.5-0.5B o TinyLlama-1.1B, las diferencias principales son la licencia (no declarada en Mnemonic), el contexto (2048 frente a 8192-32768) y el idioma (solo ingles). La ventaja de Mnemonic es la portabilidad del stack y la posibilidad de ejecutarlo en entornos sin frameworks de ML.

## Limitaciones y advertencias

- Los modelos de chat son pequenos y cometen errores con seguridad, especialmente con fechas y numeros, segun advierte el propio autor.
- Rendimiento debil en matematicas en las variantes de chat; solo Mnemonic Math esta especializado, y exclusivamente en sus 38 categorias.
- Pierden el hilo en conversaciones largas, incluso dentro de su ventana de 2048 tokens.
- Solo soportan ingles.
- La licencia no esta declarada, lo que impide determinar si el uso comercial esta permitido; hay que contactar con el autor antes de usarlo en produccion.
- El formato `.mnm` es propietario y no es un checkpoint de transformers; requiere los motores del repositorio o los builds GGUF.
- Mnemonic Math no sirve para tareas fuera de su dominio: es un modelo de proposito unico.
- No hay datos publicados sobre sesgos, alucinacion medida ni evaluaciones de seguridad.
- El proyecto tiene un unico autor, cero descargas en el momento de la consulta y una unica marca de like, por lo que no cuenta con validacion de la comunidad.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SuperGoatScriptGuy/Mnemonic
- Repositorio de codigo: https://github.com/Supergoatscriptguy/Mnemonic
- Ollama (755M): `ollama run supergoatscriptguy/mnemonic`
- Ollama (300M): `ollama run supergoatscriptguy/mnemonic:300m`
- Ollama (126M): `ollama run supergoatscriptguy/mnemonic:126m`
- Ollama (matematicas): `ollama run supergoatscriptguy/mnemonic:math`
