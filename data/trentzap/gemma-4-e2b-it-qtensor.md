# trentzap/gemma-4-e2b-it-qtensor

## Resumen

ZeroFold QTensor Gemma 4 E2B-IT es una compilación cuantizada del modelo `google/gemma-4-E2B-it` de Google, distribuida por el desarrollador independiente trentzap bajo la marca ZeroFold. El objetivo declarado es reducir la huella de VRAM de los aproximadamente 9,3 GB en BF16 del modelo original hasta unos 6,35 GB estáticos, de modo que quepa sin paginación WDDM en GPUs de consumo y edge de 8 GB, preservando al mismo tiempo las rutas no lineales críticas en BF16 nativo.

La técnica empleada combina ASVD (Activation-Aware SVD) sobre las proyecciones `q_proj` y `o_proj` de 15 capas de atención de ventana deslizante, una tabla de embeddings por capa (PLE) comprimida a INT8 por filas, y la poda de las torres multimodales de visión y audio. El resultado es un artefacto de 6,8 GB en safetensors, con 4.582.628.643 parámetros reales, orientado a inferencia de texto y razonamiento en cadena de pensamiento en entornos con restricciones severas de memoria.

Es relevante ahora porque demuestra una vía de compresión determinista y sin entrenamiento (training-free) para llevar modelos de la familia Gemma a hardware de borde, con telemetría de VRAM publicada y checksum criptográfico. La ficha se basa exclusivamente en la información de la model card y los metadatos de Hugging Face; los benchmarks reportados son de subconjuntos pequeños y deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Gemma 4, con atención global completa y atención de ventana deslizante, MLP GeGLU, tabla PLE por capa; pesos comprimidos mediante ASVD e INT8 per-row |
| Parametros totales | 4.582.628.643 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona pasadas de 1.024 y 4.096 tokens, sin declarar la ventana máxima) |
| Tipos de cuantizacion | Pesos en 8 bits (INT8 per-row en tabla PLE), ASVD de rango r=448 en proyecciones q/o, capas front/tail y anclas de atención en BF16 nativo |
| Idiomas soportados | en |
| Licencia | qtensor-dual-license (propietaria, ZeroFold Australia Pty Ltd; enlace a zerofold.com.au) |
| Formato de pesos | safetensors (model.safetensors, 6.816.522.448 bytes), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y no se reentrena: la compilación es analítica y determinista. Sobre las 35 capas se preservan en BF16 nativo las capas frontales (L00–L07) y finales (L27–L34), así como las anclas de atención global completa (L04, L09, L14, L19, L24, L29, L34), para aislar la entrada de tokens y los logits finales del vocabulario. Los MLP GeGLU de las 35 capas se mantienen íntegros en BF16, evitando fugas de fase en las rutas de gating no lineal.

La compresión se concentra en el corredor intermedio: 15 capas de atención de ventana deslizante (índices 8, 10, 11, 12, 13, 15, 16, 17, 18, 20, 21, 22, 23, 25, 26) tienen `q_proj` y `o_proj` descompuestas mediante ASVD con rango r=448, reorganizadas como `proj_u -> proj_v`. La tabla PLE de forma [262144, 8960], que en BF16 ocuparía 4,69 GB, se comprime a aproximadamente 2,19 GB con cuantización INT8 por filas y desquantización a nivel de registro, con una SNR declarada de 38,12 dB (1,2 % de ruido). Las torres de visión y audio, inactivas en despliegue de texto, se eliminan. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO; se heredan del modelo base.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat (`apply_chat_template`).
- Razonamiento en cadena de pensamiento estructurado mediante etiquetas think y etiquetas answer, con instrucción de sistema para forzar el formato.
- Razonamiento matemático y lógico multi-paso (el autor reporta resultados en MATH-500 y BBH).
- Generación de código con validez sintáctica declarada del 100 % AST en LiveCodeBench.
- Decodificación determinista: los ejemplos usan `do_sample=False`, lo que favorece reproducibilidad.
- Ejecución 100 % en chip en GPUs de 8 GB sin paginación PCIe según la telemetría del autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible más allá del modo de razonamiento CoT.
- Capacidades multilingües: limitadas a inglés según los metadatos.
- Visión y audio: eliminados en esta compilación (torres podadas).

## Casos de uso

- Razonamiento matemático en el borde: el modelo puede resolver problemas aritméticos y algebraicos paso a paso dentro de etiquetas think, con la respuesta final aislada en etiquetas answer, lo que facilita el parseo automático en aplicaciones educativas o de cálculo asistido que corren en portátiles con GPU de 8 GB.
- Asistentes locales de resolución de problemas lógicos: gracias a su huella de 6,35 GB estáticos, se puede desplegar en un equipo de sobremesa con RTX 4060/4070 de 8 GB para tareas de razonamiento tipo BBH (expresiones booleanas, seguimiento de objetos) sin depender de la nube.
- Generación de código en entornos con privacidad estricta: al ejecutarse íntegramente en chip y producir código con validez AST declarada, encaja en pipelines de autocompletado o generación de fragmentos donde el código no puede salir de la máquina del desarrollador.
- Evaluación e investigación de técnicas de compresión: el artefacto sirve como referencia reproducible (checksum SHA-256 publicado) para comparar ASVD frente a otras cuantizaciones en modelos Gemma, midiendo perplejidad y throughput con la telemetría incluida.
- Prototipado de agentes de razonamiento en dispositivos edge: el modo CoT estructurado con etiquetas permite construir bucles de razonamiento parseables en hardware de bajo consumo, como mini-PC con GPU integrada o estaciones de trabajo modestas.
- Docencia y demostraciones offline: al no requerir SDK adicional (funciona con `transformers` estándar), se puede usar en aulas o talleres sin conectividad para ilustrar decodificación determinista y razonamiento paso a paso.
- Inferencia de baja latencia en producción embebida: con un throughput sostenido declarado de 20–24 TPS en RTX 5080, es apto para tareas interactivas de texto donde la latencia importa más que la calidad máxima absoluta.

