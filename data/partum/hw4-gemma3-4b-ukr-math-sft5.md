# partum/hw4-gemma3-4b-ukr-math-sft5

## Resumen

`partum/hw4-gemma3-4b-ukr-math-sft5` es un ajuste fino de `google/gemma-3-4b-it` orientado a la resolucion de problemas de matematicas escolares ucranianas de quinto grado cuya respuesta es un unico numero (entero, decimal o fraccion irreducible). Lo desarrolla el usuario partum en el contexto del curso UCU AI 2026 y de la competicion de Kaggle *Ukrainian School Math with Small LLMs*. El modelo parte de la arquitectura Gemma 3 de 4.300 millones de parametros y se ha entrenado mediante tres etapas sucesivas de LoRA SFT, cada una fusionada en pesos bf16.

La propuesta tecnica no es solo el ajuste de pesos, sino un enrutado por habilidad: para habilidades aritmeticas el modelo genera un programa Python corto que el llamador ejecuta (program-of-thought con una ronda de autorreparacion), y para el resto produce razonamiento paso a paso que termina en `Відповідь: <число>`. Esta combinacion alcanza 0.994 de exactitud en validacion (508 problemas) y 0.99906 en el leaderboard publico de Kaggle con self-consistency k=8.

Es relevante como ejemplo reproducible de destilacion de contexto y rejection sampling sobre un modelo pequeno, con datos sinteticos generados por codigo y sin uso de LLMs cerrados ni pseudoetiquetas. El alcance es deliberadamente estrecho: no es un modelo de matematicas general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 3), ajuste fino con LoRA fusionado en bf16 |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de `google/gemma-3-4b-it`) |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos safetensors en bf16) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-4b-it`, un transformer decoder-only multimodal con pipeline declarado `image-text-to-text`, aunque el ajuste fino se centra en texto. Sobre esa base se aplican tres etapas de LoRA SFT con rango r=32 y tasa de aprendizaje 1e-4, cada una fusionada en los pesos bf16. La SFT1 parte de 13.700 soluciones correctas obtenidas por rejection sampling (k=4) sobre 7.600 problemas sinteticos generados por codigo mas 1.018 problemas reales del conjunto de entrenamiento, conservando solo aquellas con respuesta verificada. La SFT2 anade racionalizacion para habilidades debiles (`F-REDUCE`, `F-MIXED`, `D-MUL10`, `N-ROUND`) mediante destilacion de contexto: el modelo ve el problema con la respuesta verificada, escribe el razonamiento y luego se elimina la pista de la entrada de entrenamiento, con filtrado de fugas, mas 3.000 ejemplos de replay.

La SFT5, que corresponde a este modelo, continua desde SFT2 con 8.938 ejemplos durante una epoca. La innovacion principal es resolver `N-ROUND` como programas Python: se muestrean 1.582 programas desde SFT2 con una pista de metodo breve solo en el prompt de generacion (destilacion de contexto) y se conservan unicamente si el programa produce la respuesta calculada por codigo y acierta en numeros remuestreados, lo que actua como prueba de generalizacion. Se mantienen los ejemplos de racionalizacion y el replay. Se reservo una validacion de 508 problemas, aproximadamente un tercio de cada habilidad del conjunto publico, nunca usada en entrenamiento ni en ejemplos few-shot.

## Capacidades

- Generacion de texto y razonamiento matematico acotado a problemas escolares cortos con respuesta numerica unica.
- Program-of-thought: emision de programas Python de libreria estandar para habilidades aritmeticas, con una ronda de autorreparacion a partir del error de ejecucion.
- Razonamiento paso a paso (chain-of-thought) con formato de salida canonico `Відповідь: <число>`.
- Normalizacion de respuesta a entero, decimal con punto o fraccion irreducible `a/b`.
- Self-consistency opcional con 8 muestras y voto por mayoria, desempate por la respuesta greedy.
- Capacidad multilingue limitada al ucraniano.
- No se documenta soporte de tool calling, function calling, uso agentico general ni modo thinking explicito.
- Capacidad multimodal heredada del modelo base no evaluada ni entrenada en este ajuste.

## Casos de uso

- Correccion automatica de ejercicios aritmeticos: el modelo genera un programa Python para sumas, restas, multiplicaciones, MCD, MCM, divisibilidad, resto, orden de operaciones, potencias, redondeo y media; el llamador lo ejecuta en sandbox con timeout de 5 s y normaliza el resultado, lo que reduce errores de calculo frente a CoT puro.
- Generacion de feedback pedagogico en ucraniano: para problemas no aritmeticos produce razonamiento paso a paso terminado en `Відповідь:`, util para mostrar al alumno el desarrollo y no solo el numero final.
- Evaluacion de pipelines de matematicas con modelos pequenos: sirve como referencia reproducible (codigo, generadores y notebook en el repositorio) para comparar estrategias PoT frente a CoT en un dominio controlado.
- Filtrado y validacion de bancos de problemas: dado un problema y una respuesta candidata, el modelo puede verificar y racionalizar la solucion, util para construir datasets con respuesta comprobada.
- Despliegue en entornos con recursos limitados: con 4.300 millones de parametros en bf16 cabe en GPU de consumo alta y permite inferencia local para tutoria o correccion sin dependencia de API externa.
- Investigacion en destilacion de contexto: el esquema de pistas en el prompt de generacion eliminadas de la entrada de entrenamiento es reutilizable para ensenar metodos nuevos a modelos pequenos en otros dominios escolares.

## Benchmarks y rendimiento

| Modelo (greedy, enrutado PoT/CoT) | val (508) | dev_synth (3750) |
|---|---|---|
| gemma-3-4b-it (base) | 0.933 | no disponible |
| SFT1 | 0.967 | no disponible |
| SFT2 (N-ROUND via CoT) | 0.994 | 0.988 |
| SFT5 (N-ROUND via PoT) | 0.994 | 0.994 |
| SFT5 + self-consistency (k=8) | 1.000 | 0.998 |

Leaderboard publico de Kaggle (30% del test): SFT1 0.96629, SFT2 0.98314, SFT5 + self-consistency 0.99906. El autor advierte que el enrutado `N-ROUND` de SFT2 se eligio sobre validacion, por lo que su cifra es ligeramente optimista, y que `dev_synth` es in-distribution respecto a sus generadores y por tanto tambien optimista frente a plantillas reales no vistas.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 8,6 GB solo de pesos (tamano del repositorio), mas overhead de activaciones y cache KV; presupuesto practico de 10-12 GB en GPU.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 24 GB para bf16 sin cuantizar.
- Cabe en GPU de consumo: RTX 4090 24 GB y RTX 3090 24 GB en bf16; en GPUs de 12-16 GB seria necesario cuantizar, aunque el autor no publica variantes GGUF ni cuantizadas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); vLLM, llama.cpp u Ollama no estan documentados para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion recomendada es greedy con `max_tokens=1024`; el self-consistency k=8 multiplica el coste por ocho.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hw4-gemma3-4b-ukr-math-sft5 | 4.300 M | no disponible | 0.994 val / 0.99906 Kaggle publico | Gemma Terms | Hugging Face |
| google/gemma-3-4b-it (base) | 4.300 M | no disponible | 0.933 val | Gemma Terms | Hugging Face |
| SFT1 y SFT2 (misma familia) | 4.300 M | no disponible | 0.967 y 0.994 val | Gemma Terms | Hugging Face (mismo autor) |

No se dispone de comparacion con modelos de matematicas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Familia de problemas estrecha: problemas cortos con respuesta de un unico numero; no es un modelo de matematicas general.
- Plantillas de problemas verbales no vistas en entrenamiento estan solo ligeramente probadas; el rendimiento puede caer fuera de la distribucion de los generadores.
- El modelo emite programas Python que ejecuta el llamador: deben correrse en sandbox con timeout (el autor indica 5 s) por riesgo de codigo no deseado.
- Riesgo de alucinacion en problemas fuera de dominio o con formatos de respuesta distintos del canonico.
- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse sobre problemas escolares ucranianos puede reflejar sesgos de ese corpus.
- Idioma limitado al ucraniano; no se garantiza calidad en otros idiomas.
- Licencia Gemma Terms of Use: revisar restricciones de uso comercial y redistribucion antes de produccion.
- El self-consistency k=8 incrementa coste y latencia de forma lineal.
- Las cifras de validacion y `dev_synth` son optimistas segun el propio autor por seleccion de enrutado y por distribucion de los generadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/partum/hw4-gemma3-4b-ukr-math-sft5
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Repositorio con codigo, generadores de datos, evaluacion y notebook: https://github.com/partum55/ai-hw4
- Competicion de Kaggle *Ukrainian School Math with Small LLMs*: no disponible (no se proporciona URL directa en la informacion)
