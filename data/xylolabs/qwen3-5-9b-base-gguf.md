# Xylolabs/Qwen3.5-9B-Base-GGUF

## Resumen

Qwen3.5-9B-Base-GGUF es la conversion a formato GGUF, realizada por Xylolabs, del modelo base Qwen3.5-9B-Base de Alibaba Qwen. Se trata de un modelo de lenguaje causal de 9.197 millones de parametros con arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y Gated Attention clasica en un patron de 8 bloques de 3 capas DeltaNet seguidos de 1 capa de atencion, e incluye un codificador de vision para entrada multimodal. El contexto nativo es de 262.144 tokens.

El modelo base esta orientado a fine-tuning, investigacion y aprendizaje en contexto, no a interaccion directa: al ser un modelo preentrenado, no dispone de post-entrenamiento conversacional completo, aunque sus tokens de control permiten aplicar LoRA con la plantilla oficial de chat. La cuantizacion Q4_K_M ocupa 5,780 GB y declara una divergencia KL media de 0,024531 frente a los pesos BF16 en WikiText-2, con una concordancia top-1 del 92,309 %.

Su relevancia actual esta en que permite ejecutar un modelo de 9B con contexto de 262K en GPUs consumer de 12 GB de VRAM o en Apple Silicon hasta 32K de contexto, manteniendo capacidades multimodales mediante proyectores de vision cuantizados (Q8_0 de 0,62 GB o BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Gated Attention, con codificador de vision |
| Parametros totales | 9.197.093.888 (aproximadamente 9B) |
| Parametros activos | No disponible (el modelo base declara MoE disperso, sin detallar activos) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (proyectores de vision en Q8_0 y BF16); el repositorio incluye BENCHMARKS.md con mas variantes |
| Idiomas soportados | en, ko (el fabricante del modelo base declara 201 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La arquitectura se define como un modelo de lenguaje causal con codificador de vision, con dimension oculta de 4096, 32 capas y un layout de 8 bloques de la forma 3 x (Gated DeltaNet -> FFN) + 1 x (Gated Attention -> FFN). Las cabezas de Gated DeltaNet son 32 para V y 16 para QK, con dimension de cabeza 128; las de Gated Attention son 16 para Q y 4 para KV, con dimension de cabeza 256 y RoPE de dimension 64. El FFN tiene dimension intermedia 12288, el vocabulario (embedding y salida) es de 248.320 tokens con padding, y se entrena con MTP de multiples pasos. El modelo base declara Mixture-of-Experts disperso dentro de la arquitectura hibrida.

Segun el modelo base, el entrenamiento combina pre-entrenamiento y post-entrenamiento, con fusion temprana de tokens multimodales (vision-lenguaje unificada), un RL escalado a entornos con millones de agentes, y una infraestructura de entrenamiento asincrona. No se publican cifras concretas de tokens de entrenamiento ni composicion del dataset en la informacion disponible. Los tokens de control (`|im_start|`, `|im_end|`) estan entrenados para permitir LoRA sobre la plantilla oficial de chat sin reentrenar embeddings.

## Capacidades

- Generacion de texto causal y continuacion de prefijos (modelo base, no instruct).
- Razonamiento y comprension visual mediante proyectores de vision (`mmproj` Q8_0 o BF16 con `llama-mtmd-cli`).
- Fine-tuning con LoRA/PEFT usando la plantilla de chat oficial.
- Aprendizaje en contexto de un solo ejemplo y evaluacion de prompts largos hasta 262K tokens.
- Soporte multilingue declarado de 201 idiomas y dialectos por el fabricante, con en y ko etiquetados en el repositorio.
- Entrenado con MTP de multiples pasos, lo que habilita decodificacion especulativa si el runtime la implementa.
- Tool calling y comportamiento de agente: no disponibles en un modelo base sin post-entrenamiento conversacional.

## Casos de uso

- Continuacion de texto y autocompletado tecnico: el modelo base esta disenado para continuar prefijos (`llama-completion -f prompt.txt -no-cnv`), lo que permite usarlo en tareas de generacion asistida donde se controla el contexto completo manualmente.
- Fine-tuning especializado con LoRA: al incluir tokens de control entrenados, se puede adaptar a dominios concretos (legal, medico, codigo) sin reentrenar el embedding de 248.320 tokens.
- Investigacion en aprendizaje en contexto: con 262.144 tokens de ventana se pueden evaluar experimentos de many-shot in-context learning con cientos de ejemplos en un solo prompt.
- Analisis de vision por lotes en local: con `mmproj` y `llama-mtmd-cli` se pueden procesar imagenes junto a texto en una GPU de 12 GB, utiles para catalogacion, OCR asistido o descripcion de capturas.
- Despliegue en Apple Silicon: los 5,8 GB de Q4_K_M caben en Macs con memoria unificada de 16 GB o mas, soportando hasta 32K de contexto para asistentes de escritorio offline.
- Extraccion de informacion sobre documentos largos: el contexto de 262K permite pasar contratos o informes completos sin chunking, aunque antes requiere fine-tuning o few-shot para evitar salidas no alineadas.
- Generacion de codigo tras ajuste: el modelo base puede servir de punto de partida para LoRA en tareas de codigo, aunque el proyecto recomienda usar la version instruct para uso directo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WikiText-2 KL (Q4_K_M vs BF16) | 0,024531 |
| WikiText-2 top-1 (Q4_K_M vs BF16) | 92,309 % |
| Held-out KL (Q4_K_M vs BF16) | 0,027924 |
| Held-out top-1 (Q4_K_M vs BF16) | 92,255 % |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El repositorio remite a BENCHMARKS.md para comparativas frente a cuantizaciones rivales, no incluidas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 5,780 GB de pesos; sumando el proyector de vision Q8_0 (0,62 GB) se queda en unos 6,4 GB de pesos, mas cache KV para el contexto elegido.
- Cabe en GPUs consumer de 12 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4070 Ti Super, RTX 4090) y en Apple Silicon con memoria unificada.
- Contexto hasta 32K soportado en 12 GB segun el fabricante; contextos mayores requieren mas VRAM para la cache KV.
- Opciones de despliegue: `llama.cpp` (build concreto enlazado en la model card, commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior), `llama-completion` para continuacion de texto, `llama-mtmd-cli` para multimodal. En el modelo base original: Transformers, vLLM y SGLang (formato safetensors).
- Latencia y throughput estimados: no disponibles. La arquitectura hibrida con Gated DeltaNet sugiere menor coste de atencion a contextos largos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Base-GGUF (Xylolabs) | 9,197B | 262.144 | Apache 2.0 | GGUF | Hugging Face, 2.736 descargas |
| Qwen/Qwen3.5-9B-Base | 9B | 262.144 | Apache 2.0 | safetensors | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3.5-9B-Base | no disponible | 262.144 | Apache 2.0 | GGUF | no disponible |

No se dispone de datos de benchmarks comparativos con modelos similares en la informacion proporcionada; el repositorio apunta a BENCHMARKS.md para rivales de cuantizacion.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no sigue instrucciones de forma fiable ni mantiene formato conversacional sin fine-tuning o few-shot.
- El fabricante indica explicitamente que el uso previsto es fine-tuning e investigacion, no interaccion directa.
- El repositorio solo etiqueta en y ko, frente a los 201 idiomas que declara Qwen para la familia; el rendimiento real en otros idiomas no esta verificado.
- Riesgo de alucinacion propio de un modelo base: continuaciones plausibles sin verificacion factual.
- Sesgos no medidos ni publicados en la informacion disponible.
- La cuantizacion Q4_K_M introduce una divergencia KL de 0,0245 y pierde alrededor de un 7,7 % de concordancia top-1 frente a BF16; para tareas sensibles conviene Q8_0 o BF16 si el hardware lo permite.
- La cache KV con 262K tokens puede consumir varios GB y reducir el contexto maximo en GPUs de 12 GB; el propio autor habla de hasta 32K en esos casos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar obligaciones de atribucion y la advertencia sobre modelos cuantizados.
- Depende de un build concreto de llama.cpp, el commit enlazado; versiones anteriores pueden fallar con las capas Gated DeltaNet y los proyectores de vision.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Model card del modelo base (commit): https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Build recomendado de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio del equipo Xylolabs (recursos citados): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de cuantizacion del autor: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-GGUF/blob/main/BENCHMARKS.md
