# yoshio-aono/a-gpt

## Resumen

A-GPT es un proyecto educativo de código abierto desarrollado por yoshio-aono que documenta la construccion de un modelo de lenguaje desde cero. No se trata de un unico modelo, sino de una familia de diez modelos de complejidad creciente, desde uno con solo 1.361 pesos hasta el modelo 10, con aproximadamente 1.070 millones de parametros. El objetivo declarado es comprender el funcionamiento interno de un LLM construyendo manualmente el transformer, el tokenizador BPE y el bucle de entrenamiento, sin recurrir a librerias de terceros.

El repositorio de Hugging Face aloja unicamente los pesos de los modelos 6 a 10 (los modelos 1 a 5 residen en GitHub), por un total de 6,0 GB. El modelo de mayor tamano, model10, emplea una arquitectura transformer Pre-LN de 2.048 dimensiones, 20 capas y 16 cabezas de atencion, con una ventana de contexto de 1.024 tokens y un vocabulario de 32.000 tokens. Los pesos estan en formato NumPy `.npz` (float16), lo que implica que no es compatible directamente con Transformers, vLLM ni llama.cpp.

El modelo esta entrenado exclusivamente en japones y se posiciona explicitamente como material didactico, no como herramienta de produccion. El autor advierte que el modelo genera texto que "parece japones" pero cuya correccion factual no esta garantizada. Es relevante ahora como ejemplo reproducible de ingenieria de LLM de bajo nivel y como recurso pedagogico para investigadores y desarrolladores que quieran entender cada componente de un transformer sin abstracciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Pre-LN, posiciones sin/cos, ReLU, weight tying, LayerNorm con pesos |
| Parametros totales | Modelo 10: 1.072.573.696; modelo 9: 335.013.120; modelo 8: 109.627.136; modelo 7: 41.619.712; modelo 6: 16.798.336 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Modelo 10: 1.024 tokens; modelo 9: 1.024; modelo 8: 1.024; modelo 7: 512; modelo 6: 128 (256 en version chat) |
| Tipos de cuantizacion | No disponible (pesos en float16; no se documentan esquemas de cuantizacion) |
| Idiomas soportados | Japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | NumPy `.npz` (float16); tokenizador BPE en `bpe.json` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only Pre-LN con normalizacion de capas, codificacion posicional sinusoidal (sin/cos), activacion ReLU, embedding escalado por raiz de la dimension y pesos compartidos entre la capa de embedding y la de salida. El tokenizador es un BPE implementado manualmente y guardado en `models/<modelo>/bpe.json`. Las dimensiones del modelo 10 son 2.048 de dimension oculta, 20 capas y 16 cabezas de atencion, con vocabulario de 32.000 tokens.

El entrenamiento combina tres fuentes: obras de dominio publico de Aozora Bunko, Wikipedia en japones (CC BY-SA 4.0) y la porcion japonesa de FineWeb-2 (ODC-BY). El modelo 8 se entreno con aproximadamente 2.200 millones de tokens durante unas 26 horas en GPU de Mac (MLX); el modelo 9 con unos 6.700 millones de tokens durante aproximadamente 9,5 dias; y el modelo 10 con unos 21.500 millones de tokens durante unas 43 horas en una NVIDIA B200 con PyTorch. Las versiones "chat" se ajustaron con instrucciones conversacionales a partir de `kunishou/databricks-dolly-15k-ja`. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en japones con sintaxis y estilo plausibles, sin garantia de correccion factual.
- Razonamiento basico y respuesta a preguntas de cultura general: el modelo 10 acierta 130 de 189 preguntas de un cuestionario de opcion multiple (68,8 % frente al 25 % de azar).
- Version chat con instrucciones: los modelos 6 a 10 tienen variante "chat" ajustada con datos conversacionales.
- Modelado de lenguaje autoregresivo con contexto de hasta 1.024 tokens en el modelo 10.
- No soporta tool calling ni function calling.
- No soporta uso agentico ni razonamiento multi-paso estructurado.
- Capacidades multilingues practicamente nulas: solo japones.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Material didactico para cursos de LLM: el proyecto permite recorrer paso a paso la construccion de un transformer, desde 1.361 pesos hasta 1.070 millones, con el codigo y los registros de entrenamiento en GitHub.
- Reproduccion de experimentos de tokenizacion: el BPE manual y los ficheros `bpe.json` permiten estudiar como afecta el vocabulario (16.000 frente a 32.000 tokens) a la perdida por caracter en japones.
- Estudio de escalado de leyes empiricas: la tabla del autor con perdida por caracter (2.997 en modelo 6, 2.585 en modelo 10) y el acierto en el cuestionario de 189 preguntas ofrecen una curva de escalado reproducible con presupuestos modestos.
- Comparacion de estrategias de entrenamiento: el contraste entre entrenamiento en Mac con MLX (modelos 6 a 9) y en NVIDIA B200 con PyTorch (modelo 10) sirve para analizar diferencias de rendimiento y throughput.
- Generacion de texto japones de estilo literario para experimentos controlados: el entrenamiento con Aozora Bunko produce un registro que puede estudiarse en tareas de estilometria o analisis de corpus sinteticos.
- Docencia sobre alineacion y ajuste por instrucciones: las variantes chat, entrenadas con Dolly-15k-ja, permiten ilustrar el efecto de un SFT ligero sobre un modelo base pequeno.
- Pruebas de infraestructura de inferencia casera: el modelo 10 en float16 ocupa aproximadamente 2,1 GB, lo que permite ejecutarlo en equipos de consumo con el codigo propio del autor.

