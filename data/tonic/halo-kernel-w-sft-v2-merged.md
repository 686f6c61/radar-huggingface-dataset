# Tonic/halo-kernel-w-sft-v2-merged

## Resumen

halo-kernel-w-sft-v2-merged es un modelo de generacion de texto derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario Tonic en Hugging Face. Se trata de un ajuste fino mediante LoRA (adaptador `Tonic/halo-kernel-w-sft-v2`, subcarpeta `final`) que se ha fusionado en los pesos base, dando como resultado un modelo completo de 4.022.468.096 parametros (aproximadamente 4B) en formato safetensors. Su proposito especifico es la escritura de kernels (kernel-writing), es decir, la generacion de codigo de bajo nivel para aceleradores, entrenado sobre trayectorias verificadas de escritura de kernels.

El modelo fue producido para la White Circle Halo Competition (pista `ft-hf`, modelo base Qwen/Qwen3-4B-Instruct-2507, fecha de corte 10 de diciembre de 2026), con @Josephrp como lider de equipo. No es un modelo de proposito general: es un artefacto de competicion orientado a una tarea concreta, lo que condiciona tanto su evaluacion como su uso en produccion.

La relevancia de esta ficha radica en documentar con rigor un modelo de nicho: arquitectura heredada de Qwen3-4B-Instruct-2507, licencia Apache 2.0 y un pipeline de evaluacion propio (`competition.eval_kernel`). Al no disponer de model card extendida ni de resultados de benchmarks publicos, muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4B parametros. El ajuste se realizo mediante LoRA sobre trayectorias verificadas de escritura de kernels (dataset `Tonic/halo-kernel-traj-v2`), y posteriormente el adaptador se fusiono en los pesos base mediante el script `competition/daytona_materialize.py merge` ejecutado en Daytona. El resultado es un checkpoint completo, no un adaptador, lo que simplifica el despliegue con transformers y TGI.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO posteriores al ajuste supervisado. La innovacion tecnica declarada es el propio pipeline de entrenamiento Halo sobre trayectorias verificadas de kernels, orientado a mejorar la correccion del codigo generado en esa tarea especifica.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Escritura de kernels: capacidad central del ajuste, entrenada sobre trayectorias verificadas de kernel-writing.
- Generacion de codigo en general, como capacidad transferida del modelo base.
- Soporte de tool calling y function calling: no documentado explicitamente en la informacion disponible; probablemente heredado del base, pero sin confirmacion.
- Razonamiento multi-paso y uso como agente: no documentado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no documentados en la informacion disponible.

## Casos de uso

- Generacion de kernels para aceleradores: el modelo se usaria para producir codigo de kernel a partir de una especificacion, aprovechando el ajuste sobre trayectorias verificadas; es su caso de uso principal y el unico documentado por el autor.
- Asistencia en optimizacion de codigo de bajo nivel: dado un fragmento de codigo existente, el modelo puede proponer reescrituras orientadas a rendimiento, apoyandose en el conocimiento del modelo base y en el ajuste especifico.
- Evaluacion comparativa en competiciones: sirve como referencia en la pista `ft-hf` de la White Circle Halo Competition, ejecutando el script `competition.eval_kernel` con holdout y semilla fijos.
- Prototipado de pipelines de generacion de codigo: al ser un checkpoint completo en safetensors, se puede integrar en un servidor compatible con la API de OpenAI (TGI, vLLM) para experimentar con generacion de kernels a escala.
- Investigacion sobre ajuste fino con LoRA fusionado: el modelo documenta un flujo completo (adaptador, dataset de trayectorias, fusion y evaluacion) reutilizable para otros dominios de codigo.
- Base para nuevos ajustes de nicho: al estar bajo Apache 2.0 y en formato transformers, puede servir como punto de partida para fine-tunes posteriores en tareas de sistemas o compiladores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente referencia el comando de evaluacion `python -m competition.eval_kernel --base_url <server>/v1 --model <name> --holdout 4 --seed 64122`, sin adjuntar puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 8 GB solo para pesos (4B parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica, 10-12 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2,5-3 GB de pesos; cabe en GPUs consumer de gama media-alta.
- GPU recomendadas: A100 40/80 GB o H100 para servicio concurrente; RTX 4090 (24 GB) para FP16 con margen; RTX 3090/4080 (16-24 GB) para FP16 o 8 bits.
- Cabe en GPU consumer: si, en RTX 4090, 4080, 3090 y tarjetas con 12 GB o mas en cuantizacion de 8/4 bits.
- Opciones de despliegue: transformers (libreria declarada), TGI (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| halo-kernel-w-sft-v2-merged | 4,02B | no disponible | Apache 2.0 | Kernel-writing (fine-tune de Qwen3-4B) |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | no disponible en esta ficha | Apache 2.0 | Proposito general, instruction-tuned |
| CodeLlama-7B-Instruct | 7B | 16k (tipico) | Llama 2 custom | Codigo general |
| DeepSeek-Coder-6.7B-Instruct | 6,7B | 16k (tipico) | DeepSeek license | Codigo general |

La comparativa con CodeLlama y DeepSeek-Coder es orientativa por tamano y tarea de codigo; no se dispone de resultados de benchmarks que permitan una comparacion cuantitativa fiable con halo-kernel-w-sft-v2-merged.

## Limitaciones y advertencias

- Modelo de nicho: el ajuste esta orientado a kernel-writing; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Sin benchmarks publicos: no hay evidencia cuantitativa de mejora sobre Qwen3-4B-Instruct-2507 en la informacion disponible.
- Riesgo de alucinacion: como todo modelo generativo de codigo, puede producir kernels sintacticamente plausibles pero incorrectos; requiere verificacion y ejecucion de tests.
- Idiomas no documentados: se desconoce el soporte multilingue real tras el ajuste.
- Longitud de contexto no documentada: no se puede garantizar el manejo de contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se publica como artefacto de competicion.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validacion practicamente nulo.
- Los resultados de busqueda web sobre "Tonic" no estan relacionados con este modelo; no aportan informacion tecnica util.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-v2-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Adaptador LoRA referenciado: https://huggingface.co/Tonic/halo-kernel-w-sft-v2
- Dataset de trayectorias referenciado: https://huggingface.co/datasets/Tonic/halo-kernel-traj-v2
- Repositorio o paper del modelo: no disponible
- Demo: no disponible
