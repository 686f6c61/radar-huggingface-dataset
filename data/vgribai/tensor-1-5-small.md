# VGribAI/Tensor-1.5-small

## Resumen

Tensor 1.5 small es un modelo de lenguaje conversacional de 50,26 millones de parametros desarrollado desde cero por VGribAI. Se trata de la primera entrega de la linea Tensor con un esquema de nomenclatura basado en version en lugar de tamano, y el primer modelo del autor entrenado exclusivamente en ingles y entregado como asistente final tras un proceso de ajuste supervisado (SFT), en lugar de como checkpoint base.

Arquitectura decoder-only de estilo Qwen2 con 12 capas, dimension oculta de 640, atencion GQA con 8 cabezas de consulta y 2 de clave/valor, y activacion SwiGLU. Emplea embeddings atados y un vocabulario propio de 4000 tokens BPE a nivel de byte. La ventana de contexto es de 512 tokens y la longitud de respuesta por defecto de 64 tokens.

Su relevancia practica radica en el objetivo de despliegue en hardware muy limitado: CPUs, portatiles antiguos, placas de un solo board y telefonos. No compite en capacidad de razonamiento o conocimiento factual, sino en fluidez conversacional y bajo coste de inferencia, con pesos fp32 en safetensors y una build GGUF en f16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only estilo Qwen2 (12 capas, hidden 640, GQA 8 query / 2 KV heads, SwiGLU) |
| Parametros totales | 50.264.960 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp32 (safetensors) y f16 (GGUF); no se documentan otras |
| Idiomas soportados | Ingles exclusivamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) y GGUF (f16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo Qwen2 con 12 capas, dimension oculta de 640 y atencion con grouped-query attention (8 cabezas de consulta y 2 de clave/valor), lo que reduce el coste de memoria del KV cache frente a atencion multi-cabeza completa. Usa SwiGLU como activacion y embeddings atados entre entrada y salida, lo que contribuye a mantener el recuento total en 50,26 millones de parametros. El tokenizador es un BPE a nivel de byte con vocabulario de 4000 tokens, entrenado especificamente para este modelo.

El autor indica que el modelo se entreno desde cero ("from-scratch") y que paso por un ajuste supervisado para comportarse como asistente conversacional, con formato de chat basado en etiquetas im_start/im_end y parada en el fin de turno del asistente. La model card no especifica el numero de tokens de preentrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat multi-turno.
- Respuestas cortas y resumenes breves dentro de la ventana de 512 tokens.
- Reescritura ligera de texto y parafraseo simple.
- Chit-chat y conversacion informal.
- Finalizacion autonoma del turno del asistente mediante tokens de parada (id 2 e id 0).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (vision, audio) ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles por diseno del tokenizador y del entrenamiento.

## Casos de uso

- Asistentes embebidos en placas de un solo board: el modelo cabe en memoria de dispositivos tipo Raspberry Pi y puede ofrecer respuestas conversacionales breves sin conexion a servicios externos, gracias a sus 50,26 M de parametros y su contexto de 512 tokens.
- Prototipado rapido de interfaces de chat: util para validar pipelines de conversacion, formato de mensajes y gestion de turnos antes de migrar a modelos mayores, ya que implementa un formato de chat completo con tokens de parada definidos.
- Generacion de respuestas cortas en aplicaciones moviles: con una build GGUF f16 y 64 tokens de respuesta por defecto, encaja en escenarios de latencia baja en telefonos y portatiles antiguos.
- Resumenes de fragmentos muy cortos: textos de una o dos frases que quepan holgadamente en los 512 tokens de contexto, con salida concisa.
- Reescritura y parafraseo de mensajes: normalizacion de texto en ingles para formularios, notificaciones o respuestas predefinidas.
- Educacion y demostraciones de LLM: modelo de tamano reducido para ensenar arquitectura transformer, tokenizacion BPE y ajuste supervisado en entornos con recursos limitados.
- Pruebas de integracion con transformers y llama.cpp: al publicar pesos en safetensors y GGUF, sirve para validar toolchains de despliegue en CPU antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye referencias a imagenes de benchmarks (bench.jpg, c+.jpg) pero no se proporcionan cifras numericas en el texto.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,2 GB en fp32 para los pesos (50,26 M de parametros), y alrededor de 0,1 GB en f16. El KV cache para 512 tokens con 2 cabezas KV y 12 capas es marginal.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el modelo esta pensado para ejecucion en CPU. Funciona en A100, H100, RTX 4090 y GPUs integradas sin problema, pero no las aprovecha.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo moderna e incluso en iGPU y CPUs sin aceleracion dedicada.
- Opciones de despliegue: transformers (safetensors fp32), llama.cpp y derivados (GGUF f16), potencialmente Ollama si se empaqueta el GGUF. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano, se espera inferencia en tiempo real en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Tensor 1.5 small | 50,26 M | 512 | Ingles | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | 494 M | 32.768 | Multilingue | Apache 2.0 | safetensors, GGUF |
| SmolLM2-135M | 135 M | 8.192 | Ingles (principalmente) | Apache 2.0 | safetensors, GGUF |
| TinyLlama-1.1B | 1,1 B | 2.048 | Multilingue | Apache 2.0 | safetensors, GGUF |

Tensor 1.5 small es aproximadamente entre 2,7 y 22 veces mas pequeno que las alternativas de la tabla, con una ventana de contexto muy inferior (512 frente a 2.048-32.768 tokens). Su ventaja es el consumo minimo de memoria y la posibilidad de ejecucion en hardware muy restringido; su desventaja es la ausencia de conocimiento factual fiable y de capacidades multilingues. Los datos de rendimiento comparado no estan disponibles.

## Limitaciones y advertencias

- Solo ingles: el tokenizador, el preentrenamiento y el ajuste se realizaron en ingles, por lo que no se espera un comportamiento correcto en otros idiomas.
- Contexto muy limitado: 512 tokens, insuficiente para documentos largos o conversaciones extensas.
- Longitud de respuesta por defecto de 64 tokens, que limita la profundidad de las respuestas.
- Sin conocimiento factual fiable: el autor advierte explicitamente que las respuestas deben tratarse como texto, no como hechos. Riesgo alto de alucinacion en preguntas factuales.
- Sin capacidad aritmetica ni de razonamiento largo, segun la propia model card.
- Sin memoria mas alla de la ventana de contexto actual.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado desde cero en ingles, es probable que herede sesgos del corpus, pero no se detallan.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no impone restricciones adicionales conocidas.
- Para produccion: no recomendado en tareas que requieran precision factual, cumplimiento normativo estricto o soporte multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/VGribAI/Tensor-1.5-small
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
