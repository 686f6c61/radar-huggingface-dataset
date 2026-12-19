# reaperdoesntknow/Qwen3-1.7B-Thinking-Distil

## Resumen

Qwen3-1.7B-Thinking-Distil es un modelo de lenguaje de 2.031.739.904 parametros (~2,03B, con 1,7B efectivos) desarrollado por Convergent Intelligence LLC (Research Division) y publicado en Hugging Face por el usuario reaperdoesntknow. Se trata de un destilado por supervisión fina (SFT) del modelo profesor Qwen3-30B-A3B-Thinking hacia el estudiante Qwen3-1.7B, orientado a preservar las cadenas de razonamiento extendidas del profesor: deliberacion interna, backtracking y re-evaluacion antes de emitir una respuesta final.

El modelo se apoya en la arquitectura Qwen3ForCausalLM (transformer decoder-only con GQA), con 28 capas, tamano oculto de 2048, 16 cabezas de atencion Q y 8 KV, dimension de cabeza 128 y un vocabulario de 151.936 tokens. Su ventana de contexto maxima es de 40.960 tokens, aunque el entrenamiento SFT se realizo con una longitud maxima de secuencia de 4.096 tokens.

Es relevante porque demuestra que las trazas de razonamiento largo de un profesor MoE de 30B con ~3B parametros activos pueden transferirse a un estudiante denso de 1,7B mediante SFT directo sobre el dataset longwriter-6k, sin necesidad de destilacion a nivel de logits. El resultado es un modelo ligero y desplegable en hardware de consumo que conserva patrones de deliberacion extendida, lo que lo hace util para tareas de razonamiento con restricciones de recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, GQA) |
| Parametros totales | 2.031.739.904 (~2,03B; 1,7B efectivos) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens (max position); entrenamiento SFT con 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos en BF16; cuantizaciones GGUF/AWQ/GPTQ no documentadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos arquitectonicos adicionales: hidden size 2048, 28 capas, 16 cabezas Q / 8 KV, dimension de cabeza 128, capa intermedia 6144, vocabulario 151.936, activacion SiLU, precision BF16.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer decoder-only con Grouped Query Attention (16 cabezas de consulta y 8 de clave/valor), 28 capas y estado oculto de 2048. Emplea activacion SiLU y una capa intermedia de 6144. El vocabulario de 151.936 tokens indica que hereda el tokenizador de la familia Qwen3.

El entrenamiento consistio en un SFT directo usando TRL (SFTTrainer) sobre el dataset longwriter-6k, con longitud maxima de secuencia de 4.096 tokens, precision BF16 y hardware NVIDIA H100. El profesor fue Qwen3-30B-A3B-Thinking (un MoE de 30B con ~3B parametros activos) y el estudiante Qwen3-1.7B. El autor senala que la destilacion se realizo a nivel de trazas (SFT sobre generaciones largas) en lugar de destilacion a nivel de logits, porque la senal relevante esta en la estructura de la generacion (como el profesor aborda, reconsidera y resuelve) y no solo en las probabilidades del token final. Los datasets auxiliares listados en los metadatos (0xZee/dataset-CoT-Differential-Equations-636 y 0xZee/dataset-CoT-Linear-Algebra-667) aparecen como parte del ecosistema de entrenamiento, aunque la model card solo detalla longwriter-6k como dataset principal. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva con cadenas de razonamiento extendidas (estilo "thinking"), heredadas del profesor Qwen3-30B-A3B-Thinking.
- Razonamiento multi-paso con backtracking y re-evaluacion antes de responder.
- Generacion de texto largo: entrenado sobre longwriter-6k con secuencias de hasta 4.096 tokens.
- Resolucion de problemas matematicos y de ecuaciones (los datasets CoT de ecuaciones diferenciales y algebra lineal aparecen en los metadatos).
- Conversacion multi-turno con plantilla de chat (apply_chat_template).
- Capacidades multilingues: no disponibles (los idiomas no estan documentados en la informacion proporcionada).
- Tool calling / function calling: no disponible (no se documenta en la model card).
- Soporte de agentes: no disponible de forma explicita; el razonamiento extendido es un prerequisito, pero no hay documentacion de uso agentico.
- Vision y audio: no disponibles.

## Casos de uso

