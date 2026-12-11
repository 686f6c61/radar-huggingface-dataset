# Xylolabs/Qwen3-8B-Base-Tensix-BFP8

## Resumen

Qwen3-8B-Base-Tensix-BFP8 es una cuantizacion del modelo base Qwen3-8B-Base de Alibaba Qwen, publicada por Xylolabs y especificamente empaquetada para las NPU Tensix de Tenstorrent. El modelo conserva la arquitectura y los pesos originales de Qwen3-8B-Base (8.190.735.360 parametros) pero sustituye las matrices de atencion y de las capas MLP por formatos de coma flotante en bloque (block floating point) bfloat8_b, dejando el resto de tensores en bf16. El objetivo es ejecutar un LLM de 8B en hardware Tensix con un consumo de memoria reducido y una degradacion de calidad medida y documentada.

La relevancia de esta ficha no esta en el modelo linguistico en si, sino en el pipeline de cuantizacion para aceleradores no-GPU. Xylolabs publica dos formatos (BFP4 y BFP8) dentro del mismo repositorio, cada uno con una carpeta "grid" legible por transformers y una carpeta "packed" con los pesos almacenados como tiles Tensix, ademas de scripts de empaquetado y verificacion. La calidad se reporta como divergencia KL respecto a bf16 sobre 8.184 posiciones de texto en ingles y coreano, lo que permite comparar el coste de precision de cada formato.

El modelo es de tipo base: no esta ajustado por instrucciones, por lo que su uso natural es la continuacion de texto y el fine-tuning posterior, no el dialogo directo. La licencia Apache 2.0 del modelo original se mantiene, lo que facilita su uso comercial con las obligaciones habituales de atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado en bloques para Tensix |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B-Base) |
| Tipos de cuantizacion | bfloat8_b (BFP8) en atencion y MLP; bfloat4_b (BFP4) en la variante bfp4; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp8/ y bfp8-packed/ con tiles Tensix; tambien bfp4/ y bfp4-packed/) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B-Base, un transformer decoder-only denso de 8.190 millones de parametros. Xylolabs no reentrena ni ajusta el modelo: aplica una cuantizacion post-entrenamiento de tipo block floating point (BFP) sobre las matrices de atencion y de las capas MLP, manteniendo el resto de tensores en bf16. En BFP8 cada bloque de valores comparte un exponente y almacena mantisas de 8 bits, lo que reduce el peso de los tensores cuantizados aproximadamente a la mitad respecto a bf16; en BFP4 la mantisa baja a 4 bits y el ahorro es mayor a costa de mas error.

La model card documenta el procedimiento de empaquetado: los tensores se transpilan y se convierten a `ttnn.TILE_LAYOUT` con dtype `ttnn.bfloat8_b` o `ttnn.bfloat4_b`, y las carpetas `-packed` almacenan directamente los bytes de tile Tensix. Se incluyen dos scripts, `pack_tensix.py` y `verify_grid.py`, para reproducir el empaquetado y verificar tensor a tensor que los valores packed coinciden con los de la carpeta grid (salvo el signo del cero negativo). La integracion en produccion se hace mediante tt-metal v0.81.1 y tt-transformers con la opcion `--use_hf_rope`, y se documentan configuraciones de precision por capa (`precision_cfg`, `fidelity_cfg`) para el demo de texto.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto; es un modelo base sin ajuste por instrucciones.
- Razonamiento y conocimiento general heredados de Qwen3-8B-Base.
- Capacidad multilingue heredada del modelo original; la evaluacion de cuantizacion cubre ingles y coreano.
- No dispone de modo thinking ni de plantilla de instrucciones activa, aunque el tokenizador conserva la plantilla de chat del modelo base.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Inferencia en NPU Tensix mediante ttnn y tt-metal, ademas de carga estandar con transformers en CPU o GPU.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal es ejecutar un LLM de 8B en NPU Tensix con los pesos empaquetados en BFP8, reduciendo la huella de memoria a 9,87 GB packed frente a los aproximadamente 16 GB en bf16.
- Prototipado de pipelines de cuantizacion: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el flujo completo y validar tensor a tensor la equivalencia entre formatos, util para equipos que preparan otros modelos para Tensix.
- Fine-tuning especifico de dominio: al ser un modelo base, sirve como punto de partida para ajuste supervisado en tareas concretas (clasificacion, extraccion, generacion especializada) antes de volver a cuantizar.
- Evaluacion de coste de precision: la metrica KL documentada (0,00161 en BFP8 y 0,04163 en BFP4 sobre 8.184 posiciones) permite decidir que formato usar segun la tolerancia del caso de uso.
- Generacion de texto por lotes en entornos con restricciones de memoria: la variante BFP4 (6,40 GB packed) permite caber en aceleradores con menos DRAM a cambio de mayor divergencia respecto a bf16.
- Investigacion en eficiencia energetica: comparar throughput y consumo entre BFP4, BFP8 y bf16 sobre el mismo hardware Tensix para estudios de coste por token.
- Servicio de continuacion de texto en ingles y coreano: la evaluacion KL cubre ambos idiomas, por lo que es un candidato razonable para aplicaciones de autocompletado en esos idiomas.

