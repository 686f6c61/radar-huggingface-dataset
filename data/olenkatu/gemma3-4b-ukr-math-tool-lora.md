# olenkatu/gemma3-4b-ukr-math-tool-lora

## Resumen

`gemma3-4b-ukr-math-tool-lora` es un adaptador LoRA desarrollado por el usuario olenkatu sobre el modelo base `google/gemma-3-4b-it`. Su proposito es resolver problemas de matematicas de quinto de primaria en ucraniano mediante la generacion de un programa corto en Python que se ejecuta de forma externa, en lugar de responder directamente con texto. El adaptador se creo para la tarea Homework 4 del curso UCU Artificial Intelligence 2026, dentro de la competicion de Kaggle `ukrainian-school-math-slm-hw4-ucu-ai-2026`.

El modelo no es un modelo generalista: es un ajuste fino de 29,8 millones de parametros entrenables (0,69 % del total) sobre las proyecciones de atencion y MLP del modelo base Gemma 3 de 4B. La estrategia de "tool use" consiste en que el modelo emite un bloque de codigo Python que utiliza `Fraction`, `Decimal`, `gcd`, `lcm` y `math`, y cuya salida impresa constituye la respuesta final normalizada.

Su relevancia es acotada pero ilustrativa: demuestra que un adaptador LoRA pequeno, entrenado sobre 1.164 pares problema-codigo sinteticos, puede elevar la precision de un modelo base de 0,8627 (chain-of-thought) a 0,9837 en el conjunto de validacion, con un coste de entrenamiento de aproximadamente 1,7 horas en una GPU T4. Es un caso de estudio de destilacion de profesor (Qwen3-4B) a alumno (Gemma 3 4B) para una tarea muy concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 4B IT) |
| Parametros totales | 29,8 M entrenables en el adaptador (0,69 % del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; bf16 recomendado) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible (sujeto a los terminos de uso de Gemma) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango r=16, alpha=32 y dropout 0,05 sobre todas las proyecciones de atencion y MLP del modelo de lenguaje de Gemma 3 4B IT. El entrenamiento consistio en 2 epocas con tamano de lote efectivo 16 (4 x 4 de acumulacion), 144 pasos de optimizador, AdamW con lr 2e-4, warmup y decaimiento lineal, en precision bf16 y con gradient checkpointing. La perdida se calculo unicamente sobre la completion (el bloque de codigo), no sobre el prompt. Se ejecuto en una Kaggle T4 en aproximadamente 1,7 horas.

Los datos de entrenamiento proceden de 1.220 problemas del `train.csv` de la competicion (80 % de una particion estratificada fija con semilla 42). Para cada problema, el modelo profesor `Qwen/Qwen3-4B` (modo no-thinking, decodificacion greedy, maximo 300 tokens nuevos) genero una solucion en Python guiado por un prompt de reglas y cinco ejemplos escritos a mano. Cada programa se ejecuto en un proceso separado y solo se conservo si su salida impresa coincidia con la respuesta de referencia: 1.164 de 1.220 pasaron el filtro (precision del profesor del 95,4 %). Esos 1.164 pares (problema, codigo) constituyen el conjunto de SFT. No se usaron problemas ni respuestas de test.

## Capacidades

- Generacion de codigo Python para resolver problemas aritmeticos de quinto de primaria: fracciones, decimales, divisibilidad, geometria, porcentajes y unidades.
- Uso de herramientas matematicas en el codigo generado: `Fraction`, `Decimal`, `gcd`, `lcm` y `math`.
- Salida estructurada en un unico bloque de codigo Python, cuya ultima linea impresa es la respuesta.
- Normalizacion implicita del formato de respuesta: entero, decimal con punto o fraccion irreducible a/b.
- Razonamiento de un solo paso orientado a la escritura de programa, no a la explicacion en lenguaje natural.
- Capacidad de fallback a chain-of-thought del modelo base (documentada por el autor con precision de 0,9869 frente a 0,9837 del adaptador solo).
- Soporte multilingue limitado al ucraniano para esta tarea.
- No dispone de tool calling generico, agentes multi-paso ni vision entrenados en este adaptador.

## Casos de uso

