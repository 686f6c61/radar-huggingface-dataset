# tensorwire/NVIDIA-Nemotron-3-Super-120B-A12B-int5k32

## Resumen

NVIDIA-Nemotron-3-Super-120B-A12B-int5k32 es una cuantizacion a 5 bits (formato propietario int5k32) del modelo nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16, realizada por Tensorwire. El modelo original lo desarrolla NVIDIA y emplea la arquitectura nemotron_h (hibrida, con capas Mamba y atencion, segun el identificador de arquitectura del repo), con un diseno MoE de 120B parametros totales y 12B activos, segun indica su propio nombre.

Problema que resuelve: reducir el peso en disco de un modelo de 120B (de BF16 a un formato de ~5,5 bits por peso), permitiendo alojar el modelo en ~84,61 GB. La relevancia es practica: hacer viable un modelo de gran tamano en menos memoria, a cambio de depender de un motor especifico de inferencia.

Es importante senalar que esta cuantizacion no es un GGUF estandar ni un checkpoint cargable por transformers o vLLM: solo funciona con el motor Tensorwire. Para otros motores debe usarse el repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (hibrida; la model card menciona capas Mamba y atencion) |
| Parametros totales | ~120B (segun el nombre del modelo; no verificado en la model card) |
| Parametros activos | ~12B MoE (segun el nombre del modelo; la model card menciona "expertos" y "router") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5k32 (~5,5 bits por peso), F16, F32 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (other) |
| Formato de pesos | safetensors por capas (88 archivos L00000-L00087) + skeleton.safetensors; diseno propio de Tensorwire, no GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido del tipo nemotron_h, que combina capas Mamba con atencion. Es un modelo Mixture-of-Experts (MoE) con ~120B parametros totales y ~12B activos, segun la nomenclatura del repositorio. El repertorio de la cuantizacion indica que las capas lineales, los expertos, el router y la cabeza de salida usan int5k32; el embedding, las normas previas a cada capa y el bias del router se guardan en FP16; y seis tensores pequenos de cada capa Mamba se mantienen en FP32.

Sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF/DPO, innovaciones como decodificacion especulativa o atencion lineal) no se aporta informacion en la model card proporcionada: no disponible. La cuantizacion de Tensorwire aplica una estructura de bloques identica a la de Q5_K de llama.cpp (grupos de 256 pesos divididos en 8 bloques de 32, cada peso entero de 5 bits, escala y minimo de 6 bits por bloque y dos factores FP16 por grupo), pero con un orden de bytes propio. Se descartaron las capas draft del original (mtp.layers.*) y se recorto el bias del router a FP16.

## Capacidades

- Generacion de texto y conversacion (pipeline_tag: text-generation, tipo conversational).
- Razonamiento y uso de expertos MoE (estructura del modelo).
- Capacidades de codigo, matematicas o vision: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo de 120B en infraestructura propia con el motor Tensorwire: al ocupar 84,61 GB en disco, permite servir el modelo en nodos con memoria suficiente sin cargar pesos BF16 completos.
- Investigacion en cuantizacion de modelos MoE grandes: util como caso practico para evaluar esquemas de 5 bits con bloques tipo Q5_K frente al BF16 original.
- Evaluacion comparativa de calidad bajo cuantizacion: permite medir la deriva de respuestas respecto al modelo base BF16 en tareas de texto generativo.
- Integracion en pipelines internos con Tensorwire: si la organizacion ya usa este motor, el modelo puede sustituir al original reduciendo huella de almacenamiento y ancho de banda de E/S.
- Archivo y distribucion controlada: el peso reducido facilita copias y verificacion de integridad mediante MANIFEST.md5 en entornos con limites de almacenamiento.
- Experimentos de inferencia conversacional en entornos aislados: el chat_template.jinja y los archivos del tokenizer se conservan sin cambios, permitiendo reutilizar el formato de conversacion del modelo original dentro del motor soportado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que las puntuaciones de benchmark de la tarjeta original corresponden a los pesos originales y al software del fabricante, no a esta cuantizacion.

## Requisitos de hardware

- VRAM estimada: al menos ~84,61 GB solo para los pesos (tamano del repo), mas memoria de activaciones y KV/estado de inferencia no especificada. La model card no aporta cifras de activaciones ni de contexto.
- GPU recomendadas: no disponible. Por el tamano, serian necesarias GPUs de clase datacenter (A100 80 GB, H100 80 GB o superiores), pero la informacion no lo confirma.
- Cabe en GPU consumer: no disponible; con 84,61 GB de pesos, no cabe en una GPU consumer individual de memoria estandar.
- Opciones de despliegue: exclusivamente el motor Tensorwire. No es compatible con transformers, vLLM ni llama.cpp (no es GGUF); para esos motores debe usarse el repositorio original.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/motor | Licencia | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3-Super-120B-A12B-int5k32 (este) | ~120B (12B activos, segun nombre) | no disponible | int5k32 safetensors por capas / Tensorwire | NVIDIA Nemotron Open Model License | Cuantizado, 84,61 GB |
| NVIDIA-Nemotron-3-Super-120B-A12B-BF16 (base) | ~120B (12B activos, segun nombre) | no disponible | safetensors BF16 / transformers, vLLM | NVIDIA Nemotron Open Model License | Sin cuantizar, mayor peso |
| Otros modelos de ~120B MoE | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Los pesos de 5 bits son cercanos a los originales pero no iguales; las respuestas pueden diferir del modelo BF16.
- La cuantizacion pierde precision en los tensores FP16 y en el bias del router (e_score_correction_bias), cuyos valores cambian ligeramente.
- Dependencia total del motor Tensorwire: transformers y vLLM no pueden cargar este layout como modelo; el .safetensors se abre en cualquier lector, pero no es ejecutable fuera de ese motor.
- No es un GGUF: no sirve para llama.cpp ni Ollama.
- config.json sigue nombrando las capas draft (num_nextn_predict_layers) que fueron eliminadas, y referencia archivos Python del repositorio original que no estan incluidos.
- Los benchmarks de la tarjeta original no son aplicables a esta cuantizacion.
- Licencia: NVIDIA Nemotron Open Model License (terminos "other"); deben revisarse las restricciones de uso comercial en el enlace de licencia antes de usar en produccion.
- Aplican tambien las limitaciones, riesgos y recomendaciones de uso del modelo original.
- Sesgos conocidos y riesgos de alucinacion: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tensorwire/NVIDIA-Nemotron-3-Super-120B-A12B-int5k32
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Revision del modelo base citada: 2dc98e2afe4face0e4ce40972a915c45368bd34a (no se proporciona URL directa)
- Paper, blog, repositorio o demo: no disponible
