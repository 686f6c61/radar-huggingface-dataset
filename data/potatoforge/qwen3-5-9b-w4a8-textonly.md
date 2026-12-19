# PotatoForge/qwen3.5-9b-w4a8-textonly

## Resumen

`PotatoForge/qwen3.5-9b-w4a8-textonly` es un repack del codificador de texto cuantizado W4A8 que Comfy-Org publica dentro del repositorio MOSS-Image, derivado a su vez de Qwen3.5-9B. El autor, PotatoForge, no realiza una nueva cuantizacion: elimina del fichero original `qwen3.5_9b_w4a8_gptq.safetensors` la torre de vision (0,91 GB), la cabeza `lm_head` (1,02 GB) y la cabeza MTP (0,49 GB), que no intervienen en la codificacion de prompts. El resultado es un safetensors de 4,93 GB, un 33 % mas pequeno que el original de 7,34 GB, con las mismas caracteristicas de texto verificadas bit a bit en 569 prompts.

Su relevancia es acotada pero practica: sirve exclusivamente como text encoder para generacion texto-a-imagen con MOSS-Image en ComfyUI, reduciendo el peso en disco y en memoria de carga sin alterar la salida del pipeline. No es un modelo generativo autonomo: no acepta imagenes ni produce texto. La arquitectura subyacente corresponde a Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parametros, aunque el autor no documenta en esta ficha ni la longitud de contexto ni la composicion del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-9B), repack como text encoder; sin torre de vision, `lm_head` ni cabeza MTP |
| Parametros totales | No disponible de forma explicita; el modelo base se denomina Qwen3.5-9B (~9.000 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 (pesos de 4 bits, activaciones de 8 bits) con ConvRot en 200 capas lineales; token embedding en INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`qwen3.5_9b_w4a8_gptq_textonly.safetensors`, 4,93 GB) |

## Arquitectura y entrenamiento

El fichero contiene un subconjunto de los pesos de Qwen3.5-9B: 200 capas lineales cuantizadas en W4A8 con ConvRot y el token embedding en INT8. Se han eliminado la torre de vision, la cabeza de lenguaje y la cabeza MTP, de modo que el modelo conserva unicamente el encoder que transforma el prompt textual en embeddings para el difusor de MOSS-Image. La cuantizacion original es GPTQ y proviene de Comfy-Org; PotatoForge solo recorta el grafo de pesos.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La unica validacion publicada compara las caracteristicas de texto de este repack frente al encoder INT8 de 9B en 604 prompts retenidos: distancia L2 relativa media de 0,134 y coseno medio por token de 0,991. El autor indica ademas que las caracteristicas son identicas bit a bit a las del fichero W4A8 original en 569 prompts.

## Capacidades

- Codificacion de prompts textuales para generacion texto-a-imagen con MOSS-Image en ComfyUI.
- Extraccion de embeddings de texto compatibles con el tipo de CLIPLoader `moss_image`.
- Inferencia cuantizada W4A8 con soporte `asym_w4a8_int8` en ComfyUI (probado en la version 0.48.0).
- No acepta entradas de imagen: la torre de vision ha sido eliminada.
- No genera texto: `lm_head` y la cabeza MTP no estan presentes.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso, al carecer de cabeza de decodificacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion texto-a-imagen en ComfyUI con MOSS-Image: el modelo actua como text encoder del pipeline; al eliminar vision y cabezas de decodificacion, el fichero pesa 4,93 GB frente a 7,34 GB y se carga con CLIPLoader de tipo `moss_image`.
- Despliegue en equipos con VRAM limitada: el autor demuestra el pipeline completo en una GTX 1660 Super de 6 GB con 8 pasos de muestreo y CFG 1, por lo que este encoder encaja en configuraciones de consumo.
- Reduccion del almacenamiento en instalaciones de ComfyUI: sustituye al encoder W4A8 de Comfy-Org cuando solo se necesita entrada de texto, ahorrando 2,4 GB por copia.
- Pipelines de generacion por lotes a partir de prompts: al ser un encoder puro, puede precargarse una vez y reutilizarse para multiples prompts sin mantener cabezas de lenguaje en memoria.
- Reproduccion de resultados existentes: las caracteristicas de texto son identicas bit a bit a las del fichero original en 569 prompts, por lo que las imagenes generadas con el checkpoint y el LoRA DMD de 8 pasos documentados deberian coincidir.
- Integracion en flujos de trabajo de investigacion sobre cuantizacion: sirve como referencia para medir el impacto de recortar torre de vision y cabezas en un text encoder cuantizado, con metricas L2 y coseno publicadas frente al encoder INT8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica publicada es la fidelidad de las caracteristicas de texto frente al encoder INT8 de 9B:

| Metrica | Valor |
|---|---|
| Distancia L2 relativa media (604 prompts retenidos) | 0,134 |
| Coseno medio por token | 0,991 |
| Equivalencia bit a bit frente al W4A8 original | Si, en 569 prompts |

## Requisitos de hardware

- Peso en disco del safetensors: 4,93 GB; el autor no ha medido el pico de memoria ni el tiempo de carga.
- VRAM estimada para inferencia: no disponible de forma explicita; el pipeline completo con el checkpoint MOSS-Image SFT INT8 y un LoRA DMD de rango 1 se ejecuto en una GTX 1660 Super de 6 GB a 688x1040, 8 pasos y CFG 1.
- GPU recomendadas: no disponibles; el unico hardware documentado es una GTX 1660 Super de 6 GB.
- Compatibilidad con GPU de consumo: confirmada al menos en la GTX 1660 Super de 6 GB para el pipeline completo.
- Opciones de despliegue: ComfyUI (version con soporte `asym_w4a8_int8`, probado en 0.48.0), fichero en `ComfyUI/models/text_encoders` y carga con CLIPLoader de tipo `moss_image`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Cuantizacion | Uso | Licencia | Notas |
|---|---|---|---|---|---|
| `qwen3.5_9b_w4a8_gptq_textonly` (este repack) | 4,93 GB | W4A8 + embedding INT8 | Solo text encoder | Apache-2.0 | Sin vision, `lm_head` ni MTP |
| `qwen3.5_9b_w4a8_gptq` (Comfy-Org) | 7,34 GB | W4A8 | Text encoder con vision y cabezas | Apache-2.0 | Fuente directa del repack |
| `qwen3.5_9b_int8_convrot` (Comfy-Org) | 9,75 GB | INT8 | Text encoder de referencia | Apache-2.0 | Usado como baseline de calidad (L2 0,134) |
| Qwen3.5-9B (Qwen) | No disponible | BF16 original | Modelo de lenguaje completo | No disponible en la informacion | Base del encoder; no comparable en uso directo |

## Limitaciones y advertencias

- Solo codifica texto: no admite imagenes ni genera texto; usarlo fuera de un pipeline texto-a-imagen con MOSS-Image no tiene sentido.
- Requiere una version de ComfyUI con soporte `asym_w4a8_int8`; en versiones anteriores la carga fallara o producira resultados incorrectos.
- Al cargarlo, ComfyUI emite avisos `Missing weight for layer ...` (para `visual...` y `model.lm_head`) y `clip missing: ['visual...']`; el autor indica que son esperados.
- Todas las comparaciones se hacen contra el encoder INT8 de 9B, no contra los pesos BF16 originales de Qwen3.5-9B.
- Las imagenes de ejemplo se generaron con un unico checkpoint de MOSS-Image y un unico LoRA de destilacion de 8 pasos; la fidelidad en otras configuraciones no esta verificada.
- No se han medido pico de memoria ni tiempo de carga, por lo que las estimaciones de despliegue en produccion son inciertas.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al no generar texto, el riesgo se traslada al difusor que consume los embeddings.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y del repositorio Comfy-Org/MOSS-Image antes de redistribuir.

## Enlaces

- Repositorio del modelo: https://huggingface.co/PotatoForge/qwen3.5-9b-w4a8-textonly
- Repositorio base (Comfy-Org/MOSS-Image): https://huggingface.co/Comfy-Org/MOSS-Image
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
