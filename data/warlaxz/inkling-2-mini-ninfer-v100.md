# WarlaxZ/Inkling-2-Mini-NInfer-V100

## Resumen

Inkling-2-Mini-NInfer-V100 es un artefacto de inferencia empaquetado por WarlaxZ para el motor NInfer, derivado del modelo base Inkling-2-Mini de Thinking Machines. No es un checkpoint original ni una distribución estándar de pesos: es la conversión del GGUF UD-Q8_K_XL de Unsloth al contenedor propietario `.ninfer`, sin recuantizar, e incluye además el drafter especulativo DSpark del propio modelo y la torre de visión, todo en un único fichero de aproximadamente 23,9 GB.

El modelo base es un transformer de mezcla de expertos (MoE) con mecanismo de bucle: 26.200 millones de parámetros totales, 3.400 millones activos por pasada de capa y 5.400 millones por token, con 24 capas de decodificador de las cuales las capas 6-17 se ejecutan tres veces por token (48 visitas de capa en total). Soporta entrada de texto e imagen (pipeline `image-text-to-text`) y está pensado para despliegue en una sola GPU Tesla V100 de 32 GB (`sm_70`) o una RTX 3090 de 24 GB (`sm_86`), lo que lo hace relevante para quienes quieren servir un modelo multimodal de razonable tamaño en hardware de una sola tarjeta sin recurrir a clústeres.

