# Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, adaptada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo original combina un transformer de lenguaje de aproximadamente 4.400 millones de parametros con un codificador visual, y esta disenado para tareas de imagen-a-texto: descripcion de imagenes, OCR, razonamiento visual y conversacion multimodal.

La aportacion de esta variante no es un nuevo modelo, sino un esquema de cuantizacion de precision mixta denominado BFP4 (block floating point de 4 bits) aplicado a las capas MLP, con atencion en bfloat8 y el resto de pesos en bf16. Segun la model card, el paquete empaquetado ocupa 3,294 GB y presenta una divergencia media de KL de 0,0284 frente a la referencia BF16, lo que la hace util para desplegar el modelo en hardware NPU con memoria limitada.

Es relevante ahora porque el ecosistema Tenstorrent necesita pesos preempaquetados y verificados para sus NPU, y este repositorio ofrece tanto los pesos como las herramientas de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) bajo licencia Apache 2.0. La ficha se centra en lo que la informacion disponible permite afirmar; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual + LLM decoder), base Qwen3-VL |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP en bfloat4_b), atencion en bfloat8_b, resto en bf16 |
| Idiomas soportados | en, ko (segun metadatos del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), empaquetado para Tensix |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer multimodal que empareja un codificador visual con un modelo de lenguaje de la familia Qwen3. Esta variante no reentrena el modelo: parte de los pesos del modelo base y aplica una cuantizacion post-entrenamiento de precision mixta. Concretamente, las capas MLP se almacenan en `bfloat4_b` (block floating point de 4 bits), las capas de atencion en `bfloat8_b` y el resto de pesos permanecen en bf16. El resultado se empaqueta en formato compatible con las NPU Tensix de Tenstorrent (Wormhole y Blackhole).

No se dispone de informacion sobre el dataset de entrenamiento del modelo base en la informacion proporcionada, ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card unicamente documenta el proceso de cuantizacion: la version actual (actualizada el 27 de noviembre de 2026) usa una mezcla MLP que reduce la divergencia KL de 0,0423 a 0,0284 mientras el tamano empaquetado crece de 2,82 GB a 3,29 GB. Se incluyen dos scripts de utilidad: `pack_tensix.py` para empaquetar los pesos y `verify_grid.py` para verificar la rejilla, con opcion `--device` para validar el round-trip de los valores empaquetados.

## Capacidades

- Generacion de texto e imagen-a-texto: descripcion de imagenes, respuesta a preguntas visuales y conversacion multimodal.
- Comprension visual: el pipeline declarado es `image-text-to-text`, con soporte de entrada de imagen via URL o local.
- Razonamiento visual y lectura de texto en imagenes (capacidad heredada del modelo base Qwen3-VL; no se detalla en la model card de esta variante).
- Soporte multilingue limitado segun metadatos: ingles (en) y coreano (ko).
- Ejecucion en hardware Tenstorrent Tensix (Wormhole, Blackhole) ademas de inferencia estandar con Transformers.
- No se documenta en la informacion disponible soporte de tool calling, function calling, modo thinking ni audio.

## Casos de uso

- Descripcion automatica de imagenes en pipelines de accesibilidad: el modelo recibe una imagen y genera una descripcion textual en una frase, tal como muestra el ejemplo de la model card, adecuado para alt-text generado por lotes.
- Despliegue en NPU Tenstorrent con memoria limitada: el paquete BFP4 de 3,29 GB permite ejecutar el modelo en Wormhole o Blackhole donde los pesos BF16 completos no cabrian, usando los scripts de empaquetado incluidos.
- Verificacion de calidad de cuantizacion en produccion: el script `verify_grid.py` con `--device` permite validar el round-trip de los valores empaquetados antes de desplegar, util para equipos que integran modelos cuantizados en CI.
- Procesamiento de documentos con OCR ligero: al ser un modelo vision-lenguaje, puede extraer texto de capturas o imagenes, aunque la model card no detalla el rendimiento especifico en OCR.
- Prototipado de asistentes visuales en ingles y coreano: los idiomas declarados permiten construir demos de conversacion sobre imagenes en esos dos idiomas.
- Evaluacion comparativa de esquemas de cuantizacion: el repositorio publica la metrica de divergencia KL frente a BF16, lo que permite comparar esta variante BFP4 con otras alternativas de cuantizacion para el mismo modelo base.

## Benchmarks y rendimiento

La model card unicamente publica la divergencia KL frente a la referencia BF16, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 | 0,0284 |
| Tamano empaquetado | 3,294 GB |
| Divergencia KL de la version anterior | 0,0423 (tamano 2,82 GB) |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el paquete empaquetado ocupa 3,294 GB, y la inferencia con Transformers en `dtype="bfloat16"` requiere cargar el modelo en memoria, por lo que se recomienda al menos 8-10 GB de memoria de GPU para el modelo base en bf16.
- GPU recomendadas: no especificadas en la informacion disponible; el ejemplo de la model card usa `device_map="auto"`, compatible con GPUs con suficiente memoria.
- Hardware objetivo principal: NPU Tenstorrent Tensix (Wormhole, Blackhole), para el que estan empaquetados los pesos.
- Cabe en GPU consumer: no confirmado en la informacion disponible; el tamano del repositorio (8,9 GB) sugiere que una GPU consumer con 12-16 GB podria alojar los pesos, pero no se documenta.
- Opciones de despliegue: Transformers (`AutoModelForImageTextToText`, `AutoProcessor`), scripts `pack_tensix.py` y `verify_grid.py` para Tensix. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4 | 4.437.815.808 | no disponible | BFP4/BFP8/BF16 mixta | Apache 2.0 | Tenstorrent Tensix, GPU via Transformers |
| Qwen/Qwen3-VL-4B-Instruct (base) | ~4.400 millones | no disponible | BF16 | Apache 2.0 | GPU estandar |
| Otras variantes cuantizadas de Qwen3-VL-4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia frente a BF16 (KL media de 0,0284), por lo que la calidad puede degradarse en tareas sensibles a la precision numerica.
- Los idiomas declarados son solo ingles y coreano; el rendimiento en castellano no esta documentado y podria ser inferior.
- No se publican resultados de benchmarks de tareas, por lo que no es posible evaluar la degradacion en MMLU, HumanEval u otras metricas sin pruebas propias.
- Riesgo de alucinacion inherente a los modelos de lenguaje y vision-lenguaje; no se documentan mitigaciones especificas en esta variante.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las condiciones del modelo base y los avisos del archivo `NOTICE`.
- El despliegue en Tensix requiere ejecutar los scripts de empaquetado y verificacion incluidos; no es un proceso plug-and-play en ese hardware.
- No se documenta soporte de tool calling, agentes ni modo thinking en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Codigo de cuantizacion (tensix-bfp-gptq v0.1.0): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado y verificacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix/blob/main/LICENSE
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL: https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL: https://arxiv.org/abs/2409.12191
- Paper Qwen-VL: https://arxiv.org/abs/2308.12966
