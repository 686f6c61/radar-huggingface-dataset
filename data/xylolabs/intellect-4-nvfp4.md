# Xylolabs/INTELLECT-4-NVFP4

## Resumen

INTELLECT-4-NVFP4 es la version cuantizada en NVFP4 de INTELLECT-4, un modelo de lenguaje de tipo Mixture-of-Experts desarrollado por Prime Intellect y empaquetado en formato NVFP4 (ModelOpt) por Xylolabs. El modelo base cuenta con 284.000 millones de parametros totales y 13.000 millones activos, y se post-entrena a partir de DeepSeek-V4-Flash-Base para tareas agenticas de largo horizonte. La cuantizacion reduce el peso de 296,30 GB (MXFP8) a 166,44 GB repartidos en 44 shards, manteniendo sin cambios la atencion, los expertos compartidos, los routers, los embeddings y la cabeza de salida.

La relevancia de esta variante reside en que permite servir un modelo MoE de 284B en dos GPUs Hopper o Blackwell de 141 GB (H200 o B200) con vLLM y el backend `modelopt_fp4`, algo impracticable con los pesos en BF16 o MXFP8 en ese mismo hardware. Las 43 capas de expertos MoE enrutados (256 expertos por capa) usan NVFP4 con bloque de 16 y escalas unificadas para `w1`/`w3`. El modelo esta disenado para trabajo agentico nativo: escribe Python en un kernel persistente, invoca herramientas desde codigo, compacta su propio contexto y delega subtareas a sub-agentes.

La ficha se centra en la variante NVFP4; los detalles de arquitectura y entrenamiento del modelo base provienen de la model card de Prime Intellect incluida en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre DeepSeek-V4-Flash-Base; tag `deepseek_v4` |
| Parametros totales | 284B |
| Parametros activos | 13B |
| Longitud de contexto | No especificada en la model card; se menciona cache de 3,2 GB para 32K de contexto y un ejemplo de despliegue con `--max-model-len 4096` |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), bloques de 16, escalas unificadas `w1`/`w3`; empaquetado con ModelOpt; tambien disponibles GGUF y MLX 4-bit en otros repos |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (166,44 GB en 44 shards) |

## Arquitectura y entrenamiento

INTELLECT-4 es un transformer Mixture-of-Experts con 284B de parametros totales y 13B activos, post-entrenado desde DeepSeek-V4-Flash-Base por Prime Intellect para trabajo agentico de largo horizonte. Se entrena de forma nativa como recursive language model (RLM): el modelo actua escribiendo Python en un kernel persistente, llama a herramientas desde ese codigo, compacta su propio contexto para superar la ventana disponible y delega subtareas a sub-agentes. El post-entrenamiento se realizo con las herramientas `prime-rl` y `verifiers` de Prime Intellect.

La variante NVFP4 de Xylolabs aplica cuantizacion de 4 bits con bloques de 16 unicamente a las 43 capas de expertos MoE enrutados (256 expertos por capa), con escalas unificadas para `w1`/`w3`. La atencion, los expertos compartidos, los routers, los embeddings y la cabeza de salida permanecen sin cuantizar. El repo incluye un `chat_template.jinja` propio de INTELLECT-4, distinto del de DeepSeek-V4. La evaluacion de fidelidad frente al modelo MXFP8 original se midio en WikiText-2, chat y texto reservado con 8.176 tokens predichos por split: la variante W4A16 obtiene una KL media de 0,031985 y un Top-1 medio de 93,97%; la variante W4A4 obtiene KL media de 0,077247 y Top-1 medio de 90,86%.

## Capacidades

- Generacion de texto y razonamiento en modo agente, con separacion explicita entre razonamiento y respuesta (visible enviando `"skip_special_tokens": false`).
- Trabajo agentico de largo horizonte: el modelo escribe Python en un kernel persistente y ejecuta acciones desde codigo.
- Tool calling y function calling nativos, con parsers dedicados (`--reasoning-parser intellect4`, `--tool-call-parser intellect4`) en builds nightly de vLLM.
- Compactacion de contexto propia para continuar tareas mas alla de la ventana de contexto.
- Delegacion a sub-agentes para descomponer subtareas.
- Integracion con Prime Agent y el renderer oficial de Prime Intellect.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas de desarrollo con agentes de codigo: el modelo ejecuta Python en un kernel persistente, invoca herramientas desde codigo y delega subtareas, lo que encaja en flujos de refactorizacion, generacion de tests y correccion iterativa de errores dentro de un bucle controlado por el propio modelo.
- Orquestacion de agentes multi-paso en pipelines largos: al compactar su propio contexto y usar sub-agentes, puede mantener instrucciones activas en tareas que excederian la ventana de contexto nominal dentro de un orquestador como Prime Agent.
- Backend de asistentes con tool calling en produccion: con los parsers `intellect4` y `--enable-auto-tool-choice` en vLLM, se puede servir como endpoint compatible con OpenAI para asistentes que consultan APIs internas y bases de datos.
- Servicio self-hosted de generacion de texto a gran escala: un MoE de 13B activos sobre 284B totales ofrece una relacion calidad/coste razonable cuando se despiliega en 2x H200 o 2x B200, especialmente para cargas batch de alto throughput.
- Evaluacion de fidelidad de cuantizacion en investigacion: el repositorio publica KL por split y el CSV de precision por tamano, lo que permite usar esta variante como referencia para comparar cuantizaciones W4A16 y W4A4 sobre el mismo modelo base.
- Generacion de codigo y analisis tecnico asistido: para tareas de programacion donde el modelo actua como un agente que lee, modifica y ejecuta codigo en un entorno aislado, con el cambio de contexto gestionado por el propio modelo.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de cuantizacion frente al modelo MXFP8 `PrimeIntellect/INTELLECT-4` (commit `443d0b7be99c`). No hay tabla de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held-out KL | Mean KL | Mean Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 166,44 GB | 0,060188 | 0,014937 | 0,020830 | 0,031985 | 93,97% |
| Xylolabs NVFP4 (W4A4) | 166,44 GB | 0,165349 | 0,028501 | 0,037891 | 0,077247 | 90,86% |

