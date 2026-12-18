# RajAbhi2012/Prime-Ultra-GGUF

## Resumen

Prime-Ultra-GGUF es un repositorio de pesos en formato GGUF publicado por el usuario RajAbhi2012, derivado de un modelo de la familia Qwen2 de aproximadamente 7.615 millones de parametros (7,6 B). El nombre del archivo principal (`DeepSeek-R1-Distill-Qwen-7B.Q4_K_M.gguf`) indica que se trata de una destilacion de DeepSeek-R1 sobre una base Qwen-7B, cuantizada en Q4_K_M y empaquetada para su uso con llama.cpp.

El modelo se presenta como un ajuste fino ("finetuned") convertido a GGUF mediante Unsloth, con el objetivo de ofrecer inferencia local en un unico archivo de unos 4,7 GB. La model card incluye ejemplos de ejecucion con `llama-cli` y `llama-mtmd-cli` pasando `--jinja`, lo que apunta a soporte de plantillas de chat y tool calling a traves del motor llama.cpp.

Su relevancia es limitada: el repositorio no aporta informacion sobre el proceso de ajuste, la licencia, los idiomas ni resultados de evaluacion, y no registra descargas ni interacciones. Debe tratarse como un artefacto experimental sin garantias de calidad ni de trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tags y nombre del archivo) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 4,7 GB |
| Modelo base declarado | DeepSeek-R1-Distill-Qwen-7B (por nombre de archivo) |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen2, con aproximadamente 7,6 B de parametros en precision completa antes de la cuantizacion. El nombre del archivo de pesos sugiere que el modelo de partida es DeepSeek-R1-Distill-Qwen-7B, una destilacion de razonamiento de DeepSeek-R1 sobre Qwen-7B, pero el autor no documenta si el ajuste fino modifica ese comportamiento o solo reformatea los pesos.

El proceso declarado se limita a un ajuste fino y a la conversion a GGUF realizados con Unsloth, con un "BOS token behavior adjusted for GGUF compatibility". No se especifican tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni hiperparametros. La unica innovacion tecnica mencionada es la compatibilidad con la plantilla Jinja de llama.cpp, que habilita el formato de chat y el uso de tool calling en el motor.

## Capacidades

- Generacion de texto conversacional en formato chat, compatible con plantillas Jinja (`--jinja`).
- Razonamiento de tipo "thinking" por herencia del modelo base DeepSeek-R1-Distill (etiquetas think), aunque no esta verificado tras el ajuste fino.
- Tool calling / function calling a traves del motor llama.cpp con plantilla Jinja.
- Uso en flujos de agentes multi-paso, sujeto a la longitud de contexto no documentada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades multimodales: la model card menciona `llama-mtmd-cli`, pero no se publican pesos de vision ni proyector multimodal, por lo que no puede confirmarse.

## Casos de uso

- Inferencia local en portatil o estacion de trabajo: el archivo Q4_K_M de 4,7 GB cabe en una GPU consumer con 8 GB de VRAM o en CPU con RAM suficiente, lo que permite ejecutar un modelo de 7,6 B sin conexion.
- Prototipado de asistentes conversacionales: con `llama-cli -hf RajAbhi2012/Prime-Ultra-GGUF --jinja` se obtiene un chat funcional en minutos, util para validar prompts antes de pasar a un modelo mayor.
- Pruebas de tool calling en local: la combinacion de plantilla Jinja y llama.cpp permite experimentar con function calling sin depender de APIs de terceros.
- Evaluacion comparativa de destilaciones de razonamiento: sirve como punto de partida para medir, con benchmarks propios, cuanto se degrada un R1-Distill tras cuantizacion Q4_K_M y ajuste fino.
- Integracion en pipelines de generacion de codigo o texto offline: al ser un unico GGUF, se puede incrustar en herramientas de linea de comandos o scripts de automatizacion sin infraestructura de servidor.
- Educacion y experimentacion: util para estudiar el formato GGUF, la cuantizacion K-quants y el comportamiento de tokens BOS en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con cuantizacion Q4_K_M (4,7 GB de pesos mas KV cache y overhead del runtime).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, A100, H100). En GPUs de datacenter el modelo queda muy infrautilizado.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM; tambien puede ejecutarse en CPU con 8-10 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prime-Ultra-GGUF (este) | ~7,6 B | No disponible | No disponible | GGUF Q4_K_M | Ajuste fino no documentado sobre base tipo R1-Distill-Qwen-7B |
| DeepSeek-R1-Distill-Qwen-7B | ~7,6 B | 128 K (segun documentacion publica del original) | MIT (segun documentacion publica del original) | safetensors, GGUF | Modelo de referencia del que parece derivar; con benchmarks publicados |
| Qwen2.5-7B-Instruct | ~7,6 B | 128 K (segun documentacion publica del original) | Apache 2.0 (segun documentacion publica del original) | safetensors, GGUF | Alternativa generalista con soporte de tool calling documentado |

Nota: los datos de las filas comparativas provienen del conocimiento general de esos modelos publicos y no de la informacion proporcionada en esta ficha; verifiquelos en sus respectivas model cards.

## Limitaciones y advertencias

- Trazabilidad nula: el autor no documenta el dataset de ajuste fino, el procedimiento ni los hiperparametros, por lo que no puede evaluarse que comportamiento se ha modificado respecto al modelo base.
- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; el modelo base declarado (DeepSeek-R1-Distill-Qwen-7B) tiene licencia MIT segun su documentacion publica, pero el ajuste fino podria introducir restricciones no declaradas.
- Longitud de contexto no documentada: no se puede asumir la ventana del modelo original sin verificacion empirica.
- Riesgo de alucinacion: inherente a los modelos de 7 B con cuantizacion Q4_K_M; la cuantizacion agresiva puede degradar el razonamiento y el formato de las etiquetas think.
- El ajuste del token BOS para compatibilidad GGUF puede alterar el comportamiento en prompts largos o en tool calling; conviene validar con `--jinja` en el runtime concreto.
- Repositorio sin descargas ni interacciones: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- Idiomas no declarados: no se garantiza un rendimiento correcto en castellano ni en otros idiomas distintos del ingles.

## Enlaces

- Hugging Face: https://huggingface.co/RajAbhi2012/Prime-Ultra-GGUF
- Unsloth (herramienta citada en la model card): https://github.com/unslothai/unsloth
- Modelo base probable, DeepSeek-R1-Distill-Qwen-7B (no enlazado en la model card): https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