## Benchmarks y rendimiento

| Benchmark | Alcance | Resultado | Notas |
|---|---|---|---|
| Big-Bench Hard (BBH) | 25 tareas, CoT de 4.096 tokens | 64,0 % Pass@1 (16/25) | 80,0 % (12/15) en boolean_expressions, tracking_shuffled_objects y temporal_sequences |
| MATH-500 (subconjunto) | 10 problemas | 60,0 % Pass@1 (6/10) | 100 % de acierto en cadenas de razonamiento completadas |
| ARC-Challenge (subconjunto) | 10 problemas | 60,0 % Pass@1 (6/10) | Falsificación explícita de distractores dentro de etiquetas think |
| LiveCodeBench | Cohorte | 100 % validez AST | Sin errores de sintaxis ni bucles de repetición degenerados |
| Perplejidad de lenguaje | — | 22,29 | Valor reportado por el autor |

Telemetría de VRAM y rendimiento medida por el autor en RTX 5080 (CC 12.0): huella estática de 6,352 GB, pico de 6,428 GB tanto en pasadas de 1.024 como de 4.096 tokens, delta de KV de +76 MB por cada 1.024 tokens y throughput sostenido de 20–24 TPS. No se ofrecen comparaciones con el modelo base ni con alternativas en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6,352 GB estáticos y 6,428 GB de pico dinámico según el autor; requiere una GPU de al menos 8 GB para operar con margen (1,572 GB de holgura declarada).
- GPU recomendadas: RTX 5080 (medición de referencia del autor); cualquier GPU de consumo con 8 GB o más (RTX 4060 Ti 8 GB, RTX 4070, RTX 3070) debería encajar según la telemetría, aunque no se aportan medidas en esos modelos.
- Cabe en GPU de consumo: sí, el diseño apunta explícitamente a GPUs de 8 GB y al modelo de memoria WDDM de Windows.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, `accelerate` con `device_map="auto"`, y el SDK propietario QTensor (`pip install git+https://github.com/Trentzap1/qtensor-engine.git`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors con código remoto personalizado sugiere que no son compatibles directamente.
- Latencia y throughput: 20–24 TPS sostenidos en RTX 5080 con decodificación determinista; no se publican latencias de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ZeroFold QTensor Gemma 4 E2B-IT | 4.582.628.643 | no disponible | qtensor-dual-license (propietaria) | Hugging Face, 0 descargas | Compilación ASVD/INT8 de Gemma 4 E2B-IT; 6,35 GB estáticos |
| google/gemma-4-E2B-it (base) | no disponible en la información | no disponible | licencia Gemma de Google | Hugging Face (modelo oficial) | Referencia BF16 de ~9,3 GB; capacidades multimodales completas |
| Otras cuantizaciones de Gemma 4 E2B-IT | no disponible | no disponible | según autor | no disponible | No se aportan datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks del modelo base ni de cuantizaciones alternativas en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base Gemma 4 E2B-IT, no evaluados por el autor.
- Riesgo de alucinación: no cuantificado; los benchmarks reportados usan subconjuntos muy pequeños (10 problemas en MATH-500 y ARC-Challenge), lo que limita la fiabilidad estadística de las cifras.
- Limitaciones de idioma: solo inglés según los metadatos; no hay evaluación multilingüe.
- Limitaciones de contexto: la ventana máxima no se declara; la telemetría solo cubre pasadas de hasta 4.096 tokens, y no se garantiza comportamiento estable más allá.
- Restricciones de licencia: licencia dual propietaria de ZeroFold Australia Pty Ltd (jurisdicción de Tasmania); el uso comercial requiere revisar los términos en zerofold.com.au, y además se deben respetar las condiciones de la licencia Gemma de Google sobre el modelo base.
- Código remoto: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en producción.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de la telemetría ni de los benchmarks.
- Capacidades eliminadas: sin visión ni audio; no apto para tareas multimodales.
- Formato no estándar: el pipeline de cuantización personalizado puede dificultar la integración con servidores de inferencia convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trentzap/gemma-4-e2b-it-qtensor
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- ZeroFold: https://zerofold.com.au/
- QTensor: https://qtensor.com.au/
- SDK QTensor (GitHub): https://github.com/Trentzap1/qtensor-engine
- Licencia: https://zerofold.com.au