## Benchmarks y rendimiento

| Modelo | Parametros | Perdida por caracter (Aozora, validacion) | Perdida por caracter (Web, validacion) | Cuestionario 189 preguntas |
|---|---|---|---|---|
| Modelo 6 | 16.798.336 | 2,997 | No disponible | 61/189 (32,3 %) |
| Modelo 7 | 41.619.712 | 2,939 | No disponible | 82/189 (43,4 %) |
| Modelo 8 | 109.627.136 | 2,821 | No disponible | 91/189 (48,1 %) |
| Modelo 9 | 335.013.120 | 2,733 | 1,853 | 112/189 (59,3 %) |
| Modelo 10 | 1.072.573.696 | 2,585 | 1,730 | 130/189 (68,8 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, JGLUE) en la informacion disponible. Las cifras anteriores son las reportadas por el autor en la model card.

## Requisitos de hardware

- VRAM estimada para el modelo 10 en float16: aproximadamente 2,1 GB solo para pesos; con estado de inferencia y buffers, alrededor de 2,5 a 3 GB.
- Modelo 9: aproximadamente 0,7 GB en float16; modelo 8: unos 0,2 GB; modelos 6 y 7: por debajo de 0,1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para el modelo 10; los modelos 6 a 9 caben en GPUs integradas o en CPU.
- Cabe en GPU consumer: si, el modelo 10 en RTX 3060, RTX 4060, RTX 4090 o superiores; los modelos menores en practicamente cualquier hardware.
- Opciones de despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI; el unico camino documentado es el codigo propio del repositorio GitHub (`models/`, `train.py`, `model.py`) que carga los `.npz`.
- Latencia y throughput: no disponibles. El autor reporta tiempos de entrenamiento (26 h para el modelo 8 en Mac, 43 h para el modelo 10 en B200), no de inferencia.
- Existe un Space de Hugging Face (`yoshio-aono/a-gpt-model10`) para probar el modelo 10 y su variante chat.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Proposito |
|---|---|---|---|---|---|---|
| A-GPT model10 | 1.070 M | 1.024 | Japones | CC BY-SA 4.0 | `.npz` propio | Educativo, desde cero |
| TinyLlama 1.1B | 1.100 M | 2.048 | Ingles (principalmente) | Apache 2.0 | safetensors, GGUF | Uso general |
| Llama 3.2 1B | 1.240 M | 131.072 | Multilingue | Llama 3.2 Community | safetensors, GGUF | Uso general |
| Qwen2.5 1.5B | 1.540 M | 32.768 | Multilingue (incluye japones) | Apache 2.0 | safetensors, GGUF | Uso general |

La comparativa es estructural: A-GPT no compite en rendimiento con estos modelos, ya que su contexto, datos de entrenamiento y ecosistema de despliegue son muy inferiores. Su valor diferencial es la transparencia total del proceso de construccion y la ausencia de dependencias de librerias.

## Limitaciones y advertencias

- El propio autor declara que el modelo "escribe japones plausible pero con frecuencia afirma cosas falsas"; el riesgo de alucinacion es alto y estructural.
- No es apto para produccion: no hay soporte en frameworks estandar, no hay cuantizaciones y el formato `.npz` requiere codigo propio.
- Contexto muy limitado (1.024 tokens en el modelo 10; 128 en el modelo 6), insuficiente para tareas de documentos largos.
- Solo japones; no hay capacidades multilingues ni de traduccion.
- Sesgos derivados de los corpus: Aozora Bunko contiene literatura de epocas anteriores, Wikipedia y FineWeb-2 introducen sesgos de cobertura y de estilo web.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia; ademas hay que respetar las condiciones de los datos de entrenamiento (Wikipedia CC BY-SA 4.0, FineWeb-2 ODC-BY).
- El cuestionario de 189 preguntas es una evaluacion interna del autor, no un benchmark estandarizado; sus cifras no son comparables con MMLU u otras suites.
- No hay garantia de mantenimiento ni de soporte; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoshio-aono/a-gpt
- Repositorio GitHub con codigo y registros de entrenamiento: https://github.com/yoshio-aono/llm-origin
- Demo interactiva: https://llm-origin.vercel.app
- Space del modelo 10 y su version chat: https://huggingface.co/spaces/yoshio-aono/a-gpt-model10
- Dataset Wikipedia japones: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Dolly-15k-ja: https://huggingface.co/datasets/kunishou/databricks-dolly-15k-ja
- Aozora Bunko: https://www.aozora.gr.jp/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/deed.ja
