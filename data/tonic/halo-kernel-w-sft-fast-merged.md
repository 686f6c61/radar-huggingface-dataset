# Tonic/halo-kernel-w-sft-fast-merged

## Resumen

halo-kernel-w-sft-fast-merged es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario Tonic para la competicion White Circle Halo Competition (pista `ft-hf`). Se trata de un modelo derivado del Qwen3-4B-Instruct-2507 al que se le ha fusionado un adaptador LoRA entrenado sobre trayectorias verificadas de escritura de kernels (el dataset `Tonic/halo-kernel-traj-v2`). El resultado es un artefacto completo con pesos fusionados, listo para cargarse directamente con transformers.

El modelo hereda la arquitectura transformer densa de Qwen3-4B, con 4.022.468.096 parametros totales y una ventana de contexto que no se detalla en la informacion disponible, pero que en el modelo base Qwen3-4B-Instruct-2507 corresponde a 262.144 tokens. Su proposito es la generacion de codigo de bajo nivel orientado a kernels, aunque conserva las capacidades conversacionales y de generacion de texto del modelo base.

La relevancia de este modelo es acotada: se trata de un artefacto de competicion con cero descargas y cero likes en el momento de la consulta, sin model card detallada ni resultados de evaluacion publicados. Su interes principal radica en ser un ejemplo de pipeline de ajuste fino con LoRA fusionado sobre Qwen3 para una tarea vertical (escritura de kernels), y en que mantiene la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 soporta 262.144 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior mediante GPTQ, AWQ, GGUF, etc.) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,1 GB |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Adaptador fusionado | Tonic/halo-kernel-w-sft-fast (checkpoint-596) |
| Dataset de entrenamiento | Tonic/halo-kernel-traj-v2 |

## Arquitectura y entrenamiento

El modelo es el resultado de fusionar el adaptador LoRA `Tonic/halo-kernel-w-sft-fast` (concretamente el checkpoint-596) sobre los pesos completos de Qwen/Qwen3-4B-Instruct-2507. La fusion se realizo mediante el script `competition/daytona_materialize.py merge` ejecutado en Daytona, segun indica la model card. No se especifica el rango del LoRA, el alpha, la tasa de aprendizaje ni el numero de pasos de entrenamiento mas alla del identificador del checkpoint.

El adaptador se entreno con Halo sobre trayectorias verificadas de escritura de kernels recogidas en el dataset `Tonic/halo-kernel-traj-v2`. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer denso con atencion completa y las innovaciones propias de la familia Qwen3 (entre ellas, soporte de modo thinking en el modelo base, aunque la model card no confirma que se conserve en este ajuste). No se documentan innovaciones tecnicas adicionales introducidas por el ajuste.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Escritura de kernels: el ajuste se realizo especificamente sobre trayectorias verificadas de generacion de codigo de bajo nivel, por lo que se espera un rendimiento reforzado en esta tarea concreta.
- Generacion de codigo general, razonamiento y matematicas: capacidades propias del modelo base, no verificadas de forma independiente en este ajuste.
- Soporte de tool calling y function calling: heredado del modelo base, no confirmado explicitamente en la model card del ajuste.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: el modelo base Qwen3-4B-Instruct-2507 lo soporta; no se confirma si el ajuste lo conserva.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Generacion de kernels CUDA o de bajo nivel en pipelines de compilacion: el modelo se entreno sobre trayectorias verificadas de escritura de kernels, por lo que es adecuado para asistir en la redaccion de codigo de bajo nivel que posteriormente se valida con tests automaticos.
- Evaluacion de competiciones de ajuste fino: sirve como artefacto de referencia para reproducir el pipeline de fusion de LoRA descrito en la model card (script `daytona_materialize.py merge`).
- Asistente de codigo en entornos de desarrollo: al conservar las capacidades conversacionales del modelo base, puede integrarse en editores o IDE mediante la API compatible con text-generation-inference.
- Prototipado de agentes de generacion de codigo: el modelo base soporta tool calling, lo que permite construir agentes que generen, compilen y prueben kernels en bucle.
- Investigacion sobre ajuste fino vertical: util como caso de estudio de como un LoRA pequeno sobre un modelo de 4B puede especializarse en una tarea concreta sin perder las capacidades generales del base.
- Despliegue en hardware de consumo: con 4.000 millones de parametros, el modelo cabe en GPUs consumer de 8-16 GB en cuantizaciones de 4-8 bits, lo que facilita experimentacion local.
- Generacion de tests y validaciones para codigo de bajo nivel: el modelo puede redactar casos de prueba que acompanen a los kernels generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona un comando de evaluacion (`python -m competition.eval_kernel --base_url <server>/v1 --model <name> --holdout 4 --seed 64122`) sin aportar los resultados numericos obtenidos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB solo para los pesos, mas overhead de activaciones y cache KV (del orden de 10-12 GB en total para contextos moderados).
- VRAM estimada en cuantizacion de 8 bits: unos 4-5 GB para los pesos.
- VRAM estimada en cuantizacion de 4 bits: unos 2,5-3 GB para los pesos.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en produccion con contextos largos; RTX 4090 (24 GB) para inferencia comoda en BF16; RTX 3090, RTX 4080 o RTX 4070 Ti para cuantizaciones de 8 bits; RTX 3060 12 GB o similar para cuantizaciones de 4 bits.
- Cabe en GPU consumer: si, en la mayoria de GPUs con 8 GB o mas en cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp u Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| halo-kernel-w-sft-fast-merged | 4.022 M | no disponible (base: 262.144) | apache-2.0 | Hugging Face, 0 descargas | Ajuste vertical en kernels |
| Qwen/Qwen3-4B-Instruct-2507 | 4.022 M | 262.144 | apache-2.0 | Hugging Face, ampliamente usado | Modelo base, capacidades generales |
| Qwen/Qwen3-4B | 4.022 M | 32.768 (version original) | apache-2.0 | Hugging Face | Version previa de la familia Qwen3 |

La comparativa con otros ajustes verticales de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de competicion: el modelo se creo para la White Circle Halo Competition con fecha de corte del 10 de diciembre de 2026; no hay evidencia de validacion independiente ni de uso en produccion.
- Sin resultados de evaluacion publicados: no se puede confirmar la mejora real frente al modelo base en tareas de escritura de kernels.
- Riesgo de alucinacion: como todo modelo generativo de 4B, puede producir codigo sintacticamente plausible pero incorrecto; en kernels, esto puede traducirse en errores de compilacion o resultados numericos erroneos.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen3-4B-Instruct-2507.
- Idiomas soportados: no disponibles; se desconoce si el ajuste ha degradado el multilingusimo del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la competicion y del modelo base.
- Contexto: no se confirma que el ajuste conserve la ventana de 262.144 tokens del modelo base; la model card no lo especifica.
- Trazabilidad limitada: el dataset de entrenamiento (`halo-kernel-traj-v2`) y el adaptador original no se detallan en cuanto a composicion ni calidad.
- Cero descargas y cero likes: no hay senales de adopcion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-fast-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Adaptador LoRA original: https://huggingface.co/Tonic/halo-kernel-w-sft-fast
- Dataset de trayectorias: https://huggingface.co/datasets/Tonic/halo-kernel-traj-v2
- Perfil del autor: https://huggingface.co/Tonic
- Equipo de la competicion (lead): https://huggingface.co/Josephrp
