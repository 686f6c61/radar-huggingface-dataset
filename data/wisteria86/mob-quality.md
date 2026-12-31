# Wisteria86/mob-quality

## Resumen

MoB (Many Tiny Routed Low-Rank Experts) es una arquitectura experimental de capa feed-forward para modelos de lenguaje pequenos, publicada por Abdulrehman (repositorio Wisteria86 en Hugging Face y preprint asociado en Zenodo con DOI 10.5281/zenodo.25826380). Propone sustituir la capa densa feed-forward por un conjunto de muchos expertos de bajo rango (rango 16) con enrutado disperso, complementados por un camino compartido estrecho, de modo que el enrutado se calcula una sola vez por cada tramo de bloques en lugar de en cada token.

El repositorio no contiene pesos: es codigo de investigacion y registros de entrenamiento (0,0 GB en el repo de Hugging Face, 0 descargas y 0 likes en el momento de la consulta). El resultado que motiva la publicacion es experimental: en WikiText-103, con unos 100M de parametros y 3000 pasos de entrenamiento, el modelo con capas MoB alcanza una perdida de validacion de 4,395 frente a 4,616 de un modelo denso de 87M, a coste de 52 frente a 81 ms por paso.

Su relevancia actual es de investigacion: explora una via intermedia entre la capa densa clasica y el MoE convencional (muchos expertos diminutos + ruta compartida + enrutado por tramo), con kernels fusionados en Triton para reducir el sobrecoste de enrutado y computo. No es un modelo desplegable tal cual: no publica checkpoint, no declara licencia ni idiomas, y el propio autor lo etiqueta como `research-code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal con receptor auxiliar (`fast_reader.py`: convolucion causal + mezclador EMA con compuerta, bloques Reader) y capas feed-forward MoB (expertos de bajo rango rango 16 enrutados + camino compartido estrecho, enrutado por tramo de bloques) |
| Parametros totales | Aproximadamente 100M en la configuracion de referencia sobre WikiText-103 (no se publican conteos exactos por componente); tambien hay ejecuciones con un modelo de anchura 1280 sobre FineWeb-Edu |
| Parametros activos | No disponible (no se especifica cuantos expertos se activan por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponibles: el repositorio no incluye checkpoints ni datos, solo codigo Python y registros de experimentos |

## Arquitectura y entrenamiento

El nucleo es una variante de capa feed-forward: en lugar de una MLP densa, cada capa MoB contiene muchos expertos de bajo rango (rango 16) que se seleccionan mediante enrutado disperso, mas una ruta compartida de dimension reducida que procesa todos los tokens. El enrutado se calcula una vez por tramo de bloques y se reutiliza, lo que amortiza el coste del router. El modelo base combina esta capa con un bloque Reader basado en convolucion causal y mezclador EMA con compuerta, segun el codigo en `fast_reader.py`.

El entrenamiento se realiza con Adafactor (incluye una implementacion en Triton en `research_all/research_kern/`) y con kernels fusionados propios: nucleo MoB fusionado, entropia cruzada fusionada, router y mezclador. Los experimentos principales son de ~100M de parametros y 3000 pasos sobre WikiText-103, con una comparacion directa frente a un modelo denso de 87M; existe tambien una linea de experimentos con el modelo de anchura 1280 sobre FineWeb-Edu. No se documenta uso de RLHF, DPO ni ajuste por instrucciones: el objetivo declarado es `language-modeling` puro. Tampoco se indican el numero de tokens vistos ni la composicion detallada del dataset.

## Capacidades

- Modelado de lenguaje causal y generacion de texto con objetivo de entropia cruzada (no se documenta un modo de chat ni de instrucciones).
- Modelado de lenguaje a nivel de token sobre corpus de dominio general (WikiText-103 y FineWeb-Edu en los experimentos publicados).
- Capas feed-forward de bajo rango con enrutado disperso: capacidad de especializacion modular dentro de un modelo pequeno.
- Kernels fusionados en Triton para el nucleo MoB, la entropia cruzada, el router y el mezclador, pensados para reducir el coste por paso.
- No se documenta soporte de tool calling, function calling, uso como agente, vision, audio, ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles; los unicos datasets citados son en ingles.

## Casos de uso

- Investigacion academica sobre alternativas a la MLP densa: permite reproducir la comparacion 100M MoB frente a 87M denso en WikiText-103 con 3000 pasos, ejecutando `research_all/research_mob/run_round.py --round m100`, y analizar la perdida de validacion y los ms/paso por variante.
- Estudio de enrutado a grano de tramo: el diseno que calcula el router una vez por grupo de bloques es un objeto de estudio directo para medir el compromiso entre calidad y coste de enrutado frente a MoE por token.
- Prototipado de capas eficientes en modelos pequenos: el codigo de `research_all/MathOp/` sirve como punto de partida para integrar expertos de rango 16 en arquitecturas de menos de 200M de parametros.
- Experimentacion con kernels: `research_all/research_kern/` aporta implementaciones fusionadas en Triton (nucleo, CE, router, mezclador) reutilizables como referencia para optimizar capas dispersas en CUDA.
- Reproduccion de resultados: `results.jsonl` y los registros de ronda permiten auditar ejecuciones previas y comparar hiperparametros como paso de entrenamiento o variante de MoB (`mob_struct3.py`).
- Evaluacion de escalado a un modelo de anchura 1280 sobre FineWeb-Edu: la linea `research_all/research_fastmob/` permite comprobar si la ventaja frente a capas densas se mantiene al aumentar el tamano del modelo.

## Benchmarks y rendimiento

Los unicos datos numericos publicados en la informacion disponible son los del propio autor para el experimento de ~100M de parametros y 3000 pasos sobre WikiText-103:

| Metrica | MoB (~100M) | Denso (87M) |
|---|---|---|
| Perdida de validacion (WikiText-103) | 4,395 | 4,616 |
| Tiempo por paso | 52 ms/step | 81 ms/step |
| Parametros | ~100M | 87M |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU CUDA obligatoria: el autor indica que el codigo necesita PyTorch con Triton y una GPU CUDA.
- VRAM estimada para inferencia: no disponible; no se distribuyen checkpoints y no hay guia de despliegue.
- VRAM estimada para entrenamiento: no disponible de forma explicita; las ejecuciones de referencia son de ~100M de parametros y tambien hay pruebas con un modelo de anchura 1280 (registradas en `GPU_TESTS.md`, cuyo contenido no se detalla en la informacion disponible).
- GPU recomendadas: no disponible; para entrenar un modelo de ~100M con Adafactor, cualquier GPU CUDA consumer moderna con soporte Triton podria ser suficiente en principio, pero no hay cifras publicadas que lo confirmen.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el repositorio solo expone scripts de entrenamiento e investigacion, no formatos de pesos (GGUF, safetensors) ni servicio de inferencia.
- Latencia y throughput: 52 ms/step para el MoB de ~100M y 81 ms/step para el denso de 87M en el entorno del autor; throughput de inferencia no disponible.

## Comparativa con modelos similares

| Criterio | MoB (~100M) | MoE convencional de ~100M | Transformer denso de ~87-100M |
|---|---|---|---|
| Parametros | ~100M | no disponible en la informacion | 87M medido en el paper |
| Contexto | no disponible | no disponible | no disponible |
| Perdida de validacion (WikiText-103, 3000 pasos) | 4,395 | no disponible | 4,616 |
| Coste por paso | 52 ms | no disponible | 81 ms |
| Licencia | no disponible | no disponible | no disponible |
| Disponibilidad | Codigo y logs, sin checkpoints | no disponible | no disponible |

No hay en la informacion proporcionada resultados frente a modelos abiertos concretos de tamano comparable (por ejemplo, la familia fallback de 100M de referencia) ni frente a arquitecturas hibridas o SSM; cualquier comparacion adicional no estaria respaldada por datos publicados.

## Limitaciones y advertencias

- No hay perturbaciones de pesos ni checkpoints: el repositorio ocupa 0,0 GB y el autor indica explicitamente que datasets y checkpoints no estan incluidos. No puede usarse directamente para inferencia sin entrenarlo uno mismo.
- Licencia no declarada: sin licencia explicita no hay permiso claro para uso comercial ni redistribucion; hay que contactar con el autor antes de cualquier uso fuera de investigacion.
- Codigo marcado como `research-code`, "used for the paper": sin garantias de estabilidad de API, mantenimiento ni soporte.
- Requiere GPU CUDA y PyTorch con Triton; no funciona en CPU ni en entornos sin kernels Triton.
- Idiomas no disponibles: los experimentos se limitan a corpus en ingles (WikiText-103 y FineWeb-Edu), por lo que no hay evidencia de comportamiento multilingue.
- Resultados de evaluacion limitados: una sola metrica de perdida de validacion en un corpus de investigacion con 3000 pasos, sin benchmarks posteriores de generacion, razonamiento o codigo.
- No hay documentacion de contexto maximo ni de comportamiento con secuencias largas.
- Posible sesgo de corpus: WikiText-103 procede de articulos de Wikipedia en ingles, con las limitaciones de cobertura y sesgo de esa fuente.
- El resultado favorable en calidad y tiempo por paso procede del mismo autor y no cuenta con replicas independientes en la informacion disponible.
- Riesgo de alucinacion no evaluado; un modelo de ~100M entrenado 3000 pasos esta muy lejos de un asistente fiable para produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wisteria86/mob-quality
- Repositorio companion (kernels e inferencia): https://huggingface.co/Wisteria86/mob-systems
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25826380 (referenciado en la model card como `paper.pdf`)
- Paper companion (kernels e inferencia, Zenodo): https://doi.org/10.5281/zenodo.25826162
- Contacto del autor: protocolcyberia@gmail.com
