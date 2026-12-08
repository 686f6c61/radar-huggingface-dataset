# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts

## Resumen

gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts es una cuantizacion del modelo abierto gpt-oss-20b de OpenAI, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un transformer de tipo mezcla de expertos (MoE) con 20.914.757.184 parametros totales y aproximadamente 3.6B parametros activos por token, disenado por OpenAI para razonamiento, tareas agenticas y generacion de codigo. Esta version reempaqueta los pesos en formatos de coma flotante por bloques (BFP4 y BFP8) que el hardware Tensix puede ejecutar de forma nativa.

La relevancia de esta publicacion radica en que traslada un modelo de razonamiento de OpenAI a un ecosistema de aceleradores alternativo al de NVIDIA, con dos variantes de precision: una BFP4 de 13.218 GB empaquetados (expertos enrutados en bfloat4_b, atencion y LM head en bfloat8_b) y una BFP8 de 22.773 GB (atencion, expertos y LM head en bfloat8_b). La perdida de calidad se mide como divergencia KL media frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano.

El modelo hereda la licencia Apache 2.0 y la politica de uso del modelo original, e incluye utilidades de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) para validar la conversion en hardware real. No es un modelo nuevo entrenado desde cero, sino un artefacto de despliegue orientado a inferencia eficiente en silicio de Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivada de openai/gpt-oss-20b |
| Parametros totales | 20.914.757.184 |
| Parametros activos | 3.6B (segun model card del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en expertos enrutados) y BFP8 (bfloat8_b en atencion, expertos y LM head); resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 (con USAGE_POLICY del modelo base) |
| Formato de pesos | safetensors, con metadatos JSON de cuantizacion (quant4.json) y empaquetado Tensix (ttnn) |

## Arquitectura y entrenamiento

El modelo base gpt-oss-20b es un transformer con capas de mezcla de expertos: 21B parametros totales con 3.6B activos por token, lo que permite inferencia de baja latencia. OpenAI lo entreno sobre su formato de respuesta harmony, y la model card advierte que el modelo debe usarse exclusivamente con ese formato o no funcionara correctamente. La arquitectura incluye atencion multi-cabeza estandar y capas MoE con expertos enrutados; en esta cuantizacion, precisamente esos expertos enrutados son los que se comprimen a bfloat4_b en la variante BFP4.

Xylolabs no reentrena el modelo: aplica cuantizacion de coma flotante por bloques (block floating point) mediante su herramienta tensix-bfp-gptq y empaqueta los pesos para la representacion TILE_LAYOUT de ttnn en memoria DRAM del dispositivo Tensix. La innovacion tecnica reside en el formato BFP: cada bloque de valores comparte un exponente, lo que reduce el ancho de bits efectivo manteniendo rango dinamico, y en la verificacion round-trip contra PyTorch (`assert torch.equal(ttnn.to_torch(w_tt).float(), w.float())`). El repo incluye scripts de empaquetado y de verificacion de rejilla, y la variante BFP4 logra una KL media de 0.0636 frente a BF16, mientras que BFP8 baja a 0.0488.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredadas del modelo base gpt-oss-20b.
- Generacion de codigo y matematicas, orientada a casos de uso de desarrollo.
- Soporte de tool calling y function calling mediante el formato harmony.
- Capacidades agenticas: razonamiento encadenado y ejecucion de tareas multi-paso.
- Etiquetas think para modos de razonamiento explicito (heredadas del modelo base).
- Capacidades multilingues: no documentadas formalmente; la evaluacion KL cubre ingles y coreano.
- Ejecucion nativa en NPU Tenstorrent Tensix (Wormhole, Blackhole) ademas de transformers estandar.

## Casos de uso

