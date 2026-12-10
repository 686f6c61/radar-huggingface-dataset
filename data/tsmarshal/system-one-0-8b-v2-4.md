# tsmarshal/System-One-0.8B-v2.4

## Resumen

System One 0.8B v2.4 es un modelo pequeno especializado en la toma de decisiones dentro de bucles de agente (agent loops). No es un modelo generativo de texto al uso: se trata de un cabezal de decision (una MLP) acoplado a un backbone Qwen3.5-0.8B-Base que puntua un conjunto de opciones candidatas (herramientas, rutas, intenciones) y devuelve una distribucion de probabilidad calibrada sobre ellas. Lo desarrolla el autor independiente tsmarshal y se publica bajo la licencia heredada del modelo base de Qwen.

El problema que aborda es concreto: en arquitecturas de agentes, elegir la siguiente accion entre decenas o cientos de candidatos es una tarea de clasificacion con requisitos de calibracion y latencia muy estrictos. El modelo soporta hasta 255 candidatos de forma nativa, ejecuta solo las primeras 16 de las 24 capas del backbone y reporta una latencia mediana de aproximadamente 54 ms en una GPU L40S, lo que lo hace apto para routing en linea.

La version 2.4 combina el recetario de v2.2 (capacidad de aumento completa) con la correccion de distractores de v2.3 (gsm8k_v3) y elimina iSarcasm por falta de transferencia. El autor reporta mejoras notables frente a v2.2 en FinEntity (+16,2), SGD (+11,0) y GSM8K (+8,4), con un ligero retroceso en el dominio de herramientas. Es relevante para quienes construyen agentes que necesitan un componente de seleccion barato, calibrado y desacoplado del modelo generador principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5-0.8B-Base) truncado a 16/24 capas + cabezal de decision MLP que puntua candidatos |
| Parametros totales | no disponible (repo de 1,3 GB; backbone de 0,8B truncado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | qwen3.5-base-license (derivada del modelo base); codigo acompanante Apache-2.0 |
| Formato de pesos | PyTorch: `backbone_ft.pt` + `head.pt` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B-Base y solo ejecuta las primeras 16 de sus 24 capas (read_layer=16). Sobre la representacion oculta de la capa 16, un cabezal MLP puntua cada opcion candidata y aplica una softmax dentro del grupo de opciones. La innovacion clave es la separacion entre rama de entrenamiento y bifurcacion de inferencia (fork), matematicamente equivalentes y verificadas: en inferencia se comparte el prefijo de estado y se bifurca solo el sufijo de cada opcion, lo que permite soportar hasta 255 candidatos de forma nativa sin recalcular el prefijo.

El entrenamiento emplea una funcion de perdida que combina entropia cruzada (CE) con un termino de calibracion de Brier ponderado a 0,3. Se usan limites dinamicos de opciones k ~ U[32,128] y aproximadamente 1,28 millones de ejemplos de decision (conjunto completo LemonDecider mas 217k de refuerzo dirigido DI-train), con 1 epoch sobre 7 GPU L40S. Los pesos publicados son una fusion de 0,3 veces el backbone base y 0,7 veces el punto final de entrenamiento (base_blend_0.3), receta seleccionada mediante pre-registro sobre cinco entrenamientos independientes.

## Capacidades

- Seleccion de herramientas (tool selection) entre conjuntos de candidatos de hasta 255 opciones.
- Enrutamiento de intenciones (intent routing) sobre taxonomias cerradas.
- Puntuacion de candidatos con salida de probabilidades calibradas.
- Salida de confianza calibrada gracias al termino de Brier en el entrenamiento.
- Clasificacion de dominio con distractores fuera de dominio (OOS).
- Razonamiento de clasificacion en dominios especificos: entidades financieras, dialogos bancarios, NLI, verificacion de hechos.
- Razonamiento aritmetico limitado (GSM8K) como capacidad secundaria.
- No es un modelo de generacion libre de texto: su salida es un indice seleccionado y un vector de probabilidades.
- Soporte de tool calling a nivel de seleccion, no de generacion de argumentos.

## Casos de uso

- Routing de herramientas en agentes: dado un estado de conversacion y un catalogo de herramientas, el modelo devuelve la herramienta mas probable y su confianza, permitiendo umbrales de derivacion a un modelo mayor cuando la certeza es baja.
- Clasificacion de intenciones en atencion al cliente: con taxonomias cerradas tipo CLINC150 o BANKING77, selecciona la intencion del turno en pocas decenas de milisegundos, adecuado para preprocesado en linea.
- Extraccion de entidades financieras: su rendimiento en FinEntity (73,6 en DI 0.3) lo hace util para etiquetado de entidades en documentos financieros dentro de pipelines de extraccion.
- Enrutamiento de consultas en sistemas RAG: decidir que indice o coleccion consultar segun la pregunta, usando la distribucion de probabilidades para arbitrar entre fuentes.
- Verificacion de hechos y NLI: seleccionar entre hipotesis de entailment/contradiction en pipelines de comprobacion documental (HoVer, NLI4CT).
- Seleccion de dialog acts en sistemas de dialogo: el rendimiento en SGD (64,8) permite elegir la accion de dialogo siguiente en asistentes task-oriented.
- Filtro de seguridad y moderacion: puntuar categorias de politica sobre un texto como tarea de clasificacion multiopcion con calibracion.

## Benchmarks y rendimiento

Resultados reportados por el autor bajo su metrica Decision Index 0.3 (indice publico local reconstruido, no oficial):

| Benchmark | DI 0.3 |
|---|---|
| BPoMP | 91,6 |
| CLINC150+OOS | 81,4 |
| BANKING77 | 80,6 |
| FinEntity | 73,6 |
| VAST | 71,6 |
| RouterBench | 69,7 |
| SGD | 64,8 |
| WinoGrande | 62,0 |
| cfcolor | 61,7 |
| HoVer | 56,0 |
| NLI4CT | 52,1 |
| GSM8K | 26,3 |

| Metrica agregada | Valor |
|---|---|
| Decision Index 0.3 public index | 21,76 (raw 40,57) |
| Referencia mismo tamano (JPT-0.8B) | 19,37 |
| Precision / NLL en dominio (blend) | 0,7015 / 0,7586 |
| Latencia mediana | ~54 ms (L40S) |

Advertencia del autor: la puntuacion DI 0.3 se calcula sobre un conjunto reconstruido localmente (mismo numero de filas que el manifest oficial, pero con diferencias de serializacion, byte_identical=false), por lo que solo es valida para comparacion bajo el mismo criterio y no constituye un resultado oficial de leaderboard.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el backbone de 0,8B truncado a 16 capas mas un cabezal MLP cabe holgadamente en GPUs de consumo (estimacion orientativa de 2-4 GB en fp16, no confirmada por el autor).
- GPU recomendadas: L40S (la usada en la medicion de latencia); cualquier GPU con al menos unos pocos GB de VRAM deberia servir para inferencia.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060/4060 y superiores, aunque el autor no publica requisitos minimos.
- Despliegue: servidor propio `src/systemone_server.py` del repositorio GitHub, con endpoint `POST /v1/systemone`; requiere el backbone Qwen3.5-0.8B-Base por separado. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de ~54 ms en L40S segun el autor. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (DI 0.3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| System-One-0.8B-v2.4 | 0,8B (16/24 capas) | no disponible | 21,76 | qwen3.5-base-license | Hugging Face + GitHub |
| System-One-0.8B-v2.2 | 0,8B | no disponible | 21,27 | qwen3.5-base-license | Hugging Face |
| JPT-0.8B | 0,8B | no disponible | 19,37 | no disponible | no disponible |

La comparativa se limita a los datos que el autor proporciona; no hay informacion publica sobre alternativas especializadas en seleccion de herramientas del mismo tamano con metricas comparables.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo un indice seleccionado y probabilidades sobre un conjunto de opciones predefinido.
- La metrica DI 0.3 procede de un conjunto reconstruido localmente y no es un resultado oficial de leaderboard; las comparaciones con terceros deben tomarse con cautela.
- El rendimiento en GSM8K es bajo (26,3), por lo que no es adecuado para tareas aritmeticas o de razonamiento complejo.
- Requiere el backbone Qwen3.5-0.8B-Base y codigo de inferencia especifico; no es plug-and-play con frameworks estandar.
- La licencia qwen3.5-base-license impone las condiciones del modelo base; es necesario revisarlas antes de uso comercial.
- No se documentan idiomas soportados; el entrenamiento parece orientado a datos en ingles (benchmarks CLINC150, BANKING77, SGD, etc.).
- Riesgo de alucinacion acotado por el formato de clasificacion, pero la calibracion puede degradarse fuera de la distribucion de entrenamiento.
- No hay informacion sobre sesgos, cuantizacion ni contexto maximo, lo que dificulta planificar su integracion en produccion.
- Version muy reciente y con cero descargas: sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tsmarshal/System-One-0.8B-v2.4
- Version anterior v2.2: https://huggingface.co/tsmarshal/System-One-0.8B-v2.2
- Repositorio GitHub (codigo y technical report): https://github.com/tunsuy/system-one
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
