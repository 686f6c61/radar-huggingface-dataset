# patelpa1639/Alfred-VL-4B-MLX-4bit

## Resumen

Alfred-VL-4B-MLX-4bit es una cuantizacion de 4 bits en formato MLX de Alfred-VL-4B, un modelo de vision-lenguaje de 4.000 millones de parametros afinado por patelpa1639 a partir de Qwen/Qwen3.5-4B. El modelo esta especializado en ser el nucleo de Alfred, un agente de escritorio nativo para macOS basado en voz continua y ejecucion local, que interpreta el arbol de accesibilidad de macOS, capturas de pantalla e instrucciones habiles para emitir acciones de raton y teclado en JSON con coordenadas en pixeles.

La relevancia de esta variante radica en su huella: ocupa 2,8 GB en disco y entre 3,7 y 4,2 GB de RAM maxima, lo que permite ejecutar el agente completamente en local en MacBooks con Apple Silicon a unos 98 tokens por segundo, segun los datos publicados por el autor. El modelo base es un VLM nativo de Qwen con licencia Apache 2.0, y el autor declara una perdida de precision nula entre esta cuantizacion de 4 bits y los pesos bf16 completos.

El pipeline declarado es image-text-to-text y la libreria de inferencia es mlx. El repositorio tiene 3,1 GB, cero descargas y un "like" en el momento de la consulta, lo que indica que se trata de un artefacto muy reciente y de alcance reducido dentro del ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de vision-lenguaje nativo derivado de Qwen3.5-4B (familia qwen3_5); detalles internos de capas no disponibles |
| Parametros totales | 4B (segun la nomenclatura del modelo y su modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (esta variante); el modelo base se distribuye tambien en bf16 |
| Idiomas soportados | no disponibles (la model card no los especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX de 4 bits) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo nativo de vision-lenguaje de 4B parametros. El afinado se realizo con LoRA de rango 32 y alpha 64 en precision bf16, durante 2 epocas (550 pasos de optimizador) sobre una NVIDIA DGX Spark con GPU GB10. El dataset consta de 4.400 ejemplos: 1.800 de fundamentacion sobre arboles de accesibilidad reales de macOS (macpaw-research/Screen2AX-Tree), 1.600 de fundamentacion visual de escritorio (showlab/ShowUI-desktop) y 1.000 de voz continua, correccion de rumbo a mitad de tarea, filtrado de conversacion paralela y desplazamiento suave.

La innovacion practica no esta en la arquitectura del transformer sino en el formato de salida y el dominio: el modelo emite un esquema JSON `execute_batch` con coordenadas de pixel. Segun la model card, el Qwen3.5-4B base emite coordenadas normalizadas o JSON invalido con ese esquema, lo que explica su 0,0% en ScreenSpot frente al 60,0% de Alfred-VL-4B. Esta variante añade ademas la cuantizacion MLX de 4 bits, que el autor mide sin perdida de precision respecto a bf16.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre texto e imagen (pipeline image-text-to-text).
- Comprension de arboles de accesibilidad de macOS (AX-Tree) para localizar y operar controles de interfaz.
- Fundamento visual sobre capturas de pantalla: localizacion de objetivos y devolucion de coordenadas en pixeles.
- Emision de planes de accion en JSON con esquema `execute_batch` para ejecucion por lotes de clics, teclazos y desplazamientos.
- Agentes GUI de un solo turno y multi-turno, con soporte de correccion a mitad de tarea ("mid-task steering").
- Voz conversacional: interpretacion de instrucciones habladas y filtrado de conversacion paralela (side-talk).
- Desplazamiento suave (smooth-scroll) como accion de interfaz reconocida.
- Capacidades multilingues: no disponibles en la documentacion; no se confirma que idiomas migran del modelo base.

## Casos de uso

- Automatizacion de escritorio en macOS: el modelo convierte una orden hablada en una secuencia JSON de acciones de raton y teclado sobre la interfaz real, y el 94,83% de precision en AX-Tree lo hace viable para tareas repetitivas con supervision humana.
- Asistentes por voz ejecutados en local: al caber en 3,7-4,2 GB de RAM y correr en MLX sobre Apple Silicon, permite asistentes siempre activos sin enviar audio ni capturas a la nube.
- Control de aplicaciones sin API: aplicaciones que no exponen interfaz programatica pueden operarse mediante el arbol de accesibilidad, que es el formato de entrada principal del afinado.
- Agentes de navegacion web sobre escritorio: los 60,0% en ScreenSpot y 97,5% de JSON valido permiten clicar elementos en paginas renderizadas cuando el scraping directo no es posible.
- Numero de pruebas automatizadas de interfaz (GUI testing): el modelo puede generar planes de clic para regresiones de UI, usando el 60,0% de fundamentacion visual como tasa base y supervisando los fallos.
- Investigacion en modelos VLM para agentes de escritorio: la pareja de pesos bf16 y su cuantizacion 4-bit, mas las cifras comparativas con el modelo base, sirve de linea base reproducible para estudiar fundamentacion visual en macOS.
- Ensayo de politicas de permisos y aislamiento: la ejecucion local y el esquema JSON estructurado permiten registrar y filtrar cada accion antes de ejecutarla, util en entornos donde no se puede usar un modelo remoto.

## Benchmarks y rendimiento

Precision en tareas reservadas (model card del autor):

| Benchmark | Qwen3.5-4B base | Alfred-VL-4B | Diferencia |
|---|---:|---:|---:|
| Real macOS AX-Tree Accuracy (Screen2AX-Tree, n=116) | 18,1% | 94,83% | +76,7 pts |
| macOS AX-Tree JSON valido | 67,24% | 94,83% | +27,6 pts |
| Desktop + Web Vision Grounding (ScreenSpot, n=120, no visto) | 0,0% | 60,0% | +60,0 pts |
| ScreenSpot JSON valido | 69,17% | 97,5% | +28,3 pts |
| Voice & Mid-Task Steering (Alfred Suite, n=150) | 4,0% | 100,0% | +96,0 pts |
| Voice Exact JSON Match (n=150) | 0,0% | 100,0% | +100,0 pts |

Latencia medida en hardware (cuantizacion 4-bit MLX sobre M5 Pro frente a DGX Spark):

| Carga | Alfred-VL-4B 4-bit MLX (M5 Pro) | Qwen4-35B-FP8 (DGX Spark) | Alfred-VL-4B bf16 (DGX Spark) |
|---|---:|---:|---:|
| Voice & Steering | 470 ms (81 ms TTFT, 98 tok/s) | 485 ms | 1.444 ms |
| macOS AX-Tree, primer turno | 561 ms (154 ms TTFT, 98 tok/s) | 473 ms | 1.511 ms |
| Clic sobre captura | 743 ms (322 ms TTFT, 97 tok/s) | 959 ms | 1.818 ms |
| Huella | 2,8 GB (4,2 GB pico RAM) | ~38 GB | 8,5 GB |

Todos los datos proceden de la model card del autor y no estan replicados de forma independiente. No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 2,8 GB en disco y 3,7-4,2 GB de RAM maxima segun el autor para esta variante de 4 bits.
- GPU objetivo: Apple Silicon con acceso a Metal y MLX; el autor midio con una M5 Pro. No se documenta comportamiento en GPU NVIDIA ni AMD con estos pesos, que son formato MLX.
- Cabe en portatiles de consumo: si, en MacBooks con Apple Silicon, que es su plataforma declarada.
- Opciones de despliegue: `mlx-vlm` (>=0,8,0) y `mlx` (>=0,24), mas `fastapi`, `uvicorn`, `pillow` y `huggingface_hub`. El repositorio incluye un `alfred_mlx_server.py` que levanta un endpoint compatible con OpenAI en `http://127.0.0.1:18890/v1`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 97-98 tok/s, con TTFT de 81 ms (voz), 154 ms (AX-Tree) y 322 ms (captura), y latencias de turno completo de 470-743 ms en M5 Pro.
- Referencia de comparacion del autor: bf16 en DGX Spark consume 8,5 GB y tarda 1.444-1.818 ms por turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Formato/plataforma | Licencia |
|---|---|---|---|---|---|
| Alfred-VL-4B-MLX-4bit | 4B | no disponible | 94,83% AX-Tree; 60,0% ScreenSpot; 109 tok/s aprox. en M5 Pro | MLX 4-bit, Apple Silicon | Apache 2.0 |
| Alfred-VL-4B (bf16) | 4B | no disponible | Mismas cifras de tarea; 8,3-8,5 GB y 1,4-1,8 s por turno en DGX Spark | bf16, DGX Spark/NVIDIA | Apache 2.0 |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 18,1% AX-Tree; 0,0% ScreenSpot sin formato nativo | Qwen/bf16 | Apache 2.0 |
| Qwen4-35B-FP8 (DGX Spark) | no disponible en la informacion | no disponible | 473-959 ms por turno; ~38 GB | FP8 | no disponible |

No hay datos en la informacion disponible sobre otros VLM de agentes GUI (Por ejemplo, modelos tipo ShowUI) que permitan una comparacion numerica directa.

## Limitaciones y advertencias

- Los benchmarks proceden unicamente del autor, con muestras de 116 a 150 ejemplos y sin replicacion independiente; las diferencias de +76,7 y +100 puntos son plausibles por el formato de salida, pero no han sido validadas por terceros.
- El 60,0% de precision en ScreenSpot implica que 4 de cada 10 objetivos visuales no se localizan correctamente; el modelo necesita verificacion y recuperacion de errores en produccion.
- El afinado esta sesgado a macOS y a su arbol de accesibilidad; el rendimiento en Linux, Windows, Android o en entornos sin AX-Tree no esta documentado.
- El repositorio tiene 0 descargas y 1 "like": no hay evidencia de uso en produccion ni de auditoria de la comunidad.
- La longitud de contexto no se declara, y el modelo base Qwen podria requerir contexto largo para arboles de accesibilidad extensos; el autor no publica esa cifra.
- No se documentan idiomas soportados: las 1.000 muestras de voz sugieren entrenamiento en ingles, pero no se confirma, por lo que el uso en castellano no esta garantizado.
- El modelo puede ejecutar acciones reales sobre el escritorio; la falta de un filtro de seguridad documentado supone riesgo de acciones destructivas si el agente no esta aislado.
- Los pesos son MLX de 4 bits, lo que los limita practicamente a Apple Silicon; no hay version GGUF ni soporte declarado para NVIDIA.
- La licencia Apache 2.0 permite uso comercial, pero no cubre los datos de terceros usados en el entrenamiento (Screen2AX-Tree, ShowUI-desktop), cuyas condiciones deberian revisarse por separado.
- El modelo se declara "4-bit" pero no se indican el metodo de cuantizacion ni los errores de grupo; la afirmacion de "zero accuracy drop" es del autor y no se mide por token.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patelpa1639/Alfred-VL-4B-MLX-4bit
- Peso bf16 y adaptador LoRA: https://huggingface.co/patelpa1639/Alfred-VL-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Aplicacion Alfred para macOS: https://github.com/patelpa1639/alfred
- Dataset Screen2AX-Tree: https://huggingface.co/datasets/macpaw-research/Screen2AX-Tree
- Dataset ShowUI-desktop: https://huggingface.co/datasets/showlab/ShowUI-desktop
