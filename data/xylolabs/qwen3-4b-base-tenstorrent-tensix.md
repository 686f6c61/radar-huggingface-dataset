# Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Base-Tenstorrent-Tensix es una version cuantizada del modelo base Qwen3-4B-Base de Alibaba Qwen, adaptada por Xylolabs para ejecutarse en las NPU Tensix de Tenstorrent. El modelo original es un transformer denso de 4 mil millones de parametros entrenado por el equipo Qwen, y esta variante aplica cuantizacion en bloque de coma flotante (block floating point, BFP) sobre las capas de atencion y MLP, dejando el resto de pesos en bf16. Se distribuye en dos carpetas independientes, una con formato bfloat4_b y otra con bfloat8_b, cada una con sus propios ficheros de pesos e indices.

La relevancia de esta publicacion es practica: permite desplegar un modelo de 4B en hardware Tenstorrent (arquitectura Tensix, stack tt-metal/ttnn/tt-forge) con un coste de memoria reducido, manteniendo una divergencia controlada respecto al modelo en bf16. La carpeta BFP4 ocupa 2,822 GB empaquetada y la BFP8 4,639 GB, frente a los aproximadamente 8 GB de pesos bf16 del modelo original. El modelo conserva la licencia Apache 2.0 del modelo base.

Al tratarse del checkpoint base (no instruction-tuned), su funcion es la continuacion de texto y el ajuste fino posterior, no el dialogo directo. La model card indica explicitamente que el tokenizador mantiene la plantilla de chat del modelo base, pero el modelo no esta entrenado para seguir instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos cuantizados a BFP para Tensix |
| Parametros totales | 4 mil millones (modelo base Qwen3-4B-Base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b y bfloat8_b (block floating point) en atencion y MLP; resto en bf16 |
| Idiomas soportados | no disponible (el modelo base Qwen3 es multilingue, pero la model card no lo detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con ficheros auxiliares quant4.json, quant8.json y model.safetensors.index.json) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Base, un transformer denso de 4B parametros descrito en el Qwen3 Technical Report (arXiv:2505.09388). Xylolabs no reentrena el modelo: toma los pesos del checkpoint base y aplica cuantizacion block floating point sobre las matrices de atencion y MLP, manteniendo el resto en bf16. La cuantizacion se realiza mediante el pipeline tensix-bfp-gptq, que empaqueta cada matriz en un formato compatible con ttnn (bfloat4_b o bfloat8_b) y genera un fichero de metadatos por capa que indica el formato aplicado a cada proyeccion.

La validacion de la cuantizacion se mide con divergencia KL respecto al modelo en bf16 sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). La carpeta BFP8 alcanza una KL media de 0,00126, mientras que la BFP4 sube a 0,04765, lo que refleja el mayor error de la cuantizacion a 4 bits. El repo incluye scripts pack_tensix.py y verify_grid.py para empaquetar y verificar los pesos en dispositivo Tensix.

## Capacidades

- Generacion de texto y continuacion de secuencias (modelo base, no instruction-tuned).
- Razonamiento y conocimiento general heredados de Qwen3-4B-Base.
- Capacidad de ajuste fino posterior (SFT, LoRA) al ser un checkpoint base.
- Ejecucion en NPU Tenstorrent Tensix mediante ttnn, con soporte de bfloat4_b y bfloat8_b.
- Compatibilidad con transformers para inferencia en GPU/CPU usando dtype bfloat16 y device_map auto.
- Soporte de tool calling, agentes o thinking mode: no disponible (el checkpoint base no incorpora estas capacidades de forma nativa).
- Capacidades multilingues: no detalladas en la model card; dependen del modelo base.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta empaquetado para ejecutarse en NPU Tensix con ttnn, lo que permite servir generacion de texto en aceleradores Tenstorrent sin recompilar el modelo desde cero.
- Prototipado de bajo coste de memoria: la carpeta BFP4 (2,822 GB) permite cargar el modelo en entornos con VRAM limitada para experimentacion rapida.
- Ajuste fino sobre dominio especifico: al ser un checkpoint base, se puede aplicar SFT o LoRA para tareas concretas (clasificacion, extraccion, resumen) antes de cuantizar de nuevo.
- Generacion de texto en ingles y coreano: la validacion KL cubre ambos idiomas, por lo que es adecuado para tareas de continuacion y generacion en esos idiomas.
- Evaluacion de tecnicas de cuantizacion BFP: sirve como referencia para comparar el impacto de bfloat4_b frente a bfloat8_b en un modelo de 4B.
- Investigacion en eficiencia de inferencia: util para medir latencia y throughput en Tensix frente a GPU con el mismo modelo base.
- Pipeline de generacion por lotes: la version BFP8, con KL de 0,00126, es adecuada para tareas donde se prioriza fidelidad respecto al bf16.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| Xylolabs BFP4 | 2,822 | 0,04765 |
| Xylolabs BFP8 | 4,639 | 0,00126 |

La KL se calcula sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB para la carpeta BFP4 y 5 GB para la BFP8 (pesos empaquetados), mas overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100) usando transformers.
- Consumer GPU: si, cabe en GPUs de consumo con 8 GB o mas en bf16; las versiones BFP reducen el requisito.
- Despliegue en Tensix: requiere NPU Tenstorrent y el stack ttnn/tt-metal; los scripts pack_tensix.py y verify_grid.py permiten empaquetar y verificar en dispositivo.
- Opciones de despliegue: transformers (GPU/CPU), ttnn (Tensix). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Base-Tenstorrent-Tensix (este) | 4B | no disponible | BFP4 / BFP8 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base | 4B | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Qwen3-4B (instruct) | 4B | no disponible | bf16 | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y su variante instruct, ya que la model card no incluye comparaciones con otros modelos de 4B. No se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo instruction-tuned: no sigue instrucciones de forma fiable; requiere ajuste fino para tareas de dialogo o agentes.
- La cuantizacion BFP4 introduce una divergencia notable (KL 0,04765) frente a bf16; para produccion con requisitos de fidelidad es preferible BFP8 (KL 0,00126).
- Riesgo de alucinacion inherente a los modelos base de 4B; no se han publicado evaluaciones de fiabilidad.
- Idiomas soportados no documentados en la model card; la validacion cubre solo ingles y coreano.
- Longitud de contexto no indicada en la informacion disponible; conviene consultar la model card del modelo base Qwen3-4B-Base.
- Dependencia del stack Tenstorrent (ttnn, tt-metal, tt-forge) para ejecucion en NPU; en GPU/CPU se usa transformers con pesos bf16.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios realizados por Xylolabs.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper Qwen3: https://arxiv.org/abs/2505.09388
- Benchmarks del repo: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix/blob/main/LICENSE
