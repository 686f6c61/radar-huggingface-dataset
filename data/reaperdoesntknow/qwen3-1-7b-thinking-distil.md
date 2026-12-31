# reaperdoesntknow/Qwen3-1.7B-Thinking-Distil

## Resumen

Qwen3-1.7B-Thinking-Distil es un modelo de generacion de texto de 1,7B parametros efectivos desarrollado por Convergent Intelligence LLC (Research Division) y publicado por el usuario reaperdoesntknow en Hugging Face. Se trata de un Qwen3-1.7B afinado mediante SFT (supervised fine-tuning) con trazas de razonamiento extendido destiladas de Qwen3-30B-A3B-Thinking, el teacher de la familia Qwen3 que produce cadenas de pensamiento largas antes de responder.

El objetivo del modelo es trasladar a un tamano de 1,7B la capacidad de deliberacion extendida del teacher: razonamiento sobre incertidumbre, backtracking y reevaluacion antes de concluir. El entrenamiento se realizo con TRL (SFTTrainer) sobre el dataset longwriter-6k, con secuencias de hasta 4096 tokens, en precision BF16 y sobre NVIDIA H100. El modelo hereda la arquitectura Qwen3ForCausalLM con atencion GQA, 28 capas, hidden size 2048 y una ventana de contexto maxima de 40.960 tokens.

Es relevante porque propone una via sencilla (SFT directo, sin destilacion a nivel de logits) para obtener capacidades de razonamiento extendido en un modelo pequeno desplegable en hardware de consumo, con licencia Apache 2.0 y compatibilidad con transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal con GQA) |
| Parametros totales | ~2,03B (1,7B efectivos segun model card; 2.031.739.904 en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens (max position) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalles arquitectonicos adicionales: hidden size 2048, 28 capas, 16 cabezas de atencion Q y 8 KV (GQA), dimension de cabeza 128, intermediate size 6144, vocabulario de 151.936 tokens, activacion SiLU, precision BF16. Tamano del repositorio: 8,1 GB.

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3ForCausalLM, un transformer causal decoder-only con grouped-query attention (16 cabezas de query y 8 de key/value), 28 capas y dimension de cabeza 128. La ventana de contexto maxima es de 40.960 tokens, aunque el entrenamiento SFT se realizo con secuencias de hasta 4096 tokens.

El proceso de entrenamiento es una destilacion por SFT directo: el teacher es Qwen3-30B-A3B-Thinking, el student es Qwen3-1.7B, y el dataset es longwriter-6k, que contiene muestras de generacion larga que preservan cadenas de razonamiento extendidas. Se uso TRL (SFTTrainer) en BF16 sobre NVIDIA H100. El autor indica explicitamente que no se empleo destilacion a nivel de logits, sino SFT directo sobre trazas de pensamiento, porque la senal relevante esta en la estructura de la generacion (como el teacher aborda, reconsidera y resuelve un problema) y no solo en las probabilidades del token final. La model card tambien menciona datasets adicionales de CoT de ecuaciones diferenciales y algebra lineal (0xZee/dataset-CoT-Differential-Equations-636 y 0xZee/dataset-CoT-Linear-Algebra-667) en los metadatos del repositorio.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (apply_chat_template).
- Razonamiento extendido con etiquetas think heredadas del teacher Thinking: el modelo tiende a deliberar antes de responder.
- Razonamiento matematico y resolucion de problemas de algebra lineal y ecuaciones diferenciales (segun los datasets de CoT referenciados).
- Generacion de texto largo, dado que fue entrenado sobre longwriter-6k con secuencias de hasta 4096 tokens.
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el modo de razonamiento extendido es compatible con flujos multi-paso.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales: modo de razonamiento extendido (thinking), entrenamiento especifico para generacion larga.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de algebra lineal y ecuaciones diferenciales paso a paso, ya que fue afinado con datasets de chain-of-thought de esas areas y con trazas de deliberacion del teacher Thinking.
- Generacion de texto largo estructurado: gracias al entrenamiento sobre longwriter-6k con secuencias de 4096 tokens, es adecuado para redactar informes, articulos o documentacion extensa manteniendo coherencia en la cadena de razonamiento.
- Prototipado de asistentes conversacionales en local: con 1,7B parametros efectivos y licencia Apache 2.0, puede desplegarse en una GPU de consumo para pruebas de chatbots con razonamiento visible.
- Educacion y tutoria paso a paso: el modelo exhibe deliberacion antes de responder, lo que permite mostrar al estudiante el proceso de resolucion (con etiquetas think) en explicaciones de problemas tecnicos.
- Investigacion sobre destilacion de razonamiento: sirve como referencia reproducible de SFT directo desde un teacher Thinking de 30B-A3B a un student de 1,7B, util para estudiar la transferencia de cadenas de pensamiento.
- Evaluacion comparativa de variantes de destilacion: al formar parte de la coleccion DistilQwen (junto a TopologicalQwen, Coder-Distilled-SFT y variantes uncensored), permite comparar el efecto de distintas rutas de destilacion sobre el mismo modelo base.
- Generacion de codigo en pipelines ligeros: aunque no se documenta tool calling, el modelo puede integrarse en flujos de generacion de texto y scripts mediante transformers o text-generation-inference en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 4-5 GB para los pesos (~2,03B parametros) mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, aproximadamente 2,5-3 GB; en 4 bits, aproximadamente 1,5-2 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: el entrenamiento se realizo en NVIDIA H100; para inferencia son suficientes GPUs de consumo como RTX 3090, RTX 4090 o RTX 4070 Ti, e incluso GPUs con 8 GB en cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion, y en BF16 en tarjetas de 8-12 GB.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag text-generation-inference y endpoints_compatible); llama.cpp, Ollama o vLLM no se mencionan en la informacion disponible, aunque al ser un Qwen3 estandar en safetensors son compatibles con herramientas que conviertan a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Thinking-Distil | ~2,03B (1,7B efectivos) | 40.960 tokens | SFT directo desde teacher Thinking de 30B-A3B | Apache 2.0 | Hugging Face |
| TopologicalQwen | 1,7B | no disponible | Pipeline TKD completo (BV decomposition + DualMind) | no disponible en la informacion | Hugging Face (misma coleccion) |
| Qwen3-1.7B-Coder-Distilled-SFT | 1,7B | no disponible | Destilacion desde teacher Coder | no disponible en la informacion | Hugging Face (misma coleccion) |
| DiStil-Qwen3-1.7B-uncensored | 1,7B | no disponible | Destilacion DISC sin censura | no disponible en la informacion | Hugging Face (misma coleccion) |

