# shivd007/socratic-tutor-qwen3-4b-grpo

## Resumen

`socratic-tutor-qwen3-4b-grpo` es un adaptador LoRA (PEFT) desarrollado por el usuario shivd007 sobre el modelo base Qwen/Qwen3-4B, entrenado para ejercer como tutor de matematicas de estilo socratico. El objetivo es concreto: dado un problema verbal y una solucion erronea del estudiante, el modelo debe guiar mediante preguntas sin revelar la respuesta correcta. La tarea complementa un caso de uso poco cubierto por los modelos generalistas, que tienden a resolver el problema en lugar de ensenar a resolverlo.

El adaptador se entrena en dos fases: un ajuste supervisado (SFT) sobre turnos de profesores humanos del dataset MathDial (eth-nlped/mathdial), filtrado a movimientos de tipo "focus" y "probing" sin respuestas explicitas (6.393 ejemplos), y un refuerzo con GRPO contra un estudiante simulado que mantiene una solucion incorrecta. La recompensa penaliza siempre (-0.05), penaliza con -1 si se filtra la respuesta y premia con +1 cuando el estudiante simulado alcanza la respuesta correcta.

Su relevancia radica en que demuestra un pipeline reproducible de optimizacion con recompensas verificables para una tarea pedagogica: el adaptador GRPO eleva la tasa de resolucion del 37,0 % (SFT) al 56,0 % en 300 problemas retenidos, con una tasa de fuga del 8,3 %. El repositorio pesa 0,1 GB y se distribuye bajo licencia MIT, por lo que puede integrarse en aplicaciones educativas con relativa facilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con adaptador LoRA (PEFT) sobre todas las capas lineales |
| Parametros totales | No disponible en la model card; el modelo base Qwen3-4B tiene 4.000 millones de parametros. El adaptador LoRA usa rango 16 y alpha 32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; heredada de Qwen3-4B (no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible de forma explicita; el adaptador se carga en bfloat16 sobre el modelo base. El base admite cuantizacion en formatos habituales, pero la model card no lo detalla |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros. El LoRA emplea rango 16, alpha 32, dropout 0,05 y afecta a todas las capas lineales. El pipeline tiene dos etapas: primero un SFT de 1 epoca con learning rate 1e-4, batch efectivo 4x4 (acumulacion) y bfloat16, sobre 6.393 turnos de profesor procedentes de MathDial filtrados para conservar solo movimientos "focus" y "probing" y eliminar turnos que revelan la respuesta. Despues, un GRPO de 1 epoca sobre 1.881 dialogos, con 4 muestras por problema, learning rate 1e-5, beta 0 y un maximo de 128 tokens de completado.

La innovacion tecnica es el esquema de recompensa con estudiante simulado: un Qwen3-4B congelado actua como alumno con una solucion incorrecta y el tutor recibe +1 si logra que el estudiante llegue al resultado correcto. La recompensa penaliza el filtrado de la respuesta (-1) y una penalizacion fija de -0,05 por turno para evitar respuestas triviales. El adaptador final parte del adaptador SFT, por lo que es autocontenido. Las herramientas usadas son TRL, PEFT y vLLM para el estudiante simulado.

## Capacidades

- Generacion de texto conversacional orientada a tutoria matematica en ingles.
- Formulacion de preguntas guia de 1 o 2 frases que senalan pasos, numeros o datos omitidos sin resolver el problema.
- Razonamiento pedagogico multi-turno: el primer mensaje del usuario es la solucion erronea y los siguientes son respuestas del estudiante.
- Modo sin razonamiento explicito (`/no_think`, `enable_thinking=false`) recomendado durante la generacion.
- Soporte de tool calling y function calling: no disponible / no reportado.
- Soporte de agentes y multi-step reasoning general: no reportado.
- Capacidades multilingues: limitadas al ingles (`en`).
- Capacidades de vision o audio: no disponibles.
- Integracion con vLLM mediante `--enable-lora --lora-modules tutor=...` y con transformers + PEFT.

## Casos de uso

- Tutoria matematica automatizada en plataformas educativas: el modelo se inserta como tutor socratico sobre problemas de aritmetica de primaria, usando el prompt de sistema proporcionado y una ventana de conversacion corta; es adecuado porque el entrenamiento GRPO optimiza exactamente el objetivo de no revelar la respuesta.
- Asistentes de refuerzo escolar para estudiantes de grados 6 en adelante: integrado en un chat que recibe la solucion erronea del alumno y devuelve preguntas guia; el adaptador de 0,1 GB se despliega sobre Qwen3-4B en una sola GPU.
- Investigacion en RL aplicado a pedagogia: sirve como referencia reproducible del pipeline SFT + GRPO con estudiante simulado, util para experimentar con funciones de recompensa alternativas.
- Evaluacion comparativa de tutores LLM: el esquema de 300 problemas retenidos y las metricas (resueltos, fugas, recompensa media) permiten comparar variantes de prompt, tamaño o algoritmo de refuerzo.
- Generacion de datasets sinteticos de dialogos de tutoria: el modelo puede generar turnos de tutor sobre problemas nuevos, siempre que se verifique posteriormente que no filtran la respuesta.
- Despliegue en infraestructura modesta para investigacion: al ser un adaptador LoRA sobre un modelo de 4B, puede servirse con vLLM o transformers en una GPU de gama media-alta, lo que facilita iterar sin grandes presupuestos.
- Integracion en pipelines de evaluacion de calidad pedagogica: el modelo puede usarse como baseline para medir si otros tutores filtran la respuesta o alcanzan la solucion en un numero limitado de turnos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 300 problemas retenidos, con un maximo de 4 turnos de tutor contra el estudiante simulado:

| Tutor | Resueltos | Filtro de la respuesta | Recompensa media |
|---|---:|---:|---:|
| "Please check your work" en cada turno | 26,0 % | 0,0 % | 0,096 |
| Qwen3-4B, solo prompt | 23,7 % | 23,0 % | -0,148 |
| Adaptador SFT | 37,0 % | 6,7 % | 0,138 |
| Este adaptador (GRPO) | 56,0 % | 8,3 % | 0,353 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, el modelo base Qwen3-4B en bfloat16 ocupa aproximadamente 8 GB de pesos, a lo que se suman KV cache y overhead. El adaptador LoRA anade muy poco (0,1 GB de repositorio).
- GPU recomendadas: no reportadas; para servir Qwen3-4B sin cuantizar se suele requerir una GPU con 16 GB o mas (p. ej. RTX 4080/4090, L4, A10G); con cuantizacion de 4 u 8 bits puede caber en GPUs de 8-12 GB, aunque la model card no lo confirma.
- Cabe en consumer GPU: previsiblemente en RTX 4090 (24 GB) y puede caber en GPUs de 12-16 GB con cuantizacion, pero no hay medicion directa publicada.
- Opciones de despliegue: vLLM con `--enable-lora --lora-modules tutor=shivd007/socratic-tutor-qwen3-4b-grpo` y endpoint compatible con OpenAI (`enable_thinking: false`); transformers + PEFT en bfloat16 con `device_map="auto"`; no se menciona llama.cpp ni Ollama para el adaptador, aunque el base Qwen3-4B suele tenerlos disponibles.
- Latencia y throughput estimados: no disponibles. La generacion recomendada es de hasta 128 tokens nuevos con temperatura 0,7 y modo sin razonamiento, lo que reduce el coste por turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| socratic-tutor-qwen3-4b-grpo (este adaptador) | 4B (base) + LoRA rango 16 | No disponible | 56,0 % resueltos, 8,3 % filtros, recompensa 0,353 | MIT | Hugging Face (0 descargas) |
| Qwen3-4B, solo prompt | 4B | No disponible | 23,7 % resueltos, 23,0 % filtros, recompensa -0,148 | Licencia de Qwen3-4B (no especificada aqui) | Hugging Face |
| Adaptador SFT de la misma serie | 4B (base) + LoRA | No disponible | 37,0 % resueltos, 6,7 % filtros, recompensa 0,138 | MIT | Hugging Face / GitHub del autor |
| "Please check your work" (baseline trivial) | No aplica | No aplica | 26,0 % resueltos, 0,0 % filtros, recompensa 0,096 | No aplica | No aplica |

No se han identificado en la informacion proporcionada otros modelos comparables de tutoria socratica; la comparativa se limita a las variantes evaluadas por el autor.

## Limitaciones y advertencias

- Evaluado unicamente contra un estudiante simulado (Qwen3-4B congelado); no hay evidencia con alumnos reales y no debe usarse en ensenanza real sin evaluacion propia.
- Sigue filtrando la respuesta en el 8,3 % de los episodios de prueba.
- "No filtrar" no equivale a "ser socratico": la recompensa solo comprueba el numero final del estudiante, por lo que el tutor a veces explica la correccion en lugar de preguntar.
- Entrenado solo en ingles y problemas verbales de aritmetica de primaria con una unica respuesta numerica; fuera de ese dominio no se ha probado.
- Solo el primer mensaje del tutor fue optimizado por GRPO; los turnos posteriores se comportan como el tutor SFT.
- La longitud de contexto util no esta documentada en la model card; aunque el base sea mayor, el entrenamiento se ha realizado con dialogos cortos.
- Licencia MIT para el adaptador; conviene revisar la licencia del modelo base Qwen3-4B antes de un uso comercial en produccion.
- El uso recomendado exige un prompt de sistema concreto, temperatura 0,7, hasta 128 tokens nuevos y modo sin razonamiento; desviarse de esta configuracion puede degradar el comportamiento.
- Riesgo de alucinacion en explicaciones matematicas fuera del dominio de primaria no caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shivd007/socratic-tutor-qwen3-4b-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Codigo, datos y pipeline completo: https://github.com/Shivamdhuria/socratic-tutor
- Dataset MathDial: https://huggingface.co/datasets/eth-nlped/mathdial
- Referencia del dataset: MathDial (Macina et al., 2023)
