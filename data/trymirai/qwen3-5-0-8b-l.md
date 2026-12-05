# trymirai/Qwen3.5-0.8B-L

## Resumen

Mirai's Qwen3.5-0.8B Large Quantization (identificador `trymirai/Qwen3.5-0.8B-L`) es una cuantizacion de 8 bits del modelo base Qwen/Qwen3.5-0.8B, desarrollada por Mirai Labs (autor `trymirai`) y publicada bajo licencia Apache 2.0. El modelo conserva los 776.475.008 parametros del checkpoint original y esta pensado para inferencia local eficiente en Apple silicon mediante la libreria y el CLI propios de Mirai, construidos sobre el runtime `uzu`.

El problema que resuelve es el de reducir el coste de memoria y el tiempo de inferencia de un modelo de menos de mil millones de parametros sin sacrificar calidad de forma significativa. Para ello aplica cuantizacion entera simetrica de 8 bits con escalas en bfloat16 y tamano de grupo 32, complementada con transformadas de Hadamard aleatorias de bloques diagonales (block size 32) para mitigar los valores atipicos en activaciones y pesos. El autor situa el checkpoint en la frontera de Pareto tamano-divergencia KL, es decir, afirma no haber encontrado un checkpoint mas pequeno con menor divergencia KL.

La relevancia actual del modelo es acotada pero concreta: es una pieza de infraestructura para quien quiera ejecutar Qwen3.5-0.8B en un Mac sin depender de GPUs dedicadas, con un formato de pesos propietario del ecosistema Mirai/uzu y sin soporte declarado para otros backends. No es un modelo nuevo ni un fine-tuning, sino una reempaquetado cuantizado del modelo de Alibaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-0.8B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 776.475.008 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit simetrica, escalas bfloat16, group size 32, con Random Hadamard Transforms de bloque 32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para el runtime `uzu`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento (PTQ) del modelo Qwen/Qwen3.5-0.8B. La arquitectura subyacente es la del modelo original de Alibaba, que no se detalla en la informacion proporcionada; lo unico verificable es el recuento de parametros (776,5 M) y que se trata de un modelo de generacion de texto. El proceso de cuantizacion emplea enteros simetricos de 8 bits con escalas bfloat16 y agrupacion en bloques de 32 pesos. Para reducir el impacto de los valores atipicos, que son la principal fuente de degradacion en cuantizacion de 8 bits, se aplican transformadas de Hadamard aleatorias con estructura de bloques diagonales de tamano 32 sobre pesos y activaciones.

No se especifica en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla si el modelo base incorpora innovaciones como decodificacion especulativa o atencion lineal. La unica innovacion atribuible a esta publicacion es el esquema de cuantizacion y su integracion en el runtime `uzu` para Apple silicon.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3.5-0.8B.
- Razonamiento y comprension del lenguaje propias de un modelo de 0,8 mil millones de parametros; el alcance exacto no esta documentado en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas de la ficha de Hugging Face figura como no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Inferencia local en Apple silicon mediante el CLI `mirai`, con soporte exclusivo declarado para esa plataforma.

## Casos de uso

- Prototipado local en Mac: un desarrollador puede instalar el paquete `mirai` via Homebrew y ejecutar el modelo con un solo comando, lo que permite probar flujos de generacion de texto sin aprovisionar GPU ni configurar entornos CUDA.
- Asistentes de texto en aplicaciones de escritorio para macOS: al ejecutarse de forma nativa en Apple silicon, el modelo puede integrarse en herramientas ofimaticas o editores que necesiten resumenes, reescritura o generacion de borradores sin enviar datos a la nube.
- Clasificacion y etiquetado de texto a pequena escala: con 0,8 mil millones de parametros y cuantizacion de 8 bits, es viable procesar lotes de documentos en local para tareas de extraccion o categorizacion donde no se requiera maxima precision.
- Generacion de texto en entornos con requisitos de privacidad: al no depender de una API externa, encaja en escenarios donde el contenido no puede salir del dispositivo, como borradores internos o documentacion sensible.
- Educacion y experimentacion: sirve como banco de pruebas para estudiar el efecto de la cuantizacion de 8 bits con Hadamard transforms sobre la calidad de un modelo pequeno, comparando con el checkpoint original.
- Evaluacion de la cadena de herramientas Mirai/uzu: util para equipos que quieran medir la latencia y el consumo de memoria del runtime en distintos Macs antes de adoptarlo en produccion.
- Base para fine-tuning ligero en local: al estar bajo Apache 2.0 y conservar la estructura del modelo original, puede servir de punto de partida para adaptaciones con LoRA en hardware de Apple, siempre que el pipeline soporte el formato de pesos.

## Benchmarks y rendimiento

La model card incluye una grafica de divergencia KL frente al tamano del checkpoint, pero no se proporcionan valores numericos en la informacion disponible. El autor afirma que el checkpoint esta en la frontera de Pareto tamano-KL, sin cifras concretas que lo respalden en el texto extraido.

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional, ya que el unico backend soportado es Apple silicon; la memoria unificada necesaria sera aproximadamente el tamano del checkpoint cuantizado mas el overhead del runtime, pero no se proporciona una cifra exacta.
- GPU recomendadas: no aplica; el modelo no declara soporte para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el soporte declarado se limita a Apple silicon (chips M-series).
- Opciones de despliegue: CLI `mirai` (instalable via Homebrew) y runtime `uzu`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| trymirai/Qwen3.5-0.8B-L | 776,5 M | No disponible | 8-bit con Hadamard | Apache 2.0 | Apple silicon (uzu) |
| Qwen/Qwen3.5-0.8B | No disponible | No disponible | Original (BF16 presumiblemente) | Apache 2.0 | Multiples backends |
| Otras cuantizaciones de Qwen3.5-0.8B | 776,5 M | No disponible | 4-bit/8-bit GGUF u otras | Segun autor | Segun backend |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y plataforma de despliegue.

## Limitaciones y advertencias

- El modelo solo declara soporte para inferencia en Apple silicon mediante el runtime `uzu`; no es desplegable en GPUs NVIDIA, AMD ni en CPU generica con las herramientas documentadas.
- El formato de pesos esta empaquetado para `uzu` y no se garantiza su compatibilidad con llama.cpp, vLLM, TGI u otros motores, lo que limita su portabilidad.
- Al ser una cuantizacion de 8 bits, existe una degradacion esperada respecto al modelo original; el autor la situa en la frontera de Pareto, pero no aporta cifras de calidad absoluta.
- Riesgo de alucinacion inherente a un modelo de 0,8 mil millones de parametros; no se documentan evaluaciones de factualidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen3.5-0.8B.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento adecuado fuera del ingles o el chino sin verificacion previa.
- Longitud de contexto: no disponible; no se debe asumir una ventana concreta sin consultar la model card del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-0.8B, a la que el autor remite explicitamente.
- El modelo tiene un volumen bajo de adopcion (459 descargas, 2 likes en el momento de la consulta), lo que reduce la probabilidad de que los problemas de integracion esten documentados por la comunidad.
- No se proporcionan garantias de mantenimiento ni hoja de ruta por parte de Mirai Labs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trymirai/Qwen3.5-0.8B-L
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Pagina del modelo en Mirai: https://trymirai.com/local-models/alibaba-qwen3-5-0-8b-mirai-mirai-l-8
- Blog de cuantizacion de Mirai: https://trymirai.com/blog/quantization
- Documentacion del runtime uzu: https://github.com/trymirai/uzu/blob/how-to/docs/how-to-run-uzu.md
