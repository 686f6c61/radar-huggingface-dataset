# NGARiAI/qwen3.8-27B

## Resumen

NGARiAI/qwen3.8-27B es un repositorio de configuracion de despliegue (Modelfile y model card) para ejecutar un modelo instruct de la familia Qwen3.5 de 27.300 millones de parametros en hardware edge NVIDIA Jetson AGX Orin de 64 GB mediante Ollama, sin dependencia de la nube. El repositorio no redistribuye pesos: las ponderaciones se descargan del registro de Ollama bajo la etiqueta `qwen3.8:27b` con cuantizacion Q4_K_M y una huella en disco de aproximadamente 16 GB.

Su relevancia radica en el papel que ocupa dentro del stack de NGARi: el modelo de 27B actua como motor de I+D y profesor (teacher) para destilar modelos edge mas pequenos de 1,5B, generar datos sinteticos, entrenar uso de herramientas y actuar como juez LLM en procesos de DPO. La configuracion declara una ventana de contexto de 262.000 tokens y capacidades de generacion, tool calling, modo de razonamiento (etiquetas think) y vision.

La licencia declarada del repositorio es Apache 2.0, aunque la propia model card advierte de que esa licencia cubre el Modelfile y la documentacion, no los pesos, cuya licencia depende del publicador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles no disponibles) |
| Parametros totales | 27,3B |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras no disponibles |
| Idiomas soportados | Ingles (segun la model card); no disponible para otros idiomas |
| Licencia | Apache 2.0 (repositorio y configuracion); licencia de los pesos: no disponible, sujeta a los terminos del publicador original |
| Formato de pesos | GGUF (via registro de Ollama); no se incluyen pesos en el repositorio |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base, mas alla de identificarlo como un modelo instruct de la familia Qwen3.5 con 27,3B de parametros. No se especifican el numero de capas, la dimension oculta, el tipo de atencion ni si emplea mecanismos de mezcla de expertos.

Tampoco se documentan los datos de entrenamiento del modelo base: no hay cifras de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card si describe el uso del modelo como profesor en un pipeline de destilacion: genera trazas de razonamiento y logits para entrenar estudiantes de 1,5B, produce datos sinteticos de alta fidelidad, simula esquemas de herramientas y actua como juez para afinado por preferencias. Esta funcion de profesor no implica un entrenamiento especifico del modelo, sino un rol asignado en el flujo de trabajo de NGARi.

## Capacidades

- Generacion de texto en ingles con ventana de contexto de 262.000 tokens.
- Modo de razonamiento (etiquetas think) para tareas que requieren cadenas de pensamiento explicitas.
- Soporte de tool calling y function calling, con un modelo derivado (ngari-tool) que reporta un 100 % en evaluacion de formato de herramientas.
- Capacidades de vision declaradas en la model card.
- Uso como modelo profesor para destilacion de conocimiento hacia modelos edge mas pequenos.
- Generacion de datos sinteticos y simulacion de esquemas de herramientas.
- Evaluacion como juez LLM para puntuacion de salidas y afinado DPO.
- Ejecucion en modo air-gap verificado, sin llamadas a la nube durante la inferencia.

## Casos de uso

- Destilacion de modelos edge: el modelo actua como profesor generando trazas de razonamiento y logits que alimentan el entrenamiento de estudiantes de 1,5B, reduciendo la brecha de calidad entre modelos pequenos y grandes en despliegues con recursos limitados.
- Generacion de datos sinteticos: produce ejemplos de entrenamiento diversos y de alta fidelidad para cubrir dominios donde no hay datos etiquetados, aprovechando su contexto de 262K tokens para mantener coherencia en conjuntos extensos.
- Entrenamiento de uso de herramientas: simula esquemas, consultas y llamadas correctas para construir datasets de tool calling, con el modelo derivado ngari-tool alcanzando un 100 % en evaluacion de formato.
- Afinado por preferencias (DPO): puntua salidas de modelos estudiantes como juez LLM, generando pares de preferencia que reducen alucinaciones en los modelos finales.
- Especializacion soberana en entornos aislados: procesa datos privados locales en un nodo Orin de 64 GB con air-gap verificado y destila el conocimiento en modelos edge que preservan la privacidad.
- Asistente de razonamiento en produccion edge: con 262K tokens de contexto y modo de razonamiento, puede gestionar conversaciones largas o analisis de documentos extensos en hardware local sin conexion.
- Analisis multimodal local: las capacidades de vision declaradas permiten procesar imagenes en el mismo nodo edge, util en inspeccion industrial o documentacion tecnica en entornos sin red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento estimado: aproximadamente 16 GB con cuantizacion Q4_K_M.
- Hardware de referencia: NVIDIA Jetson AGX Orin de 64 GB (aarch64), validado por el autor.
- GPU consumer: no se especifican modelos concretos; una GPU con 16 GB o mas de VRAM (por ejemplo, RTX 4080/4090) seria suficiente para la cuantizacion Q4_K_M, aunque no esta verificado por el autor.
- Despliegue: Ollama como opcion documentada (`ollama run qwen3.8:27b`, con soporte de `--keepalive` para sesiones largas). Otras opciones como vLLM, llama.cpp o TGI no estan documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo un Modelfile y la model card. Los pesos se obtienen del registro de Ollama y su licencia no esta confirmada en esta ficha.
- La licencia Apache 2.0 del repositorio cubre la configuracion, no los pesos. Antes de uso comercial hay que verificar la licencia del modelo base en su origen.
- Idioma: la model card declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- No hay benchmarks publicados, por lo que el rendimiento real en tareas de razonamiento, codigo o matematicas no puede verificarse.
- La cuantizacion Q4_K_M introduce perdida de precision frente a pesos en BF16/FP16; el impacto en tareas sensibles no esta cuantificado.
- Riesgo de alucinacion: no documentado por el autor; como modelo instruct de gran tamano es esperable, pero no hay evaluaciones que lo midan.
- La ventana de 262K tokens esta declarada, pero no se documenta el rendimiento efectivo en contextos muy largos ni el consumo de memoria asociado.
- El modelo esta disenado para hardware edge aarch64; el soporte en otras plataformas no esta verificado por el autor.
- La model card advierte de que cualquier cifra sin registro asociado debe tratarse como un error; las cifras de esta ficha provienen directamente de la documentacion del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NGARiAI/qwen3.8-27B
- Modelo estudiante destilado: https://huggingface.co/NGARiAI/ngari-ft-distilled
- Datasets sinteticos: https://huggingface.co/NGARiAI/ngari-datasets
- Modelo de uso de herramientas: https://huggingface.co/NGARiAI/ngari-tool
- Kernel del sistema: https://github.com/NGARiAI/ns-bos-kernel
- Open Source Saturday: https://ngari.ai/open-source-saturday
- Coleccion Open Source Saturday: https://huggingface.co/collections/NGARiAI/open-source-saturday-6b0a5e2732568212b40439a4