## Benchmarks y rendimiento

La model card reporta divergencia KL respecto a bf16 sobre 8.184 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), en formato de texto plano:

| Formato | Tamano packed (GB) | KL media a bf16 |
|---|---|---|
| BFP4 (`bfp4/`) | 6,397 | 0,04163 |
| BFP4 packed (`bfp4-packed/`) | 6,404 | 0,04163 |
| BFP8 (`bfp8/`) | 9,870 | 0,00161 |
| BFP8 packed (`bfp8-packed/`) | 9,877 | 0,00161 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite a `BENCHMARKS.md` del repositorio para la comparacion completa con alternativas, sin que se incluyan esos datos en el material proporcionado.

## Requisitos de hardware

- VRAM/DRAM estimada: 9,87 GB para BFP8 packed y 6,40 GB para BFP4 packed; la carga en transformers en bf16 requiere aproximadamente 16 GB.
- Hardware objetivo: NPU Tenstorrent Tensix con tt-metal v0.81.1 y tt-transformers; el demo de texto se ejecuta con `pytest models/tt_transformers/demo/simple_text_demo.py` y `--use_hf_rope`.
- GPU consumer: no es el objetivo del modelo; la carga estandar con transformers en bf16 necesita al menos 16 GB de VRAM, por lo que cabe en RTX 4090 (24 GB) y A100/H100, pero sin las optimizaciones de tiles Tensix.
- Opciones de despliegue: tt-metal/tt-transformers sobre Tensix; transformers con `AutoModelForCausalLM` en CPU o GPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona un demo de rendimiento con batch 1 pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-Tensix-BFP8 | 8,19B | no disponible | BFP8/BFP4 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B-Base | 8,19B | no disponible | bf16 original | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-8B-Base-Tensix-BFP4 | 8,19B | no disponible | BFP4 para Tensix | Apache 2.0 | Hugging Face (mismo repo) |

La comparacion con alternativas fuera del ecosistema Tensix (por ejemplo, cuantizaciones GGUF o GPTQ de Qwen3-8B para GPU) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene dialogos de forma fiable; requiere ajuste o prompting de continuacion.
- La cuantizacion BFP8 introduce una divergencia KL media de 0,00161 respecto a bf16, y BFP4 de 0,04163; en tareas sensibles a la precision conviene validar el impacto.
- La evaluacion de calidad solo cubre ingles y coreano; el comportamiento en castellano no esta medido.
- El modelo esta pensado para Tensix; fuera de ese hardware se pierden las ventajas de memoria y solo se obtiene una carga estandar en bf16.
- Riesgo de alucinacion y sesgos heredados de Qwen3-8B-Base, sin mitigaciones adicionales documentadas.
- La licencia Apache 2.0 permite uso comercial, pero se deben conservar el aviso de licencia y el fichero NOTICE con los cambios de Xylolabs.
- Las carpetas packed requieren tensix-runner en el commit 1cd8d64 o posterior; versiones anteriores pueden no cargarlas.
- El repositorio ocupa 42,8 GB al incluir todas las variantes; descargar solo la carpeta necesaria con `--include`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- tt-metal v0.81.1: https://github.com/tenstorrent/tt-metal
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tensix-BFP8/blob/main/BENCHMARKS.md
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
