# Tonic/halo-kernel-w-sft-gemma4e2b-merged

## Resumen

`Tonic/halo-kernel-w-sft-gemma4e2b-merged` es un modelo de generacion de texto derivado de `Qwen/Qwen3-4B-Instruct-2507`, publicado por el usuario Tonic en Hugging Face. Consiste en el modelo base completo con un adaptador LoRA (`Tonic/halo-kernel-w-sft-gemma4e2b`) fusionado en los pesos originales mediante un script de merge ejecutado en Daytona (`competition/daytona_materialize.py merge`). El adaptador se entreno con "Halo" sobre trayectorias verificadas de escritura de kernels (`Tonic/halo-kernel-traj-v2`).

El modelo se produjo para la White Circle Halo Competition (track `ft-hf`, con corte el 10 de diciembre de 2026 y lider de equipo @Josephrp), una competicion centrada en la generacion de kernels. Su relevancia es acotada: es un artefacto de competicion con 133 descargas y 0 likes, pensado para evaluarse con el script `competition.eval_kernel` sobre un holdout de 4 ejemplos y semilla 64122.

Al estar construido sobre Qwen3-4B-Instruct-2507, hereda la arquitectura transformer densa de 4.022.468.096 parametros del modelo base, con licencia Apache 2.0 y pesos en safetensors (tamano del repo: 8,1 GB). No hay informacion publicada sobre el numero de tokens de entrenamiento del adaptador ni sobre idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning por LoRA sobre `Qwen/Qwen3-4B-Instruct-2507`. El adaptador `Tonic/halo-kernel-w-sft-gemma4e2b` se entreno con Halo sobre el dataset `Tonic/halo-kernel-traj-v2`, compuesto por trayectorias verificadas de escritura de kernels. Posteriormente, el adaptador se fusiono en los pesos del modelo base mediante `competition/daytona_materialize.py merge` en Daytona, dando lugar a este artefacto "W" (modelo completo fusionado).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del adaptador. El nombre del repositorio menciona "gemma4e2b", pero no hay documentacion que explique su significado ni que relacione el modelo con la familia Gemma. La evaluacion prevista se realiza con `python -m competition.eval_kernel --base_url <server>/v1 --model <name> --holdout 4 --seed 64122`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Escritura de kernels: el adaptador se entreno especificamente sobre trayectorias verificadas de generacion de kernels, por lo que esta es la capacidad objetivo del fine-tuning.
- Razonamiento y generacion de codigo general: heredados del modelo base Qwen3-4B-Instruct-2507, aunque no hay evaluacion publicada en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada (el modelo base Qwen3 emplea etiquetas think, pero no se confirma su comportamiento tras el fine-tuning).
- Vision o audio: no disponible; el pipeline declarado es exclusivamente de texto.

## Casos de uso

- Generacion de kernels para competiciones o benchmarks: el modelo se diseno para la White Circle Halo Competition y se evalua con `competition.eval_kernel` sobre un holdout de 4 ejemplos; es adecuado para tareas de escritura de kernels verificables con ese protocolo.
- Asistente de programacion de bajo nivel en entornos de desarrollo: al estar especializado en trayectorias de escritura de kernels, puede emplearse como generador de borradores de kernels que luego se validan con tests y compiladores en un pipeline de CI.
- Prototipado rapido de operaciones de computo: util para generar variantes iniciales de kernels que un ingeniero revisa y optimiza manualmente, dado el tamano de 4B parametros que permite inferencia local.
- Evaluacion comparativa de tecnicas de fine-tuning: como artefacto de competicion con merge de LoRA documentado, sirve para reproducir y comparar el efecto del SFT sobre trayectorias verificadas frente al modelo base Qwen3-4B-Instruct-2507.
- Despliegue en servidores compatibles con OpenAI: el tag `endpoints_compatible` y el pipeline `text-generation-inference` permiten servirlo detras de una API `/v1` y conectarlo al script de evaluacion oficial.
- Experimentacion academica con modelos pequenos: con 4B parametros y licencia Apache 2.0, es viable ejecutarlo en una unica GPU consumer para estudiar el comportamiento de modelos fine-tuneados en tareas de generacion de codigo de bajo nivel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica el comando de evaluacion (`competition.eval_kernel --holdout 4 --seed 64122`) sin reportar metricas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 8-9 GB para los 4.022.468.096 parametros mas overhead de activaciones y cache KV; el repo ocupa 8,1 GB en safetensors.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4-5 GB; en 4 bits: alrededor de 2,5-3 GB (estimaciones basadas en el tamano de parametros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para servido con concurrencia; en consumer, RTX 4090, RTX 3090 o RTX 4080 permiten ejecutar el modelo en BF16 con holgura.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en BF16 y en tarjetas de 4-6 GB con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles con OpenAI (`endpoints_compatible`); vLLM, llama.cpp y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-kernel-w-sft-gemma4e2b-merged | 4.022.468.096 | no disponible | SFT en trayectorias de escritura de kernels (Halo) | Apache 2.0 | Hugging Face, 133 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4B (aproximado) | no disponible en esta ficha | Modelo base instruct generalista | Apache 2.0 | Hugging Face (modelo base) |
| Tonic/halo-kernel-w-sft-gemma4e2b | no disponible | no disponible | Adaptador LoRA antes del merge | no disponible | Hugging Face (adaptador) |

No se dispone de datos de rendimiento para comparar numericamente frente al modelo base ni frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Es un artefacto de competicion con evaluacion sobre un holdout muy pequeno (4 ejemplos); el rendimiento reportado en ese protocolo no garantiza generalizacion.
- No hay informacion publicada sobre sesgos, tasas de alucinacion ni comportamiento fuera del dominio de escritura de kernels.
- La especializacion en kernels puede degradar el rendimiento en tareas generales respecto al modelo base Qwen3-4B-Instruct-2507; no hay evaluaciones que lo confirmen o desmientan.
- No se documentan idiomas soportados; se desconoce si el fine-tuning afecta a capacidades multilingues.
- La licencia Apache 2.0 permite uso comercial, pero no hay garantias del autor sobre el comportamiento en produccion.
- El nombre del repositorio incluye "gemma4e2b" sin explicacion; no debe asumirse ninguna relacion con la familia Gemma.
- El modelo tiene 0 likes y 133 descargas; no hay evidencia de uso en produccion ni de validacion por terceros.
- La evaluacion oficial requiere un servidor compatible con `/v1` y el script `competition.eval_kernel`, lo que limita su uso fuera de ese entorno.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-gemma4e2b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Adaptador LoRA: https://huggingface.co/Tonic/halo-kernel-w-sft-gemma4e2b
- Dataset de trayectorias: https://huggingface.co/datasets/Tonic/halo-kernel-traj-v2
- Resultados de busqueda web: no se encontraron enlaces relevantes al modelo (las busquedas devolvieron resultados sobre Tonic App, agua tonica, Tonic Radio y ToNIC, sin relacion con este repositorio).
