# Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix

## Resumen

Qwen3.5-27B-Tenstorrent-Tensix es una distribucion cuantizada del modelo multimodal Qwen3.5-27B de Qwen Team, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo base resuelve tareas de generacion de texto, razonamiento y comprension de imagenes dentro de un unico modelo image-text-to-text; esta version traslada esos pesos a un formato de coma flotante por bloques (BFP4) pensado para el hardware de Tenstorrent.

La contribucion tecnica principal no es el modelo en si, sino el pipeline de cuantizacion `tensix-bfp-gptq` (v0.1.0) que convierte las capas DeltaNet, atencion y MLP a `bfloat4_b`, manteniendo el resto en bf16/float32. El resultado ocupa 18,788 GB empaquetados frente a los 55,6 GB del repositorio completo, con una divergencia media de KL de 0,0254 respecto al modelo en BF16.

Es relevante ahora porque permite desplegar un modelo multimodal de 27B en NPUs de Tenstorrent, una alternativa de aceleracion fuera del ecosistema NVIDIA/AMD, con licencia Apache 2.0 heredada del modelo base y herramientas de empaquetado y verificacion incluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas DeltaNet (modelo base Qwen3.5); pesos cuantizados a BFP4 para Tensix |
| Parametros totales | 27B (segun denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en DeltaNet, atencion y MLP; resto en bf16/float32 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), empaquetado adicional para Tensix via `pack_tensix.py` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B es un transformer multimodal de la familia Qwen3.5, presentada por Qwen Team como orientada a "agentes multimodales nativos". La model card de esta distribucion menciona explicitamente capas DeltaNet, atencion y MLP como los componentes sometidos a cuantizacion, lo que sugiere una arquitectura hibrida con mecanismos de atencion lineal o de estado recurrente combinados con atencion clasica. No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO.

El trabajo de Xylolabs consiste en un pipeline GPTQ adaptado a bloques de coma flotante (`tensix-bfp-gptq` v0.1.0): las capas DeltaNet, atencion y MLP se convierten a `bfloat4_b`, mientras el resto de pesos permanece en bf16/float32. Se incluyen dos utilidades, `pack_tensix.py` (empaquetado para el formato de memoria de Tensix) y `verify_grid.py` (verificacion del round-trip de valores empaquetados, con opcion `--device`). La fidelidad se mide como divergencia media de KL frente al modelo en BF16: 0,0254 para el unico formato publicado.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, con plantilla de chat (`apply_chat_template`) y control explicito de modo pensamiento mediante el parametro `enable_thinking`.
- Comprension de imagenes: pipeline `image-text-to-text`, es decir, entrada conjunta de imagen y texto.
- Respuesta a preguntas visuales, descripcion de imagenes y tareas que combinan contexto visual con instrucciones textuales.
- Generacion determinista opcional (`do_sample=False`) para casos que requieren reproducibilidad.
- Soporte bilingue declarado: ingles y coreano.
- No se documenta en la informacion disponible soporte de tool calling, function calling ni capacidades de audio.

## Casos de uso

- Despliegue en NPUs Tenstorrent: el caso de uso central. El formato BFP4 y las herramientas de empaquetado permiten ejecutar un modelo de 27B en Wormhole o Blackhole, reduciendo la dependencia de GPUs NVIDIA en entornos con hardware Tenstorrent.
- Analisis de documentos con imagenes en ingles: extraccion de informacion de capturas, diagramas o formularios combinando la entrada visual con instrucciones textuales, aprovechando el pipeline image-text-to-text.
- Asistente conversacional bilingue ingles-coreano: atencion a usuarios en esos dos idiomas con un unico modelo, util en productos con base de usuarios en Corea del Sur.
- Evaluacion comparativa de cuantizacion: la metrica de divergencia KL (0,0254) y las herramientas `verify_grid.py` permiten medir el impacto de BFP4 frente a BF16 en pipelines de investigacion sobre cuantizacion de bajo bit-width.
- Prototipado en investigación de hardware: validacion de kernels y flujos de compilacion (`tt-metal`, `ttnn`) usando un modelo multimodal realista como carga de trabajo.
- Generacion de respuestas deterministas en produccion: con `do_sample=False` y `max_new_tokens` acotado, adecuado para tareas de extraccion o clasificacion donde la reproducibilidad importa.

## Benchmarks y rendimiento

La informacion disponible solo incluye la metrica de fidelidad de cuantizacion frente al modelo en BF16. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Divergencia media de KL frente a BF16 | 0,0254 |
| Tamano empaquetado (BFP4) | 18,788 GB |
| Tamano del repositorio completo | 55,6 GB |

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, arquitecturas Wormhole y Blackhole. No esta pensado para ejecucion nativa en GPU convencional.
- VRAM/espacio estimado: 18,788 GB empaquetados en BFP4; la carga en Transformers con `dtype=torch.bfloat16` y `device_map="auto"` requiere memoria suficiente para los pesos en bf16 del modelo base (no disponible la cifra exacta).
- GPU consumer: no se documenta compatibilidad; el flujo indicado es empaquetado y verificacion sobre Tensix.
- Opciones de despliegue: Transformers (`AutoModelForImageTextToText`) para inspeccion y validacion; `pack_tensix.py` y `verify_grid.py` para el flujo Tensix. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix | 27B | no disponible | BFP4 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-27B | 27B | no disponible | safetensors (bf16) | Apache 2.0 | Hugging Face |
| Otras distribuciones cuantizadas de Qwen3.5-27B | 27B | no disponible | no disponible | Apache 2.0 (heredada) | no disponible |

La comparativa se limita al modelo base y a su version cuantizada; no se dispone de datos de rendimiento de terceros para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo se declaran dos idiomas (ingles y coreano); el rendimiento en castellano no esta garantizado ni documentado.
- La cuantizacion BFP4 introduce una divergencia no nula frente a BF16 (KL medio de 0,0254); en tareas sensibles a precision conviene validar contra el modelo base.
- La distribucion esta atada al hardware Tensix: no es un artefacto portable a GPU sin reconversion.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El uso comercial esta permitido por la licencia Apache 2.0, pero las modificaciones deben reflejarse en el fichero `NOTICE` segun indica la model card.
- El repositorio se renombro el 2026-11-27 (antes `Qwen3.5-27B-Tenstorrent-Tensix-BFP4`) y los ficheros se movieron a `bfp4/`; scripts o rutas antiguas pueden fallar.
- El pipeline de cuantizacion esta en version 0.1.0, por lo que la API y el formato pueden cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix/blob/main/LICENSE
