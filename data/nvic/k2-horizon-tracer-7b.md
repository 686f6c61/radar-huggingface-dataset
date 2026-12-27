# NVIC/K2-Horizon-Tracer-7B

## Resumen
K2-Horizon-Tracer-7B es un ajuste fino mediante QLoRA de 4 bits de K2-Horizon-7B orientado a la atribucion de fallos en sistemas multiagente LLM. Dado un enunciado de tarea y una trayectoria de ejecucion fallida, el modelo identifica que agente es responsable y en que paso se produjo el error decisivo, devolviendo una unica etiqueta con formato `<answer>AGENT|STEP</answer>` (etiquetas answer). Lo desarrolla NVIC, partiendo del modelo base IFM/K2-Horizon-7B.

El problema que resuelve es la depuracion ("tracing") de cadenas de agentes: localizar el punto de fallo en trazas largas (hasta 16.384 tokens en entrenamiento y 32.768 en evaluacion) sin necesidad de inspeccion manual. Su resultado mas solido es la mejora de conformidad de formato, que pasa de un 4,2 % a un 98,4 % en TracerTraj (777/790 registros parseables frente a 33/790 de la base), y una precision conjunta agente-paso del 83,3 % en el mismo conjunto sin verdad de referencia.

Es relevante por su coste de produccion muy bajo: fue entrenado en una sola GPU RTX 4090 D de 24 GB durante unas 15 horas, con solo 87,3 M parametros entrenables (0,96 % de los 9,09 B de la base), y se distribuye con licencia Apache-2.0 y en formato de pesos safetensors para `transformers`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`K2HorizonForCausalLM`), ajuste QLoRA sobre K2-Horizon-7B |
| Parametros totales | 9,09 B (base de 9,00 B en BF16) |
| Parametros activos | 87.293.952 parametros entrenables en LoRA (0,96 % del total; no es MoE) |
| Longitud de contexto | 16.384 tokens en entrenamiento; 32.768 en evaluacion; recomendado <= 12k en tarjeta de 24 GB |
| Tipos de cuantizacion | Entrenado con NF4 de 4 bits (QLoRA); advertencia del autor: no cargar el modelo fusionado con cuantizacion de 4 bits |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors / `transformers` (repo de 0,0 GB en el momento de la consulta) |

## Arquitectura y entrenamiento
La arquitectura es la del modelo base K2-Horizon-7B, un transformer causal de tipo decoder-only que se carga mediante codigo remoto (`trust_remote_code=True`) con la clase personalizada `K2HorizonForCausalLM`. El modelo base se mantiene congelado en BF16 dentro de una cuantizacion NF4 de 4 bits y sobre el se aplican adaptadores LoRA de rango r=32, α=64, insertados en 252 modulos de proyeccion. El entrenamiento usa entropia cruzada dispersa (sparse cross-entropy) restringida al span de la respuesta, es decir, al contenido dentro de las etiquetas answer, en lugar de a la trayectoria completa.

El conjunto de datos es TracerTraj v1.0.0, con 4.581 muestras tras filtrar por longitud de 16k tokens. Se ejecutan 2 epocas (574 pasos de optimizador) con contexto de 16.384 tokens, a 96 s por paso, en una unica RTX 4090 D de 24 GB bajo Windows 11, con un pico de VRAM de ~12,6 GB y una duracion total de ~15 horas. No se menciona el uso de RLHF ni DPO en la informacion disponible.

El autor subraya como innovacion tecnica el formato del prompt y de la salida: el prompt se compone de secciones `## Task`, `## Execution Trajectory` (pasos como bloques `[Step N] (agent)`) y `## Instructions`, anadiendo `## Ground Truth Answer` solo en la condicion con verdad de referencia (w/ GT). La salida se restrict certificada a una unica etiqueta answer, con decodificacion greedy.

## Capacidades
- Atribucion de fallos en sistemas multiagente: identifica el agente responsable (Agent accuracy) y el paso decisivo (Step accuracy) a partir de una trayectoria de ejecucion.
- Salida estructurada estricta: genera una sola etiqueta `<answer>AGENT|STEP</answer>`, lo que facilita el parseo automatizado con expresiones regulares.
- Operacion con y sin verdad de referencia: admite dos condiciones de prompt (w/ GT y w/o GT), ofreciendo mayor precision cuando se dispone de la respuesta correcta.
- Trazado de trayectorias largas: diseccionado para entradas de hasta 16.384 tokens durante el entrenamiento y 32.768 en evaluacion.
- Analisis de dominios variados: la model card incluye un desglose de resultados por dominio y por subconjunto (detalle no disponible en el fragmento proporcionado).
- Soporte multilingue limitado a ingles y chino.
- No consta soporte de tool calling, function calling, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso
- Depuracion automatica de pipelines multiagente: integrar el modelo como paso de post-procesado tras fallar una ejecucion; recibe la traza y devuelve agente y paso culpables, reduciendo el tiempo de analisis manual en sistemas de docenas de pasos.
- Evaluacion continua de agentes en CI/CD: ante una regresion en una prueba end-to-end de un flujo agente, el modelo senala el nodo responsable, permitiendo enrutar la alerta al componente o prompt indicado.
- Monitorizacion de calidad en produccion: procesar trazas fallidas en lote para agregar estadisticas por agente (quien falla mas) y por paso (donde se concentran los errores) con salida parseable y baja cuarentena de formato (98,4 % de conformidad en TracerTraj sin GT).
- Investigacion sobre atribucion de fallos: reproducir y comparar tecnicas de tracer con conjuntos como TracerTraj y Who&When sobre un checkpoint Apache-2.0 de una sola GPU.
- Asistente de revision en autopsias post-mortem: herramienta interna para ingenieros que revisan trazas; el modelo propone candidato y paso y el ingeniero valida.
- Control de calidad de datos de entrenamiento de agentes: detectar en grandes corpus sinteticos de trayectorias donde falla un agente para filtrar o corregir ejemplos antes de reentrenar.
- Despliegue en entornos con recursos limitados: al requerir ~12,6 GB de pico en entrenamiento (y contexto recomendado <= 12k en 24 GB) es viable ejecutarlo en una estacion de trabajo con una RTX 4090 single-card fuera de la nube.

