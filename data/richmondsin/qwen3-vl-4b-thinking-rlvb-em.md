# richmondsin/Qwen3-VL-4B-Thinking-RLVB-EM

## Resumen

Qwen3-VL-4B-Thinking-RLVB-EM es un ajuste fino del modelo multimodal Qwen3-VL-4B-Thinking de Alibaba Qwen, publicado por el autor richmondsin (Richmond Sin Jing Xuan) en el marco del paper "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe" (arXiv:2611.32884). No se trata de un modelo entrenado desde cero, sino de un merge de un adaptador LoRA (rango 16, alpha 32) sobre los pesos base, con 252 modulos fusionados y el resto de tensores byte-identicos al original.

El objetivo del trabajo es corregir un fallo de coherencia interna en agentes: el modelo tiende a responder en contra de sus propias creencias cuando se le consulta, y el metodo RLVB (Reinforcement Learning with Verifiable Beliefs) con un aprendiz EM introduce una "linea de creencia" (belief line) y una recompensa de creencia verificable para que el modelo actue segun lo que cree. El resultado es un modelo de 4.437.815.808 parametros (~4,4 mil millones) orientado a tareas de agente multimodal con razonamiento de multiples pasos.

Es relevante para investigadores interesados en alineacion de agentes, RL con recompensas verificables y coherencia belief-action, asi como para desarrolladores que quieran reproducir los experimentos del paper en RoboQuest y HiddenGames. El repositorio ocupa 17,8 GB y la model card no especifica licencia ni idiomas soportados de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-lenguaje con modo thinking; ajuste mediante LoRA fusionado |
| Parametros totales | 4.437.815.808 (~4,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3-VL, un transformer multimodal que procesa imagen y texto (pipeline image-text-to-text) con capacidad de razonamiento extendido en modo thinking. Sobre este modelo base se entreno un adaptador LoRA con rango 16 y lora_alpha 32, que se fusiono con la regla W <- W + (lora_alpha / r) * B @ A (escala 2.0), calculada en fp32 y almacenada en bf16. Se fusionaron 252 modulos; el resto de tensores (461) son byte-identicos al modelo base. Los ficheros no-peso (config, tokenizer, chat template, processor configs, generation config) son los del base sin cambios.

El entrenamiento sigue el metodo RLVB (EM) del paper: una linea de creencia mas una recompensa de creencia verificable, con un aprendiz EM, dentro de la suite de ejecucion suite_qwen3vl_4b_thinking (run-v46, W&B 3ne438fn). El adaptador es el mismo que cargaron las pruebas RoboQuest y HiddenGames del paper para Qwen3-VL-4B-Thinking RLVB (EM). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de RLHF/DPO mas alla del esquema RLVB descrito.

## Capacidades

- Generacion de texto e imagen-a-texto (image-text-to-text) con razonamiento en modo thinking.
- Razonamiento de multiples pasos orientado a agentes, con coherencia entre creencia interna y accion (objetivo central del ajuste RLVB).
- Capacidades de vision heredadas de Qwen3-VL (comprension de imagenes en conversaciones).
- Conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigacion en alineacion de agentes: reproducir los experimentos del paper en RoboQuest y HiddenGames con este checkpoint para estudiar la coherencia belief-action en agentes multimodales.
- Evaluacion de RL con recompensas verificables: usar el modelo como referencia para comparar metodos de aprendizaje por refuerzo con senales de creencia verificable frente al modelo base sin ajuste.
- Agentes visuales de multiples pasos: tareas donde el modelo debe razonar sobre imagenes y actuar de forma consistente con su interpretacion previa, aprovechando el modo thinking y la linea de creencia.
- Prototipado de asistentes multimodales: conversaciones multi-turno con entrada de imagen, adecuado por su tamano de 4,4 B que permite despliegue en hardware modesto.
- Experimentos de merging de LoRA: el repositorio documenta el proceso de fusion (MERGE-REPORT.json, verificacion de 3 modulos aleatorios y 461 tensores byte-identicos), util como caso de estudio de reproducibilidad.
- Benchmarking de coherencia interna: medir la tendencia del modelo a responder en contra de sus creencias frente al base, usando las suites del paper como referencia metodologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona cifras del paper ("Pro-Worlds numbers") asociadas a la revision 96b91b5409febadd0fdd9bc04f9517568516c8f3, pero no incluye los valores numericos en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~4,4 B parametros en bf16 los pesos ocupan aproximadamente 8,9 GB (coincide con los 8.875.631.616 bytes de tensores indicados en la model card); en cuantizacion de 8 bits rondaria 4,5 GB y en 4 bits unos 2,5 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: una GPU con 16 GB o mas (RTX 4090, A100, H100) para bf16 sin cuantizar; GPUs consumer de 8-12 GB podrian alojar el modelo solo con cuantizacion, que no esta disponible oficialmente.
- Cabe en consumer GPU: si, en tarjetas con 16 GB o mas en bf16; en 8-12 GB requeriria cuantizacion no publicada.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles (tag endpoints_compatible); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Thinking-RLVB-EM | ~4,4 B | no disponible | imagen-texto | no disponible | Hugging Face (98 descargas) |
| Qwen/Qwen3-VL-4B-Thinking (base) | ~4,4 B | no disponible | imagen-texto | no disponible | Hugging Face oficial |
| Otros ajustes RLVB del paper | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen3-VL-4B-Thinking es la alternativa directa de referencia: comparte arquitectura y pesos (salvo los 252 modulos fusionados) y sirve como linea base para medir el efecto del ajuste RLVB. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: la model card no indica licencia, por lo que el uso comercial queda sin marco claro y debe consultarse con el autor o con la licencia del modelo base Qwen3-VL-4B-Thinking.
- Idiomas no declarados: no se documenta que idiomas soporta el ajuste.
- Alucinacion: el ajuste busca mejorar la coherencia belief-action, pero no elimina el riesgo de respuestas incorrectas o inconsistentes, especialmente fuera de los dominios de entrenamiento (RoboQuest, HiddenGames).
- Diferencias por fusion en bf16: el merge se hizo en bf16, por lo que las salidas pueden diferir ligeramente de las de base + adaptador en tiempo de ejecucion.
- Procedencia y trazabilidad: el modelo fue renombrado (antes pl-qwen3-vl-4b-thinking) y las cifras del paper corresponden a una revision concreta anterior; usar la revision actual puede no reproducir exactamente esos numeros.
- Sin datos de contexto ni de cuantizacion: no hay informacion sobre la ventana de contexto efectiva ni sobre variantes GGUF/4-bit, lo que limita la planificacion de despliegue en produccion.
- Comunidad reducida: 98 descargas y 2 likes, sin validacion externa amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/Qwen3-VL-4B-Thinking-RLVB-EM
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Paper (arXiv:2611.32884): https://arxiv.org/abs/2611.32884
- Pagina del proyecto: https://declare-lab.github.io/RLVB/
