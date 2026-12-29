# siliconperception/vla

## Resumen

VLA (ConvDelta, bytes) es un modelo de lenguaje a nivel de byte desarrollado por Silicon Perception, publicado en Hugging Face bajo el identificador `siliconperception/vla`. Se trata de un modelo de 23,9 millones de parametros entrenado completamente desde cero, sin tokenizador, que lee y escribe bytes UTF-8 uno por uno con un estado recurrente de tamano fijo de 5.388.768 valores. Su arquitectura combina convoluciones 3x3 sobre una rejilla de 9x9 con memorias asociativas de regla delta con compuerta (gated delta rule) en cuatro bloques residuales ConvDelta de 256 canales.

El modelo se plantea como el nucleo text-trained de un diseno vision-language-action orientado a robotica autonoma, donde interesan la latencia determinista, el coste energetico bajo y la capacidad de ejecutarse en un chip sin DRAM externa. Con alrededor de 1,95 G de multiplicaciones-acumulaciones por tick, un tamano de 23,9 M de parametros y formato safetensors, es un modelo pequeno y reproducible: toda la ejecucion de entrenamiento se ha llevado a cabo en una unica GPU de consumo NVIDIA RTX 4090.

Su relevancia actual radica en que propone una alternativa no-transformer (CNN recurrente con fast-weights y delta-rule) que elimina el tokenizador y mantiene un estado de tamano constante, lo que simplifica el despliegue en hardware embebido. El repositorio se actualiza de forma continua: la version v803 corresponde al paso 36.000.000 de entrenamiento (576,0 M de bytes vistos) y el modelo sigue entrenandose.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN recurrente con bloques ConvDelta (convoluciones 3x3 sobre rejilla 9x9 + memorias asociativas con gated delta rule), sin normalizacion ni codificacion posicional |
| Parametros totales | 23,9 M (24.041.404 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el estado es fijo (5.388.768 valores) e incluye una ventana base aprendida por cabeza entre 0,5 y 8,9 ticks, extensible por la entrada; sin limite de contexto definido en la model card |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (con config.json; carga mediante vla.py, no es un modelo de transformers) |

## Arquitectura y entrenamiento

Cada bloque ConvDelta opera sobre una rejilla de 9x9 posiciones con 256 canales. El bloque calcula `u = x + 1x1(9 x (3x3 conv, ReLU))`, seguido de proyecciones 1x1 para q, k y v (con una conv depthwise causal 3x3 sobre los ultimos 4 ticks), compuertas beta y alpha, una memoria asociativa de regla delta con compuerta por posicion y cabeza, y finalmente `x' = u + 1x1 out(read)`. Las memorias tienen 24x24 entradas y 21 cabezas por posicion, con la actualizacion `M <- alpha M (I - beta k k^T) + beta v k^T` y lectura `M q`, con q y k normalizados a longitud unidad. El parametro alpha se calcula como `exp(-2 sigma(g) / w)` con una ventana base aprendida w por cabeza (inicializada a 1 tick), lo que permite que cada byte modifique su ventana sin limite superior. La salida son los 256 logits del siguiente byte, obtenidos como promedio de la salida del ultimo bloque sobre las 81 posiciones de la rejilla, sin capa de salida con pesos.

El entrenamiento se ha realizado desde cero en una ejecucion continua sobre una NVIDIA RTX 4090, con 36.000.000 pasos, un byte por fila por paso, 16 filas (576,0 M de bytes) y 140.625 actualizaciones del optimizador. Cada fila entrena sobre ventanas de 256 ticks calculadas en paralelo mediante un scan exacto por bloques. El dataset de entrenamiento es HuggingFaceFW/fineweb. No se indica en la informacion disponible el uso de RLHF, DPO ni tecnicas similares.

## Capacidades

- Generacion de texto a nivel de byte en UTF-8, sin tokenizador; el modelo acepta el byte actual en one-hot sobre 256 valores y emite los 256 logits del siguiente byte.
- Manejo de estado recurrente de tamano fijo, adecuado para generacion continua sin crecer en memoria.
- Capacidad de "document start" mediante el simbolo especial de entrada `<NUL>` (todo ceros), lo que permite iniciar generaciones desde vacio.
- Soporte multilingue limitado al ingles segun la model card (idiomas declarados: en).
- No se declaran capacidades de tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.
- Disenado como nucleo text-trained de una arquitectura vision-language-action, pero el repositorio solo proporciona el componente de texto.

## Casos de uso

- Generacion de texto en dispositivos embebidos con presupuesto energetico reducido: el modelo cabe en SRAM o memoria de baja capacidad (23,9 M de parametros) y su estado fijo de 5,39 M de valores evita asignaciones dinamicas, lo que facilita su despliegue en microcontroladores o SoCs con poca memoria.
- Nucleo de lenguaje para agentes roboticos: al ser el componente text-trained de un diseno VLA, puede integrarse como modulo de dialogo o planificacion en sistemas robotica que requieran respuestas a baja latencia y con coste computacional constante por tick (1,95 G MAC).
- Experimentacion en arquitecturas alternativas a transformers: investigadores interesados en CNN recurrentes con memorias asociativas y delta-rule pueden reproducir resultados con una sola GPU RTX 4090, ya que el entrenamiento completo es reproducible y el codigo esta disponible en GitHub.
- Generacion de texto desde cero o continuacion de prompts largos con estado constante: util para prototipos de generacion de bytes en los que no se desea gestionar un tokenizador ni una ventana de contexto variable.
- Investigacion sobre la regla delta y fast-weights en modelos de lenguaje de escala pequena: el modelo permite analizar el comportamiento de memorias asociativas con ventanas aprendidas por cabeza y compuertas dependientes de la entrada.
- Evaluacion de cuantizacion y despliegue en GPU de consumo: con 23,9 M de parametros, el modelo puede ejecutarse en cualquier GPU consumer, lo que sirve como banco de pruebas para experimentos de inferencia y comparativas de arquitecturas no-transformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El entrenamiento completo se ha realizado en una unica NVIDIA RTX 4090, por lo que el modelo es ejecutable en GPU de consumo con memoria reducida.
- VRAM estimada para inferencia: no se proporciona un dato concreto; con 23,9 M de parametros (unos 0,1 GB en pesos en precision de 32 bits) y un estado fijo de 5,39 M de valores, el requisito es muy bajo y cabe en cualquier GPU consumer actual.
- GPU recomendadas: NVIDIA RTX 4090 (usada en entrenamiento); cualquier GPU con capacidad CUDA suficiente para ~0,2 GB de pesos y el estado.
- Cabe en GPU consumer: si, practicamente en cualquier modelo reciente (serie RTX, incluso GPUs integradas con aceleracion adecuada). La model card menciona `--device cuda` para ejecucion.
- Opciones de despliegue: la model card indica que los pesos no son un modelo de `transformers` y deben cargarse mediante `vla.py` del repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible como datos medidos; el modelo declara alrededor de 1,95 G MAC por tick, constante en cada paso.

## Comparativa con modelos similares

No disponible: no se han encontrado en la informacion proporcionada modelos comparables de la misma categoria (CNN recurrente byte-level con delta-rule y estado fijo) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo esta entrenado solo en ingles y sobre HuggingFaceFW/fineweb; no se garantiza rendimiento multilingue.
- Al ser un modelo a nivel de byte de 23,9 M de parametros, la calidad de generacion puede ser limitada en comparacion con modelos a nivel de token de mayor escala; no se han publicado benchmarks que la cuantifiquen.
- El unico idioma declarado es ingles, y la model card no detalla cobertura de dominios ni sesgos conocidos.
- El repositorio se actualiza continuamente y las versiones anteriores de pesos no se conservan; las generaciones pueden variar entre actualizaciones.
- No es un modelo compatible con `transformers`; el cargador propio dentro de `vla.py` es necesario, lo que limita la integracion directa en pipelines estandar.
- La licencia MIT permite uso comercial, pero no se detallan restricciones adicionales.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- El estado fijo y las ventanas de memoria aprendidas por cabeza pueden limitar la captura de dependencias muy largas; no se especifica un limite de contexto explicito.

## Enlaces

- Hugging Face: https://huggingface.co/siliconperception/vla
- Repositorio GitHub: https://github.com/siliconperception/vla
- Tag v803: https://github.com/siliconperception/vla/tree/v803
- Especificacion funcional: https://github.com/siliconperception/vla/blob/v803/docs/spec/README.md
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Papers referenciados en los tags (arXiv): 2412.06484, 2406.06484, 2102.11174, 2006.16236, 2405.21060, 1506.04214, 1512.03385, 1502.01852, 2212.14052, 2312.00752, 2103.00065, 2406.17557