- Razonamiento y agentes en hardware Tenstorrent: desplegar gpt-oss-20b sobre NPU Wormhole o Blackhole para tareas agenticas sin depender de GPUs NVIDIA, aprovechando la variante BFP4 de 13.2 GB para caber en memoria de dispositivo limitada.
- Generacion de codigo en pipelines de CI/CD: usar el modelo con tool calling y el formato harmony para revisar parches, generar tests o explicar errores de compilacion en un runner con acelerador Tensix.
- Asistencia tecnica multi-turno: el modelo base soporta contexto largo y razonamiento; en esta cuantizacion se puede servir como backend de chat con historial, validando primero la calidad con la KL reportada.
- Evaluacion de cuantizacion en produccion: emplear las dos variantes (BFP4 y BFP8) para medir el compromiso entre tamano (13.2 GB frente a 22.8 GB) y calidad (KL 0.0636 frente a 0.0488) antes de fijar una configuracion.
- Investigacion en formatos de coma flotante por bloques: usar `pack_tensix.py` y `verify_grid.py` para reproducir el empaquetado y validar la fidelidad de BFP4/BFP8 frente a BF16 en nuevas capas o modelos.
- Prototipado local en silicio alternativo: servir el modelo en una estacion con Tensix para pruebas de latencia y throughput antes de escalar a un cluster, dado el tamano reducido de la variante BFP4.
- Traduccion y procesamiento de texto ingles-coreano: la evaluacion KL sobre WikiText-2 y Wikipedia coreana sugiere que el modelo mantiene calidad aceptable en ambos idiomas, aunque no hay benchmarks de tarea publicados.

## Benchmarks y rendimiento

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | Expertos enrutados bfloat4_b; atencion y LM head bfloat8_b; resto bf16 | 13.218 | 0.0636 |
| Xylolabs BFP8 (`bfp8/`) | Atencion, expertos enrutados y LM head bfloat8_b; resto bf16 | 22.773 | 0.0488 |

La KL se calcula sobre 8.188 posiciones de texto en ingles y coreano (test de WikiText-2 y Wikipedia en coreano), en texto plano. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible; el autor remite a BENCHMARKS.md para la comparacion completa.

## Requisitos de hardware

- VRAM/DRAM: la variante BFP4 ocupa 13.218 GB empaquetados y la BFP8 22.773 GB; el repo completo pesa 81.4 GB.
- Aceleradores objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, mediante tt-metal, ttnn y tt-forge.
- GPU consumer: no es el objetivo; la variante BFP4 podria caber en GPUs de 16 GB o mas solo si se ejecuta en modo transformers estandar, no como formato Tensix nativo.
- Despliegue: transformers (con `device_map="auto"` y dtype bfloat16) para la ruta generica; ttnn para la ruta Tensix con `ttnn.open_device`, `ttnn.as_tensor` y `TILE_LAYOUT` en `DRAM_MEMORY_CONFIG`.
- Herramientas incluidas: `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar la rejilla, con opcion `--device` para round-trip en hardware.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts | 20.9B | 3.6B | no disponible | Apache 2.0 | Hugging Face, 233 descargas |
| openai/gpt-oss-20b (base) | 21B | 3.6B | no disponible | Apache 2.0 | Hugging Face, ampliamente usado |
| openai/gpt-oss-120b | 117B | 5.1B | no disponible | Apache 2.0 | Hugging Face, un solo GPU de 80 GB |

La comparativa directa con otras cuantizaciones de gpt-oss-20b (GGUF, AWQ, GPTQ) no esta disponible en la informacion proporcionada; el autor remite a BENCHMARKS.md para rivales y cifras completas.

## Limitaciones y advertencias

- El modelo solo funciona correctamente con el formato harmony del modelo base; usarlo con otro formato de prompt degrada la salida.
- La cuantizacion BFP4 introduce una divergencia KL media de 0.0636 frente a BF16; en tareas sensibles a precision conviene validar con la variante BFP8 (0.0488) o con el modelo original.
- Los pesos estan empaquetados para Tensix; fuera de ese hardware se ejecutan via transformers pero sin las ventajas de ttnn, y el rendimiento no esta documentado.
- No hay benchmarks de tarea publicados (MMLU, HumanEval, GSM8K) en la informacion disponible, solo la metrica KL.
- Idiomas soportados no documentados formalmente; la evaluacion cubre solo ingles y coreano.
- Riesgo de alucinacion y sesgos heredados del modelo base; no se documentan mitigaciones especificas en esta cuantizacion.
- Licencia Apache 2.0 con la USAGE_POLICY del modelo base; revisar esa politica antes de uso comercial.
- El repo incluye dos variantes en un mismo espacio (antes separadas); verificar la carpeta descargada (`bfp4/` o `bfp8/`) para no mezclar formatos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo mayor: https://huggingface.co/openai/gpt-oss-120b
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Model card de OpenAI (arXiv): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Formato harmony: https://github.com/openai/harmony
- Guias: https://cookbook.openai.com/topic/gpt-oss
- Demo: https://gpt-oss.com
- Repo de OpenAI: https://github.com/openai/gpt-oss