Las metricas se midieron en GPU NVIDIA CUDA sobre WikiText-2, chat y texto reservado, con 8.176 tokens predichos por split.

## Requisitos de hardware

- VRAM: la model card exige al menos 176 GB totales repartidos en 2 GPUs Hopper o Blackwell de 141 GB. Los pesos ocupan 166,4 GB y la cache KV para 32K de contexto ocupa 3,2 GB adicionales.
- GPUs recomendadas: 2x NVIDIA H200 (141 GB) o 2x B200, con `--tensor-parallel-size 2`.
- No cabe en GPUs de consumo: el tamano de pesos (166,44 GB) excede la VRAM de cualquier RTX 4090 o similar.
- Despliegue con vLLM: requiere `--quantization modelopt_fp4 --trust-remote-code --tokenizer-mode hf --kernel-config '{"enable_jit_warmup": false}'`. El warm-up JIT del kernel bloqueaba la carga segun la model card. Para tool calling hace falta un build nightly de vLLM (`--tokenizer-mode intellect4 --reasoning-parser intellect4 --tool-call-parser intellect4 --enable-auto-tool-choice`); ninguna version estable hasta la 0.36.0 incluye ese modo.
- Alternativas de despliegue: existen variantes GGUF y MLX 4-bit publicadas por el mismo autor en Hugging Face; la model card no indica soporte directo en llama.cpp, Ollama ni TGI para los pesos NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros (total/activos) | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---:|---|---|---|---|
| INTELLECT-4-NVFP4 (Xylolabs) | MoE DeepSeek-V4 | 284B / 13B | No especificada (3,2 GB de KV para 32K) | MIT | NVFP4 safetensors, 166,44 GB | Hugging Face; vLLM con `modelopt_fp4` |
| INTELLECT-4 MXFP8 (Prime Intellect) | MoE DeepSeek-V4 | 284B / 13B | No especificada | MIT | MXFP8, 296,30 GB | Hugging Face; vLLM |
| INTELLECT-4 BF16 (Prime Intellect) | MoE DeepSeek-V4 | 284B / 13B | No especificada | MIT | BF16 | Hugging Face |
| DeepSeek-V4-Flash-Base (DeepSeek) | MoE DeepSeek-V4 | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Los pesos NVFP4 solo estan soportados oficialmente en vLLM con `--quantization modelopt_fp4`; fuera de ese camino no hay garantia de carga correcta.
- Sin `--tokenizer-mode hf` y sin `chat_template.jinja`, vLLM aplica la plantilla de DeepSeek-V4, que es incorrecta para INTELLECT-4. En 117 de 120 conversaciones de prueba la plantilla coincidio con el renderer de Prime Intellect.
- El modo de tool calling necesita un build nightly de vLLM: ninguna version estable hasta 0.36.0 lo incluye.
- La carga puede colgarse si se activa el warm-up JIT por defecto (`enable_jit_warmup: false` recomendado).
- La cuantizacion introduce divergencia frente al modelo MXFP8: KL media de 0,031985 en W4A16 y de 0,077247 en W4A4, con Top-1 medio de 93,97% y 90,86% respectivamente. La variante W4A4 presenta una perdida notablemente mayor.
- El modelo base puede alucinar en tareas genericas: no hay datos de evaluacion de alucinacion en la informacion disponible.
- Idiomas soportados no especificados: no conviene asumir buen rendimiento multilingue fuera del ingles sin evaluarlo.
- La licencia es MIT, lo que permite uso comercial, pero el repo incluye `NOTICE` que debe conservarse.
- La infraestructura es costosa: dos GPUs de 141 GB como minimo y 176 GB de VRAM agregados, lo que descarta despliegues economicos en un nodo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/INTELLECT-4-NVFP4
- Modelo base INTELLECT-4: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Modelo base DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Variante GGUF: https://huggingface.co/Xylolabs/INTELLECT-4-GGUF
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/INTELLECT-4-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/intellect-4-nvfp4/
- Informe tecnico de INTELLECT-4: https://www.primeintellect.ai/papers/intellect-4.pdf
- Blog de INTELLECT-4: https://www.primeintellect.ai/blog/intellect-4
- Renderer de Prime Intellect: https://github.com/PrimeIntellect-ai/renderers
- prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
- verifiers: https://github.com/PrimeIntellect-ai/verifiers
- Prime Agent: https://github.com/PrimeIntellect-ai/prime-agent
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
