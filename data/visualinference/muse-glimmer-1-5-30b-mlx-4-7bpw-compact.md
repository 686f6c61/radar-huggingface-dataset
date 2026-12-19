# VisualInference/Muse-Glimmer-1.5-30B-MLX-4.7bpw-Compact

## Resumen

Muse-Glimmer-1.5-30B-MLX-4.7bpw-Compact es una conversion cuantizada en formato MLX de pesos mixtos del modelo multimodal Muse-Glimmer-1.5-30B, publicado por VisualInference a partir del checkpoint BF16 de Meta. El resultado es un paquete de aproximadamente 20 GB (16,22 GB de pesos de texto a 4,66 bits por peso, mas la torre de vision en BF16) orientado a inferencia local rapida en Apple Silicon, con soporte de entrada imagen-texto y de tool calling.

El modelo resuelve un problema concreto: ejecutar un modelo de 30B en memoria unificada de Mac con un equilibrio agresivo entre velocidad de decodificacion (23,77 tok/s en un M5 Max) y fidelidad respecto al modelo original (87,99 % de acuerdo top-1 en WikiText). Se distingue de otras cuantizaciones porque protege selectivamente las proyecciones de valor y salida mas sensibles, en lugar de aplicar una cuantizacion uniforme de 4 bits.

