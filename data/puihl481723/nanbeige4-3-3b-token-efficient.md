# puihl481723/nanbeige4-3-3b-token-efficient

## Resumen
Nanbeige4.3-3B Token Efficient es un fine-tune mediante LoRA del modelo Nanbeige4.3-3B (3.000 millones de parametros) orientado a respuestas breves y centradas en codigo: comandos de terminal, shell, Python, depuracion y tareas de agente pequenas. Lo publica el usuario de Hugging Face puihl481723 como adaptacion comunitaria, no como lanzamiento oficial de Nanbeige, y se distribuye bajo licencia Apache-2.0.

El objetivo declarado es reducir la verbosidad del modelo base sin perder correccion. Segun la model card, en una comprobacion con 5 prompts reservados el adaptador emplea un 76 % menos de palabras (36,2 frente a 148,2) y responde 5 veces mas rapido (19,7 s frente a 101,9 s en una T4), porque el modelo base agota el presupuesto de generacion en prosa. Se ofrece como adaptador PEFT (rango 32) y como GGUF fusionado en cuantizaciones F16, Q8_0, Q5_K_M y Q4_K_M.

Su relevancia practica esta en el coste por token y la latencia en flujos de terminal y agentes: un modelo de 3B que contesta en decenas de tokens en lugar de cientos reduce el gasto de inferencia y permite ejecucion local en portatiles y GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer): 22 capas ejecutadas dos veces por token, segun la model card |
| Parametros totales | 3B en el modelo base (Nanbeige4.3-3B); parametros entrenables del adaptador: 47.939.584 (1,14 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en el ejemplo de llama.cpp (`-c 8192`); no se especifica el maximo nativo del base |
| Tipos de cuantizacion | LoRA en safetensors (fp16/fp32 segun carga); GGUF F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | PEFT/safetensors (`adapter_model.safetensors`, ~192 MB) y GGUF fusionado (8,34 GB F16, 4,43 GB Q8_0, 2,99 GB Q5_K_M, 2,57 GB Q4_K_M) |

## Arquitectura y entrenamiento
El modelo base Nanbeige4.3-3B es un transformer con capas en bucle: 22 capas que se recorren dos veces por token, una variante de peso compartido que aumenta la profundidad efectiva sin multiplicar los parametros. El adaptador se entrena con QLoRA SFT usando PEFT: cuantizacion 4-bit NF4 con doble cuantizacion y computo en fp16, rango LoRA 32 y alpha 64, aplicado a las proyecciones q, k, v, o, gate, up y down.

El conjunto de datos es manual y consta de 2.258 filas (2.194 de entrenamiento y 63 de evaluacion, un 3 % reservado) sobre tareas de terminal y shell, Python y depuracion, SQL, git y ejecuciones de agente pequenas. Se entrenaron 3 epocas (825 pasos) con tasa de aprendizaje 1e-4 coseno, 20 pasos de calentamiento, batch 1 por dispositivo con 8 de acumulacion y longitud maxima de 1.024 tokens, en una unica T4 de Kaggle (6,74 GB de VRAM) durante 2 h 40 min. La perdida de entrenamiento bajo de 2,5061 a 0,3433, pero la perdida de evaluacion fue minima en el paso 275 (epoca 1, 0,7964) y subio despues (0,8313 en el paso 550 y 0,9536 en el 825), por lo que el adaptador publicado es el checkpoint 275. Las filas de herramientas se aplanaron en un unico turno de asistente y el entrenamiento se hizo solo en modo sin razonamiento (etiquetas think desactivadas).

## Capacidades
- Generacion de texto breve y orientada a codigo en ingles.
- Redaccion de comandos de terminal y shell, a menudo con una linea de salida de ejemplo.
- Programacion y depuracion en Python: correccion de errores de importacion, scripts pequenos, lectura de trazas.
- Consultas SQL y operaciones basicas de git dentro de las tareas del dataset.
- Tareas de agente pequenas y de un solo paso; no emite JSON nativo de `tool_calls` porque las filas de herramientas se aplanaron.
- Modo de respuesta concisa por diseno; el modo de razonamiento (etiquetas think) esta desactivado y no se entreno.
- Multilingue: no disponible; solo ingles declarado.

## Casos de uso
- Asistente de terminal en local: el modelo devuelve el comando exacto y una linea de salida esperada en decenas de tokens, lo que permite ejecutarlo con llama.cpp en un portatil con el GGUF Q4_K_M (2,57 GB) y revisar la orden antes de lanzarla.
- Autocompletado de correcciones en pipelines de CI: ante un error de Python o de dependencias, genera una respuesta corta con el arreglo, reduciendo el coste por llamada frente al base que agota el presupuesto de 256 tokens.
- Generacion de scripts Python pequenos: util para utilidades de un solo archivo, con la advertencia de revisar el resultado porque el modelo acierta menos que el base en HumanEval (75,0 % frente a 85,0 %).
- Consultas SQL y comandos git en herramientas internas: el dataset cubre ambos dominios, de modo que sirve como backend de un asistente de linea de comandos con contexto de 8.192 tokens.
- Agente de un solo paso en entornos de desarrollo: con el adaptador cargado via PEFT y transformers, se integra en un bucle simple de "observar error, proponer comando" sin necesidad de JSON estructurado.
- Despliegue en dispositivos con poca VRAM: las variantes Q4_K_M y Q5_K_M caben en GPUs de consumo y en CPU con llama.cpp v0.4.0 o superior, que reconoce la arquitectura `nanbeige`.

## Benchmarks y rendimiento

Comprobacion reservada con 5 prompts (modelo base frente al adaptador):

| Medida | Base | Adaptador |
|---|---|---|
| Palabras por respuesta | 148,2 | 36,2 |
| Tokens nuevos por respuesta | 256 (tope alcanzado en los 5) | 69,8 |
| Segundos por respuesta (T4) | 101,9 | 19,7 |

HumanEval, 40 de los 164 problemas oficiales elegidos al azar con semilla 42, decodificacion voraz, maximo 512 tokens nuevos, modo sin razonamiento, cada respuesta en un proceso Python nuevo con limite de 10 s:

| Modelo | pass@1 | Tokens nuevos medios | Tope de 512 alcanzado |
|---|---|---|---|
| Base | 34/40 (85,0 %) | 195,2 | 1/40 |
| Token Efficient | 30/40 (75,0 %) | 95,5 | 0/40 |

Perdida de evaluacion por checkpoint: paso 275 (epoca 1) 0,7964, mejor puntuacion reservada; paso 550 (epoca 2) 0,8313; paso 825 (epoca 3) 0,9536. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el adaptador PEFT exige cargar el base de 3B en fp16 (unos 6 GB de pesos) mas el adaptador de ~192 MB; con GGUF, Q4_K_M ocupa 2,57 GB, Q5_K_M 2,99 GB, Q8_0 4,43 GB y F16 8,34 GB de archivo.
- GPU recomendadas: el entrenamiento se hizo en una T4 con 6,74 GB de VRAM; para inferencia con GGUF Q4_K_M o Q5_K_M basta una GPU de consumo con 4-6 GB, y con F16 se recomienda una GPU de 8-12 GB o superior.
- Cabe en GPU de consumo: si, con las variantes Q4_K_M y Q5_K_M; en CPU tambien es viable con llama.cpp.
- Opciones de despliegue: llama.cpp v0.4.0 o superior (reconoce la arquitectura `nanbeige`), Ollama y LM Studio importando el GGUF; transformers con PEFT para el adaptador.
- Latencia y throughput: en una T4, 19,7 s por respuesta frente a 101,9 s del base en los 5 prompts reservados; no hay datos de throughput agregado.
- Ajustes recomendados: `--jinja -ngl 99 -fa on -c 8192 --temp 0.6 --top-p 0.95` y `enable_thinking` desactivado en la plantilla de chat.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B Token Efficient (este) | 3B + LoRA rango 32 | 8.192 en ejemplo | HumanEval 75,0 % (30/40); 36,2 palabras/respuesta | Apache-2.0 | Hugging Face, PEFT y GGUF |
| Nanbeige4.3-3B (base) | 3B | no disponible | HumanEval 85,0 % (34/40); 148,2 palabras/respuesta | Apache-2.0 | Hugging Face oficial |
| Otras alternativas de 3B para codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye datos de terceros comparables.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento se hizo en ingles y sobre un dataset manual de 2.258 filas, con el sesgo de dominio que ello implica.
- Riesgo de alucinacion: el modelo escribe comandos como texto y a menudo anade una linea de salida de ejemplo; hay que verificar cada comando antes de ejecutarlo.
- Limitaciones de contexto e idioma: solo ingles declarado; el ejemplo usa 8.192 tokens y el entrenamiento se hizo con longitud maxima de 1.024, por lo que el comportamiento en contextos largos no esta validado.
- Restricciones de licencia: Apache-2.0 heredada del base; hay que conservar esta ficha y la licencia en cualquier copia.
- Caveats para produccion: es un fine-tune comunitario, no oficial de Nanbeige; rinde 4 problemas menos que el base en HumanEval, asi que conviene usar el base para codigo que deba pasar pruebas estrictas; no emite JSON nativo de `tool_calls`; el modo de razonamiento esta desactivado y no se entreno; con 3B comete errores en tareas largas y en APIs que no ha visto; las respuestas son breves por diseno y hay que pedir explicitamente una explicacion larga cuando se necesite.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/puihl481723/nanbeige4-3-3b-token-efficient
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
