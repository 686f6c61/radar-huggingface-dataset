# xiaorui638/VERVE-8B-opsv

## Resumen

VERVE-8B-opsv es un ajuste fino (fine-tune) del modelo multimodal Qwen/Qwen3-VL-8B-Instruct, publicado por el usuario xiaorui638 en Hugging Face. Forma parte del marco de trabajo VERVE (Verified Visual Search), un framework de investigacion orientado a medir y mitigar el compromiso entre percepcion y alucinacion en tareas de busqueda visual. El checkpoint corresponde especificamente al modo OPSV de VERVE-Train, un metodo basado en GRPO (Group Relative Policy Optimization) que entrena al modelo para verificar la existencia de un objetivo en lugar de asumirla.

El modelo conserva la arquitectura, el tokenizador, el procesador y la plantilla de chat del modelo base Qwen3-VL-8B-Instruct, por lo que hereda sus capacidades multimodales de entrada imagen-texto y su ventana de contexto. Cuenta con 8.767.123.696 parametros totales segun los pesos en safetensors, y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que aborda un problema concreto de los modelos de vision-lenguaje: la tendencia a alucinar la presencia de objetos que no estan en la imagen cuando se les pide localizarlos. Al entrenar con recompensas de verificacion, el modelo aprende a responder negativamente cuando el objetivo no existe, lo que resulta critico en aplicaciones de inspeccion visual, control de calidad o analisis documental automatizado. El repositorio tiene un volumen de descargas muy bajo (26) y ninguna valoracion, lo que sugiere que se trata de un artefacto de investigacion reciente y poco difundido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen3-VL) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal que procesa entradas de imagen y texto para generar respuestas conversacionales. VERVE-8B-opsv mantiene intacta esa arquitectura, el tokenizador, el procesador y la plantilla de chat, de modo que el cambio se produce exclusivamente en los pesos tras el ajuste fino.

El entrenamiento se realiza mediante VERVE-Train en su modo OPSV, un procedimiento basado en GRPO que optimiza al modelo para verificar la existencia del objetivo de busqueda visual antes de responder. En lugar de recompensar directamente la localizacion correcta, el metodo penaliza las respuestas que asumen la presencia de un objeto no presente, mitigando asi la alucinacion perceptiva. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO adicionales mas alla del esquema GRPO descrito.

## Capacidades

- Generacion de texto conversacional multimodal a partir de pares imagen-texto.
- Busqueda visual verificada: el modelo comprueba si un objetivo existe en la imagen antes de localizarlo, en lugar de asumir su presencia.
- Razonamiento multi-paso orientado a la verificacion de hipotesis visuales.
- Respuesta negativa explicita cuando el objeto buscado no aparece en la imagen.
- Capacidades heredadas del modelo base Qwen3-VL-8B-Instruct en comprension de imagenes y texto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio adicionales: no disponible en la informacion proporcionada.

## Casos de uso

- Inspeccion visual de calidad en fabricacion: el modelo puede verificar si un componente concreto aparece en la imagen de una linea de produccion y rechazar falsos positivos cuando la pieza no esta presente, reduciendo alertas erroneas.
- Analisis documental automatizado: en la revision de formularios o expedientes escaneados, el modelo comprueba la existencia de sellos, firmas o campos concretos antes de extraerlos, evitando extraer datos inexistentes.
- Busqueda de productos en catalogos visuales: dado un catalogo de imagenes, el modelo determina si un articulo solicitado esta realmente en la fotografia, lo que mejora la precision de los sistemas de recuperacion visual.
- Vigilancia y seguridad perimetral: verificacion de la presencia de objetos o personas en fotogramas de camaras, con respuesta negativa fiable cuando el objetivo no aparece, lo que reduce falsas alarmas.
- Asistencia a personas con discapacidad visual: descripcion y localizacion de objetos en el entorno con verificacion previa de existencia, evitando afirmar que un objeto esta presente cuando no lo esta.
- Control de inventario en almacenes: comprobacion visual de que un producto concreto se encuentra en una estanteria o contenedor, con capacidad de reportar ausencia de forma explicita.
- Analisis de imagenes medicas o tecnicas: verificacion de la presencia de marcadores o artefactos concretos en la imagen antes de emitir una descripcion, reduciendo el riesgo de hallazgos inventados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 17,5 GB solo para pesos, mas memoria para el procesador de vision y el cache KV; se recomienda un minimo de 24 GB.
- VRAM estimada con cuantizacion de 8 bits: en torno a 9-10 GB de pesos, con margen adicional para activaciones.
- VRAM estimada con cuantizacion de 4 bits: en torno a 5-6 GB de pesos, con margen adicional para activaciones.
- GPU recomendadas para produccion: NVIDIA A100 (40/80 GB), H100, L40S o A10G con suficiente memoria.
- GPU de consumo: cabe en RTX 4090 (24 GB) en fp16 con margen ajustado, y en RTX 3090 (24 GB) o RTX 4080 (16 GB) con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI y llama.cpp/Ollama si se generan pesos GGUF, aunque el repositorio solo distribuye safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VERVE-8B-opsv | 8,77 B | no disponible | Apache 2.0 | Hugging Face (26 descargas) |
| Qwen/Qwen3-VL-8B-Instruct | 8 B (aproximado) | no disponible | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Alternativas multimodales de 7-9 B | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen3-VL-8B-Instruct es la referencia directa: comparte arquitectura y licencia, pero no incorpora el entrenamiento de verificacion de VERVE. No se dispone de datos de rendimiento comparativo entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con muy baja adopcion (26 descargas, 0 valoraciones), sin validacion comunitaria independiente.
- No se han publicado resultados de benchmarks que permitan cuantificar la mejora frente al modelo base.
- El ajuste se centra en busqueda visual verificada; su comportamiento en otras tareas multimodales puede diferir del modelo base y no esta documentado.
- Riesgo de alucinacion residual: aunque el entrenamiento GRPO busca mitigarlo, no se garantiza la eliminacion total de falsos positivos.
- Sesgos conocidos: no disponible en la informacion proporcionada; se heredan los del modelo base Qwen3-VL-8B-Instruct.
- Idiomas soportados: no disponible; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- Longitud de contexto: no disponible; debe consultarse la documentacion del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio ocupa 17,5 GB, lo que exige almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaorui638/VERVE-8B-opsv
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper de VERVE: https://huggingface.co/papers/2612.00589
- Pagina del proyecto: https://sean-xr.github.io/verve_project/
- Codigo: https://github.com/ExplainableML/verve
