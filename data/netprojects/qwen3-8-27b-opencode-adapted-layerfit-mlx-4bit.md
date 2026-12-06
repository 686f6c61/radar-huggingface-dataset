# netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit

## Resumen

Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-opencode-adapted, una adaptacion del Qwen3.8-27B de Alibaba orientada a tareas de agente y generacion de codigo (integracion con OpenCode). La publica netprojects (Paris Michalas, NetProjects) mediante su tecnica propietaria LayerFit, que asigna presupuesto de bits de forma no uniforme por capa en lugar de aplicar la misma precision a toda la red. El resultado ocupa 16,5 GB en disco y esta pensado para Macs con 32 GB de memoria unificada.

El modelo conserva la torre de vision en bf16 (es multimodal image-text-to-text), mantiene una ventana de contexto de 262K tokens e incluye la cabeza de prediccion multi-token (MTP) del modelo original cuantizada a 8 bits, lo que permite decodificacion especulativa con el propio modelo como draft. La arquitectura subyacente es un transformer hibrido con bloques de atencion lineal (etiqueta qwen3_5), con 28.206.101.232 parametros reales segun safetensors.

Su relevancia practica es doble: por un lado demuestra que una cuantizacion informada por capas puede acercarse mas al modelo bf16 que una cuantizacion estandar del mismo tamano (94,0% frente a 92,5% de acuerdo top-1, y KL un 35% menor); por otro, empaqueta un modelo de 27B con vision, contexto largo y tool calling en el rango de memoria de un Mac de gama alta, usando herramientas estandar del ecosistema MLX (mlx-lm, mlx-vlm, LM Studio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal (familia qwen3_5), multimodal con torre de vision |
| Parametros totales | 28.206.101.232 (28,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 4 bits con receta LayerFit por capa (mixed precision); torre de vision en bf16; cabeza MTP en 8 bits. Existen builds 2, 2.5, 3, 6 y 8 bits del mismo modelo |
| Idiomas soportados | no disponible (la model card no detalla la lista; el harness de evaluacion incluye ingles, otros idiomas, codigo, tool calls y matematicas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5 con atencion hibrida: la model card y las etiquetas mencionan bloques de atencion lineal junto a atencion estandar, y LayerFit mide por separado cada MLP, bloque de atencion, bloque de atencion lineal, los embeddings y la cabeza de salida. Incluye una torre de vision (pipeline image-text-to-text) y una cabeza de prediccion multi-token (MTP) que actua como modelo draft para decodificacion especulativa. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

La innovacion de esta publicacion no esta en el entrenamiento sino en la cuantizacion. LayerFit mide la degradacion de cada componente del modelo a baja precision y reparte un presupuesto de bits fijo donde mas ayuda, en lugar de aplicar 4 bits uniformes. Segun la model card, con el mismo tamano y el mismo test, LayerFit 4-bit alcanza un 94,0% de acuerdo top-1 con bf16 frente al 92,5% de la cuantizacion estandar de 4 bits, y reduce la divergencia KL de 0,0357 a 0,0232 (un 35% menos). La receta exacta de bits por capa se publica en `layerfit-recipe.json`. El modelo base, a su vez, es una adaptacion de harness-hub de Qwen3.8-27B para el flujo de trabajo de OpenCode (agente de codigo), de ahi las etiquetas agent, coding y harness-adapter.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, con modo de pensamiento (thinking) activable; la model card reporta 2/2 en sus pruebas de thinking.
- Generacion de codigo y tareas de agente de programacion, al estar adaptado para OpenCode; la model card reporta 3/3 en tool call y coding.
- Tool calling y function calling, con pruebas superadas en el harness del autor.
- Razonamiento matematico basico: 45/50 en GSM8K-50 con thinking desactivado.
- Entrada de imagen (image-text-to-text) con torre de vision conservada en bf16; la prueba de entrada de imagen pasa.
- Decodificacion especulativa mediante la cabeza MTP incluida en 8 bits, usando el propio modelo como draft.
- Capacidades multilingues: no detalladas en la model card; el harness de evaluacion incluye pasajes en ingles y otros idiomas, pero no se especifica la cobertura.

## Casos de uso

- Asistente de programacion en local sobre Apple Silicon: el modelo esta adaptado para OpenCode y soporta tool calling, por lo que puede integrarse en un flujo de agente que lee ficheros, ejecuta comandos y aplica parches en el editor, sin salir del Mac.
- Agente de codigo en pipelines de CI/CD: con 262K de contexto puede recibir el arbol de un repositorio, los diffs y los logs de un build en una sola ventana y proponer correcciones o revisiones automatizadas.
- Revision de codigo asistida por imagen: al aceptar entrada de imagen, puede procesar capturas de errores, diagramas de arquitectura o mockups de interfaz junto con el codigo relevante para generar explicaciones o cambios.
- Analisis de documentos largos con contexto extendido: los 262K tokens permiten resumir o extraer informacion de contratos, informes o transcripciones extensas en una sola pasada, con la ventaja de que la cuantizacion LayerFit limita la perdida de fidelidad frente a bf16.
- Prototipado de agentes multimodales en un portatil: investigadores pueden montar experimentos de razonamiento multi-paso con vision y herramientas en un Mac de 32 GB usando mlx-vlm, sin depender de GPUs en la nube.
- Atencion al cliente o asistentes tecnicos multi-turno: el contexto largo y el soporte de tool calling permiten mantener conversaciones con historial extenso y consultar sistemas externos (estado de pedidos, bases de conocimiento) mediante funciones.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica la receta LayerFit y los numeros de acuerdo top-1 y KL, lo que lo convierte en un caso de referencia para comparar cuantizacion uniforme frente a informada por capas.

## Benchmarks y rendimiento

Datos publicados en la model card (harness propio del autor, no benchmarks oficiales del modelo base):

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 45/50 |
| Tool call y coding | 3/3 (pass) |
| Thinking | 2/2 (pass) |
| Entrada de imagen | pass |

| Comparativa de cuantizacion (mismo tamano, mismo test) | Acuerdo top-1 con bf16 | Error (KL) |
|---|---|---|
| 4 bits estandar (mismos bits en cada capa) | 92,5% | 0,0357 |
| LayerFit 4 bits | 94,0% | 0,0232 (35% menor) |

No se han publicado resultados de MMLU, HumanEval u otros benchmarks estandar en la informacion disponible; la model card remite a la card del modelo base para los resultados del publicador original.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,5 GB de pesos en disco; la model card recomienda un Mac de 32 GB, dejando margen para macOS y prompts largos (el autor calcula que la descarga debe ser como maximo el 60% de la memoria).
- GPU recomendadas: Apple Silicon con 32 GB de memoria unificada (serie M con esa configuracion). Para 16 GB existen los builds de 2 bits (9,1 GB, solo texto) y 2,5 bits (11,5 GB); para 24 GB el de 3 bits (13,1 GB); para 48 GB o mas, los de 6 y 8 bits.
- Cabe en GPU de consumo: si, en Macs de 32 GB o mas; no esta pensado para GPUs NVIDIA consumer, ya que el formato es MLX.
- Opciones de despliegue: mlx-lm (texto), mlx-vlm (texto e imagen) y LM Studio, al ser formato MLX estandar. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa con la cabeza MTP puede acelerar la generacion, pero no se publican cifras. El autor sugiere, en modo stretch para 16 GB, ampliar el limite de memoria GPU con `sudo sysctl iogpu.wired_limit_mb=12800`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (LayerFit MLX 4-bit) | 28,2B | 262K | 4 bits mixta, MLX, vision bf16, MTP 8 bits | Apache-2.0 | 16,5 GB, orientado a Mac 32 GB |
| Mismo modelo, MLX 4-bit estandar (referencia del autor) | 28,2B | 262K | 4 bits uniforme, MLX | Apache-2.0 | 92,5% acuerdo top-1 y KL 0,0357 frente a 94,0% y 0,0232 de LayerFit |
| Mismo modelo, LayerFit MLX 6-bit / 8-bit | 28,2B | 262K | 6 u 8 bits, MLX | Apache-2.0 | Para 48 GB o mas; el autor indica que LayerFit aporta poco a partir de 6 bits |
| Modelo base harness-hub/Qwen3.8-27B-opencode-adapted | 27B (nominal) | no disponible en la informacion | bf16 (referencia) | Apache-2.0 | Referencia de calidad; requiere mucha mas memoria |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: incluso con LayerFit, el acuerdo top-1 con bf16 es del 94,0%, por lo que hay un 6% de casos en los que la prediccion difiere del modelo original.
- Todos los benchmarks citados (GSM8K-50, tool call, thinking, imagen) son pruebas internas del autor con muestras pequenas (50 preguntas, 3 y 2 casos), no evaluaciones estandarizadas; deben tomarse como indicios, no como garantias.
- No se detalla la lista de idiomas soportados ni el comportamiento fuera del ingles; el rendimiento multilingue es incierto.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la informacion disponible; en tareas de codigo y tool calling conviene validar las acciones del agente antes de ejecutarlas.
- Sesgos conocidos: no disponibles en la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE; LayerFit es una marca registrada de NetProjects y el autor declara no estar afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub.
- Dependencia de hardware: el formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin conversion.
- El modelo base es una adaptacion de terceros (harness-hub) sobre Qwen3.8-27B, por lo que hereda cualquier limitacion de esa adaptacion, no documentada aqui.
- En Macs de 16 GB solo hay builds de 2 y 2,5 bits (el de 2 bits es solo texto), con mayor degradacion esperada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Build 2 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2bit
- Build 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2.5bit
- Build 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit
- Build 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
