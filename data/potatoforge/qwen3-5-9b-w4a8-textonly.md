# PotatoForge/qwen3.5-9b-w4a8-textonly

## Resumen

`PotatoForge/qwen3.5-9b-w4a8-textonly` es un repack del codificador de texto cuantizado `qwen3.5_9b_w4a8_gptq.safetensors` publicado por Comfy-Org dentro del repositorio MOSS-Image. No se trata de una nueva cuantizacion ni de un modelo entrenado desde cero: el autor ha tomado el fichero original de Comfy-Org y le ha eliminado la torre de vision, sin modificar los pesos restantes. El resultado es un fichero de 4,93 GB frente a los 7,34 GB del original, es decir, 2,4 GB menos, pensado exclusivamente para usarse como text encoder de MOSS-Image en ComfyUI cuando no se necesita entrada de imagen.

El modelo subyacente es Qwen3.5-9B, desarrollado por el equipo Qwen, del que no se detallan en la model card ni la arquitectura interna ni el contexto. La cuantizacion aplicada por Comfy-Org es W4A8 (pesos de 4 bits, activaciones de 8 bits) con ConvRot en 200 capas lineales, mas un token embedding en INT8. La relevancia de este repack es practica: reduce el peso en disco y en memoria del text encoder para flujos text-to-image en GPUs con poca VRAM, manteniendo unas caracteristicas de texto practicamente identicas a las del codificador INT8 de referencia.

La licencia es Apache-2.0, heredada del repositorio de Comfy-Org y del modelo Qwen3.5-9B original. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 13 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B), cuantizado W4A8 con ConvRot; torre de vision eliminada |
| Parametros totales | 9B (modelo base Qwen3.5-9B; no se detalla el recuento exacto tras el repack) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 (4 bits pesos, 8 bits activaciones) en 200 capas lineales; token embedding INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`qwen3.5_9b_w4a8_gptq_textonly.safetensors`) |

## Arquitectura y entrenamiento

El fichero es un repack del cuantizado de Comfy-Org, no un modelo reentrenado. La arquitectura de partida es Qwen3.5-9B, un transformer del que la model card no aporta detalles de capas, atencion ni contexto. Sobre esa base, Comfy-Org aplico cuantizacion W4A8 con ConvRot en 200 capas lineales y dejo el token embedding en INT8. PotatoForge ha eliminado unicamente la torre de vision (`visual...`), conservando el resto de pesos sin tocar.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO, porque el autor del repack no entrena nada: solo recorta un fichero existente. La innovacion tecnica relevante es la propia cuantizacion W4A8 con ConvRot de Comfy-Org y el recorte selectivo de la torre de vision, que reduce el tamano un 33 % aproximadamente (de 7,34 GB a 4,93 GB) manteniendo las caracteristicas de texto identicas bit a bit al original en 569 prompts, segun el autor.

## Capacidades

- Generacion de caracteristicas de texto para text-to-image con MOSS-Image en ComfyUI.
- Uso exclusivamente como text encoder: no genera texto de forma autonoma en este formato.
- Sin entrada de imagen: la torre de vision ha sido eliminada, por lo que no procesa imagenes.
- Compatible con CLIPLoader de ComfyUI con tipo `moss_image`.
- Requiere una version de ComfyUI con soporte para `asym_w4a8_int8` (probado en 0.48.0).
- Caracteristicas de texto equivalentes al codificador INT8 de referencia (coseno medio de tokens 0,991, L2 relativa 0,134 en 604 prompts).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues para este fichero.

## Casos de uso

