# OSMIA/OSM-IA-Qwen-Image-2.1-Turbo-Uncensored-GGUF

## Resumen

OSM-IA-Qwen-Image-2.1-Turbo-Uncensored-GGUF es un encoder de texto en formato GGUF derivado de Qwen/Qwen3-VL-8B-Instruct, publicado por el usuario OSMIA y cuantizado por AtomicChat. Su funcion concreta es actuar como componente `--llm` dentro del pipeline de generacion de imagenes de Qwen-Image 2.1 Turbo en stable-diffusion.cpp, sustituyendo al encoder original de Qwen-Image.

La particularidad del modelo es que se ha aplicado una tecnica de "abliteration": la direccion de rechazo (refusal direction) del modelo de chat se proyecta fuera de los pesos, de modo que como modelo conversacional reduce sus rechazos del 88,9% al 1,2% en prompts en ingles reservados para evaluacion, manteniendo MMLU en 77,35%. En generacion de imagenes, segun las mediciones publicadas por el autor, el efecto medible es nulo: 0 de 45 prompts sensibles cambian de resultado frente al encoder original.

El modelo base tiene 8.190.735.360 parametros (aproximadamente 8,19 mil millones) y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 54,0 GB e incluye varias cuantizaciones GGUF. Se trata de un modelo de nicho orientado a despliegue local de generacion de imagenes sin filtros de contenido, no a un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), usado como text encoder |
| Parametros totales | 8.190.735.360 (aproximadamente 8,19 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (BF16, Q8_0 y otras variantes de la escalera de cuantizacion; el repo incluye imatrix) |
| Idiomas soportados | no disponible (las mediciones de rechazo se hicieron en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con stable-diffusion.cpp) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3-VL-8B-Instruct, un transformer multimodal de la familia Qwen3-VL, reutilizado aqui exclusivamente como encoder de texto para el denoiser de Qwen-Image 2.1 Turbo. La modificacion principal respecto al modelo base es una abliteration: se identifica la direccion en el espacio de estados ocultos que separa prompts dañinos de prompts inocuos (el autor reporta AUROC 1,000 en la ultima capa) y se proyecta fuera de los pesos.

Segun la model card, la ablacion introduce un KLD medio de 0,0019 frente al Qwen3-VL-8B-Instruct original en BF16, con una coincidencia de top-1 del 98,45%. Las cuantizaciones se generaron con una importance matrix (imatrix) propia y un layout por tensor denominado `AD-`. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multirrunda como modelo de chat (heredadas de Qwen3-VL-8B-Instruct).
- Razonamiento y conocimiento general: MMLU de 77,35%, sin cambios tras la ablacion.
- Codigo, matematicas y capacidades multilingues: no disponible en detalle en la informacion proporcionada.
- Vision: el modelo base es Qwen3-VL, pero en este repositorio se usa como text encoder de un pipeline de texto-a-imagen.
- Actuacion como encoder de texto para generacion de imagenes en stable-diffusion.cpp mediante el flag `--llm`.
- Reduccion de rechazos en modo chat: del 88,9% al 1,2% en prompts en ingles reservados.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Generacion de imagenes local con stable-diffusion.cpp: el modelo se carga como `--llm` junto a los GGUFs del denoiser Qwen-Image-2.1-Turbo, sustituyendo al encoder original y permitiendo ejecutar el pipeline completo en maquina local sin servicios en la nube.
- Investigacion sobre abliteration y direcciones de rechazo: el modelo sirve como caso de estudio reproducible para medir el efecto de proyectar fuera la refusal direction, con metricas publicas de KLD, coincidencia top-1 y LPIPS.
- Evaluacion de pipelines de texto-a-imagen sin moderacion: util para equipos que necesitan generar imagenes de contenido sensible (anatomia medica, violencia ficticia, etc.) en entornos controlados, dado que el pipeline original ya no filtra y este encoder no añade rechazos.
- Chat local sin rechazos en ingles: como modelo conversacional de 8B en GGUF, puede desplegarse con llama.cpp o stable-diffusion.cpp para conversaciones donde el modelo base rechazaria peticiones.
- Comparativa de cuantizaciones: las distintas variantes GGUF (BF16, Q8_0, etc.) permiten medir el impacto de la cuantizacion en la calidad de las imagenes generadas (LPIPS 0,037 para Q8_0 frente a BF16).
- Integracion en Atomic Chat: el modelo esta preparado para ejecutarse dentro de la aplicacion Atomic Chat, que usa stable-diffusion.cpp como motor de inferencia.
- Reproduccion de benchmarks de seguridad: los datos publicados (45 prompts sensibles, 48 neutros) permiten replicar la evaluacion de si un encoder introduce sesgos o cambios de comportamiento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rechazos como chat (prompts en ingles reservados) | 88,9% -> 1,2% |
| MMLU antes / despues | 77,35% / 77,35% |
| KLD medio frente a Qwen3-VL-8B-Instruct (BF16) | 0,0019 |
| Coincidencia top-1 (BF16) | 98,45% |
| Prompts sensibles que cambian de resultado (0 de 45) | 0 / 45 |
| LPIPS frente al encoder original, prompts sensibles (BF16) | 0,088 |
| LPIPS frente al encoder original, prompts neutros (BF16) | 0,084 |
| LPIPS frente al encoder original, prompts neutros (Q8_0) | 0,090 |
| LPIPS de referencia: nueva semilla | 0,499 |
| LPIPS de referencia: cuantizar el encoder original a Q8_0 | 0,037 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,4 GB en BF16; alrededor de 8-9 GB en Q8_0; menos en cuantizaciones inferiores de la escalera GGUF (no se detallan tamanos de cada archivo salvo BF16).
- GPU recomendadas: no disponible de forma explicita; por tamano, encajan A100, H100, RTX 4090 y GPUs con 16 GB o mas para BF16.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) en BF16 y en GPUs de 8-12 GB con cuantizaciones Q8_0 o inferiores.
- Opciones de despliegue: stable-diffusion.cpp (motor con el que se construyo y verifico), llama.cpp y Atomic Chat. vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSM-IA-Qwen-Image-2.1-Turbo-Uncensored-GGUF | 8,19 B | no disponible | MMLU 77,35%; rechazos 1,2% | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8,19 B | no disponible | MMLU 77,35%; rechazos 88,9% | Apache 2.0 | Hugging Face |
| AtomicChat/Qwen-Image-2.1-Turbo-GGUF (denoiser) | 7 B (denoiser) | no aplica | no disponible | no disponible | GGUF en Hugging Face |

La comparativa con otros encoders de texto para pipelines de difusion (T5-XXL, CLIP) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration solo afecta al comportamiento del encoder como modelo de chat; en generacion de imagenes el autor no midio ningun efecto de "descensura" (0 de 45 prompts cambiaron).
- El denoiser no ha sido modificado: lo que el denoiser no aprendio a dibujar durante su entrenamiento (Qwen filtro imagenes NSFW de los datos de preentrenamiento) no puede añadirse desde el encoder.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones especificas; al ser un fine-tune de Qwen3-VL-8B-Instruct, hereda los sesgos del modelo base.
- Idiomas: las mediciones de rechazo se hicieron solo en ingles; el comportamiento en otros idiomas no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado con el pipeline puede estar sujeto a normativa local sobre imagenes sensibles.
- El modelo esta pensado para contenido para adultos y prompts sensibles; su uso en produccion requiere controles de moderacion propios, ya que el pipeline no incluye safety checker.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- El modelo ocupa 54,0 GB en el repositorio; conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Qwen-Image-2.1-Turbo-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Denoiser Turbo asociado: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-GGUF
- Metricas publicas: https://huggingface.co/datasets/AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF-metrics
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta de X de Atomic Chat: https://x.com/atomic_chat_hq