La relevancia de este artefacto es fundamentalmente de ingeniería: demuestra que un MoE multimodal de 26B con contexto de 262.144 tokens puede correr en una V100 con cuantización INT8 del KV cache y decodificación especulativa, alcanzando velocidades medidas de 112,5 tok/s con DSpark y 79,8 tok/s sin él a 200 W. Está publicado bajo licencia Apache 2.0, aunque su uso requiere obligatoriamente los ejecutables de NInfer.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (looped MoE), sin RoPE, con atención de sumideros por cabeza y convoluciones cortas |
| Parámetros totales | 26,2B |
| Parámetros activos | 3,4B por pasada de capa; 5,4B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | Pesos del GGUF UD-Q8_K_XL preservados sin recuantizar; expertos de capas 0-19 en NVFP4, capas 20-23 en BF16; KV cache INT8 en las pruebas reportadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.ninfer` (no es safetensors ni GGUF; derivado de GGUF) |
| Tamaño del repositorio | 23,9 GB |
| Hidden size | 2.304 |
| Vocabulario | 200.058 tokens |
| Capas del decodificador | 24 (capas 6-17 ejecutadas 3 veces, 48 visitas por token) |
| Expertos enrutados | 128, top-8 con enrutamiento sigmoide y SwiGLU con softcap |
| Controlador de bucle | Rank-64, con residuales de atención de profundidad sobre bloques de 6 capas |
| Posición | Bias relativo aprendido (extensión 1024), sin RoPE |
| Drafter especulativo | DSpark, 3 capas, block size 8, Q8_0 en proyecciones y BF16 en cabeza Markov |
| Hardware objetivo | Tesla V100 32 GB (`sm_70`, Linux, compilado desde fuente) o RTX 3090 24 GB (`sm_86`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina un transformer MoE con un esquema de ejecución en bucle: de las 24 capas del decodificador, las capas 6 a 17 se recorren tres veces por token, cada visita con su propio estado KV y de convolución, gobernadas por un controlador de bucle de rango 64 y con residuales de atención de profundidad sobre bloques de 6 capas. El modelo prescinde de RoPE y usa en su lugar un bias de posición relativo aprendido con extensión 1024, acompañado de sumideros de atención por cabeza, clipping L2 de q, k y r, y convoluciones cortas de 4 taps. El MoE tiene 128 expertos enrutados con top-8, enrutamiento sigmoide y SwiGLU con softcap, y un logit softcap de 30.

En cuanto al entrenamiento, la información proporcionada no detalla el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí se documenta es la existencia del drafter DSpark, un modelo de 3 capas entrenado junto al modelo principal con tamaño de bloque 8, que reutiliza los embeddings y la LM head del modelo objetivo. La innovación técnica más destacable del artefacto es precisamente la integración de ese drafter con garantía de equivalencia: según el autor, la especulación DSpark no altera la respuesta, de modo que la salida greedy coincide con la decodificación greedy simple y las peticiones con muestreo extraen los mismos tokens que el muestreo simple con la misma semilla, a diferencia de lo que ocurre con el drafter en llama.cpp según las notas de Unsloth.

## Capacidades

- Generación de texto conversacional multi-turno, con ventana de contexto de 262.144 tokens.
- Comprensión de imágenes junto con texto (pipeline `image-text-to-text`); no admite entrada de vídeo.
- Razonamiento de varios pasos y matemáticas, con rendimiento medido específicamente en tareas de matemáticas (120,7 tok/s a 250 W).
- Decodificación especulativa integrada mediante DSpark, que acelera la generación sin alterar la salida.
- Ejecución de un MoE de 26B con 5,4B parámetros activos por token, lo que reduce el coste computacional frente a un modelo denso del mismo tamaño.
- API compatible con OpenAI y Anthropic a través del motor NInfer, lo que permite conectar herramientas como Claude Code, Codex, Cursor o Cline.
- Soporte de contexto largo con KV cache en INT8.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo acepta texto e imágenes y mantiene conversaciones multi-turno con hasta 262.144 tokens de contexto, adecuado para despliegues privados donde no se quiere enviar datos a APIs externas.
- Análisis de documentos con imágenes: gracias a la torre de visión y al contexto largo, se pueden procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales extensas en una sola petición.
- Sustitución de API de OpenAI o Anthropic en herramientas de desarrollo: NInfer expone APIs compatibles, de modo que Claude Code, Cursor, Cline o Codex pueden apuntar a la GPU propia, útil para equipos que quieren control de costes y privacidad.
- Razonamiento matemático y resolución de problemas: las pruebas del autor miden throughput específicamente en tareas de matemáticas (120,7 tok/s a 250 W), lo que lo hace viable para generación de soluciones paso a paso en entornos educativos o de investigación.
- Servicio de inferencia en hardware legacy: la V100 de 32 GB es una tarjeta ampliamente disponible en centros de datos y segunda mano; este artefacto permite reutilizarla para servir un MoE multimodal moderno sin migrar a H100 o A100.
- Prototipado de agentes con contexto largo: la ventana de 262K tokens permite mantener historiales de agente extensos con trazas de herramientas, documentos y observaciones intermedias sin truncar.
- Investigación en decodificación especulativa: al incluir el drafter DSpark y documentar la equivalencia de salida con decodificación greedy, sirve como banco de pruebas reproducible para estudiar aceleración especulativa en MoE.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de throughput del autor sobre una Tesla V100 32 GB, no resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.), que no se han publicado en la información disponible.

| Métrica | Valor | Condiciones |
|---|---|---|
| Generación con DSpark | 112,5 tok/s | 200 W, 12 chats, contexto completo de 262.144 tokens con imágenes y KV INT8 |
| Generación sin drafter | 79,8 tok/s | 200 W, mismas condiciones |
| Generación en matemáticas | 120,7 tok/s | 250 W |
| Prefill a 8K | 2.727 tok/s | `--prefill-chunk 8192` |
| Prefill a 8K (chunk por defecto) | 2.170 tok/s | chunk por defecto |
| Prefill con DSpark e imágenes | 2.125 tok/s | contexto completo de 262.144 tokens |
| Referencia externa (puerto de Csavoldi sobre Lapilli) | 69 tok/s sin drafter; 850 tok/s de lectura de prompt | máquina y prompts distintos |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el repositorio ocupa 23,9 GB, por lo que encaja en una Tesla V100 de 32 GB o una RTX 3090 de 24 GB; el KV cache en INT8 a contexto completo de 262.144 tokens consume memoria adicional que el autor no cuantifica explícitamente.
- GPU recomendadas: Tesla V100 32 GB (`sm_70`, Linux, compilación desde fuente) y RTX 3090 24 GB (`sm_86`, con binarios precompilados para Windows y Linux).
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB; no se documenta soporte para otras tarjetas de consumo.
- Despliegue: exclusivamente mediante NInfer (motor C++/CUDA); no es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: 112,5 tok/s con DSpark y 79,8 tok/s sin él a 200 W en V100; 2.727 tok/s de prefill a 8K con chunk de 8192.
- Requisitos de software: el artefacto necesita los ejecutables de NInfer; en V100 requiere compilación desde fuente en Linux.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-NInfer-V100 (este) | 26,2B totales / 5,4B por token | 262.144 | Apache 2.0 | Solo NInfer, V100 o RTX 3090 | Incluye drafter DSpark y torre de visión; 112,5 tok/s en V100 |
| Inkling-2-Mini (base, Thinking Machines) | 26,2B totales / 5,4B por token | 262.144 | no disponible | Ecosistema estándar (Transformers, GGUF, etc.) | Checkpoint original; sin las optimizaciones de NInfer |
| Inkling-2-Mini UD-Q8_K_XL (Unsloth, GGUF) | 26,2B totales / 5,4B por token | 262.144 | Apache 2.0 (según este repo) | llama.cpp y derivados | Fuente de la conversión; su drafter no garantiza salida bit-idéntica en greedy según las notas citadas |
| Puerto de Csavoldi sobre Lapilli (V100) | 26,2B totales / 5,4B por token | no disponible | no disponible | Lapilli, V100 | 69 tok/s sin drafter y 850 tok/s de lectura de prompt en otra máquina |

## Limitaciones y advertencias

- El artefacto solo funciona con los ejecutables de NInfer; no es un checkpoint de Transformers ni un GGUF estándar, lo que limita la portabilidad y crea dependencia de un motor mantenido por un único proyecto.
- El soporte de hardware está restringido a Tesla V100 32 GB y RTX 3090 24 GB; otras GPU no están documentadas.
- En V100 requiere compilación desde fuente en Linux, lo que añade fricción operativa frente a binarios precompilados.
- La información sobre idiomas soportados no está disponible, por lo que no se puede garantizar calidad multilingüe en producción.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.), solo mediciones de throughput; la evaluación de capacidades reales queda pendiente.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan medidas específicas de mitigación.
- Sesgos conocidos: no disponible en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del motor NInfer (con su propia licencia en el repositorio GitHub) debe verificarse por separado antes de un despliegue comercial.
- El modelo no admite entrada de vídeo.
- El contexto de 262.144 tokens con KV cache INT8 puede consumir VRAM significativa adicional sobre los 23,9 GB del fichero, especialmente en la RTX 3090 de 24 GB.
- Las cifras de rendimiento provienen del autor del artefacto y no han sido replicadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/WarlaxZ/Inkling-2-Mini-NInfer-V100
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Model card del modelo base: https://thinkingmachines.ai/model-card/inkling-2-mini/
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Motor NInfer (GitHub): https://github.com/ashalliants/ninfer-3090
- Guía de compilación para V100: https://github.com/ashalliants/ninfer-3090/blob/master/docs/tesla-v100.md
- Releases de NInfer: https://github.com/ashalliants/ninfer-3090/releases/latest
- Issues de NInfer: https://github.com/ashalliants/ninfer-3090/issues
- Informe del puerto de Csavoldi sobre Lapilli: https://github.com/chris83-dev/lapilli-v100/blob/f9b7dd093a9ff018bc68f177f81a1d27d3ffec91/docs/community/inkling2-mini.md
