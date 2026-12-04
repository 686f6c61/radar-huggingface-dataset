# SusanHill/zils-lite-Bknowline

## Resumen

zils-lite-Bknowline es un modelo de lenguaje de 852.985.920 parametros publicado por el usuario SusanHill en Hugging Face. Se trata de un "soup" (mezcla de pesos) construido sobre la familia Qwen3.5-0.8B, en el que se han fusionado el soup publico d3-lite (representado por joamCriff123/zils-lite-l1125a y joamCriff123/zils-lite-l1123q) y el vector de tarea completo, es decir, la diferencia de pesos respecto a Qwen/Qwen3.5-0.8B, del modelo de decision PelaAI/KnowLine-0.8B-Gen1, aplicado sobre las capas de lenguaje.

El modelo se presenta con las etiquetas "zils", "decision" y "d3-lite", lo que sugiere una orientacion hacia tareas de decision y clasificacion dentro del ecosistema zils. El repositorio incluye codigo personalizado (custom_code) y pesos en formato safetensors, con un tamano total de 1,7 GB y licencia Apache-2.0.

La relevancia de esta ficha es limitada pero concreta: se trata de un experimento de fusion de pesos de la comunidad, con 23 descargas y sin likes en el momento de la consulta, lo que indica un uso incipiente. No se dispone de model card extensa, resultados de benchmarks ni documentacion de entrenamiento mas alla de la nota tecnica citada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B; detalles no disponibles) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es un "soup body" del soup publico d3-lite, al que se le ha incorporado el vector de tarea completo del modelo PelaAI/KnowLine-0.8B-Gen1 sobre las capas de lenguaje. El vector de tarea se define como la diferencia entre los pesos de KnowLine-0.8B-Gen1 y los de Qwen/Qwen3.5-0.8B, su modelo base. Se trata, por tanto, de una tecnica de edicion de pesos por aritmetica de vectores de tarea (task arithmetic) combinada con model souping, no de un reentrenamiento desde cero.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo fases de RLHF, DPO o ajuste supervisado en el modelo resultante. La model card menciona un archivo NOTICE con detalles adicionales, pero su contenido no esta incluido en la informacion proporcionada. El repositorio incluye codigo personalizado, lo que implica que la carga del modelo puede requerir confiar en codigo remoto o replicar la logica de fusion.

## Capacidades

- Generacion de texto: heredada de la base Qwen3.5-0.8B, aunque no se documentan capacidades concretas en la model card.
- Tareas de decision: la etiqueta "decision" y la incorporacion del vector de tarea de KnowLine-0.8B-Gen1 sugieren una orientacion hacia clasificacion o toma de decisiones, sin especificar el formato de salida.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas no esta cumplimentado.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Experimentacion con fusion de pesos: el modelo sirve como banco de pruebas para estudiar como afecta la inyeccion de un vector de tarea de un modelo de decision sobre un soup de la familia Qwen3.5-0.8B, comparando la salida con la de los modelos de origen.
- Clasificacion ligera en entornos con recursos limitados: con menos de 1000 millones de parametros y pesos en safetensors, puede desplegarse en una sola GPU de gama media para tareas de decision acotadas, siempre que se valide su comportamiento.
- Prototipado rapido de pipelines de decision: al derivar de un modelo de decision Apache-2.0, puede integrarse en prototipos de enrutamiento o etiquetado donde la latencia y el coste importan mas que la precision maxima.
- Investigacion sobre model souping: util para reproducir y analizar la receta descrita (soup d3-lite mas vector de tarea) y medir su efecto frente a los checkpoints individuales.
- Evaluacion de calidad de fusiones comunitarias: permite comparar el rendimiento del soup frente a Qwen3.5-0.8B y KnowLine-0.8B-Gen1 en tareas de decision, como paso previo a adoptar modelos fusionados en produccion.
- Base para ajuste fino posterior: al ser un modelo pequeno con licencia permisiva, puede servir como punto de partida para un fine-tuning supervisado en dominios especificos de decision, con coste de computo reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 1,7 GB para pesos, mas overhead; en la practica, entre 2,5 y 4 GB segun longitud de contexto y batch.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,9 GB para pesos; en 4 bits, aproximadamente 0,5 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente en fp16; para produccion con concurrencia, una A10G, L4 o A100 ofrece margen.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6-8 GB de VRAM o mas, especialmente con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son opciones habituales para modelos de este tamano, aunque la presencia de codigo personalizado puede requerir verificar la compatibilidad de la arquitectura con cada runtime antes de usarlo.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| zils-lite-Bknowline | 852.985.920 | no disponible | apache-2.0 | Soup con vector de tarea de decision; 23 descargas |
| Qwen/Qwen3.5-0.8B | no disponible en la informacion | no disponible | no disponible en la informacion | Modelo base de la familia Qwen3.5 |
| PelaAI/KnowLine-0.8B-Gen1 | no disponible en la informacion | no disponible | apache-2.0 | Modelo de decision cuyo vector de tarea se incorpora |
| joamCriff123/zils-lite-l1125a y l1123q | no disponible en la informacion | no disponible | no disponible en la informacion | Componentes del soup d3-lite |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar de Qwen3.5-0.8B y de un modelo de decision, puede reproducir sesgos presentes en sus datos de origen, sin que el autor los haya evaluado.
- Riesgo de alucinacion: no evaluado; los modelos de menos de 1000 millones de parametros y las fusiones de pesos sin validacion tienden a producir salidas inconsistentes en tareas abiertas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados, por lo que no deben asumirse capacidades multilingues ni ventanas largas.
- Restricciones de licencia: la licencia es Apache-2.0, lo que permite uso comercial, pero el repositorio incluye codigo personalizado y un archivo NOTICE cuyo contenido no se ha verificado; conviene revisarlo antes de desplegar.
- Caveat de produccion: es un experimento comunitario con 23 descargas, sin benchmarks ni evaluaciones publicadas; no se recomienda su uso en produccion sin una validacion propia exhaustiva frente a los modelos de origen.
- Trazabilidad: la receta de fusion depende de pesos de terceros (joamCriff123, PelaAI); la reproducibilidad no esta garantizada si esos repositorios cambian o se eliminan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SusanHill/zils-lite-Bknowline
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo de decision KnowLine-0.8B-Gen1: https://huggingface.co/PelaAI/KnowLine-0.8B-Gen1
- Componente del soup zils-lite-l1125a: https://huggingface.co/joamCriff123/zils-lite-l1125a
- Componente del soup zils-lite-l1123q: https://huggingface.co/joamCriff123/zils-lite-l1123q
