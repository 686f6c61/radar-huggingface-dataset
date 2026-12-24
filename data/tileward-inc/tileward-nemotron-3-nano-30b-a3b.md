# Tileward-Inc/Tileward-Nemotron-3-Nano-30B-A3B

## Resumen

Tileward-Nemotron-3-Nano-30B-A3B es una version comprimida del modelo MoE de NVIDIA Nemotron 3 Nano 30B-A3B (publicado en BF16). Lo desarrolla Tileward, una compania que aplica tecnicas propias de compresion de pesos al modelo base de NVIDIA, reduciendo su huella en disco de 63,2 GB a 21,1 GB, es decir, un factor de reduccion de 3,0x. El modelo se presenta como text-generation de tipo mixture-of-experts, con una evaluacion declarada de 73,1 de precision en MMLU (5-shot), frente a los 73,4 del modelo original sin comprimir.

La relevancia de esta ficha radica, sobre todo, en su modelo de disponibilidad: **los pesos no estan publicados en Hugging Face**. La model card indica explicitamente que la distribucion se realiza bajo peticion previa reunion comercial con un ingeniero de Tileward. Esto convierte al modelo en un artefacto cerrado para la comunidad, pese a estar alojado en un repositorio de Hugging Face y a derivar de una licencia abierta.

La arquitectura subyacente es la del Nemotron 3 Nano 30B-A3B de NVIDIA, un Moe con etiquetas think de razonamiento en el modelo base. Los datos de entrenamiento, longitud de contexto, cuantizaciones disponibles e idiomas soportados no aparecen en la informacion proporcionada; se detallan como "no disponible". La licencia aplicable es la NVIDIA Nemotron Open Model License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), derivada de NVIDIA Nemotron 3 Nano 30B-A3B |
| Parametros totales | 30B (segun el nombre del modelo; no se detalla desglose en la informacion proporcionada) |
| Parametros activos | No disponible (el sufijo A3B sugiere aproximadamente 3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el artefacto es una compresion propia de Tileward a 21,1 GB (frente a 63,2 GB en BF16) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | NVIDIA Nemotron Open Model License (licencia de tipo "other") |
| Formato de pesos | No disponible; los pesos no se distribuyen publicamente en el repositorio |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del NVIDIA Nemotron 3 Nano 30B-A3B en formato BF16. Tal como indica el nombre, se trata de un modelo MoE de 30B parametros totales con un subconjunto de expertos activos por token; el repositorio etiqueta el artefacto con "moe" y con la relacion de modelo base "quantized" respecto a nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16. No se ha proporcionado informacion sobre capas, numero de expertos, mecanismo de enrutamiento, atencion ni uso de etiquetas think en esta ficha, aunque la model card del modelo base de NVIDIA las menciona en su publicacion original.

El entrenamiento subyacente corresponde al del modelo de NVIDIA; Tileward solo aplica post-procesado de compresion de pesos, no reentrenamiento. La fuente oficial del modelo declara una precision de 73,4 en MMLU (5-shot) para el original en BF16, y la model card de Tileward reporta 73,1 tras la compresion, lo que representa una perdida de 0,3 puntos de precision a cambio de una reduccion de tamano de 63,2 GB a 21,1 GB en disco. No se especifican detalles del metodo de compresion, ni si se altera la precision numerica de los expertos o la estructura de enrutamiento. No consta informacion sobre datasets de entrenamiento, numero de tokens, composicion del dataset ni proceso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva segun pipeline_tag "text-generation".
- Razonamiento y conocimiento general, con un resultado declarado de 73,1 de precision en MMLU (5-shot).
- Compatibilidad con tool calling y function calling: no se indica explicitamente en la informacion proporcionada; el modelo base de NVIDIA en BF16 si se publica con capacidades de agente, pero esta ficha no lo confirma para la version Tileward.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no figuran en la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponible para esta version; la model card original del base menciona etiquetas think, pero la informacion de Tileward no las detalla.
- Eficiencia de despliegue: al ocupar 21,1 GB en lugar de 63,2 GB, permite inferencia y almacenamiento en hardware mas modesto que el original en BF16.
- Distribucion bajo peticion: acceso restringido mediante reunion con el equipo de Tileward, no descarga directa desde Hugging Face.

## Casos de uso

- Despliegue en servidores con VRAM limitada: la compresion a 21,1 GB permite cargar el modelo en una unica GPU de 24 GB o 32 GB (por ejemplo, RTX 4090 o A6000) donde el BF16 original (63,2 GB) requeriria varias GPUs o cuantizacion adicional. Es su principal ventaja practica.
- Prototipado de asistentes conversacionales internos: al mantener un MMLU (5-shot) de 73,1, muy cercano al 73,4 del original, el modelo sirve para evaluaciones internas de calidad de texto generado en tareas generales de conocimiento y redaccion.
- Investigacion comparativa de metodos de compresion: sirve como referencia empirica de que una reduccion de 3x en peso puede conservar la precision MMLU con una perdida de 0,3 puntos, util para equipos que evaluan tecnicas de cuantizacion o poda.
- Inferencia en entornos con almacenamiento y ancho de banda restringidos: donde cargar 63,2 GB en disco o en memoria de intercambio no es viable, la version de 21,1 GB reduce tiempo de carga inicial y coste de almacenamiento en repositorios internos.
- Evaluacion previa a integracion en produccion: al no existir pesos publicos, sirve en la fase de due diligence tecnica para comparar el binomio tamano-rendimiento con alternativas como el modelo original cuantizado a formatos GGUF o AWQ.
- Despliegue en multiples instancias: al ser tres veces menor en disco, permite alojar varias replicas en un mismo nodo o repartir el mismo proceso entre contenedores sin agotar el disco local, util en orquestadores con limite de imagen.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por Hugging Face; "verified": false).

