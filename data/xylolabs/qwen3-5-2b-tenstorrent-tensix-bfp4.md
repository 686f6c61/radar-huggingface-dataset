# Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-2B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo multimodal Qwen3.5-2B de Alibaba Qwen, adaptada por Xylolabs para ejecutarse en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base resuelve tareas de generacion de texto, razonamiento y comprension de imagen y texto, y esta version reduce el peso de los pesos a un formato de coma flotante por bloques de 4 bits (bfloat4_b) especifico del hardware Tensix, con el objetivo de desplegar inferencia multimodal en aceleradores de bajo consumo en lugar de GPUs convencionales.

La cuantizacion afecta a las capas DeltaNet, de atencion y MLP, mientras que el resto de componentes se mantiene en bf16 o float32. El paquete empaquetado ocupa 1,790 GB y presenta una divergencia media de KL frente al modelo BF16 de 0,0577, una metrica que el autor publica para caracterizar la perdida de fidelidad introducida por la cuantizacion. El modelo base tiene 2.274.069.824 parametros y una licencia Apache 2.0, lo que facilita su uso comercial.

Su relevancia actual radica en que demuestra un flujo completo de cuantizacion y empaquetado para NPU Tensix con herramientas abiertas (tensix-bfp-gptq v0.1.0), un nicho poco cubierto frente al ecosistema dominante de CUDA. Esta pensado para desarrolladores que quieran evaluar modelos multimodales de 2B en hardware de Tenstorrent con un consumo energetico contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas DeltaNet y atencion (modelo base Qwen3.5-2B); cuantizacion por bloques bfloat4_b para Tensix |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en DeltaNet, atencion y MLP; bf16/float32 en el resto |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), con scripts de empaquetado para Tensix |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un transformer multimodal de 2.274 millones de parametros que procesa entradas de imagen y texto (pipeline `image-text-to-text`). La model card menciona capas DeltaNet junto con capas de atencion y MLP, lo que sugiere una arquitectura hibrida en la que DeltaNet aporta un mecanismo de estado recurrente o lineal combinado con atencion clasica. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion de esta publicacion no esta en el entrenamiento sino en el post-entrenamiento: Xylolabs aplica cuantizacion de coma flotante por bloques de 4 bits (bfloat4_b) sobre las capas DeltaNet, de atencion y MLP, dejando el resto en bf16 o float32, y empaqueta los pesos para el formato nativo de las NPU Tensix mediante las herramientas `pack_tensix.py` y `verify_grid.py` del repositorio tensix-bfp-gptq v0.1.0. El autor reporta una divergencia media de KL de 0,0577 respecto al modelo BF16, metrica que sirve para estimar la degradacion de la distribucion de salida tras la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento en ingles y coreano.
- Comprension de imagen y texto (pipeline image-text-to-text), incluyendo preguntas sobre imagenes.
- Modo de pensamiento (thinking) activable mediante `enable_thinking` en la plantilla de chat; el ejemplo de la model card lo desactiva explicitamente.
- Plantilla de chat compatible con `apply_chat_template` de transformers.
- Ejecucion en NPU Tensix (Wormhole, Blackhole) mediante empaquetado con `pack_tensix.py`.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso con agentes en la informacion disponible.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: desplegar el modelo en NPU Wormhole o Blackhole para tareas de imagen-texto con bajo consumo energetico, aprovechando el empaquetado nativo BFP4 y los scripts de verificacion incluidos.
- Clasificacion y descripcion de imagenes en el borde: usar el modelo para generar descripciones o responder preguntas sobre imagenes en entornos donde no hay GPU disponible y se prefiere un acelerador Tensix.
- Prototipado de pipelines multimodales: validar rapidamente flujos de vision-lenguaje en ingles o coreano antes de escalar a modelos mayores, con un peso empaquetado de 1,790 GB.
- Evaluacion de cuantizacion: emplear la metrica de divergencia KL (0,0577) y los scripts `verify_grid.py` para comparar la fidelidad de BFP4 frente a BF16 en tareas concretas.
- Asistencia conversacional en ingles y coreano: mantener dialogos multi-turno con la plantilla de chat del modelo base, con el modo thinking desactivado para respuestas directas.
- Investigacion en compilacion para NPU: usar el repositorio tensix-bfp-gptq como referencia para adaptar otros modelos Qwen a Tensix, ya que las herramientas son reutilizables y estan bajo Apache 2.0.
- Educacion y demostraciones: ejecutar un modelo multimodal de 2B en hardware de bajo consumo para talleres o demos de IA en el borde.

## Benchmarks y rendimiento

La model card solo publica la divergencia media de KL frente a BF16 para el formato BFP4. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Formato | Tamano empaquetado (GB) | Divergencia media KL a BF16 |
|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | 1,790 | 0,0577 |

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el destino es NPU Tensix; el paquete empaquetado ocupa 1,790 GB, por lo que la memoria necesaria en el acelerador ronda esa cifra mas overhead de activaciones y KV cache (no cuantificada en la informacion disponible).
- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole.
- GPU consumer: no es el objetivo del modelo; el ejemplo de la model card usa `device_map="auto"` con `dtype=torch.bfloat16`, lo que sugiere que puede cargarse en GPU, pero no se documenta soporte oficial ni rendimiento en CUDA.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), empaquetado con `pack_tensix.py` y verificacion con `verify_grid.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Tenstorrent-Tensix-BFP4 (este) | 2.274.069.824 | no disponible | safetensors BFP4 para Tensix | Apache 2.0 | Hugging Face, 100 descargas |
| Qwen/Qwen3.5-2B (base) | 2.274.069.824 | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-Tenstorrent-Tensix (BF16/otros formatos) | 2.274.069.824 | no disponible | safetensors para Tensix | Apache 2.0 | Hugging Face (referenciado en la model card) |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la divergencia KL publicada para BFP4.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de KL de 0,0577 frente a BF16; esto puede degradar la calidad en tareas sensibles a la precision, como matematicas o generacion de codigo.
- El modelo solo declara soporte para ingles y coreano; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- No se detalla la longitud de contexto soportada, lo que dificulta planificar casos de uso con entradas largas.
- El destino es hardware Tensix; ejecutarlo en GPU o CPU requiere cargar los pesos en bf16 y no se garantiza un rendimiento equivalente.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling.
- Riesgo de alucinacion inherente a un modelo de 2B; no se publican evaluaciones de veracidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo `NOTICE` por los cambios introducidos por Xylolabs y la licencia del codigo (`CODE_LICENSE`) de las herramientas.
- El modelo fue renombrado el 2026-11-27 y los archivos se movieron a `bfp4/`; scripts o rutas antiguas pueden fallar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de codigo tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix/blob/main/LICENSE
