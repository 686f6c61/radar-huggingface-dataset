# vnillix/chefir-1-pro

## Resumen

Chefir-1-Pro es un ajuste fino (LoRA fusionado) del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario vnillix como buque insignia de la familia Chefir. Se presenta como un proyecto de humor y parodia cuyo objetivo no es el rendimiento de propósito general, sino la especialización en un universo ficticio propio (productos "Chefir", leyes de producción inventadas, personajes y un lenguaje de programación ficticio llamado iChefir#qwe). El modelo se entrenó mediante supervisión sobre el corpus vnillix/BredDialogs, unas 3.000 parejas de pregunta y respuesta multilingües.

Técnicamente hereda la arquitectura de Qwen3.5-2B: transformer causal híbrido con atención lineal combinada con atención completa cada cuatro capas, GQA con 8 cabezas de consulta y 2 de clave-valor, 24 capas y una ventana de contexto nativa de 262.144 tokens. El modelo incluye además un proyector multimodal en formato F16 (mmproj) que habilita entrada de imágenes en llama.cpp y LM Studio, por lo que el pipeline declarado es image-text-to-text.

Su relevancia es acotada: resulta interesante como caso de estudio de ajuste fino de bajo coste sobre un backbone reciente, de empaquetado GGUF con visión y de personalización extrema de estilo, más que como modelo de producción generalista. La model card advierte explícitamente que las cifras de mejora publicadas son medidas internas sobre tareas del dominio Chefir y no deben interpretarse como capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido (atención lineal + atención completa cada 4 capas), con codificador de visión |
| Parametros totales | 1.942.653.248 (según safetensors); la model card indica 2B y 2,27B incluyendo el codificador de visión |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | GGUF F16, Q8_0 y Q4_K_M; proyector multimodal F16 (mmproj) |
| Idiomas soportados | en, ru, zh, ko, ja, ar, fr, de, es (la model card del backbone declara 201 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 9,6 GB); safetensors para los pesos base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer causal con 24 capas que combina capas de atención lineal con capas de atención completa cada cuatro capas, usando GQA con 8 cabezas de consulta y 2 de clave-valor. El ajuste se realizó mediante LoRA posteriormente fusionado en los pesos base, sobre el dataset vnillix/BredDialogs, compuesto por aproximadamente 3.000 pares pregunta-respuesta multilingües centrados en el universo Chefir: productos ficticios, "leyes de producción", la licencia de cooperación Chefirnya, el reparto de personajes y la sintaxis del lenguaje inventado iChefir#qwe (declaración de variables con `chefir.bytilka`, salida con `chefir.visrat(@var)`, bucles con `chefirneo.govnokrat` y reglas de orden de importación y descarga de módulos).

No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; la model card solo indica supervisión fina (SFT). La innovación técnica destacable no está en el ajuste en sí, sino en el empaquetado: se distribuye un proyector multimodal F16 independiente que permite entrada de imágenes en llama.cpp y LM Studio, y se aprovecha la ventana de contexto nativa de 262.144 tokens del backbone. Las cifras de mejora frente a Chefir-1-Lite (+1957 % en generación de código, +407 % en escritura de texto, +43 % en la prueba de alucinación) son mediciones internas del dominio Chefir y no comparables con benchmarks estándar.

## Capacidades

- Generación de texto conversacional multi-turno con una persona muy marcada: gramática fluida y lógica absurda deliberada, con la frase de cierre característica "Drink Chefir and be healthy!" / "Пей чефир и будь здоров!".
- Conocimiento del dominio ficticio Chefir: gama de productos (Chefir X Nano/Micro/Mini/Long/Ultra/Ultimate, iChefir Xe/X/Pro/Ultra), leyes de producción, licencia Chefirnya y personajes (Kunigor, Lisik, Lysichka, Oslik ЫАЫК, Alberto, Golana, John Aternos).
- Generación de código en el lenguaje ficticio iChefir#qwe: declaración de variables, salida, bucles y reglas de importación y descarga de módulos.
- Entrada de imágenes a través del proyector mmproj F16 en llama.cpp y LM Studio (pipeline image-text-to-text).
- Capacidades multilingües en nueve idiomas declarados: inglés, ruso, chino, coreano, japonés, árabe, francés, alemán y español.
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Modo de razonamiento explícito (etiquetas think): no disponible (no se documenta).

## Casos de uso

- Demostraciones y prototipos de personajes conversacionales: el modelo mantiene una persona coherente y reconocible a lo largo de conversaciones multi-turno, con un registro y un cierre característicos, lo que lo hace adecuado para bots de entretenimiento o experiencias narrativas.
- Investigación sobre ajuste fino de estilo: sirve como caso reproducible de cómo un LoRA sobre un backbone de 2B puede imponer un vocabulario, una mitología y una sintaxis propias sin reentrenar desde cero.
- Generación de código para el lenguaje ficticio iChefir#qwe: útil en materiales didácticos o paródicos que necesiten ejemplos sintácticamente consistentes de declaración de variables, bucles y gestión de módulos.
- Pruebas de pipelines multimodales en local: al incluir un mmproj F16, permite validar flujos de imagen y texto en llama.cpp o LM Studio con un modelo pequeño que cabe en hardware de consumo.
- Evaluación de robustez frente a la alucinación controlada: el corpus BredDialogs está diseñado para producir respuestas confiadas y absurdas, lo que lo convierte en un banco de pruebas para detectar y medir alucinación en sistemas de filtrado.
- Experimentos de contexto largo: con 262.144 tokens nativos se pueden probar estrategias de recuperación y resumen sobre documentos extensos, aunque la calidad fuera del dominio Chefir no está garantizada.
- Localización multilingüe de contenido paródico: los nueve idiomas declarados permiten generar variantes del mismo material en ruso, chino, japonés, árabe, francés, alemán o español para campañas o demos.

## Benchmarks y rendimiento

La model card solo publica métricas internas del dominio Chefir, expresadas como mejora relativa frente a Chefir-1-Lite. No hay resultados de MMLU, HumanEval, GSM8K ni de ningún benchmark estándar.

| Tarea (interna, dominio Chefir) | Mejora relativa frente a Chefir-1-Lite |
|---|---|
| Generación de código | +1957 % |
| Escritura de texto | +407 % |
| Prueba de alucinación | +43 % |

El propio autor atribuye la brecha en generación de código a que el tier Lite usa un backbone Qwen3 de 0,6B que no maneja sintaxis estructurada con fiabilidad, mientras que el Pro se apoya en Qwen3.5-2B. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4,5 GB en Q4_K_M, unos 6,5 GB en Q8_0 y aproximadamente 9,5 GB en F16, a los que se suman unos pocos cientos de MB para el proyector mmproj F16.
- GPU recomendadas: cualquier GPU con 8 GB o más para Q4_K_M (RTX 3060 Ti, RTX 4060, RTX 4070); 12-16 GB para Q8_0 con contexto amplio; A100 o H100 solo si se necesita exprimir la ventana completa de 262.144 tokens.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más usando cuantización Q4_K_M; en F16 requiere 12-16 GB.
- Opciones de despliegue: llama.cpp y LM Studio (soporte nativo de GGUF y del mmproj), Ollama mediante importación del GGUF, y TGI o vLLM si se convierte a safetensors (el tag text-generation-inference está presente, pero no se documenta una receta oficial).
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Chefir-1-Pro | ~2B (1,94B en safetensors) | 262.144 | Apache 2.0 | Persona paródica y dominio ficticio, con visión | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B | 262.144 | Apache 2.0 | Modelo generalista multilingüe | Hugging Face |
| Chefir-1-Lite | ~0,6B | no disponible | no disponible | Versión ligera de la misma familia | Hugging Face |
| Un modelo generalista de 2-3B (p. ej. Qwen2.5-3B o Llama 3.2-3B) | 2-3B | 32K-128K | Apache 2.0 / licencia comunitaria | Asistente general, código y razonamiento | Hugging Face, Ollama, vLLM |

La comparación relevante es contra el propio backbone: Chefir-1-Pro no pretende superar a Qwen3.5-2B en tareas generales, sino especializarlo. Frente a un modelo generalista de tamaño similar, pierde en razonamiento y código real y gana en consistencia de persona y en conocimiento del dominio Chefir.

## Limitaciones y advertencias

- Es un proyecto de humor y parodia: todos los productos, recetas y leyes descritas son ficticios y la model card pide explícitamente no intentar preparar ni consumir nada de lo que el modelo describa.
- Riesgo de alucinación deliberada: el corpus de entrenamiento está diseñado para producir razonamiento "confiadamente absurdo", por lo que el modelo puede afirmar hechos falsos con total seguridad. No es apto para tareas de recuperación de información o asistencia factual.
- Las cifras de mejora (+1957 %, +407 %, +43 %) son mediciones internas del dominio Chefir y no indican capacidad general; no deben citarse como rendimiento en código o escritura reales.
- Sesgos conocidos: no documentados; no hay información sobre evaluación de sesgos ni de seguridad.
- Idiomas: aunque se declaran nueve idiomas y el backbone anuncia 201, no se especifica la calidad por idioma ni el volumen de datos de entrenamiento en cada uno; el ruso y el inglés parecen los mejor representados por el contenido del corpus.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-2B conviene revisar los términos del modelo base y del dataset BredDialogs antes de explotarlo en producción.
- Soporte de tool calling, agentes y modo de razonamiento no documentado; no asumir estas capacidades.
- El soporte de visión depende del proyector mmproj F16 y de llama.cpp o LM Studio; no se documenta su funcionamiento en vLLM o TGI.
- El modelo tiene 0 descargas y 2 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vnillix/chefir-1-pro
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset BredDialogs: https://huggingface.co/datasets/vnillix/BredDialogs
- Modelo predecesor Chefir-1-Lite: https://huggingface.co/vnillix/Chefir-1-Lite
