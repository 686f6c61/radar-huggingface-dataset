# yanjunfu/LogT-RL

## Resumen

LogT-RL es un checkpoint de aprendizaje por refuerzo (RL) derivado de Qwen2.5-VL-7B-Instruct, desarrollado por Yanjun Fu y colaboradores (con afiliaciones que incluyen investigadores de Adobe Research segun la lista de autores) y presentado en el articulo "LogT: Logically Think with Images for Visual Search" en NeurIPS 2026. El modelo aborda el problema de la busqueda visual: razonar sobre imagenes de forma iterativa para localizar objetos, regiones o informacion dentro de una escena visual, combinando el razonamiento textual con operaciones sobre la propia imagen.

Se trata de un modelo de vision-lenguaje de aproximadamente 8.290 millones de parametros construido sobre la arquitectura Qwen2.5-VL (transformer multimodal con vision encoder y decoder de lenguaje), afinado mediante RL para mejorar el razonamiento multi-paso en tareas de busqueda visual. El checkpoint se distribuye en formato safetensors con pesos completos (16,6 GB de repositorio) y es compatible con transformers y text-generation-inference.

Su relevancia actual radica en que aplica tecnicas de RL (en la linea de los modelos con modo de razonamiento) a un dominio multimodal concreto, la busqueda visual, donde el modelo debe "pensar con imagenes" en lugar de limitarse a describirlas. La informacion publica disponible es escasa: la model card es minima y no detalla hiperparametros de entrenamiento, datos ni resultados numericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL: vision encoder + decoder de lenguaje) |
| Parametros totales | 8.292.166.656 (~8,29 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-7B-Instruct, un transformer multimodal compuesto por un codificador visual y un decoder de lenguaje autorregresivo. Sobre esa base, LogT-RL aplica un proceso de aprendizaje por refuerzo orientado a la busqueda visual, segun se describe en el articulo asociado (NeurIPS 2026). El objetivo declarado es que el modelo razone logicamente con las imagenes de forma iterativa, en lugar de responder de manera directa.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset de RL, la funcion de recompensa empleada, ni si se utilizaron tecnicas como DPO, PPO o GRPO. Tampoco se detallan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) mas alla del propio mecanismo de razonamiento visual que da nombre al trabajo. Toda esta informacion debe consultarse en el paper arXiv:2611.19200.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Busqueda visual: localizacion y razonamiento sobre regiones u objetos dentro de una imagen mediante pasos intermedios.
- Razonamiento multi-paso ("thinking") orientado a tareas visuales, segun la propuesta del articulo.
- Comprension de imagenes en conversaciones multi-turno (hereda la naturaleza conversacional de Qwen2.5-VL-Instruct).
- Capacidades de codigo, matematicas y tool calling: presumiblemente heredadas del modelo base, aunque no confirmadas en la informacion disponible.
- Capacidades multilingues: no confirmadas en la informacion disponible.

## Casos de uso

- Busqueda visual en catalogos de producto: el modelo puede razonar sobre una imagen de consulta y localizar articulos similares dentro de una escena, usando pasos intermedios de razonamiento para acotar la region relevante.
- Analisis de imagenes medicas o tecnicas asistido: localizacion de regiones de interes con justificacion paso a paso, util para revision humana posterior.
- Automatizacion de inspeccion visual: dado un conjunto de imagenes (por ejemplo, de una linea de produccion), el modelo razona sobre anomalias o elementos concretos y describe su ubicacion.
- Asistentes de accesibilidad: descripcion razonada de escenas y localizacion de objetos para usuarios con discapacidad visual, con explicaciones intermedias.
- Documentos y capturas de pantalla: extraccion y localizacion de informacion en interfaces o documentos escaneados mediante razonamiento visual iterativo.
- Investigacion en RL multimodal: punto de partida para experimentos de aprendizaje por refuerzo sobre tareas de grounding y busqueda visual, dado que es un checkpoint RL publicado.
- Moderacion de contenido visual: identificacion razonada de elementos concretos en imagenes con trazabilidad del razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de resultados; deben consultarse en el paper arXiv:2611.19200.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): en torno a 16-17 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 8-9 GB; con 4 bits: aproximadamente 4-5 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en produccion; RTX 4090 (24 GB) para inferencia en bf16 con margen ajustado.
- GPU de consumo: cabe en RTX 4090 en bf16; en GPUs de 12-16 GB requeriria cuantizacion, aunque no se han publicado pesos GGUF/AWQ oficiales.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible); llama.cpp/Ollama/vLLM no confirmados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| LogT-RL (este) | ~8,29 B | no disponible | no disponible | Vision-lenguaje con RL para busqueda visual |
| Qwen2.5-VL-7B-Instruct (base) | ~8,29 B | no disponible | no disponible en la informacion | Vision-lenguaje generalista con instrucciones |
| Qwen2.5-VL-7B (sin instruct) | ~8,29 B | no disponible | no disponible en la informacion | Vision-lenguaje base |

La comparacion con alternativas de la misma categoria (por ejemplo, otros modelos vision-lenguaje de 7-8 B con soporte de razonamiento) no puede completarse con datos verificados en la informacion proporcionada; los valores de rendimiento comparativo no estan disponibles.

## Limitaciones y advertencias

- La model card es minima: no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a los modelos de lenguaje y vision-lenguaje, especialmente en la localizacion de objetos en escenas complejas.
- Al ser un checkpoint de RL especializado en busqueda visual, su comportamiento en tareas generales puede diferir del modelo base; no se ha verificado su rendimiento fuera del dominio objetivo.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse antes de cualquier despliegue en produccion.
- Idiomas soportados no confirmados; el soporte multilingue del modelo base no garantiza el mismo comportamiento tras el ajuste por RL.
- Longitud de contexto no documentada para este checkpoint.
- Numero de descargas muy bajo (17) y ausencia de likes: ecosistema y validacion comunitaria practicamente inexistentes; tratar como modelo de investigacion.
- No se han publicado pesos cuantizados oficiales, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanjunfu/LogT-RL
- Espacio con modelos y datos LogT: https://huggingface.co/spaces/yanjunfu/LogT
- Paper (Hugging Face Papers): https://huggingface.co/papers/2611.19200
- arXiv: https://arxiv.org/abs/2611.19200
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
