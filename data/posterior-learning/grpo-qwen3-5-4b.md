# posterior-learning/grpo-qwen3.5-4b

## Resumen

grpo-qwen3.5-4b es un modelo multimodal de tipo image-text-to-text obtenido al fusionar (merge) un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B. Lo publica el usuario posterior-learning y forma parte del trabajo de investigacion descrito en el paper arXiv:2611.32884, titulado "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe", del grupo declare-lab. El adaptador se entreno con GRPO (Group Relative Policy Optimization) mediante el framework verl, en una ejecucion denominada grpo_qwen35_4b_turn, con el objetivo de que el agente actue de forma coherente con sus propias creencias verificables en lugar de responder en contra de ellas.

El modelo conserva la arquitectura y el tokenizador del base Qwen3.5-4B, con 4.659.865.088 parametros totales y un repositorio de 9,3 GB en safetensors. La unica diferencia respecto al base son los 200 modulos LoRA fusionados (r 16, alpha 32, escala 2.0), calculados en fp32 y almacenados en bf16; el resto de tensores son byte a byte identicos al modelo original. No se especifica licencia ni lista de idiomas en la informacion disponible.

Es relevante ahora porque ejemplifica una linea de investigacion sobre RL con recompensas verificables aplicada a agentes que razonan en varios pasos, y porque el resultado se distribuye como un checkpoint completo listo para usar con transformers, sin necesidad de cargar el adaptador por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-4B; no se detalla la variante interna |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al estar en safetensors bf16 es cuantizable a GGUF/AWQ por herramientas externas, pero no se documenta |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), 9,3 GB de repositorio |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con pipeline image-text-to-text, y mantiene intactos config, tokenizer, chat template, processor configs y generation config del base. Sobre el se aplico un adaptador LoRA de rango 16 y alpha 32 entrenado con GRPO en verl, en la ejecucion grpo_qwen35_4b_turn (fichero de configuracion scripts/rl/train/grpo_qwen35_4b_turn.yaml), con un formato de turno de accion de una linea por turno y learning rate 1e-5. El entrenamiento se detuvo en global_step_50 de 50, ejecutado en las GPUs 1, 5, 6 y 7 de un nodo identificado como Server10, el 15 de noviembre de 2026. El adaptador se genero con verl model_merger y se fusiono con la regla W <- W + (lora_alpha / r) * B @ A (escala 2.0) en fp32 y almacenamiento en bf16.

La fusion afecta a 200 modulos LoRA; el resto de tensores (538 comprobados) son byte a byte identicos al base, y el total de bytes de tensores coincide con el base (9.319.737.856). El informe MERGE-REPORT.json verifica que 3 modulos aleatorios estan dentro del redondeo bf16 de W + s*B@A. Al haberse fusionado en bf16, las salidas pueden diferir ligeramente respecto a ejecutar base + adaptador en tiempo de inferencia. El entrenamiento con GRPO se enmarca en el paper sobre "verifiable beliefs", que propone recompensas verificables para que el agente actue segun lo que cree; no se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada del base Qwen3.5-4B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con processor y configuracion multimodal del base.
- Razonamiento de agente en varios pasos, con formato de turno de accion de una linea por turno, segun el entrenamiento GRPO recibido.
- Alineacion con "creencias verificables": el entrenamiento busca que el agente responda de forma coherente con lo que cree, segun el paper asociado.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se lista el conjunto de idiomas.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Investigacion en RL para agentes: reproducir o comparar el efecto del entrenamiento GRPO con recompensas verificables frente al base Qwen3.5-4B, cargando el checkpoint directamente con transformers.
- Evaluacion de coherencia creencia-accion: usar el modelo en entornos de agente donde se registra lo que el modelo "cree" y se comprueba si su accion es consistente, tal como propone el paper.
- Experimentos de merge de LoRA: servir como referencia reproducible de una fusion LoRA verificada (200 modulos, MERGE-REPORT.json) para validar pipelines de model_merger en verl.
- Prototipos de agentes multimodales: al aceptar imagen y texto, puede emplearse en tareas de un solo turno de accion sobre una captura o documento, integrado en un bucle de agente propio.
- Docencia y formacion: ejemplo didactico de entrenamiento GRPO de bajo coste (4B parametros, LoRA r 16) y de su publicacion como checkpoint fusionado.
- Base para fine-tuning posterior: al ser un modelo de 4,66B en bf16, sirve como punto de partida para nuevos adaptadores LoRA en tareas de agente, con la ventaja de partir de un modelo ya ajustado por RL.
- Comparativas de ablacion: medir la diferencia entre el modelo fusionado en bf16 y el par base + adaptador en tiempo de inferencia, aprovechando que la model card documenta esa posible discrepancia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto largo o imagenes de alta resolucion el consumo sube.
- Cuantizacion a 8 bits: aproximadamente 4,7 GB de pesos; a 4 bits, aproximadamente 2,3 GB, aunque no se documentan ficheros GGUF oficiales.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para servicio en bf16 con concurrencia; una RTX 4090 (24 GB) es suficiente para bf16 en una sola GPU con contexto moderado.
- Consumer GPU: cabe en RTX 4090, RTX 3090 (24 GB) y, con cuantizacion, en GPUs de 8-12 GB; no se confirma soporte de llama.cpp u Ollama en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI y llama.cpp no se mencionan en la model card, por lo que su compatibilidad no esta confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grpo-qwen3.5-4b | 4,66B | no disponible | GRPO + LoRA fusionado sobre Qwen3.5-4B | no disponible | Hugging Face (88 descargas) |
| Qwen/Qwen3.5-4B | no disponible en la informacion | no disponible | base preentrenado/instruido | no disponible en la informacion | Hugging Face (modelo base) |
| Base + adaptador LoRA original | 4,66B + adaptador | no disponible | GRPO sin fusionar | no disponible | no distribuido publicamente segun la informacion |

La comparativa con otras familias de 4B no puede completarse porque la informacion proporcionada no incluye especificaciones de modelos alternativos.

## Limitaciones y advertencias

- No se declara licencia en la informacion disponible; antes de uso comercial debe verificarse la licencia del modelo base Qwen/Qwen3.5-4B y la del checkpoint publicado.
- El entrenamiento GRPO se detuvo en el paso 50 de 50 de una unica ejecucion; no hay datos de robustez ni de evaluacion fuera del paper.
- La fusion en bf16 puede producir salidas ligeramente distintas a las de base + adaptador en tiempo de inferencia, segun advierte la propia model card.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad; al ser un modelo de 4B, la tasa de error en tareas de conocimiento abierto puede ser alta.
- Idiomas soportados no declarados: no se garantiza un comportamiento correcto fuera de los idiomas del base.
- Longitud de contexto no documentada: no debe asumirse una ventana concreta sin consultar la configuracion del base.
- El modelo esta orientado a investigacion sobre agentes y creencias verificables; no se presenta como modelo de proposito general listo para produccion.
- Solo 88 descargas y 2 likes en el momento de la consulta: comunidad pequena, sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/posterior-learning/grpo-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: https://arxiv.org/abs/2611.32884
- Pagina del proyecto: https://declare-lab.github.io/RLVB/
