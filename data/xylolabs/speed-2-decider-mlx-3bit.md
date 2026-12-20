# Xylolabs/Speed-2-Decider-MLX-3bit

## Resumen

Speed-2-Decider-MLX-3bit es una cuantizacion en 3 bits (group_size=64) para Apple Silicon MLX del modelo Speed-2-Decider, un Mixture-of-Experts (MoE) ligero entrenado desde cero por sKT-Ai-Labs para tomar decisiones tipadas (typed decisions). Dado un estado y un conjunto de opciones, el modelo selecciona la opcion optima junto con probabilidades calibradas, lo que lo hace adecuado para enrutamiento, clasificacion y sistemas de decision automatizados.

Esta build concreta, publicada por Xylolabs, mapea de forma sin perdida la arquitectura original Speed2CausalLM a la clase estandar MixtralForCausalLM (PCC = 1.000000) y cuantiza solo los pesos del MoE a 3 bits, manteniendo los embeddings atados y la atencion en 8 bits y los routers MoE en FP16. El resultado ocupa 0.416 GB en disco, lo que permite ejecutar el modelo en equipos con memoria muy limitada, a costa de una cierta perdida de fidelidad frente a las builds de 4, 6 y 8 bits.

El modelo es relevante para desarrolladores que necesitan un componente de decision rapido y pequeno en entornos Apple Silicon, con licencia Apache 2.0 y soporte de la libreria MLX. La cuantizacion a 3 bits lo situa por debajo de 4.5 bits por peso (bpw), pensado explicitamente para configuraciones con restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Mixtral, mapeada desde Speed2CausalLM a MixtralForCausalLM |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (group_size=64); embeddings atados y atencion en 8 bits; routers MoE en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 0.4 GB; pesos 0.416 GB) |

## Arquitectura y entrenamiento

El modelo base Speed-2-Decider es un Mixture-of-Experts ligero entrenado desde cero por sKT-Ai-Labs para decisiones tipadas. La build MLX-3bit conserva la topologia MixtralForCausalLM y aplica cuantizacion selectiva: los pesos del MoE se cuantizan a 3 bits con group_size=64, mientras que los embeddings atados y las capas de atencion permanecen en 8 bits y los routers MoE en FP16. El mapeo desde la arquitectura original Speed2CausalLM es sin perdida, con una correlacion de Pearson (PCC) de 1.000000.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el modelo produce probabilidades calibradas sobre las opciones candidatas, lo que sugiere un entrenamiento orientado a la calibracion de la distribucion de salida, pero no se detallan los metodos concretos.

## Capacidades

- Generacion de texto orientada a decisiones: selecciona una opcion entre un conjunto de candidatas dado un estado y unas instrucciones.
- Salida con probabilidades calibradas normalizadas sobre todas las opciones candidatas.
- Decisiones tipadas (typed decisions), con opciones etiquetadas (por ejemplo, `true`/`false`, o categorias como `billing`, `shipping`, `technical`).
- Soporte de conversacion multi-turno mediante el formato de prompt `### User:` / `### Assistant:`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el mensaje de un cliente y una lista de equipos (facturacion, envios, tecnico), el modelo devuelve la opcion mas probable junto con la distribucion de probabilidades, lo que permite umbrales de confianza y escalado a revision humana cuando la probabilidad maxima es baja.
- Clasificacion binaria en pipelines de negocio: con opciones `true`/`false` (por ejemplo, "Should we refund?"), el modelo actua como clasificador ligero en entornos con poca memoria, al ocupar 0.416 GB.
- Toma de decisiones en agentes: como componente de seleccion de siguiente accion ("Decide the next action."), el modelo elige entre acciones candidatas y expone probabilidades utiles para politicas de exploracion o desempate.
- Filtrado y moderacion previa: seleccion entre categorias de riesgo o aprobacion/rechazo en flujos de contenido, aprovechando la salida calibrada para fijar umbrales.
- Sistemas de recomendacion de siguiente paso en flujos de trabajo: elegir entre opciones como escalar, responder, archivar o derivar, con probabilidades que permiten priorizar.
- Despliegue local en Apple Silicon: ejecucion en portatiles o equipos de escritorio con memoria limitada mediante MLX, para tareas de decision de baja latencia sin depender de la nube.
- Evaluacion de alternativas en entornos de investigacion: comparar la fidelidad de distintas cuantizaciones (3, 4, 6 y 8 bits) usando las metricas publicadas (KL media y acuerdo top-1) para elegir el compromiso tamano/precision adecuado.

