# Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix

## Resumen

Qwen3-0.6B-Tenstorrent-Tensix es una version cuantizada del modelo Qwen3-0.6B de Alibaba Qwen, adaptada especificamente para su ejecucion en las NPU Tensix de Tenstorrent. El trabajo lo firma Xylolabs, que aplica su pipeline de cuantizacion tensix-bfp-gptq para convertir las proyecciones de atencion y MLP al formato block-floating-point bfloat4_b (BFP4), manteniendo el resto de pesos en bf16. El resultado es un checkpoint de 0,559 GB empaquetado frente a los 1,19 GB del modelo base en BF16, es decir, aproximadamente la mitad del tamano.

El modelo hereda la arquitectura transformer densa de Qwen3-0.6B, un modelo pequeno pensado para generacion de texto, razonamiento ligero y despliegue en entornos con recursos limitados. La relevancia de esta variante no esta en el modelo en si, sino en el formato: demuestra que es posible cuantizar a 4 bits en bloque un modelo de la familia Qwen3 y empaquetarlo para el stack tt-metal/ttnn de Tenstorrent, con una perdida de fidelidad medida y documentada (KL media de 0,135 frente a BF16 y top-1 del 79,74 % sobre 16.240 posiciones de texto en ingles y coreano).

Es, por tanto, un artefacto de interes para quienes trabajan con hardware Tenstorrent (Grayskull, Wormhole, Blackhole) y quieren ejecutar modelos Qwen3 pequenos en NPU con pesos ya preparados, evitando tener que aplicar el pipeline de cuantizacion por su cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos cuantizados a BFP4 en atencion y MLP |
| Parametros totales | 0,6 mil millones (heredados de Qwen3-0.6B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (BFP4) en proyecciones de atencion y MLP; bf16 en el resto |
| Idiomas soportados | no disponible en la informacion proporcionada (la evaluacion cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), con `quant4.json` e index de safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3-0.6B es un transformer denso de la familia Qwen3 descrita en el informe tecnico arXiv:2505.09388. Esta variante no reentrena el modelo: parte de los pesos de Qwen/Qwen3-0.6B y aplica una cuantizacion post-entrenamiento mediante el pipeline tensix-bfp-gptq (version v0.4.1 de las herramientas). Las proyecciones de atencion y MLP se convierten al formato block-floating-point bfloat4_b, mientras que el resto de tensores permanecen en bf16. La carpeta `bfp4/` incluye un fichero `quant4.json` que detalla el formato aplicado a cada proyeccion, ademas de scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los pesos en el stack ttnn de Tenstorrent.

La evaluacion de calidad de la cuantizacion se realizo sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat, puntuadas con la herramienta `tensix_bfp.kl`. Los resultados reportados son una KL media de 0,135 frente a BF16 y un top-1 del 79,74 %. No se detalla en la informacion disponible el proceso de entrenamiento original de Qwen3-0.6B (numero de tokens, composicion del dataset, RLHF/DPO), por lo que se remite al informe tecnico de Qwen3.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante la plantilla de chat de Qwen3.
- Razonamiento basico y respuesta a preguntas, heredado del modelo base Qwen3-0.6B.
- Generacion de codigo y matematicas a nivel propio de un modelo de 0,6 mil millones de parametros.
- Soporte de tool calling y function calling segun las capacidades del modelo base Qwen3.
- Capacidades multilingues segun el modelo base; la evaluacion de la cuantizacion cubre ingles y coreano.
- Ejecucion en NPU Tensix (Grayskull, Wormhole, Blackhole) mediante el stack tt-metal/ttnn.
- Empaquetado y verificacion de pesos para Tensix con las herramientas incluidas.

## Casos de uso

- Despliegue en NPU Tenstorrent: ejecutar Qwen3-0.6B en hardware Tensix con pesos ya cuantizados a BFP4, reduciendo el uso de memoria a aproximadamente la mitad (0,559 GB frente a 1,19 GB en BF16) y evitando aplicar el pipeline de cuantizacion manualmente.
- Prototipado en entornos con memoria limitada: usar el checkpoint `bfp4/` en configuraciones donde el modelo BF16 no cabe, manteniendo una fidelidad medida (KL 0,135, top-1 79,74 %) aceptable para tareas de generacion no criticas.
- Evaluacion de pipelines de cuantizacion: servir como referencia reproducible para validar el comportamiento de tensix-bfp-gptq v0.4.1 con los scripts `pack_tensix.py` y `verify_grid.py`, incluyendo la comprobacion round-trip con `--device`.
- Generacion de texto en ingles y coreano: la evaluacion del autor cubre ambos idiomas, por lo que es adecuado para tareas de generacion en esos idiomas en entornos Tensix.
- Chatbots ligeros y asistentes de bajo coste: al ser un modelo de 0,6 mil millones de parametros, encaja en escenarios de atencion al cliente o asistentes internos donde el coste por token y la latencia importan mas que la calidad maxima.
- Investigacion en cuantizacion de bajo bit: estudiar el impacto de BFP4 en proyecciones de atencion y MLP sobre un modelo Qwen3 pequeno, comparando la KL y el top-1 reportados con otros esquemas de cuantizacion.
- Integracion en pipelines de CI/CD para validacion de pesos: usar los scripts incluidos para verificar que los tensores empaquetados coinciden con los originales antes de desplegar en produccion.

## Benchmarks y rendimiento

| Carpeta | Formatos | Tamano (GB, empaquetado) | KL media a BF16 | Top-1 (%) |
|---|---|---|---|---|
| `bfp4/` | Atencion y MLP bfloat4_b; resto bf16 | 0,559 | 0,135 | 79,74 |
| BF16 (Qwen/Qwen3-0.6B) | - | 1,19 | 0 | 100 |

La evaluacion cubre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con la plantilla de chat, puntuadas con `tensix_bfp.kl`. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante cuantizada.

## Requisitos de hardware

- VRAM/DRAM estimada: el checkpoint `bfp4/` ocupa 0,559 GB empaquetado, por lo que cabe holgadamente en la memoria de cualquier NPU Tensix actual y en GPUs consumer de gama baja.
- Hardware objetivo: NPU Tensix de Tenstorrent (Grayskull, Wormhole, Blackhole) mediante tt-metal/ttnn.
- GPUs: al ser un modelo de 0,6 mil millones de parametros, cabe en cualquier GPU consumer con al menos 2 GB de VRAM en bf16; la variante BFP4 esta pensada para Tensix, no para CUDA.
- Despliegue: el ejemplo de la model card usa `transformers` con `dtype="bfloat16"` y `device_map="auto"`; para Tensix se usan `ttnn` y las herramientas `pack_tensix.py` y `verify_grid.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix | 0,6 B | no disponible | BFP4 (bfloat4_b) en atencion y MLP | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | 0,6 B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B en otros formatos cuantizados (GGUF, AWQ, etc.) | 0,6 B | no disponible | 4-8 bits segun variante | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a otras variantes cuantizadas de Qwen3-0.6B; no se dispone en la informacion proporcionada de datos de rendimiento de alternativas para contrastar con la KL y el top-1 reportados.

## Limitaciones y advertencias

- La cuantizacion a BFP4 introduce perdida de fidelidad: KL media de 0,135 y top-1 del 79,74 % frente a BF16, lo que implica que aproximadamente una de cada cinco predicciones top-1 difiere del modelo original.
- La evaluacion de calidad se limita a 16.240 posiciones de texto en ingles y coreano; no hay datos para otros idiomas ni para tareas de codigo o matematicas.
- El modelo base Qwen3-0.6B es pequeno y, por tanto, propenso a errores de razonamiento y a alucinaciones en tareas complejas; la cuantizacion puede amplificar estos errores.
- La variante esta disenada para el stack Tensix de Tenstorrent; su uso en GPU o CPU requiere el modelo base o convertir los pesos, y no se documenta soporte para otros runtimes.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-04; es un artefacto muy reciente y sin validacion externa conocida.
- Licencia Apache 2.0, que permite uso comercial, pero cada carpeta lleva su propio LICENSE y NOTICE, y las herramientas incluidas (`pack_tensix.py`, `verify_grid.py`) son de Xylolabs bajo la misma licencia.
- No se documentan sesgos especificos del modelo base en la informacion proporcionada; se remite a la model card de Qwen3-0.6B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Herramientas tensix-bfp-gptq v0.4.1: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.4.1/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico de Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Licencia: https://huggingface.co/Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix/blob/main/LICENSE