## Benchmarks y rendimiento
Resultados publicados en la model card. Los numeros condicionales de la base descansan sobre muy pocos registros parseables (de 2 a 33), por lo que el autor los califica de anecdoticos; la mejora robusta es la de formato.

| Modelo | Conjunto | Agente % | Paso % | Conjunta % | Parseos fallidos |
|---|---|---:|---:|---:|---:|
| Base | TracerTraj w/o GT | 93,94 | 63,64 | 63,64 | 757/790 |
| SFT | TracerTraj w/o GT | 96,65 | 83,27 | 83,27 | 13/790 |
| Base | TracerTraj w/ GT | 64,29 | 50,00 | 50,00 | 176/190 |
| SFT | TracerTraj w/ GT | 86,63 | 63,64 | 63,64 | 3/190 |
| Base | Who&When w/o GT | 50,00 | 50,00 | 50,00 | 182/184 |
| SFT | Who&When w/o GT | 59,54 | 30,00 | 29,41 | 11/184 |
| Base | Who&When w/ GT | 33,33 | 66,67 | 33,33 | 181/184 |
| SFT | Who&When w/ GT | 61,85 | 30,59 | 30,00 | 11/184 |

Cifras clave anunciadas:
- Conformidad de formato de 4,2 % a 98,4 % en TracerTraj sin GT (33/790 -> 777/790).
- Precision conjunta del 83,3 % en TracerTraj sin GT y del 29,4 % en Who&When sin GT.
- Subconjunto mas dificil: Who&When Hand-Crafted, con 2,2 % de precision de paso (1/45), un estilo de anotacion ausente del entrenamiento.

## Requisitos de hardware
- VRAM estimada para inferencia: pico de ~12,6 GB durante el entrenamiento QLoRA; el autor recomienda mantener la inferencia BF16 del modelo fusionado y evitar cargarlo con cuantizacion de 4 bits.
- GPU recomendadas: entrenamiento y evaluacion se realizaron en una RTX 4090 D de 24 GB; para contextos superiores a 12k el autor recomienda la ruta de adaptador (base en 4 bits + LoRA) en lugar del modelo fusionado.
- Cabe en GPU consumer: si, en una RTX 4090 / 4090 D de 24 GB con contexto <= 12k.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, `device_map="auto"` y `dtype=torch.bfloat16`; el repo indica endpoints compatibles. Degradacion con llama.cpp, Ollama, vLLM o TGI: no disponible.
- Latencia y throughput: no disponible (entrenamiento a 96 s por paso no equivale a inferencia; no se publican cifras de inferencia).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento (atribucion de fallos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-Tracer-7B (este) | 9,09 B (87,3 M entrenables) | 16k train / 32k eval | 83,27 % conjunto en TracerTraj sin GT; 29,41 % en Who&When sin GT | Apache-2.0 | Hugging Face NVIC |
| K2-Horizon-7B (base, IFM) | 9,00 B | no disponible | 63,64 % conjunto en TracerTraj sin GT (33/790 parseados); 50 % en Who&When sin GT | no disponible | Hugging Face IFM |
| AgenTracer-8B | 8 B (referenciado por el autor) | no disponible | no disponible (el autor aclara que este modelo no es el oficial) | no disponible | no disponible |

No se dispone de otros modelos comparables de atribucion de fallos con datos publicados en la informacion proporcionada.

## Limitaciones y advertencias
- No es el modelo oficial AgenTracer-8B: la model card indica explicitamente que se trata de una adaptacion SFT sobre K2-Horizon-7B, no el modelo original.
- Degradacion fuera de dominio: en Who&When (184 registros, conjunto solo de evaluacion) la precision de paso cae al 30 % y en el subconjunto Hand-Crafted al 2,2 % (1/45), por ausencia de ese estilo de anotacion en el entrenamiento.
- Riesgo de alucinacion de agente y paso: la salida es una etiqueta unica y el modelo puede emitirla aun con trazas mal formadas; se recomienda parseo robusto y validacion del paso contra la traza.
- Advertencia tecnica de carga: no cargar el modelo fusionado con cuantizacion de 4 bits; usar BF16 y `trust_remote_code=True`; en 24 GB limitar el contexto a 12k.
- Cobertura linguistica limitada a ingles y chino; no se reportan evaluaciones en otros idiomas.
- Los numeros condicionales de la base se apoyan en 2-33 registros parseados, por lo que las comparaciones absolutas con la base no son fiables.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales especificadas, aunque el uso de `trust_remote_code=True` implica ejecutar codigo remoto del autor.
- Estabilidad y sesgos: no se documentan analisis de sesgos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/NVIC/K2-Horizon-Tracer-7B
- Repositorio GitHub: https://github.com/HelloNVIC/K2-Horizon-Tracer-7B
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Paper referenciado (arXiv:2509.03312): https://arxiv.org/abs/2509.03312