## Benchmarks y rendimiento

La model card incluye metricas de fidelidad de la cuantizacion frente al modelo base, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K, etc.). Se reproducen a continuacion los datos publicados:

| Build | Pesos (GB) | KL media | Top-1 medio | Decision en 64 prompts |
|---|---:|---:|---:|---:|
| MLX-3bit | 0.416 | 0.045838 | 81.67% | 53/64 (82.8%) |
| MLX-4bit | 0.491 | 0.024807 | 87.34% | 58/64 (90.6%) |
| MLX-6bit | 0.642 | 0.015532 | 90.19% | 59/64 (92.2%) |
| MLX-8bit | 0.793 | 0.014588 | 90.58% | 60/64 (93.8%) |

No se han publicado resultados de benchmarks de tareas estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 0.416 GB de pesos en 3 bits, mas overhead de runtime MLX; el repo completo ocupa 0.4 GB.
- GPU recomendadas: Apple Silicon (MLX); no se documentan requisitos para GPU NVIDIA en esta build concreta.
- Cabe en GPU consumer: si, en cualquier equipo Apple Silicon con memoria unificada suficiente para el runtime de MLX; el modelo esta disenado para configuraciones con restricciones de memoria (por debajo de 4.5 bpw).
- Opciones de despliegue: MLX (`mlx_lm.generate --model Xylolabs/Speed-2-Decider-MLX-3bit --prompt "Decide the next action."`); existen builds alternativas en GGUF y NVFP4 para otros entornos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Pesos (GB) | KL media | Top-1 medio | Licencia |
|---|---|---:|---:|---:|---|
| Speed-2-Decider-MLX-3bit | MLX 3-bit | 0.416 | 0.045838 | 81.67% | Apache 2.0 |
| Speed-2-Decider-MLX-4bit | MLX 4-bit | 0.491 | 0.024807 | 87.34% | Apache 2.0 |
| Speed-2-Decider-MLX-6bit | MLX 6-bit | 0.642 | 0.015532 | 90.19% | Apache 2.0 |
| Speed-2-Decider-MLX-8bit | MLX 8-bit | 0.793 | 0.014588 | 90.58% | Apache 2.0 |

La comparativa natural es entre las distintas cuantizaciones de la misma familia: la build de 3 bits sacrifica aproximadamente 5.7 puntos de acuerdo top-1 y mas que duplica la KL media respecto a 4 bits, a cambio de un ahorro de unos 75 MB de pesos. No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una perdida de fidelidad notable: KL media de 0.045838 y acuerdo top-1 del 81.67%, frente a 90.58% en 8 bits; para tareas sensibles a la precision conviene evaluar builds superiores.
- La build esta pensada para configuraciones con restricciones de memoria (por debajo de 4.5 bpw); no es la opcion recomendada cuando la memoria no es limitante.
- El modelo esta especializado en decisiones tipadas con opciones explicitas; no se documenta su comportamiento en generacion abierta, codigo o matematicas.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos; al ser un modelo de decision con opciones cerradas, el riesgo principal es una seleccion incorrecta con probabilidad mal calibrada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y esta build no documentan garantias de calidad para produccion; se recomienda validacion con datos propios.
- La longitud de contexto no esta documentada, lo que limita la planificacion de prompts largos.
- El recuento de descargas (28) y likes (0) indica un modelo poco adoptado; la madurez del ecosistema de soporte es limitada.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Build MLX-4bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-4bit
- Build MLX-6bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-6bit
- Build MLX-8bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-8bit
- Build GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF
- Build NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4
- Repositorio Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