- Text-to-image en ComfyUI con MOSS-Image sin entrada de imagen: se coloca el fichero en `ComfyUI/models/text_encoders` y se carga con CLIPLoader tipo `moss_image`; es el caso de uso principal y el unico probado por el autor.
- Despliegue en GPUs con poca VRAM: al ocupar 4,93 GB frente a 7,34 GB del original, permite cargar el text encoder en tarjetas de 6 GB como la GTX 1660 Super empleada en los ejemplos de la model card.
- Ahorro de disco en instalaciones con varios modelos: reduce 2,4 GB por copia del text encoder, util en entornos con almacenamiento limitado o multiples checkpoints de MOSS-Image.
- Pipelines de generacion de imagenes por lotes: al mantener las caracteristicas de texto identicas al INT8, se puede sustituir el codificador original sin recalibrar prompts ni LoRAs en flujos ya validados.
- Pruebas y evaluacion de MOSS-Image en maquinas de desarrollo modestas: permite reproducir los ejemplos de la model card (688x1040, 8 pasos, CFG 1, LoRA DMD de rango 1) en hardware consumer.
- Flujos donde no se necesita condicionamiento por imagen: al eliminar la torre de vision se evita cargar pesos innecesarios cuando el pipeline solo usa prompts de texto.

## Benchmarks y rendimiento

La model card no publica benchmarks de MMLU, HumanEval, GSM8K ni similares. Solo aporta una comparacion de caracteristicas de texto frente al codificador INT8 9B de Comfy-Org en 604 prompts retenidos:

| Metrica | Valor |
|---|---|
| L2 relativa (menor es mejor) | 0,134 |
| Coseno medio de tokens | 0,991 |

Ademas, el autor indica que las caracteristicas de texto son identicas bit a bit a las del fichero original en 569 prompts. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no medida por el autor; el fichero pesa 4,93 GB en disco y debe caber en memoria junto con el resto del pipeline de MOSS-Image.
- GPU probada: GTX 1660 Super de 6 GB, con la que se generaron los ejemplos de la model card.
- Cabe en GPU consumer: si, al menos en una GTX 1660 Super de 6 GB segun el autor; no se documentan pruebas en otras tarjetas.
- GPU recomendadas: no disponibles; el autor no aporta recomendaciones para A100, H100 ni RTX 4090.
- Opciones de despliegue: ComfyUI (version con soporte `asym_w4a8_int8`, probado en 0.48.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos; la model card indica explicitamente que el pico de memoria y el tiempo de carga no se han medido.

## Comparativa con modelos similares

| Modelo | Tamano | Vision | Cuantizacion | Licencia | Uso |
|---|---|---|---|---|---|
| `qwen3.5_9b_w4a8_gptq_textonly.safetensors` (este repack) | 4,93 GB | No | W4A8 + INT8 embedding | Apache-2.0 | Text encoder de MOSS-Image, solo texto |
| `qwen3.5_9b_w4a8_gptq.safetensors` (Comfy-Org) | 7,34 GB | Si | W4A8 + INT8 embedding | Apache-2.0 | Text encoder de MOSS-Image, texto e imagen |
| `qwen3.5_9b_int8_convrot.safetensors` (Comfy-Org) | 9,75 GB | Si | INT8 con ConvRot | Apache-2.0 | Text encoder de MOSS-Image, referencia de calidad |

No se dispone de datos para comparar con otros codificadores de texto de la misma categoria fuera del repositorio MOSS-Image.

## Limitaciones y advertencias

- No es un modelo nuevo ni una cuantizacion propia: es un recorte del fichero de Comfy-Org, y todo el merito de la cuantizacion corresponde a Comfy-Org.
- Solo texto: no acepta entradas de imagen al haberse eliminado la torre de vision.
- ComfyUI mostrara avisos `Missing weight for layer visual...` y `clip missing: ['visual...']` al cargarlo; el autor indica que son esperados.
- Las comparaciones de calidad son contra el codificador INT8, no contra los pesos BF16 originales, por lo que la perdida acumulada frente al modelo sin cuantizar no esta cuantificada.
- Las imagenes de ejemplo se generaron con un unico checkpoint de MOSS-Image y una sola LoRA de un paso, lo que limita la generalizacion de la evaluacion.
- No se han medido pico de memoria ni tiempo de carga.
- Requiere una version concreta de ComfyUI con soporte `asym_w4a8_int8`; versiones anteriores no cargaran el fichero correctamente.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni contexto, ya que el fichero no se distribuye para generacion de texto autonomo.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y del repositorio Comfy-Org/MOSS-Image.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PotatoForge/qwen3.5-9b-w4a8-textonly
- Repositorio de origen de la cuantizacion: https://huggingface.co/Comfy-Org/MOSS-Image
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
