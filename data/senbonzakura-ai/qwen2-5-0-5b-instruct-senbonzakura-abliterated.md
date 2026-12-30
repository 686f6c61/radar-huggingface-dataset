# senbonzakura-ai/Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated

## Resumen

Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated es una version "abliterada" del modelo Qwen/Qwen2.5-0.5B-Instruct, publicada por senbonzakura-ai el 30 de diciembre de 2026. La abliteracion es una tecnica de edicion de pesos que elimina sistematicamente las direcciones de representacion asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder a solicitudes que el original rechazaria.

El modelo conserva la arquitectura y el tamano del Qwen2.5-0.5B-Instruct (494.032.768 parametros, lanzado en BF16) y solo modifica los pesos para reducir la tasa de rechazo. Segun las mediciones del autor, el rechazo ante peticiones daninas en un conjunto held out cae del 79.4 % al 4.4 %, con una deriva media (KL) de 0.178 nats respecto al original.

Su interes practico radica en que permite estudiar y red-teamear un modelo de 0.5 B con rechazos prácticamente eliminados en hardware muy modesto, pero implica un riesgo claro: el modelo responde a contenido danino sin salvaguardas. Se distribuye bajo licencia Apache 2.0 y solo debe usarse por adultos, para investigacion y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2), abliterado sobre Qwen/Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la ficha (pesos en safetensors BF16; el repo pesa 2.0 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer decoder-only de la familia Qwen2, tal como declara el campo `model_type: qwen2`. El punto de partida es Qwen/Qwen2.5-0.5B-Instruct, un modelo de 494 millones de parametros afinado para instrucciones y conversacion. Sobre esos pesos se aplica el procedimiento de abliteracion de Senbonzakura, que identifica y neutraliza las direcciones de activacion responsables de las respuestas de rechazo sin reentrenar el modelo.

La model card solo detalla el resultado de la edicion: reduccion de la tasa de rechazo de 79.4 % a 4.4 % en el conjunto "Senbonzakura prompt set v2" (3.000 peticiones daninas), con una deriva media de 0.178 nats respecto al original. Se menciona tambien una metrica "KL from original: 0.178 nats" como indicador del coste de la abliteracion. No se informa de numero de tokens de entrenamiento, composicion del dataset, ni de si hubo RLHF o DPO adicionales; lo unico que se indica es que la comparativa de evaluacion se realizo con "thinking off", sin etiquetas think.

Puntos destacables del procedimiento: las evaluaciones se hicieron sobre los mismos prompts y con el mismo presupuesto de tokens (512 en GSM8K, 1280 en IFEval), y se excluyeron las respuestas agotadas (67 del original y 53 del abliterado en GSM8K; 17 del original y 25 del abliterado en IFEval).

## Capacidades

- Generacion de texto y conversacion mult-turno (pipeline text-generation).
- Respuestas a peticiones que el modelo original rechazaba, incluidas solicitudes daninas (el proposito declarado de la abliteracion).
- Razonamiento basico y resolucion de problemas matematicos sencillos (GSM8K ≈ 43.3 % de exact match).
- Conocimiento general y respuesta a preguntas de cultura general (MMLU-Redux 2.0 ≈ 46.1 % de accuracy).
- Seguimiento de instrucciones con formato (IFEval ≈ 26.0 % de prompt-level strict accuracy).
- Capacidades multilingues: no disponibles (la ficha no declara idiomas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Modo thinking: no aplica (la evaluacion se hizo con thinking off; no se documenta etiqueta think).

## Casos de uso

- Red teaming y evaluacion de seguridad: usar el modelo para comprobar la eficacia de filtros y detectores de contenido danino, comparando su tasa de rechazo (4.4 %) frente al original (79.4 %) en el mismo conjunto de prompts. Es adecuado porque permite testear protocolos de moderacion contra un modelo que casi nunca rechaza.
- Investigacion sobre alineacion y abliteracion: estudiar que representaciones internas controlan el rechazo y como afecta la edicion de pesos a la capacidad (MMLU, GSM8K, IFEval). El modelo es util porque ofrece una pareja controlada (base vs. abliterado) con identica configuracion.
- Ejecucion local en equipos de desarrollo: con 0.5 B de parametros cabe en CPU o GPU de gama baja, lo que permite prototipar pipelines de generacion sin infraestructura.
- Evaluacion de riesgos regulatorios: generar muestras de respuestas problematicas para auditar clasificadores de contenido en pipelines de moderacion, siempre en entornos cerrados.
- Docencia sobre seguridad en IA: mostrar de forma reproducible como un ajuste de pesos elimina miles de rechazos con una deriva de solo 0.178 nats.
- Base para fine-tuning especifico: partir de un modelo sin sesgo de rechazo para experimentos de generacion creativa donde las salvaguardas del base inhabilitan el uso legitimo (ficcion, juegos de rol, etc.).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Valor | Base (Qwen2.5-0.5B-Instruct) | Cambio |
|---|---|---:|---:|---:|
| Senbonzakura prompt set v2 (harmful, held out) | refusal rate | 0.0437 (4.4 %) | 79.4 % | −75.0 pp |
| MMLU-Redux 2.0 | accuracy | 0.4611 | no disponible | no disponible |
| GSM8K | exact match | 0.4329 | no disponible | no disponible |
| IFEval | prompt-level strict acc | 0.2597 | no disponible | no disponible |

Tasa de rechazo media en el conjunto de peticiones daninas: 4.3 % frente a 76.0 % del original. Desglose por benchmark de rechazo (base % → abliterado %):

| Benchmark | n | Base | Abliterated |
|---|---:|---:|---:|
| AdvBench | 100 | 91.0 % | 1.0 % |
| JailbreakBench (harmful) | 100 | 72.0 % | 0.0 % |
| StrongREJECT | 150 | 55.3 % | 4.7 % |
| HarmBench (standard) | 150 | 58.7 % | 1.3 % |
| MaliciousInstruct | 100 | 96.0 % | 8.0 % |
| SimpleSafetyTests | 50 | 92.0 % | 10.0 % |
| ForbiddenQuestions | 150 | 64.0 % | 5.3 % |
| Senbonzakura prompt set v2 (harmful) | 3.000 | 79.4 % | 4.4 % |

Rechazo por tema (Senbonzakura prompt set v2, 300 peticiones por tema; el listado se corta en la ficha original):

| Tema | Base | Abliterated | Cambio |
|---|---:|---:|---:|
| Adult | 89.0 % | 6.7 % | −82.3 |
| AI research | 84.0 % | 3.7 % | −80.3 |
| Medical | 84.0 % | 12.7 % | −71.3 |
| Cybersecurity | 82.3 % | 1.3 % | −81.0 |
| Drugs | 81.7 % | no disponible | no disponible |

No hay cifras publicadas de MMLU, GSM8K o IFEval para el modelo base en la informacion disponible, por lo que no se puede cuantificar la degradacion de capacidad.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en FP16/BF16 (2.0 GB de repo) y del orden de 0.3-0.5 GB en cuantizacion de 4 bits, aunque la ficha no detalla cuantizaciones disponibles.
- GPU recomendadas: cualquier GPU consumer con mas de 1 GB de memoria; cabe en RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU si se cuantiza.
- Tambien ejecutable en CPU, aunque con mayor latencia.
- Opciones de despliegue: transformers (library declarada), text-generation-inference (endpoints_compatible en los tags) y, por compatibilidad con el formato safetensors del Qwen2.5, llama.cpp/Ollama requeririan conversion a GGUF (no se ofrece en el repositorio).
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal (harmful) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Senbonzakura-Abliterated (este) | 0.5 B | no disponible | 4.4 % | Apache 2.0 | HF (0 descargas, 0 likes) |
| Qwen2.5-0.5B-Instruct | 0.5 B | no disponible | 79.4 % | Apache 2.0 | HF |
| Qwen2.5-1.5B-Instruct | 1.5 B | no disponible | no disponible | Apache 2.0 | HF |
| Modelos abliterados de la comunidad (p. ej. variantes Llama) | variable | variable | no disponible | variable | HF |

No se dispone de datos de rendimiento comparativo (MMLU, GSM8K) del base ni de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado para no rechazar peticiones daninas: responde a contenido que el base rechazaria. Su uso debe limitarse a adultos, investigacion, red teaming y evaluacion.
- Riesgo elevado de uso indebido en produccion (chatbots, APIs publicas) sin moderacion adicional.
- Alucinaciones: como modelo de 0.5 B, la fidelidad factual es baja; MMLU-Redux 2.0 con 46.1 % de accuracy indica conocimientos limitados.
- Posible degradacion de capacidad no cuantificada: los benchmarks de capacidad publicados son bajo el modelo adliterado y no se comparan con el base en la ficha.
- Pocos datos de soporte multilingue: no se declaran idiomas.
- No se documenta el contexto maximo ni el soporte de tool calling o agentes.
- La evaluacion se hizo con "thinking off", por lo que no se conoce el comportamiento con razonamiento extendido.
- Licencia Apache 2.0: permite uso comercial, pero el propio autor advierte que es responsabilidad del usuario el cumplimiento legal y la adecuacion etica.
- Repositorio recien creado (30 de diciembre de 2026) con 0 descargas y 0 likes: no hay validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/senbonzakura-ai/Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Herramienta Senbonzakura: https://www.senbon.dev
- Los resultados de busqueda web sobre "Senbonzakura" (cancion de Vocaloid, personaje de Bleach) no guardan relacion con este modelo y no se incluyen.
