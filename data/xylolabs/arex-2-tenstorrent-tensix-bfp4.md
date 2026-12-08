# Xylolabs/AREX-2-Tenstorrent-Tensix-BFP4

## Resumen

AREX-2-Tenstorrent-Tensix-BFP4 es una distribucion cuantizada del modelo multimodal BAAI/AREX-2, un ajuste fino orientado a agentes desarrollado por el Beijing Academy of Artificial Intelligence (BAAI) sobre Qwen/Qwen3.8-27B. La version publicada por Xylolabs adapta los pesos para su ejecucion en NPUs Tenstorrent Tensix mediante formatos de coma flotante en bloque (BFP4 y BFP8), lo que permite desplegar un modelo de 27.356 millones de parametros en hardware de aceleracion no-GPU con un coste de memoria notablemente reducido.

El modelo base resuelve tareas de agente de horizonte largo con reflexion, razonamiento multi-paso y comprension de imagen y texto, segun la nomenclatura del pipeline image-text-to-text. Esta variante concreta no introduce cambios en capacidades: su valor esta en la cuantizacion a bfloat4_b y bfloat8_b de las capas de atencion, DeltaNet y MLP, con la LM head en bfloat8_b y el resto en bf16, manteniendo una divergencia KL media de 0,03640 (BFP4) y 0,00082 (BFP8) respecto al modelo en BF16.

Es relevante ahora porque demuestra la viabilidad de ejecutar modelos multimodales de ~27B en aceleradores Tensix con perdida de calidad medible y controlada, algo poco comun fuera del ecosistema CUDA. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.8-27B) con capas DeltaNet; pesos cuantizados en block floating point para Tensix |
| Parametros totales | 27.356.728.560 (~27,36B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion, DeltaNet y MLP; LM head bfloat8_b; resto bf16) y BFP8 (bfloat8_b en atencion, DeltaNet y MLP; resto bf16) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; carpetas separadas `bfp4/` (17,596 GB empaquetado) y `bfp8/` (30,963 GB empaquetado) |

## Arquitectura y entrenamiento

El modelo base BAAI/AREX-2 es un ajuste fino de Qwen/Qwen3.8-27B orientado a agentes auto-mejorables mediante tareas reflexivas de horizonte largo, segun el paper arXiv:2609.38288. La arquitectura subyacente es un transformer multimodal con capas DeltaNet (mecanismo de atencion lineal recurrente), lo que explica que la cuantizacion se aplique especificamente a atencion, DeltaNet y MLP. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

La innovacion de esta distribucion es el pipeline de cuantizacion block floating point de Xylolabs (`tensix-bfp-gptq`), que empaqueta matrices en formatos nativos de tt-metal (ttnn.bfloat4_b y ttnn.bfloat8_b) con verificacion de round-trip a traves de DRAM del dispositivo (`pack_tensix.py`, `verify_grid.py`). La fidelidad se mide como divergencia KL sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con plantilla de chat.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del ajuste fino de agentes de AREX-2.
- Comprension de imagen y texto (pipeline image-text-to-text).
- Razonamiento agentico de horizonte largo con tareas reflexivas, segun el paper del modelo base.
- Capacidades de codigo y matematicas: no disponibles de forma explicita en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la evaluacion cubre ingles y coreano.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent Tensix: el caso principal, ya que los pesos estan empaquetados en formatos nativos de tt-metal y se ejecutan mediante la demo `qwen38_27b_qb2` de tt-metal v0.81.1.
- Sustitucion de GPUs en inferencia de modelos de ~27B: la carpeta BFP4 ocupa 17,596 GB empaquetados, lo que permite servir el modelo en hardware Tensix con menor huella de memoria que la version BF16.
- Tareas de agente reflexivo: el modelo base esta entrenado para tareas de horizonte largo con auto-mejora, adecuado para pipelines que requieren planificacion y revision iterativa.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede emplearse en extraccion y razonamiento sobre capturas, formularios o diagramas.
- Evaluacion comparativa de cuantizacion: la metrica de divergencia KL permite usar esta distribucion como referencia para medir el impacto de BFP4 frente a BFP8 en tareas reales.
- Investigacion en hardware no-CUDA: util para equipos que estudian el rendimiento de transformers multimodales en NPUs Tensix frente a GPUs.
- Prototipado en local con transformers: la carpeta `bfp4/` se puede cargar con `AutoModelForCausalLM` en bfloat16 y `device_map="auto"` para generacion de texto.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 17,596 | 30,963 |
| Divergencia KL media vs BF16 | 0,03640 | 0,00082 |
| Cobertura de la evaluacion KL | 16.240 posiciones (WikiText-2 test y Wikipedia coreana, plano y con plantilla de chat) | idem |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix con tt-metal v0.81.1 y ttnn; la demo de referencia es `models/demos/qwen38_27b_qb2/demo/text_demo.py`.
- Memoria: la carpeta BFP4 ocupa 17,596 GB empaquetados y la BFP8 30,963 GB, sin contar overhead de activaciones y KV cache.
- GPUs: no se especifican GPUs recomendadas; la carga con transformers en bfloat16 requiere aproximadamente 55 GB de VRAM (27,36B parametros x 2 bytes), por lo que no cabe en GPUs de consumo de 24 GB sin cuantizacion adicional.
- Opciones de despliegue: tt-metal/ttnn en Tensix; transformers para carga en bf16; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/AREX-2-Tenstorrent-Tensix-BFP4 (este) | 27,36B | no disponible | BFP4 / BFP8 | Apache 2.0 | Hugging Face |
| BAAI/AREX-2 (base) | 27,36B (presumible) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (modelo origen) | 27B (presumible) | no disponible | BF16 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,03640 frente a BF16, superior a la de BFP8 (0,00082); para tareas sensibles a la precision conviene usar BFP8.
- La evaluacion de fidelidad solo cubre ingles y coreano; el comportamiento en castellano no esta medido.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de contexto en la informacion disponible.
- El modelo esta empaquetado para Tensix; fuera de ese hardware la carpeta `bfp4/` se carga en transformers como bfloat16, perdiendo la ventaja de memoria.
- La licencia Apache 2.0 se hereda del modelo base; conviene revisar el archivo NOTICE para los cambios introducidos por Xylolabs.
- Requiere tt-metal v0.81.1 y compilacion segun INSTALLING.md; no es un despliegue plug-and-play.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Modelo origen: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper: https://arxiv.org/abs/2609.38288
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