- Razonamiento matematico asistido en entornos con recursos limitados: el modelo genera cadenas de razonamiento largas antes de dar la respuesta, lo que resulta util para resolver ecuaciones diferenciales o problemas de algebra lineal en un portatil o una GPU de consumo, donde un profesor de 30B no cabria.
- Generacion de texto largo estructurado: gracias a su entrenamiento sobre longwriter-6k con secuencias de hasta 4.096 tokens, puede redactar informes, articulos o documentacion tecnica extensa manteniendo coherencia interna.
- Prototipado de asistentes conversacionales: con 1,7B efectivos y licencia Apache 2.0, es viable desplegarlo en un endpoint propio para iterar sobre prompts y plantillas de chat sin costes elevados de inferencia.
- Educacion y tutoria paso a paso: el modelo muestra su deliberacion antes de concluir, lo que permite usarlo como herramienta de explicacion de razonamientos en contextos formativos.
- Filtrado y analisis de documentos con contexto medio: la ventana de 40.960 tokens permite procesar articulos o informes completos en una sola pasada, aunque el entrenamiento SFT se limito a 4.096 tokens, por lo que el rendimiento mas alla de esa longitud no esta validado.
- Investigacion sobre destilacion de razonamiento: es un caso de estudio reproducible de transferencia de cadenas de pensamiento de un MoE de 30B a un denso de 1,7B mediante SFT directo, util para experimentos academicos comparativos dentro de la coleccion DistilQwen.
- Generacion de codigo y scripts: aunque no es un modelo especializado en codigo (existe una variante Coder en la coleccion), puede generar fragmentos y explicar su logica gracias al razonamiento extendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,1 GB solo para pesos (2,03B parametros x 2 bytes), mas overhead de KV cache y activaciones; en la practica, entre 5 y 6 GB para secuencias cortas.
- En cuantizacion de 8 bits: ~2,1 GB de pesos; en 4 bits: ~1,1 GB (estimaciones teoricas, no documentadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; NVIDIA A100, H100 o RTX 4090 lo ejecutan con holgura.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070 o superiores; en configuraciones de 8 GB puede requerir cuantizacion.
- Opciones de despliegue: transformers (documentado por el autor), text-generation-inference (tag text-generation-inference en los metadatos), endpoints compatibles; vLLM, llama.cpp y Ollama no estan documentados explicitamente, pero al ser un Qwen3 denso de 1,7B son compatibles en principio.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Thinking-Distil | ~2,03B (1,7B efectivos) | 40.960 tokens | SFT de razonamiento desde Qwen3-30B-A3B-Thinking | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (base) | ~1,7B | 40.960 tokens (familia Qwen3) | Modelo base de la familia | Apache 2.0 | Hugging Face |
| TopologicalQwen (misma coleccion) | ~1,7B | no disponible | Pipeline TKD completo con descomposicion BV y DualMind | Apache 2.0 | Hugging Face |
| Qwen3-1.7B-Coder-Distilled-SFT (misma coleccion) | ~1,7B | no disponible | Destilado de profesor Coder, descomposicion jerarquica | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3, hereda los sesgos del modelo base y del profesor, no evaluados en la model card.
- Riesgo de alucinacion: presente como en cualquier LLM; el autor recomienda repetition_penalty de 1,1-1,2 para evitar bucles de razonamiento, lo que sugiere riesgo de divagacion en generaciones largas.
- Limitacion de contexto efectivo: aunque la ventana maxima es de 40.960 tokens, el entrenamiento SFT se realizo con 4.096 tokens, por lo que el rendimiento mas alla de esa longitud no esta validado.
- Idiomas: no documentados; no se puede garantizar un buen rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base Qwen3 subyacente.
- Caveat de produccion: el modelo es un fine-tune experimental de un autor individual (reaperdoesntknow) con solo 1 like y 2.675 descargas en el momento de la consulta; no hay evaluaciones independientes ni benchmarks publicados, por lo que no se recomienda su uso en produccion critica sin validacion propia.
- La model card menciona "uncensored" en variantes hermanas de la coleccion, pero no en este modelo; no obstante, no hay evaluacion de seguridad documentada.
- El modelo genera cadenas de razonamiento largas por diseno, lo que incrementa el coste de tokens y la latencia en comparacion con un modelo instruct estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- DiStil-Qwen3-1.7B-uncensored: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- DistilQwen3-1.7B-uncensored: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Dataset longwriter-6k: https://huggingface.co/datasets/longwriter-6k
