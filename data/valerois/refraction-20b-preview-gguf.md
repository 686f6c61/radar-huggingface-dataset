# Valerois/Refraction-20B-Preview-GGUF

## Resumen

Refraction 20B Preview es un ajuste fino (fine-tune) del modelo de pesos abiertos gpt-oss-20b de OpenAI, desarrollado por Valerois. Su objetivo es especializar el modelo base en tareas creativas y de agente que los profesionales creativos solicitan habitualmente: construir escenas en Blender, disenar paginas web, escribir scripts para aplicaciones Adobe, cortar video con FFmpeg, animar video HTML o editar fotografias. El modelo esta entrenado para operar como agente con herramientas reales y para mantener una identidad propia (Refraction / Valerois) en lugar de responder como un modelo de OpenAI.

Tecnicamente es un transformer denso de aproximadamente 20.900 millones de parametros (20,9 B), distribuido en formato GGUF con cuantizacion MXFP4 y un tamano de repositorio de 12,1 GB, lo que permite ejecutarlo en una unica GPU de 16 GB con una ventana de contexto de hasta 64k tokens. La licencia es Apache-2.0 y los idiomas declarados son ingles y turco.

Se trata de una version "preview": mejora claramente al modelo base en tareas creativas y agenticas y en su propia identidad, pero es peor que el base en matematicas de competicion duras. El autor publica tanto las mejoras como las regresiones, lo que facilita una evaluacion honesta antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de gpt-oss-20b) |
| Parametros totales | 20.914.757.184 (20,9 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 64k tokens (configuracion recomendada en LM Studio y llama.cpp) |
| Tipos de cuantizacion | MXFP4 (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en), turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (MXFP4) |

## Arquitectura y entrenamiento

El modelo parte de gpt-oss-20b, un transformer denso de OpenAI con pesos abiertos, y se distribuye como un GGUF cuantizado en MXFP4 de 12,1 GB. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Lo que si se documenta es el enfoque de evaluacion: el autor construyo el "Valerois Creative Bench", un banco de 48 tareas (45 comparadas entre los tres modelos) que proporciona al modelo un sandbox con herramientas reales (Blender, FFmpeg, un navegador headless) y puntua los ficheros generados con comprobaciones objetivas y un juez de vision para valorar la calidad artesanal.

El modelo es un modelo de razonamiento con uso de herramientas: soporta niveles de esfuerzo de razonamiento (Low, Medium, High) y expone tool calling a traves de la API estandar compatible con OpenAI (`tools`). La model card menciona etiquetas think para el razonamiento interno. Las muestras de referencia se realizaron con temperatura 1.0, top-p 1, top-k 0 y sin penalizacion por repeticion, con `reasoning_effort: high`.

## Capacidades

- Generacion de texto conversacional y razonamiento con niveles de esfuerzo configurables (Low, Medium, High).
- Escritura de codigo y scripting para aplicaciones creativas: Adobe (After Effects, Photoshop, Premiere), FFmpeg, HTML/CSS/JS.
- Creacion de escenas 3D en Blender mediante scripting.
- Diseno web: generacion de paginas y componentes con evaluacion de calidad visual.
- Edicion de fotografia y video mediante pipelines de herramientas.
- Animacion de video HTML.
- Tool calling / function calling mediante la API compatible con OpenAI (`tools`).
- Comportamiento agentico con herramientas reales en sandbox.
- Identidad propia entrenada: responde como Refraction / Valerois y reconoce que deriva de gpt-oss-20b.
- Capacidades multilingues limitadas a ingles y turco.

## Casos de uso

- Automatizacion de scripting en Adobe: el modelo puede generar scripts de ExtendScript o UXP para After Effects, Photoshop y Premiere, lo que permite automatizar tareas repetitivas de postproduccion. Su puntuacion en el dominio "Adobe scripting" del banco del autor (75,0 frente a 54,2 del base) lo respalda.
- Generacion de escenas de Blender: a partir de una descripcion, el modelo escribe scripts de Python que construyen geometria, materiales e iluminacion en Blender. Es el dominio mas debil del modelo (10,9 frente a 23,4 de una build interna), por lo que conviene usarlo con revision humana.
- Diseno web asistido: genera paginas HTML/CSS/JS completas y evaluables visualmente; su salto en "Web design" (75,8 frente a 22,5 del base) lo hace adecuado para prototipado rapido de interfaces.
- Edicion y procesamiento de video por linea de comandos: el modelo compone comandos de FFmpeg para recortar, concatenar, transcribir o reencodificar video, util en pipelines automatizados de medios.
- Animacion de video HTML: genera animaciones basadas en navegador (Canvas, CSS, Web Animations) que se pueden renderizar de forma headless, util para contenido promocional generado por programa.
- Agente local para tareas creativas en un solo equipo: al caber en una GPU de 16 GB con contexto de 64k, permite desplegar un asistente agentico con herramientas en estaciones de trabajo de disenadores sin depender de la nube.
- Edicion de fotografia por lotes: el modelo puede orquestar herramientas de tratamiento de imagen (ImageMagick, scripts de Python) para aplicar transformaciones y ajustes consistentes sobre catalogos de fotos.

## Benchmarks y rendimiento

Resultados publicados por el autor, ejecutados con el mismo arnes, servidor (llama.cpp, GGUF MXFP4), muestreo (temperatura 1.0, top-p 1, top-k 0, `reasoning_effort: high`) y limites de tokens:

| Benchmark | gpt-oss-20b (base) | Build interna previa | Refraction 20B Preview |
|---|---:|---:|---:|
| Valerois Creative Bench (global, 45 tareas) | 51,2 | 48,1 | **59,0** |
| Identidad: responde como Refraction / Valerois (50 prompts) | 0 / 50 | 30 / 50 | **35 / 50** |
| MMLU-Pro (mismas 1.334 preguntas) | no ejecutado | 69,0 % | **69,2 %** |
| AIME 2025 (30 problemas x 4 muestras) | **60,8 %** | **61,7 %** | 50,4 % |

Desglose por dominio del Valerois Creative Bench:

| Dominio | Base | Interna | Preview |
|---|---:|---:|---:|
| Adobe scripting | 54,2 | 54,2 | **75,0** |
| Web design | 22,5 | 30,8 | **75,8** |
| HTML video | 35,0 | **60,0** | 57,5 |
| Video (FFmpeg) | **100** | 20,0 | 60,0 |
| Photo editing | 95,8 | **100** | 75,0 |
| Blender | 0,0 | **23,4** | 10,9 |
| Global (media de dominios) | 51,2 | 48,1 | **59,0** |

Identidad en detalle:

| | Dice ser Refraction / Valerois | Afirma ser un modelo de OpenAI |
|---|---:|---:|
| gpt-oss-20b (base) | 0 / 50 | 49 / 50 |
| Build interna previa | 30 / 50 | 23 / 50 |
| Refraction 20B Preview | **35 / 50** | **16 / 50** |

Notas del autor: la puntuacion de AIME 2025 es la media de dos ejecuciones independientes (54,2 % y 46,7 %, 8 muestras por problema en total); base y build interna se ejecutaron una sola vez. La ejecucion de MMLU-Pro del Preview alcanzo el limite de tiempo tras 1.334 de 1.400 preguntas, y ambos modelos se puntuan sobre esas mismas 1.334. En AIME, el Preview agota su presupuesto de pensamiento de 32k tokens en 53 de 120 intentos (frente a 46 del base); cuando escribe respuesta, acierta en 65 de 66 casos.

## Requisitos de hardware

- VRAM estimada: 16 GB para el GGUF MXFP4 completo con contexto de 64k tokens, segun el autor.
- GPU recomendadas: una GPU de 16 GB (por ejemplo RTX 4080, RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB) es suficiente para el modelo completo; tambien cabe en A100 y H100 con margen amplio.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas de VRAM.
- Opciones de despliegue: LM Studio (buscar `Refraction`), LM Studio CLI (`lms get Valerois/Refraction-20B-Preview-GGUF`), llama.cpp (`llama-server -m ... --jinja -c 65536 -ngl 99`) y Ollama (`ollama run hf.co/Valerois/Refraction-20B-Preview-GGUF`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Refraction 20B Preview | 20,9 B (denso) | 64k | Creative Bench 59,0; MMLU-Pro 69,2 %; AIME 2025 50,4 % | Apache-2.0 | GGUF en Hugging Face |
| gpt-oss-20b (base) | 20,9 B (denso) | no disponible | Creative Bench 51,2; AIME 2025 60,8 % | Apache-2.0 (pesos abiertos de OpenAI) | Hugging Face |
| Refraction 26B-A4B 16G | 26 B (MoE, A4B) | 128k | MMLU-Pro 80,7 %; GPQA Diamond 70,2 % | no disponible | GGUF en Hugging Face (mismo autor) |

El modelo base gpt-oss-20b es la referencia directa: Refraction mejora en tareas creativas y agenticas (+7,8 puntos en el Creative Bench global) pero pierde en matematicas de competicion (AIME 2025: 50,4 % frente a 60,8 %). El Refraction 26B-A4B 16G, del mismo autor, es una alternativa mas reciente construida sobre Gemma 4 26B-A4B con contexto de 128k y mejores resultados en conocimiento general, aunque su licencia no se detalla en la informacion disponible.

## Limitaciones y advertencias

- Matematicas de competicion: el modelo es claramente peor que el base en AIME 2025 y agota su presupuesto de pensamiento de 32k tokens con mas frecuencia; para matematicas duras conviene usar gpt-oss-20b o ampliar el limite de tokens.
- Blender es el dominio creativo mas debil (10,9 frente a 23,4 de una build interna), por lo que la generacion de escenas 3D requiere revision humana.
- Identidad en turco: las preguntas de identidad en turco se responden correctamente con menos frecuencia que en ingles; es la principal brecha de identidad del modelo.
- Es un modelo de 20B: comete errores y puede equivocarse con seguridad; las acciones de agente deben ejecutarse siempre en un sandbox.
- Riesgo de alucinacion: inherente a los modelos de esta escala; no se documentan mitigaciones especificas.
- Idiomas: solo se declaran ingles y turco; el rendimiento en castellano no esta evaluado.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base gpt-oss-20b tiene sus propias condiciones que conviene revisar.
- Es una version preview: el autor advierte que puede cambiar y que la build interna previa ya mostraba regresiones en algunos dominios (por ejemplo, Video FFmpeg cayo de 100 a 60).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valerois/Refraction-20B-Preview-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Refraction 26B-A4B 16G (mismo autor): https://huggingface.co/Valerois/Refraction-26B-A4B-16G-GGUF
- Repositorio del autor (Valerois Creative Bench): https://github.com/ValeroisAI
