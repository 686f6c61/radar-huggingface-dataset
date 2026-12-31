# ushah/OrbitAlign-Qwen2.5-VL-3B-F100

## Resumen

OrbitAlign-Qwen2.5-VL-3B-F100 es un adaptador LoRA publicado por el usuario ushah sobre el modelo base Qwen/Qwen2.5-VL-3B-Instruct. El adaptador forma parte del trabajo titulado *When the Agent Turns: Correctness-Aware Multimodal Reasoning over Panoramic Yaw Orbits*, y corresponde al checkpoint etiquetado como F100. Su propósito es especializar el modelo base en razonamiento espacial sobre panoramas y en la interpretación de rotaciones de yaw (orientación horizontal) en entornos panorámicos, una tarea relevante para agentes multimodales que deben razonar sobre vistas de 360 grados.

El repositorio contiene únicamente los pesos del adaptador (0,8 GB, formato safetensors con configuración PEFT), no el modelo completo. Para utilizarlo es necesario cargar el modelo base Qwen2.5-VL-3B-Instruct en la revisión fijada 66285546d2b821cf421d4f5eb2576359d3770cd3 junto con su procesador de imágenes. La evaluación asociada se realiza sobre el conjunto YawOrbit-Bench, también publicado por el autor.

La relevancia de este adaptador radica en que aborda un nicho concreto —el razonamiento espacial correcto sobre órbitas de yaw en panoramas— con un coste de entrenamiento bajo (LoRA sobre un modelo de 3B) y con artefactos de reproducibilidad explícitos, como el hash SHA-256 de los pesos y el manifiesto del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-3B-Instruct (transformer multimodal con vision encoder) |
| Parametros totales | No disponible (el adaptador pesa 0,8 GB; el modelo base tiene aproximadamente 3B parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card remite a la licencia y terminos del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye mediante LoRA sobre Qwen2.5-VL-3B-Instruct, un modelo multimodal de tipo transformer con codificador de visión y pipeline image-text-to-text. El repositorio solo incluye los pesos del adaptador; la configuración PEFT referencia el modelo base en Hugging Face en lugar de la ruta local usada durante el entrenamiento, aunque el archivo de pesos es idéntico al evaluado. Se documenta el hash SHA-256 del adaptador (f24fd4290c83f97974294149ce3a8644580e5305ae9f02a4a8d326fbd1f2d638) y un checkpoint_manifest.json con el hash de la configuración original para verificar correspondencia con el checkpoint evaluado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El nombre del checkpoint (F100) y la referencia al artículo sugieren un proceso de ajuste orientado a corrección en razonamiento multimodal sobre órbitas de yaw panorámicas, pero los detalles concretos del procedimiento no están disponibles en la información proporcionada.

## Capacidades

- Razonamiento espacial sobre panoramas y rotaciones de yaw (orientación horizontal) en imágenes de 360 grados.
- Comprensión imagen-texto (pipeline image-text-to-text) heredada del modelo base Qwen2.5-VL-3B-Instruct.
- Generación de texto condicionada a imagen, con especial énfasis en tareas de corrección de razonamiento espacial.
- Evaluación específica mediante el benchmark YawOrbit-Bench.
- Capacidades multimodales generales del modelo base (visión y texto), aunque el adaptador está especializado en el dominio panorámico.
- Soporte de tool calling, agentes multi-paso, modo thinking o audio: no disponible en la información proporcionada para este adaptador.

## Casos de uso

- Razonamiento sobre panoramas en agentes robóticos: el adaptador permite interpretar vistas de 360 grados y determinar la orientación (yaw) correcta de un agente, útil en navegación y localización en interiores.
- Evaluación de corrección espacial en investigación: sirve como checkpoint de referencia para reproducir los resultados de YawOrbit-Bench usando el prompt y el scorer del artículo.
- Análisis de imágenes equirectangulares: aplicable a tareas de descripción y razonamiento sobre fotografías panorámicas donde la orientación relativa entre elementos es crítica.
- Sistemas de asistencia visual con orientación: integrable en aplicaciones que necesitan responder preguntas del tipo "¿hacia dónde mira el objeto?" o "¿qué hay a la izquierda tras girar X grados?".
- Investigación en adaptación eficiente (PEFT): ejemplo reproducible de ajuste LoRA sobre un modelo multimodal de 3B con artefactos de verificación (hashes y manifiesto).
- Prototipado de agentes multimodales de bajo coste: al partir de un modelo de 3B, permite experimentar con razonamiento espacial en hardware modesto antes de escalar a modelos mayores.
- Benchmarking comparativo: uso como línea base especializada frente a Qwen2.5-VL-3B-Instruct sin adaptar en tareas de yaw y panoramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a YawOrbit-Bench y al repositorio OrbitAlign para scripts y puntuaciones, pero no incluye cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo base de 3B, el requisito vendrá determinado por el modelo base y la precisión de carga (orientativamente, varios GB de VRAM en fp16/bf16 y menos en cuantización de 4-8 bits, aunque no se aportan cifras oficiales).
- GPU recomendadas: no disponible en la información proporcionada; el tamaño del modelo base (3B) sugiere compatibilidad con GPU de consumo de gama alta, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño del adaptador (0,8 GB) y del modelo base (3B) lo hacen plausible, pero no hay datos oficiales.
- Opciones de despliegue: no disponible; el repositorio usa la librería peft, por lo que la carga requerirá PEFT junto con el modelo base. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OrbitAlign-Qwen2.5-VL-3B-F100 | Adaptador LoRA sobre 3B | No disponible | Razonamiento espacial en panoramas y yaw | No disponible (remite al base) | Hugging Face (ushah) |
| Qwen/Qwen2.5-VL-3B-Instruct | ~3B | No disponible en esta ficha | Multimodal general imagen-texto | Segun modelo base | Hugging Face (Qwen) |
| Otros adaptadores LoRA sobre Qwen2.5-VL | No disponible | No disponible | Variables | No disponible | No disponible |

La comparación directa más relevante es frente al modelo base Qwen2.5-VL-3B-Instruct sin adaptar, ya que el adaptador solo modifica un subconjunto de pesos mediante LoRA y hereda arquitectura, contexto e idiomas del base. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA; es imprescindible cargar el modelo base Qwen2.5-VL-3B-Instruct en la revisión fijada 66285546d2b821cf421d4f5eb2576359d3770cd3 y su procesador de imágenes.
- La licencia no está indicada en el repositorio; la model card remite a la licencia y términos del modelo base, que deben verificarse antes de cualquier uso comercial.
- No se documentan idiomas soportados ni longitud de contexto específica del adaptador; estos valores dependen del modelo base.
- La especialización en panoramas y yaw puede degradar el rendimiento en tareas multimodales generales fuera de ese dominio, aunque no se aportan datos al respecto.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; al heredar del modelo base, arrastra los sesgos y limitaciones de Qwen2.5-VL-3B-Instruct.
- Para comparar resultados es obligatorio usar el prompt y el scorer del artículo, así como la revisión fijada del modelo base; de lo contrario las cifras no serán comparables.
- El adaptador tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria externa.
- No se proporcionan datos de cuantización, latencia ni requisitos de hardware verificados.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/ushah/OrbitAlign-Qwen2.5-VL-3B-F100
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Dataset de evaluación YawOrbit-Bench: https://huggingface.co/datasets/ushah/YawOrbit-Bench
- Repositorio de código OrbitAlign: https://github.com/Uzshah/OrbitAlign