Las alternativas de la misma coleccion difieren en la ruta de destilacion y en el objetivo (razonamiento extendido frente a precision estructural o resolucion jerarquica de problemas). No se dispone de datos de benchmarks para comparar rendimiento numerico entre ellas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo hereda los sesgos del modelo base Qwen3-1.7B y del teacher, no documentados en la model card.
- Riesgo de alucinacion: presente como en cualquier modelo de 1,7B; el autor recomienda repetition penalty de 1,1-1,2 para evitar bucles de razonamiento durante generaciones largas.
- Limitaciones de contexto: aunque la arquitectura soporta 40.960 tokens, el entrenamiento SFT se realizo con max sequence length de 4096, por lo que el rendimiento mas alla de esa longitud no esta garantizado.
- Limitaciones de idioma: los idiomas soportados no estan declarados; no hay garantia de calidad multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-1.7B y de los datasets utilizados.
- Caveats para produccion: el modelo no documenta soporte de tool calling ni function calling; la calidad de las trazas de razonamiento puede degradarse en tareas muy largas o fuera del dominio de entrenamiento (matematicas y generacion larga). El autor indica que este modelo prioriza razonamiento extendido frente a precision estructural de otras variantes de la coleccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Modelo base: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- TopologicalQwen (pipeline TKD completo): https://huggingface.co/reaperdoesntknow/TopologicalQwen
- DiStil-Qwen3-1.7B-uncensored: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- DistilQwen3-1.7B-uncensored: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Dataset longwriter-6k: https://huggingface.co/datasets/longwriter-6k
