# Xylolabs/Qwen3.5-9B-MLX-8bit

## Resumen

Qwen3.5-9B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs y optimizada para ejecutarse con la libreria MLX sobre hardware Apple Silicon. El modelo base es un transformer multimodal de Qwen (Alibaba) con aproximadamente 8.950 millones de parametros totales en su version de pesos de texto, del que esta version conserva unicamente la torre de texto y descarta la torre de vision y la capa MTP (multi-token prediction) del original.

El paquete resuelve un problema muy concreto: permitir ejecutar un modelo de ~9B en Macs con memoria unificada, manteniendo una fidelidad numerica alta respecto a los pesos BF16 de referencia. Segun la model card, la cuantizacion 8-bit alcanza una divergencia KL de 0.000573 en WikiText-2 y un 99.05% de coincidencia top-1, muy por encima de las conversiones 8-bit de mlx-community y lmstudio-community, que se quedan en torno al 97.6-98.0% de top-1.

La relevancia actual es doble: por un lado, MLX se ha consolidado como el runtime de referencia para inferencia local en Apple Silicon; por otro, la tecnica de cuantizacion aplicada por Xylolabs (OBS con Hessiano completo en dos pasadas y reajuste de escalas y sesgos) demuestra que es posible reducir el error de cuantizacion en un orden de magnitud frente a metodos RTN tradicionales. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; se omite torre de vision y capa MTP en esta conversion) |
| Parametros totales | 8.953.801.728 (~8.95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (esta publicacion); 4-bit disponible en el mismo repo como variante |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer denso de aproximadamente 9B parametros. La model card de esta conversion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo original de Qwen, que no se incluye en la informacion proporcionada. Lo que si se documenta es que el modelo base es multimodal (incluye torre de vision) y dispone de una capa MTP (multi-token prediction), ambas eliminadas en esta conversion para reducir el tamano y centrarse en generacion de texto.

La innovacion tecnica destacable de esta publicacion no esta en la arquitectura, sino en el proceso de cuantizacion. Segun la seccion de actualizaciones, los pesos 4-bit se regeneraron con OBS (optimal brain surgeon) de Hessiano completo en dos pasadas y reajuste posterior de escalas y sesgos, lo que redujo la KL de 0.063576 a 0.024386 en WikiText-2 y de 0.067069 a 0.017237 en chat respecto a la build RTN anterior. La version 8-bit, que es la que nos ocupa, mantiene una KL de 0.000573 (WikiText-2), 0.000806 (chat) y 0.000343 (held-out), con top-1 del 99.05%, 99.16% y 98.65% respectivamente. La evaluacion se realizo sobre 40/20/20 fragmentos de 512 tokens de WikiText-2, chat y texto held-out.

## Capacidades

- Generacion de texto conversacional y de proposito general, con modo de razonamiento activado por defecto ("the model thinks by default").
- Modo de respuesta directa sin razonamiento, activable mediante `--chat-template-config '{"enable_thinking": false}'`.
- Generacion de codigo y matematicas: capacidad heredada del modelo base Qwen3.5, aunque no se documentan benchmarks especificos en esta conversion.
- Soporte multilingue: no disponible en la informacion proporcionada (los idiomas no se listan).
- Tool calling / function calling: no documentado explicitamente en esta model card; debe verificarse contra la documentacion del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta ficha.
- Vision: no soportada en esta conversion (la torre de vision se omite deliberadamente).
- Contexto largo: hasta 256K tokens segun la tabla de recomendaciones de hardware.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno con contexto de hasta 256K tokens, lo que permite mantener conversaciones largas o adjuntar documentos extensos sin truncar, todo ello en memoria unificada de un Mac Studio o MacBook de gama alta.
- Generacion de codigo en el editor: al ejecutarse via `mlx_lm.chat`, se integra en flujos de trabajo locales (por ejemplo, extensiones de VS Code o scripts propios) sin depender de la nube, lo que resulta util para entornos con requisitos de privacidad.
- Procesamiento de documentos largos: con 256K de contexto y buena fidelidad de cuantizacion (top-1 del 99% en WikiText-2), es adecuado para resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de conocimiento extensas.
- Razonamiento asistido con modo thinking: el modo de razonamiento por defecto permite abordar problemas de matematicas o logica paso a paso; para tareas simples se puede desactivar y reducir latencia.
- Prototipado e investigacion en Apple Silicon: investigadores que necesiten comparar tecnicas de cuantizacion pueden usar este repo como referencia, ya que incluye CSV de precision (`accuracy-by-size.csv`) y graficas de KL y top-1.
- Despliegue en estaciones de trabajo Mac Studio: la tabla de hardware de la model card confirma compatibilidad con Mac Studio M5 Max y M5 Ultra desde 36 GB de memoria unificada, lo que permite montar un servicio de inferencia local para equipos pequenos.
- Evaluacion de fidelidad de cuantizacion: util como baseline para medir el impacto de distintas tecnicas (RTN, GPTQ, OBS) sobre un modelo de ~9B, gracias a las metricas publicadas.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Lo que si publica son metricas de fidelidad de cuantizacion frente a los pesos BF16 de referencia:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (esta publicacion) | 9.51 GB | 0.000573 | 99.05% | 0.000806 | 99.16% | 0.000343 | 98.65% |
| MLX 4-bit (misma autoria) | 5.70 GB | 0.024386 | 92.22% | 0.017237 | 92.84% | 0.027930 | 92.30% |
| lmstudio-community 8-bit | 9.51 GB | 0.002001 | 97.68% | 0.002086 | 97.98% | 0.000866 | 97.67% |
| mlx-community 8-bit | 9.51 GB | 0.001977 | 97.62% | 0.001920 | 98.20% | 0.000858 | 97.65% |
| lmstudio-community 4-bit | 5.04 GB | 0.080403 | 87.38% | 0.082229 | 87.35% | 0.078266 | 83.69% |
| mlx-community 4-bit | 5.04 GB | 0.079806 | 87.49% | 0.082142 | 87.53% | 0.078624 | 83.71% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9.51 GB para los pesos 8-bit, mas overhead de contexto KV. Con 36 GB de memoria unificada se puede ejecutar con contexto de 256K segun la model card.
- Hardware recomendado segun el autor: Mac Studio M5 Max (32 o 40 nucleos de GPU, 36-128 GB) y Mac Studio M5 Ultra (96-512 GB). La model card no menciona MacBooks, aunque por memoria deberian ser viables modelos con 16 GB o mas.
- Cabe en GPU de consumo: si, en el ecosistema Apple Silicon. No se documenta soporte para GPU NVIDIA o AMD en esta publicacion (es especifica de MLX).
- Opciones de despliegue: `mlx-lm==0.32.2` (comandos `mlx_lm.generate` y `mlx_lm.chat`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con el formato MLX de este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Fidelidad de cuantizacion (top-1 WikiText-2) |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-8bit | ~8.95B | 256K | MLX safetensors 8-bit | Apache 2.0 | 99.05% |
| mlx-community/Qwen3.5-9B 8-bit | ~8.95B | no disponible | MLX 8-bit | Apache 2.0 (heredada) | 97.62% |
| lmstudio-community/Qwen3.5-9B 8-bit | ~8.95B | no disponible | MLX 8-bit | Apache 2.0 (heredada) | 97.68% |
| Xylolabs/Qwen3.5-9B-MLX-4bit | ~8.95B | 256K | MLX 4-bit (5.70 GB) | Apache 2.0 | 92.22% |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos de otros fabricantes con los que contrastar.

## Limitaciones y advertencias

- Solo texto: la torre de vision del modelo base se ha eliminado, por lo que no admite entradas de imagen.
- Solo Apple Silicon: el formato MLX no es portable a CUDA, ROCm ni CPU generica; requiere hardware Apple y `mlx-lm`.
- Idiomas no documentados: la model card no especifica que lenguas soporta; debe consultarse la documentacion del modelo base Qwen3.5-9B antes de usarlo en produccion multilingue.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de factualidad en esta conversion.
- Sesgos: no documentados en la informacion proporcionada; se heredan del modelo base.
- Tool calling y agentes: no confirmados en esta model card; verificar contra la documentacion oficial de Qwen3.5-9B.
- Rendimiento en tareas: no hay benchmarks de MMLU, HumanEval o GSM8K para esta conversion; las metricas publicadas miden solo fidelidad de cuantizacion, no calidad absoluta.
- Version de libreria fijada: la model card indica `mlx-lm==0.32.2`; versiones distintas pueden no cargar los pesos correctamente.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` que acompana al repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio MLX: https://github.com/ml-explore/mlx
- CSV de precision: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit/blob/main/accuracy-by-size.csv
- Grafica KL: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Grafica top-1: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit/resolve/main/accuracy-top1-dark.png
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