- Evaluacion academica de tecnicas de tool use: el adaptador sirve como referencia reproducible para comparar chain-of-thought frente a generacion de codigo en tareas matematicas de primaria, con una particion de validacion fija de 306 problemas.
- Destilacion profesor-alumno en dominios acotados: el flujo descrito (profesor Qwen3-4B, filtrado por ejecucion, SFT con LoRA) es replicable para otras tareas escolares o de nicho con presupuesto de una sola GPU T4.
- Generacion de soluciones verificables por ejecucion: al producir codigo en lugar de texto libre, la respuesta puede validarse automaticamente ejecutando el programa en un sandbox, lo que reduce el riesgo de alucinacion aritmetica.
- Benchmark interno de modelos pequenos en ucraniano: util para medir la degradacion o mejora de Gemma 3 4B en un idioma de recursos medios dentro de un dominio concreto.
- Prototipo de tutoria matematica automatizada: integrado en un pipeline que ejecute el codigo en un entorno aislado y devuelva la ultima linea impresa normalizada, puede servir como motor de respuestas para ejercicios de quinto de primaria.
- Investigacion sobre formato de salida: permite estudiar como un adaptador de bajo rango fuerza una estructura de respuesta (bloque de codigo) sin reentrenar el modelo base.

## Benchmarks y rendimiento

Resultados sobre validacion de 306 problemas de `train.csv` (misma particion para todos los metodos), con `google/gemma-3-4b-it` como base:

| Metodo | Precision |
|---|---|
| Chain-of-thought | 0,8627 |
| Tool use con reglas y ejemplos escritos a mano en el prompt (v2) | 0,9248 |
| Tool use v2 con fallback a chain-of-thought | 0,9379 |
| Este adaptador (tool use) | 0,9837 |
| Este adaptador con fallback a chain-of-thought del modelo base | 0,9869 |

Leaderboard publico de Kaggle con este adaptador: 0,99344.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade 29,8 M parametros sobre Gemma 3 4B; en bf16 el modelo base ronda los 8 GB de pesos, por lo que se recomienda al menos 10-12 GB de VRAM para inferencia comoda.
- GPU recomendadas: T4 (usada para el entrenamiento), RTX 3090, RTX 4090, A100, H100. En T4 es obligatorio usar bfloat16, ya que Gemma 3 desborda en float16 segun el autor.
- Cabe en GPU de consumo: si, en RTX 3090/4090 y previsiblemente en GPUs con 12 GB o mas en bf16; en T4 (16 GB) esta documentado el entrenamiento.
- Opciones de despliegue: transformers + PEFT (documentado en la model card), con `attn_implementation="eager"`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento completo requirio aproximadamente 1,7 horas en una T4 para 144 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma3-4b-ukr-math-tool-lora | 29,8 M adaptador sobre 4B | no disponible | LoRA tool use matematicas ucraniano | no disponible (terminos Gemma) | Hugging Face |
| google/gemma-3-4b-it (base) | 4B | no disponible en la informacion | Modelo generalista IT | terminos Gemma | Hugging Face |
| Qwen/Qwen3-4B (profesor) | 4B | no disponible en la informacion | Modelo generalista con modo thinking | no disponible en la informacion | Hugging Face |

La comparacion directa de rendimiento solo esta documentada frente al modelo base Gemma 3 4B en la tarea concreta (0,9837 frente a 0,8627 con chain-of-thought). No hay datos publicados que permitan comparar con otros adaptadores ucranianos de matematicas.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre los tipos de problema de la competicion (aritmetica de quinto de primaria, fracciones, decimales, divisibilidad, geometria, porcentajes, unidades); no es un modelo matematico general.
- La habilidad mas debil en validacion fueron las unidades de masa (aproximadamente 0,64 sobre unos 10 problemas), con muestra por habilidad pequena y ruidosa.
- El modelo genera codigo que debe ejecutarse en un sandbox; el codigo generado no debe ejecutarse fuera de un entorno aislado.
- El modelo base esta sujeto a los terminos de uso de Gemma; la licencia del adaptador no esta declarada en la informacion disponible.
- Riesgo de alucinacion en problemas fuera de la distribucion de entrenamiento; la verificacion por ejecucion mitiga pero no elimina este riesgo.
- Limitacion idiomatica: solo ucraniano; no se documenta comportamiento en castellano ni en otros idiomas.
- Sin datos publicados sobre sesgos, contexto maximo efectivo ni rendimiento en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/olenkatu/gemma3-4b-ukr-math-tool-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B
- Competicion de Kaggle: `ukrainian-school-math-slm-hw4-ucu-ai-2026` (no se proporciona URL directa en la informacion disponible)