La relevancia actual reside en que permite flujos agente de multiples turnos y razonamiento visual en equipos de consumo Apple sin GPU dedicada, algo que con el checkpoint BF16 original no es viable en 32-36 GiB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de texto + torre de vision), arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 30B (segun el nombre del modelo base; recuento de parametros del repo sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens segun la configuracion upstream; capacidad probada no disponible (solo se han medido prompts de hasta 4.096 tokens) |
| Tipos de cuantizacion | MLX affine mixed-precision de 4 bits (4,66 bits/peso efectivos incluyendo overhead); torre de vision en BF16; no incluye los pesos INT4 destilados de Meta |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (libreria mlx, mlx-lm, mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B de Meta, un modelo multimodal de 30.000 millones de parametros con torre de texto y torre de vision. Esta publicacion no es un entrenamiento nuevo: es una conversion post-entrenamiento independiente del checkpoint BF16 (revision 4bc2b405) a precision mixta afine de MLX, manteniendo activaciones en BF16 y los pesos de vision originales. No incorpora los pesos INT4 destilados por Meta ni un modelo borrador para decodificacion especulativa.

La innovacion tecnica principal es el mapa de precision: en lugar de cuantizar uniformemente a 4 bits con grupo 64, se asignan mas bits a las proyecciones de valor y de salida, que son las mas sensibles a la cuantizacion. El efecto medido es una KL completa de 0,0747 (sonda corta) y 0,0972 (forma larga) frente a 0,1145 y 0,1013 de la cuantizacion uniforme de 4 bits. La perplexidad en WikiText es 6,925 frente a 7,120 del BF16, y el acuerdo top-1 en Metal es 89,51 % en 820 posiciones. No se detalla el numero de tokens de entrenamiento del modelo base ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento configurable (el template upstream usa `reasoning_effort`, por defecto xhigh).
- Entrada de imagen: pipeline image-text-to-text; la ruta de vision carga 3,844 GB adicionales de pesos y usa mlx-vlm 0.8.5 con un procesador especifico.
- Tool calling y function calling: el modelo usa marcado ATEM y formato de destinatario nativo; las llamadas se parsean y los argumentos se devuelven al template como diccionarios.
- Comportamiento agente multi-turno: 35 de 36 turnos estrictos superados en el conjunto de pruebas del autor, con sesiones de nueve turnos que incluyen busqueda sobre un indice local y escritura y prueba de codigo.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidad de matematicas y codigo: si, segun los ejemplos de la model card (calculo aritmetico y migracion de Python), sin benchmarks publicados.

## Casos de uso

- Asistente local en Mac con imagenes: el modelo acepta imagen y texto en un mismo turno, por lo que se puede usar para describir capturas, extraer informacion de documentos o responder preguntas sobre diagramas desde una aplicacion de escritorio en Apple Silicon, aprovechando que la torre de vision permanece en BF16 y no degrada la percepcion.
- Agente de codigo con herramientas: gracias al tool calling con marcado ATEM y a los 35/36 turnos de agente estrictos, encaja en flujos que leen ficheros, ejecutan pruebas y corrigen errores en varias iteraciones, con el cliente parseando los destinatarios del asistente.
- Automatizacion de tareas de investigacion con busqueda: las sesiones de agente del autor incluyen busqueda sobre un indice local de paginas sinteticas y resumenes congelados de la documentacion de Python, escenario replicable para asistentes de documentacion offline.
- Razonamiento aritmetico y calculo rapido: con `reasoning_effort="low"` y presupuesto de salida acotado, el modelo responde consultas numericas sencillas con baja latencia (primer token en 0,64 s para 512 tokens de prompt), adecuado para calculadoras conversacionales integradas.
- Chat multi-turno con contexto largo en local: la configuracion admite hasta 1.048.576 tokens, aunque solo se ha probado hasta 4.096; con 32 GiB o mas de memoria unificada se pueden mantener conversaciones largas con KV cache BF16, teniendo en cuenta la formula de memoria KV del autor.
- Prototipado de pipelines multimodales sin GPU: al no requerir CUDA, el modelo sirve para desarrollar y depurar adaptadores de chat, plantillas y parseo de tool calls en portatiles Apple antes de desplegar en servidores H200 con el modelo BF16.
- Evaluacion de cuantizaciones: el repositorio incluye scripts y resultados de comparacion entre las variantes de 4,7, 5,0 y 5,6 BPW, util para equipos que necesitan decidir el punto de equilibrio entre velocidad y fidelidad.

## Benchmarks y rendimiento

Rendimiento nativo medido en macOS 26.7.2 sobre Apple M5 Max de 36 GiB, batch uno, sin modelo borrador, KV cache en BF16, medianas de tres ensayos de 512 tokens y seis de 4.096 tokens:

| Tokens de prompt | Prefill (tok/s) | Decode (tok/s) | Primer token | Pico MLX |
|---:|---:|---:|---:|---:|
| 512 | 805 | 23,76 | 0,64 s | 15,61 GiB |
| 4.096 | 711 | 23,77 | 5,78 s | 15,75 GiB |

Fidelidad respecto al BF16 original:

| Medicion | Compact | Comparador |
|---|---:|---:|
| Acuerdo top-1 en Metal, 820 posiciones | 89,51 % | BF16 de Transformers como profesor |
| Cota inferior de KL en Metal, top 128 + cola | 0,0652 | BF16 de Transformers como profesor |
| Perplexidad WikiText, 8.192 predicciones | 6,925 | 7,120 BF16 |
| Acuerdo top-1 en WikiText | 87,99 % | BF16 de Transformers como profesor |
| KL completa corta, MLX CUDA empaquetado | 0,0747 | 0,1145 uniforme 4 bits, grupo 64 |
| KL completa larga, MLX dequantizado | 0,0972 | 0,1013 uniforme 4 bits, grupo 64 |

Comparativa entre variantes del mismo autor en el mismo M5 Max, con prompts de 4.096 tokens y batch uno:

| Release | Texto (GB) | Pico (GiB) | Prefill (tok/s) | Decode (tok/s) | Acuerdo Wiki | Turnos de agente |
|---|---:|---:|---:|---:|---:|---:|
| 4.7 BPW Compact | 16,22 | 15,75 | 711 | 23,77 | 87,99 % | 35/36 |
| 5.0 BPW Balanced | 17,27 | 16,73 | 588 | 22,97 | 93,03 % | 36/36 |
| 5.6 BPW Select | 19,58 | 18,89 | 676 | 19,83 | 94,09 % | 36/36 |

No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 32 GiB o mas para trabajar con holgura junto a otras aplicaciones; solo se ha probado en un M5 Max de 36 GiB.
- Pico de memoria MLX medido: 15,61-15,75 GiB para la ruta de texto; la ruta de imagen anade 3,844 GB de pesos.
- Memoria KV de texto a longitud L: aproximadamente `1024 x (39 x min(L, 2048) + 13 x L)` bytes antes de redondeos y buffers temporales.
- GPU: solo se ha validado en Apple Silicon (Metal). No hay datos de NVIDIA ni CUDA para esta variante; las pruebas de KL corta mencionan MLX CUDA como runtime de comparacion.
- Cabe en GPU de consumo Apple: si, en chips con 32 GiB o mas de memoria unificada (M5 Max probado). No aplica a GPU consumer NVIDIA con menos de 24 GB sin cuantizacion adicional.
- Despliegue: mlx-lm 0.32.2 para texto y mlx-vlm 0.8.5 para imagenes, con mlx 0.33.0, transformers 5.27.1 y Python 3.12. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: primer token en 0,64 s (512 tokens) y 5,78 s (4.096 tokens); decodificacion de 23,76-23,77 tok/s; prefill de 711-805 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-4.7bpw-Compact | 30B (cuantizado a 4,66 bits/peso) | 1.048.576 configurado, 4.096 probado | 23,77 tok/s decode, 87,99 % acuerdo WikiText | Apache-2.0 | Hugging Face, solo MLX |
| Muse-Glimmer-1.5-30B-MLX-5.0bpw-Balanced | 30B (5,0 bits/peso) | Igual | 22,97 tok/s, 93,03 % acuerdo, 36/36 agente | Apache-2.0 | Hugging Face, solo MLX |
| Muse-Glimmer-1.5-30B-MLX-5.6bpw-Select | 30B (5,6 bits/peso) | Igual | 19,83 tok/s, 94,09 % acuerdo, 36/36 agente | Apache-2.0 | Hugging Face, solo MLX |
| Muse-Glimmer-1.5-30B BF16 (base) | 30B | Igual | Referencia de fidelidad, sin datos de velocidad en la informacion | Licencia del modelo base no disponible | Hugging Face |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La calidad visual general y el video no estan verificados: solo se pasaron dos comprobaciones de humo con colores solidos (2/2), que unicamente ejercitan preprocesado, proyeccion y decodificacion.
- El limite de contexto de 1.048.576 tokens es una configuracion upstream, no una capacidad probada; las mediciones se limitan a 4.096 tokens.
- La perplexidad WikiText se evalua sobre un unico extracto contiguo, por lo que pequenas diferencias no implican mejora general.
- En la sonda corta la mejora de KL frente a la cuantizacion uniforme es mayor que en la forma larga; el control solo-KV tuvo menor KL en forma larga sobre ese extracto.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre evaluaciones de sesgo o tasas de alucinacion.
- El template upstream usa razonamiento xhigh por defecto; con presupuestos de salida pequenos puede no llegar a la respuesta final (el ejemplo lanza un error si no aparece el marcador de respuesta).
- Un endpoint de chat sin procesar puede exponer canales intermedios; hay que probar el adaptador del cliente antes de conectar herramientas reales y detener la generacion en los tokens 200008 o 200001.
- La licencia Apache-2.0 cubre esta conversion, pero la licencia y restricciones del modelo base no estan detalladas en la informacion; conviene verificarlas antes de uso comercial.
- La memoria KV crece de forma lineal con la longitud de contexto; con contextos largos en 32 GiB puede no haber margen.
- El repositorio tiene 0 descargas y 0 likes, y el recuento de parametros no esta verificado; el soporte de la comunidad es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-4.7bpw-Compact
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Variante 5.0 BPW Balanced: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-5.0bpw-Balanced
- Variante 5.6 BPW Select: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-5.6bpw-Select
- Comparativa completa: study/COMPARISON.md (en el repositorio)
- Metodos: study/METHODS.md (en el repositorio)
- Mapa de precision: study/results/compact-map.json (en el repositorio)
- Ejemplo de vision: study/vision_test.py (en el repositorio)
- Resultados de rendimiento: study/results/metal-compact.json, study/results/repeat-compact.json (en el repositorio)
- Puntuaciones nativas: study/results/native-compact.json (en el repositorio)
- WikiText por bloques de 2.048 tokens: study/results/wiki-compact.json (en el repositorio)
