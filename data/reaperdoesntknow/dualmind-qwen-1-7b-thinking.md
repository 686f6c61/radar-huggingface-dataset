# reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking

## Resumen

Dualmind-Qwen-1.7B-Thinking es un modelo de lenguaje de 1.700 millones de parametros efectivos (2.031.739.904 parametros totales segun safetensors) desarrollado por reaperdoesntknow bajo la marca Convergent Intelligence LLC (Research Division). Se trata de un ajuste fino por supervisión (SFT) del modelo Disctil-Qwen3-1.7B, que a su vez deriva de Qwen3-1.7B, entrenado sobre aproximadamente 2,5 millones de tokens de trazas de razonamiento de Claude Opus 4.6 procedentes del dataset Opus-4.6-Reasoning-3000x-filtered.

El objetivo declarado del autor es destilar el "patron de deliberacion" de un modelo frontera (backtracking, autocorreccion, exploracion de hipotesis) en un modelo pequeno apto para entornos edge. La metodologia DualMind plantea que el bucle cognitivo (explorar, examinar, responder) puede absorberse mediante SFT estandar cuando el profesor exhibe de forma natural razonamiento multifase. El modelo emplea la arquitectura Qwen3ForCausalLM con una ventana de contexto maxima de 40.960 tokens.

Es relevante por su enfoque de destilacion de trazas de razonamiento de un modelo propietario y por su licencia Apache 2.0, que permite uso comercial. No obstante, se trata de un modelo de investigacion con escasa validacion externa: solo 1 like en Hugging Face y sin benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, GQA) |
| Parametros totales | 2.031.739.904 (~2,03B; 1,7B efectivos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens (max position); entrenado con longitud maxima de secuencia de 4.096 |
| Tipos de cuantizacion | no disponible en la model card (formato BF16 nativo; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Hidden size | 2.048 |
| Capas | 28 |
| Cabeceras de atencion | 16 (Q) / 8 (KV), GQA |
| Dimension de cabecera | 128 |
| Intermediate size | 6.144 |
| Vocabulario | 151.936 tokens |
| Funcion de activacion | SiLU |
| Tamano del repositorio | 8,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso basado en la arquitectura Qwen3, con 28 capas, hidden size de 2.048, atencion con query groups (GQA) de 16 cabeceras de consulta y 8 de clave/valor, y un FFN intermedio de 6.144. El vocabulario es amplio (151.936 tokens), heredado de Qwen3. Los pesos se distribuyen en BF16.

El entrenamiento consistio en un SFT con TRL SFTTrainer sobre el dataset Opus-4.6-Reasoning-3000x-filtered (trazas de razonamiento extendido de Claude Opus 4.6 con rechazos eliminados) y, segun los tags, tambien sobre zai-org/LongWriter-6k. Se anaden aproximadamente 2,5M de tokens, con 512 pasos totales, unas 7,4 epocas, longitud maxima de secuencia de 4.096 y precision BF16 sobre NVIDIA H100. La perdida de entrenamiento paso de 1,744 a 1,455, con perdida de evaluacion final de 1,406 (por debajo de la de entrenamiento, lo que el autor interpreta como ausencia de sobreajuste) y una precision de token que subio del 61,0% al 67,8%. No se documenta RLHF ni DPO. La cadena de linaje es Qwen3-1.7B, DiStil-Qwen3-1.7B-uncensored (SFT sin censura), Disctil-Qwen3-1.7B (refinamiento DISC) y finalmente este modelo. No se describe ninguna innovacion arquitectonica propia (sin decodificacion especulativa ni atencion lineal): la "innovacion" es exclusivamente metodologica, en la seleccion del profesor y la senal de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de plantilla de chat (apply_chat_template).
- Razonamiento extendido multifase: el modelo puede producir cadenas largas de deliberacion, con backtracking, autocorreccion y sintesis de enfoques alternativos, imitando el estilo de las trazas de Opus 4.6.
- Autoexamen y critica interna: segun el autor, el bucle cognitivo explorar, examinar, responder emerge de la senal de entrenamiento.
- Generacion de codigo y matematicas: capacidad heredada de Qwen3-1.7B, aunque no se documenta un ajuste especifico ni resultados medidos en estas areas.
- Soporte de tool calling / function calling: no documentado en la informacion disponible (la plantilla de chat de Qwen3 lo permite, pero el autor no lo valida).
- Soporte de agentes y razonamiento multi-paso: parcialmente implicito por el razonamiento extendido, sin validacion publicada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: si, mediante "etiquetas think" en la plantilla de chat heredada de Qwen3.
- Vision y audio: no soportados.

## Casos de uso

- Investigacion sobre destilacion de razonamiento: util como caso de estudio reproducible de como el SFT sobre trazas de un modelo frontera transfiere patrones de deliberacion a un modelo de 1,7B; adecuado para experimentos academicos sobre senales de entrenamiento.
- Prototipado de agentes de razonamiento en edge: con ~2B parametros y BF16 cabe en GPUs de consumo con 8-16 GB, lo que permite desplegar un asistente con cadenas de razonamiento largas en portatiles o dispositivos locales.
- Generacion de explicaciones paso a paso: para tareas educativas o de documentacion donde interesa ver el proceso de razonamiento y no solo la respuesta, gracias a su tendencia a producir deliberacion multifase.
- Evaluacion comparativa de tecnicas de destilacion: como miembro de la familia DualMind, sirve para contrastar senales de profesor (LogicInference frente a Opus 4.6) en experimentos controlados.
- Filtrado y reescritura de textos con autocorreccion: el modelo puede generar un borrador, revisarlo y reescribirlo en la misma generacion, util en pipelines de edicion automatica de contenido en ingles.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y con arquitectura Qwen3 estandar, es un punto de partida barato para ajustes especificos de dominio con recursos limitados.
- Demostraciones de razonamiento con incertidumbre: para escenarios donde se quiere que el modelo exprese dudas y considere alternativas (analisis de riesgos, lluvia de ideas), aunque sin garantias de precision factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida final de entrenamiento 1,455, perdida de evaluacion 1,406 y precision de token del 67,8% al final del SFT. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones estandarizadas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,1 GB solo para pesos (2,03B parametros x 2 bytes), mas cache KV y activaciones; en la practica, entre 6 y 10 GB segun longitud de contexto. Con contexto de 40.960 tokens la cache KV crece de forma notable (28 capas, 8 cabeceras KV de dimension 128).
- Cuantizacion: el autor no publica versiones GGUF, AWQ ni GPTQ; habria que generarlas con llama.cpp o AutoAWQ a partir de los safetensors.
- GPU recomendadas: NVIDIA H100 fue la usada para entrenar; para inferencia basta una RTX 4090, RTX 4080, RTX 3090 o incluso GPUs de 8 GB en cuantizacion de 4 bits (si se genera).
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en BF16; en 8 GB requiere cuantizacion.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag text-generation-inference y endpoints_compatible), vLLM (arquitectura Qwen3 estandar), llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dualmind-Qwen-1.7B-Thinking | ~2,03B | 40.960 | Apache 2.0 | Destilado de trazas de Opus 4.6; solo ingles; sin benchmarks |
| Qwen3-1.7B (base) | 1,7B | 32.768 (ampliable) | Apache 2.0 | Modelo original de Alibaba; multilingue; benchmarks publicados por el autor original |
| Disctil-Qwen3-1.7B | 1,7B | heredado de Qwen3 | Apache 2.0 | Refinamiento DISC previo del mismo autor; sin benchmarks propios |
| DualMind (LogicInference) | 1,7B | heredado de Qwen3 | Apache 2.0 | Misma metodologia con profesor de logica sintetica; caracter mas mecanico |

La comparacion con modelos de la misma categoria (p. ej., Llama 3.2 1B, Gemma 3 1B, Phi-3.5-mini) no esta disponible en la informacion proporcionada, ya que no hay benchmarks que permitan situar el rendimiento relativo.

## Limitaciones y advertencias

- Solo entrenado y evaluado en ingles; el rendimiento en castellano u otros idiomas no esta validado y probablemente sea deficiente.
- Riesgo alto de alucinacion: es un modelo de 1,7B sin benchmarks de factualidad; la imitacion del estilo de razonamiento de Opus no garantiza correccion de las respuestas.
- Sesgos: al entrenarse sobre trazas de un modelo propietario y un dataset filtrado, puede heredar sesgos de ese profesor; el autor no documenta evaluaciones de sesgo.
- Datos de entrenamiento con rechazos eliminados ("refusals removed"): puede ser mas propenso a responder sin las salvaguardas habituales, con implicaciones de seguridad en produccion.
- Ventana de contexto: aunque la posicion maxima es 40.960, el entrenamiento se hizo con secuencias de 4.096; el rendimiento mas alla de esa longitud no esta validado.
- Sin benchmarks publicados ni validacion externa (1 like, ~1.965 descargas): no hay evidencia independiente de su calidad.
- Licencia Apache 2.0 permite uso comercial, pero el origen de los datos de destilacion (trazas de un modelo propietario) puede plantear dudas legales sobre los terminos de uso del profesor; el autor no las aborda.
- Modelo de investigacion: no recomendado como base de produccion sin evaluacion propia previa.
- El autor recomienda temperatura 0,6-0,8 y penalizacion de repeticion 1,1-1,2; fuera de ese rango puede entrar en bucles durante cadenas de razonamiento largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Modelo base: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Modelo base declarado en la card: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Dataset de razonamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset adicional: https://huggingface.co/datasets/zai-org/LongWriter-6k
- Variante DualMind (LogicInference): https://huggingface.co/reaperdoesntknow/DualMind
- Variante TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Modelo original Qwen3-1.7B: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