| Modelo | Tamano en disco | MMLU (5-shot) |
|---|---|---|
| Nemotron 3 Nano 30B-A3B (original, BF16) | 63,2 GB | 73,4 |
| Tileward-Nemotron-3-Nano-30B-A3B | 21,1 GB | 73,1 |

No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, MATH, IFEval, etc.) en la informacion proporcionada. Tampoco se ha facilitado el detalle del protocolo de evaluacion mas alla de "MMLU 5-shot" sobre el dataset cais/mmlu.

## Requisos de hardware

- VRAM estimada: 21,1 GB de pesos en disco; asumiendo carga en GPU en el mismo rango de precision, se necesita al menos una GPU con 24 GB para inferencia con margen para cache KV y activaciones; para contexto largo no se dispone del dato de longitud de contexto, por lo que el pico de memoria no puede estimarse con precision.
- GPU recomendadas: NVIDIA A10G (24 GB), L4 (24 GB), RTX 4090 (24 GB), RTX A6000 (48 GB) o A100 (40/80 GB) para holgura con contexto amplio y procesamiento por lotes.
- Cabe en GPU de consumo: si, en modelos con 24 GB o mas (RTX 3090, RTX 4090); no cabe en GPUs de 12 GB o 16 GB sin cuantizacion adicional, que no se documenta.
- Opciones de despliegue: no se indican formatos de pesos ni motores soportados en la model card; no se confirma compatibilidad con vLLM, llama.cpp, Ollama, TGI ni TensorRT-LLM. Dado que los pesos no son publicos, estas opciones quedan sujetas a los formatos que entregue Tileward.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (5-shot) | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tileward-Nemotron-3-Nano-30B-A3B | 30B totales (MoE) | No disponible | 73,1 | 21,1 GB | NVIDIA Nemotron Open Model License | Bajo peticion, sin pesos publicos |
| NVIDIA Nemotron 3 Nano 30B-A3B (-BF16) | 30B totales (MoE) | No disponible en la informacion proporcionada | 73,4 | 63,2 GB | NVIDIA Nemotron Open Model License | Sesion publica en Hugging Face |
| Alternativas MoE abiertas de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se ha proporcionado informacion suficiente para establecer comparativas con otros modelos de la misma categoria fuera del modelo base de NVIDIA.

## Limitaciones y advertencias

- Pesos no publicados: la model card declara explicitamente que los pesos no se alojan en el repositorio y solo se entregan bajo peticion mediante reunion comercial. No es un modelo descargable de forma directa.
- Solo se declara un benchmark (MMLU 5-shot) y con verificacion desactivada ("verified": false); no hay evidencias publicas de rendimiento en codigo, matematicas, razonamiento largo ni tareas de agente para confirmar que la compresion 3x preserve esas capacidades.
- Licencia NVIDIA Nemotron Open Model License: licencia "other" con terminos propietarios de NVIDIA, que pueden incluir condiciones de uso responsable, atribucion y restricciones. Es imprescindible revisar el enlace de la licencia antes de cualquier uso comercial.
- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar del modelo base, los sesgos del original aplican, pero no se documentan aqui.
- Riesgo de alucinacion: no evaluado en la informacion disponible; no hay pruebas de faithfulness o calibracion.
- Limitaciones de contexto e idioma: no se publica informacion sobre longitud de contexto ni sobre idiomas soportados; un resultado bajo en idiomas cubiertos o contexto corto impediria su uso en casos de conversacion multi-turno extensa.
- Compresion no verificada externamente: el resultado 73,1 vs. 73,4 es una autoevaluacion de Tileward sin protocolo reproducible detallado ni verificacion independiente.
- Repositorio con 0 descargas y 0 likes en el momento de redactar la ficha, y una actualizacion reciente (13 de diciembre de 2026); conviene comprobar cambios en la model card antes de tomar decisiones.
- Advertencia de proceso: la model card menciona etiquetas think entorno al modelo base, pero no se confirma su comportamiento en la version comprimida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Nemotron-3-Nano-30B-A3B
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Web de Tileward: https://tileward.com
- Investigacion de Tileward: https://tileward.com/research/
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Enlace de contacto para solicitar acceso: https://calendar.app.google/hg2DzFTxKJgwFWm19
