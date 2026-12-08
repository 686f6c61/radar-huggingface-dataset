# netprojects/Inkling-2-Mini-omp-adapted-MLX-4-8bit

## Resumen

Inkling-2-Mini-omp-adapted-MLX-4-8bit es una conversión a formato MLX con cuantización mixta de 4 y 8 bits del modelo multimodal Inkling-2-Mini, adaptado previamente por Harness Hub para el ecosistema Oh My Pi (omp). Lo publica el usuario netprojects y está pensado exclusivamente para inferencia en Apple Silicon mediante la librería mlx-vlm. El modelo original procede de thinkingmachines/Inkling-2-Mini y la adaptación intermedia de harness-hub/Inkling-2-Mini-omp-adapted.

El artefacto mantiene 26.388.641.280 parámetros en safetensors (aproximadamente 26,4 mil millones) y ocupa 20,2 GB en el repositorio. La pipeline declarada es image-text-to-text, por lo que cubre entrada de imagen y texto con salida de texto conversacional. Las 96 proyecciones de atención adaptadas se conservan en BF16 para preservar la fidelidad del adaptador, mientras que el resto de capas se reparten entre 4 y 8 bits.

La relevancia de esta ficha es doble: por un lado documenta un caso real de cuantización mixta sobre MLX para modelos multimodales de gran tamano en hardware de consumo Apple; por otro, advierte de que el autor solo valida un fixture local de generación visual y una prueba de dos turnos con API compatible con OpenAI, sin benchmarks ni verificación de compatibilidad con Oh My Pi. Es, por tanto, un artefacto experimental de despliegue, no un modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; pesos en formato MLX) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mixta 4 y 8 bits; 96 proyecciones de atención adaptadas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 20,2 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. La model card solo indica que se trata de una build de precisión mixta para Apple Silicon derivada del adaptador Oh My Pi de Harness Hub, fijado en el commit 606036379e8be58216e37fa27d6558baa010aa7c. Las 96 proyecciones de atención adaptadas se mantienen en BF16, lo que sugiere que el adaptador modifica esas capas y que el autor prioriza su fidelidad frente a la reducción de tamano.

El proceso de conversión conserva los pesos draft originales incluidos en el paquete, presumiblemente para decodificación especulativa, aunque el autor declara explícitamente que la decodificación especulativa no se probó en esta release. No hay datos sobre tokens de entrenamiento, composición del dataset, RLHF, DPO ni innovaciones de atención. La adaptación intermedia de Harness Hub tampoco detalla su metodología en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno, según la prueba de dos turnos con API compatible con OpenAI que el autor reporta.
- Entrada de imagen y texto (pipeline image-text-to-text), con generación de descripciones o respuestas condicionadas por imagen.
- Soporte de function calling y tool calling: el autor valida nombre de función, argumentos y continuación con resultado de herramienta.
- Integración con servidor mlx-vlm (python -m mlx_vlm.server), que expone una API compatible con OpenAI.
- Capacidades multilingües: no disponibles.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Prototipado local en Mac con Apple Silicon: el modelo se puede servir con mlx-vlm en un Mac Studio o MacBook Pro para experimentar con un multimodal de 26,4 mil millones de parámetros sin GPU dedicada, gracias a la cuantización mixta de 4 y 8 bits.
- Asistentes con entrada visual en escritorio: clasificación o descripción de capturas, diagramas o documentos escaneados en flujos locales donde la privacidad impide enviar imágenes a la nube.
- Agentes con tool calling en local: la validación de nombre de función, argumentos y continuación con resultado permite construir agentes que invoquen APIs locales o scripts del sistema mediante la API compatible con OpenAI.
- Evaluación de adaptadores Oh My Pi: el artefacto sirve para comparar el comportamiento del adaptador Harness Hub frente al modelo base en tareas de instrucción, siempre que se asuma la falta de benchmarks oficiales.
- Investigación en cuantización MLX: útil para estudiar el impacto de mantener 96 proyecciones de atención en BF16 frente a cuantizarlas, midiendo degradación en tareas visuales y de tool calling.
- Servicio interno de bajo volumen: con 20,2 GB de pesos y despliegue en un único nodo Apple, encaja en entornos de desarrollo o demos internas donde el throughput no es crítico.
- Base para decodificación especulativa: los pesos draft se conservan, por lo que un equipo puede experimentar con decodificación especulativa en MLX aunque el autor no la haya validado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta un fixture local de generación visual y una prueba de dos turnos con API compatible con OpenAI, y advierte explícitamente de que no constituyen un benchmark.

## Requisitos de hardware

- VRAM/unified memory estimada: al menos 20,2 GB solo para pesos; con overhead de mlx-vlm y caché KV conviene disponer de 24-32 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 en variantes Pro, Max o Ultra). No está pensado para GPU NVIDIA ni CUDA.
- Cabe en consumer: sí, en Mac con 32 GB o más de memoria unificada; en configuraciones de 24 GB el margen es muy ajustado.
- Despliegue: mlx-vlm 0.8.2 con `python -m mlx_vlm.server --host 127.0.0.1 --port 8000 --model /path/to/snapshot`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-omp-adapted-MLX-4-8bit | 26,4 B | no disponible | MLX safetensors | Apache 2.0 | Build experimental para Apple Silicon, sin benchmarks |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Modelo original multimodal del que deriva |
| harness-hub/Inkling-2-Mini-omp-adapted | no disponible | no disponible | no disponible | no disponible | Adaptador Oh My Pi intermedio |

No se dispone de datos de rendimiento ni de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría. Cualquier comparación con otros multimodales de tamano similar requeriría benchmarks que no se han publicado.

## Limitaciones y advertencias

- Artefacto experimental: el autor solo valida un fixture de generación visual y una prueba de tool calling de dos turnos; no hay evaluación sistemática.
- Sin benchmarks: no se puede inferir calidad relativa frente al modelo base ni frente a alternativas.
- Compatibilidad con Oh My Pi no verificada: el propio autor indica que la prueba no establece compatibilidad con el cliente Oh My Pi.
- Decodificación especulativa no probada pese a conservar los pesos draft; su uso puede dar resultados inesperados.
- Solo Apple Silicon y mlx-vlm: no hay soporte documentado para CUDA, vLLM, llama.cpp, Ollama o TGI, lo que limita el despliegue en producción convencional.
- Idiomas y contexto no documentados: no se puede garantizar cobertura multilingüe ni ventanas largas.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; deben asumirse los del modelo base y el adaptador.
- Licencia Apache 2.0 permite uso comercial, pero al ser una build experimental conviene validar el comportamiento antes de integrarla en producción.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la señal de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-omp-adapted-MLX-4-8bit
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador intermedio: https://huggingface.co/harness-hub/Inkling-2-Mini-omp-adapted
- Librería de inferencia: mlx-vlm 0.8.2 (no se proporciona URL en la información disponible)
