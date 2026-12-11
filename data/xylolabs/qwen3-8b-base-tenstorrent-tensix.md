# Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix

## Resumen

Qwen3-8B-Base-Tenstorrent-Tensix es una cuantizacion del modelo base Qwen/Qwen3-8B-Base realizada por Xylolabs, optimizada especificamente para las NPU Tensix de Tenstorrent. El modelo conserva la arquitectura y los pesos del Qwen3-8B-Base original (8.000 millones de parametros, transformer denso) pero sustituye las matrices de atencion y MLP por formatos de coma flotante en bloque (block floating point) bfloat4_b y bfloat8_b, que son los formatos nativos de las unidades Tensix. El resto de tensores permanece en bf16.

La relevancia de esta ficha radica en que es una de las pocas cuantizaciones publicas pensadas exclusivamente para hardware de Tenstorrent (tt-metal, ttnn, tt-forge), no para GPU convencionales. Se distribuye en cuatro carpetas: BFP4 y BFP8, cada una en version desempaquetada y empaquetada como tiles Tensix. El repo ocupa 42,8 GB en total, aunque cada carpeta individual pesa entre 6,4 GB (BFP4) y 9,9 GB (BFP8).

El modelo es de tipo base, no instruction-tuned: continua texto y no sigue instrucciones. La licencia es Apache 2.0, heredada del modelo base. No se dispone de informacion sobre benchmarks de tareas (MMLU, HumanEval, etc.) en la model card; solo se publican metricas de divergencia KL respecto a bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos cuantizados a bfloat4_b / bfloat8_b en atencion y MLP |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B-Base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b); variantes desempaquetadas y empaquetadas como tiles Tensix |
| Idiomas soportados | No disponibles (la evaluacion KL usa texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/ |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B-Base, un transformer denso de 8.000 millones de parametros desarrollado por el equipo Qwen de Alibaba. Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento mediante su herramienta tensix-bfp-gptq, que convierte las matrices de atencion y MLP a formatos block floating point bfloat4_b o bfloat8_b, dejando el resto de tensores en bf16. Los formatos BFP son nativos de las unidades Tensix de Tenstorrent y permiten ejecutar el modelo en NPU sin necesidad de GPU.

La innovacion tecnica principal es el empaquetado en tiles Tensix (carpetas -packed), que almacena los pesos como bytes de tile listos para cargar con tensix-runner, evitando el desempaquetado en tiempo de ejecucion. Segun la model card, los valores empaquetados son identicos a los desempaquetados salvo el signo del cero (-0.0 se carga como +0.0). La evaluacion de calidad se limita a la divergencia KL frente a bf16 sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,04163 para BFP4 y 0,00161 para BFP8. No se documentan datos de entrenamiento, RLHF ni DPO, ya que se trata de una cuantizacion del modelo base preentrenado.

## Capacidades

- Generacion de texto y continuacion de texto (modelo base, no instruction-tuned).
- Razonamiento y conocimiento general heredados de Qwen3-8B-Base.
- Capacidades multilingues del modelo base (no verificadas en esta cuantizacion; la evaluacion KL usa ingles y coreano).
- No soporta tool calling ni function calling de forma nativa (no es instruction-tuned).
- No soporta agentes ni razonamiento multi-paso guiado por instrucciones.
- No dispone de modo thinking, vision ni audio.
- El tokenizer conserva la plantilla de chat del modelo base, pero el modelo no sigue instrucciones.
- Ejecucion en NPU Tensix mediante tt-metal, ttnn y tt-forge (tt-transformers).

## Casos de uso

- Investigacion en hardware Tenstorrent: evaluar el rendimiento de Qwen3-8B en NPU Tensix con formatos BFP4/BFP8 frente a bf16, usando las metricas KL publicadas como referencia.
- Continuacion de texto en pipelines de generacion: el modelo puede completar prompts de texto en ingles o coreano en entornos con NPU Tensix, sin necesidad de GPU.
- Prototipado de inferencia de bajo consumo: al ejecutarse en NPU Tensix con pesos BFP4 (6,4 GB), es adecuado para entornos donde el consumo energetico o la disponibilidad de GPU son limitados.
- Benchmarking de cuantizacion: comparar la degradacion de calidad entre BFP4 (KL 0,04163) y BFP8 (KL 0,00161) para decidir el formato segun la tolerancia a errores.
- Desarrollo de tooling para tt-metal: servir como modelo de referencia para validar tensix-runner, pack_tensix.py y verify_grid.py en pipelines de CI.
- Fine-tuning posterior sobre el modelo base: al estar en safetensors y mantener la estructura de Qwen3-8B-Base, puede servir como punto de partida para ajuste en tareas especificas antes de recuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo publica metricas de divergencia KL frente a bf16:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 | 6,397 | 0,04163 |
| BFP4 packed | 6,404 | 0,04163 |
| BFP8 | 9,870 | 0,00161 |
| BFP8 packed | 9,877 | 0,00161 |

La KL se calcula sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent (no GPU convencional).
- VRAM estimada: no aplica; el modelo se ejecuta en memoria DRAM de la NPU Tensix.
- Tamano de pesos: 6,4 GB (BFP4) y 9,9 GB (BFP8) empaquetados.
- GPU recomendadas: no aplica; el modelo esta disenado para Tensix. La model card muestra un ejemplo de carga con transformers en bf16, pero la ejecucion optimizada requiere tt-metal.
- Cabe en GPU consumer: no es el objetivo; la carga en transformers con device_map="auto" es posible pero no aprovecha la cuantizacion Tensix.
- Opciones de despliegue: tt-metal v0.81.1 con tt-transformers y flag --use_hf_rope; tensix-runner (commit 1cd8d64 o posterior) para las carpetas -packed; transformers para carga en bf16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix | 8.000 M | No disponible | BFP4 / BFP8 | Apache 2.0 | NPU Tensix |
| Qwen/Qwen3-8B-Base | 8.000 M | No disponible | bf16 | Apache 2.0 | GPU / CPU |
| Otras cuantizaciones de Qwen3-8B (GPTQ, AWQ, GGUF) | 8.000 M | No disponible | 4-8 bits | Apache 2.0 | GPU / CPU |

La comparativa se limita a la familia Qwen3-8B; no se dispone de datos de rendimiento de tareas para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo base, no instruction-tuned: no sigue instrucciones ni mantiene conversaciones guiadas; solo continua texto.
- Sin soporte nativo de tool calling, agentes ni modo thinking.
- La evaluacion de calidad se limita a KL sobre texto en ingles y coreano; no hay benchmarks de tareas que confirmen el rendimiento en razonamiento, codigo o matematicas.
- La cuantizacion BFP4 introduce una divergencia KL de 0,04163, considerablemente mayor que BFP8 (0,00161); puede degradar la calidad en tareas sensibles.
- Requiere hardware Tenstorrent Tensix y tt-metal v0.81.1 para el despliegue optimizado; no es portable a GPU sin perder la ventaja de la cuantizacion.
- Las carpetas -packed requieren tensix-runner 1cd8d64 o posterior.
- Riesgo de alucinacion inherente al modelo base Qwen3-8B; no se documentan sesgos especificos en la model card.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar NOTICE y LICENSE del repo para los cambios introducidos por Xylolabs.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repo de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner (commit 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- tt-metal v0.81.1: https://github.com/tenstorrent/tt-metal
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
