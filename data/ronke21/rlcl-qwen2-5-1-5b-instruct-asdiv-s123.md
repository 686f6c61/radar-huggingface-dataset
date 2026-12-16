# ronke21/rlcl-Qwen2.5-1.5B-Instruct-asdiv-s123

## Resumen

`rlcl-Qwen2.5-1.5B-Instruct-asdiv-s123` es un ajuste fino (fine-tune) experimental del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario ronke21 en Hugging Face. El identificador sugiere que se trata de un modelo entrenado con RLCL (Reinforcement Learning with Continual Learning, o alguna variante equivalente) para estudiar el fenomeno del olvido catastrofico (*forgetting*) en modelos de lenguaje, segun indican las etiquetas `rlcl`, `forgetting` y `lora-merged`.

El modelo deriva de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.543.714.304 parametros (aproximadamente 1,54 mil millones) con una ventana de contexto nativa de 32.768 tokens en la familia Qwen2.5. Los pesos se han fusionado con los adaptadores LoRA (`lora-merged`), por lo que el repositorio contiene un modelo completo en formato safetensors de 3,1 GB, listo para cargar con `transformers` y compatible con text-generation-inference.

Es relevante como pieza de investigacion sobre olvido en ajuste fino continuo, no como modelo de produccion. El acceso esta restringido (gated) en Hugging Face y no se publican datos de licencia, idiomas ni resultados de evaluacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1,54 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | No disponible en el repositorio; compatible con cuantizacion estandar via transformers/GGUF/llama.cpp al ser arquitectura Qwen2 |
| Idiomas soportados | No disponibles (heredados de Qwen2.5: multilingue, no confirmado) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Libreria | transformers |
| Tamano del repositorio | 3,1 GB |
| Acceso | Restringido (gated) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-11-27 |
| Fecha de actualizacion | 2026-11-28 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atencion de causal auto-regresiva, normalizacion RMSNorm, activacion SwiGLU y embeddings de atencion con RoPE. El modelo base fue entrenado por Alibaba Qwen con un corpus multilingue de gran escala (los detalles exactos de tokens de entrenamiento de Qwen2.5-1.5B no aparecen en la informacion proporcionada).

El ajuste fino se realizo mediante LoRA y posteriormente se fusionaron los adaptadores en los pesos base (`lora-merged`). Las etiquetas `rlcl` y `forgetting` apuntan a un experimento de aprendizaje continuo con refuerzo, probablemente disenado para medir cuanto conocimiento previo del modelo base se pierde tras el ajuste. El sufijo `asdiv-s123` sugiere que el conjunto de datos de ajuste podria ser ASDiv (un benchmark de problemas matematicos de primaria) con una semilla o configuracion concreta (`s123`), aunque esto no se confirma en la informacion disponible. No se especifican hiperparametros, numero de tokens de entrenamiento, ni si hubo RLHF o DPO adicional.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento basico y resolucion de problemas matematicos elementales (potencialmente reforzado en ASDiv, segun el nombre del modelo).
- Generacion de codigo y comprension de instrucciones, en la medida en que el ajuste no haya degradado estas capacidades del modelo base.
- Soporte de tool calling / function calling: heredado de Qwen2.5-Instruct, aunque no verificado tras el fine-tune.
- Capacidades multilingues: heredadas de Qwen2.5 (no confirmadas en la model card).
- No se documentan capacidades de vision, audio, modo thinking ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre olvido catastrofico: el modelo sirve como punto de comparacion para medir la degradacion de capacidades del Qwen2.5-1.5B-Instruct original tras un ajuste continuo con RLCL sobre ASDiv. Se compararian evaluaciones en MMLU, GSM8K o HumanEval antes y despues del ajuste.
- Experimentos de aprendizaje continuo en entornos academicos: util para reproducir y extender estudios sobre tecnicas de mitigacion del olvido (replay, regularizacion, LoRA selectivo) en modelos de 1,5 B.
- Prototipado de ajuste fino con LoRA fusionado: sirve como ejemplo de pipeline completo (LoRA + merge) para desarrolladores que quieran verificar el flujo de trabajo en un modelo pequeno antes de escalar a modelos mayores.
- Evaluacion de modelos pequenos en tareas matematicas: si el ajuste con ASDiv es efectivo, el modelo podria usarse en experimentos controlados de resolucion de problemas aritmeticos de primaria en un entorno de investigacion.
- Generacion de texto en entornos con recursos limitados: con 1,54 B de parametros, el modelo cabe en GPUs de consumo (por ejemplo, RTX 3060 de 12 GB en fp16 o cuantizado en 4 bits), lo que permite desplegarlo en estaciones de trabajo para pruebas de laboratorio.
- Base para estudios de destilacion o comparacion de arquitecturas: al ser un fine-tune documentado de Qwen2.5-1.5B, puede usarse como referencia en estudios comparativos de modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB para los pesos mas overhead de activaciones y KV cache; en la practica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantizacion 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 1 GB de pesos, con un total de 2 a 3 GB incluyendo overhead.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 2070); para cuantizacion 4 bits, GPUs con 4 GB o incluso CPU con llama.cpp.
- Cabe en GPU de consumo: si, en RTX 3060/4060/4090 y similares; tambien en Apple Silicon con Metal.
- Opciones de despliegue: transformers (libreria nativa del repositorio), text-generation-inference (tag `text-generation-inference`), vLLM (compatible con arquitectura Qwen2), llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rlcl-Qwen2.5-1.5B-Instruct-asdiv-s123 | 1,54 B | 32.768 (heredado, no confirmado) | No disponible | Gated en HF |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | Apache 2.0 (segun Qwen2.5) | Publico en HF |
| Qwen/Qwen2.5-1.5B | 1,54 B | 32.768 | Apache 2.0 (segun Qwen2.5) | Publico en HF |
| Llama-3.2-1B-Instruct | 1,24 B | 128.000 | Llama 3.2 Community License | Gated en HF |

La comparativa se limita a modelos de tamano similar de la familia Qwen2.5 y Llama 3.2. No hay datos de rendimiento del modelo ajustado que permitan comparar calidad; la unica diferencia verificable es el acceso restringido y la ausencia de licencia declarada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; el acceso esta restringido (gated), lo que anade una barrera adicional para su uso en produccion.
- Modelo experimental de investigacion: las etiquetas `rlcl` y `forgetting` indican que su proposito es estudiar el olvido, por lo que es probable que haya degradado capacidades del modelo base (razonamiento, codigo, multilingue) tras el ajuste.
- Riesgo de alucinacion: heredado de un modelo de 1,5 B, con mayor propension a errores factuales que modelos de mayor tamano.
- Ventana de contexto: aunque Qwen2.5 soporta 32.768 tokens, no se confirma que el ajuste haya preservado el comportamiento en contextos largos.
- Idiomas: no declarados; el ajuste sobre ASDiv (en ingles) podria haber sesgado el modelo hacia el ingles.
- Sin datos de evaluacion: no hay benchmarks publicados que permitan verificar la calidad del fine-tune ni compararlo con el modelo base.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion externa.
- Fecha de creacion en 2026: el modelo es muy reciente en el momento de redactar esta ficha, lo que refuerza la ausencia de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-1.5B-Instruct-asdiv-s123
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio Qwen2.5 (GitHub): https://github.com/QwenLM/Qwen2.5
- Paper Qwen2.5 (arXiv): https://arxiv.org/abs/2412.15115
- Benchmark ASDiv (referencia): https://github.com/chaochun/nlu-asdiv-dataset
