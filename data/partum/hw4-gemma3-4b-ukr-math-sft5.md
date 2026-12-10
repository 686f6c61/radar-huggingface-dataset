# partum/hw4-gemma3-4b-ukr-math-sft5

## Resumen

hw4-gemma3-4b-ukr-math-sft5 es un ajuste fino mediante LoRA y SFT del modelo google/gemma-3-4b-it, desarrollado por el usuario partum para la competicion de Kaggle *Ukrainian School Math with Small LLMs* en el marco del curso UCU AI 2026. El modelo esta especializado en resolver problemas cortos de matematicas escolares ucranianas de quinto grado cuya respuesta es un unico numero (entero, decimal con punto o fraccion irreducible a/b).

La propuesta tecnica combina dos estilos de prompt segun la habilidad del problema: para habilidades aritmeticas (suma, resta, multiplicacion y division de varios digitos, MCD, mcm, divisibilidad, resto, orden de operaciones, potencias, redondeo, media) el modelo genera un pequeno programa Python que el llamante ejecuta y normaliza, con una ronda de autorreparacion si falla (program-of-thought); para el resto, razonamiento paso a paso que termina con "Відповідь: <número>". Esta es la iteracion SFT5, continuacion de SFT2, con 8.938 ejemplos y LoRA r=32.

El modelo tiene 4.300.079.472 parametros, un repositorio de 8,6 GB y se distribuye en formato safetensors bajo licencia Gemma. Es relevante como ejemplo de destilacion de contexto y enrutado PoT/CoT sobre un modelo pequeno para una tarea estrecha, con resultados de validacion de 0,994 en greedy y 1,000 con self-consistency k=8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), ajuste fino LoRA sobre google/gemma-3-4b-it |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de gemma-3-4b-it) |
| Tipos de cuantizacion | no disponible (pesos en bf16 tras fusion de LoRA) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,6 GB |
| Modelo base | google/gemma-3-4b-it |
| Pipeline | text-generation (image-text-to-text en tags) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-it, un transformer decoder-only multimodal, y se ajusta mediante tres etapas de LoRA SFT, cada una fusionada en pesos bf16. La etapa SFT1 usa 13,7k soluciones correctas propias obtenidas por rejection sampling (k=4) sobre 7,6k problemas sinteticos de generadores propios mas 1.018 problemas reales de entrenamiento, conservando solo soluciones con respuesta verificada. SFT2 aplica racionalizacion para habilidades debiles (F-REDUCE, F-MIXED, D-MUL10, N-ROUND): el modelo ve el problema con su respuesta verificada, escribe el razonamiento y la pista se elimina de la entrada de entrenamiento (filtrado de fugas), mas 3.000 ejemplos de replay.

SFT5, la version aqui descrita, continua desde SFT2 con 8.938 ejemplos, 1 epoca y lr 1e-4 con LoRA r=32. La innovacion principal es resolver N-ROUND como programas Python: 1.582 programas muestreados de SFT2 con una pista de metodo corta solo en el prompt de generacion (destilacion de contexto), conservados solo si el programa produce la respuesta calculada por codigo y acierta en numeros remuestreados (comprobacion de generalizacion). Se anaden ejemplos de racionalizacion para F-REDUCE, F-MIXED y D-MUL10, mas 3.000 ejemplos de replay. Se reservo una validacion de 508 problemas (aproximadamente 1/3 de cada habilidad del train publico) nunca usada en entrenamiento ni en few-shot. No se usaron LLM cerrados, etiquetas de test ni pseudo-etiquetas.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso para problemas escolares cortos con respuesta numerica unica.
- Program-of-thought: escribe programas Python (solo stdlib, timeout de 5 s) para habilidades aritmeticas, con una ronda de autorreparacion mostrando el error.
- Razonamiento multi-paso en formato CoT que termina con "Відповідь: <número>".
- Enrutado por habilidad: dos estilos de prompt elegidos segun la columna `skill` del problema.
- Self-consistency opcional (8 muestras, voto mayoritario, empate resuelto por la respuesta greedy).
- Capacidades multilingues limitadas al ucraniano para esta tarea.
- Capacidad image-text-to-text heredada del modelo base (no validada para esta tarea).
- Soporte de tool calling / function calling: no disponible de forma especifica; la ejecucion de programas la realiza el llamante.

## Casos de uso

- Evaluacion academica automatizada: el modelo resuelve problemas de matematicas de quinto grado en ucraniano y devuelve un unico numero normalizado, adecuado para corregir ejercicios de forma automatica.
- Generacion de datos sinteticos de entrenamiento: sus soluciones verificadas y programas Python pueden usarse como fuente de ejemplos para otros modelos pequenos en ucraniano.
- Tutor educativo con verificacion: el llamante ejecuta el programa Python generado y comprueba la respuesta antes de mostrarla al alumno, reduciendo errores aritmeticos.
- Investigacion en destilacion de contexto: sirve como referencia reproducible de enrutado PoT/CoT y destilacion sobre un modelo de 4B, con codigo y generadores publicos.
- Benchmark de modelos pequenos en matematicas ucranianas: util para comparar el rendimiento de variantes de Gemma 3 en una tarea estrecha y bien definida.
- Pipeline de resolucion por lotes: con decodificacion greedy y max_tokens=1024 puede procesar lotes de problemas cortos en entornos con GPU modesta, ejecutando los programas en sandbox con timeout.
- Prototipo de agente aritmetico: el patron de generar codigo, ejecutarlo y autorrepararse puede integrarse en flujos de agentes que necesiten calculo exacto en lugar de aritmetica neuronal.

## Benchmarks y rendimiento

| Modelo (greedy, PoT/CoT enrutado) | val (508) | dev_synth (3750) |
|---|---|---|
| gemma-3-4b-it (base) | 0,933 | no disponible |
| SFT1 | 0,967 | no disponible |
| SFT2 (N-ROUND via CoT) | 0,994 | 0,988 |
| SFT5 (N-ROUND via PoT) | 0,994 | 0,994 |
| SFT5 + self-consistency (k=8) | 1,000 | 0,998 |

Kaggle public leaderboard (30% del test): SFT1 0,96629; SFT2 0,98314; SFT5 + self-consistency 0,99906. El enrutado N-ROUND de SFT2 se eligio en validacion, por lo que su cifra de val es ligeramente optimista; dev_synth es in-distribution respecto a los generadores propios y por tanto tambien optimista frente a plantillas reales no vistas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,6 GB de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 16 GB o mas.
- Cuantizacion a 8 bits o 4 bits (no documentada por el autor) reduciria los requisitos a unos 4-5 GB y 2,5-3 GB respectivamente, aunque no se han publicado pesos GGUF.
- GPU recomendadas: A100, H100 o L40S para lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para bf16 con lotes moderados.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y potencialmente en GPUs de 16 GB con cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (endpoints_compatible segun tags), vLLM; llama.cpp u Ollama no disponibles sin conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hw4-gemma3-4b-ukr-math-sft5 | 4,3B | no disponible | val 0,994 (greedy), 1,000 (SC k=8) | Gemma | Hugging Face |
| google/gemma-3-4b-it (base) | 4,3B | no disponible | val 0,933 | Gemma | Hugging Face |
| SFT2 (misma familia) | 4,3B | no disponible | val 0,994, dev_synth 0,988 | Gemma | Hugging Face |
| SFT1 (misma familia) | 4,3B | no disponible | val 0,967, Kaggle 0,96629 | Gemma | Hugging Face |

No se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Familia de problemas estrecha: problemas cortos con respuesta de un unico numero; no es un modelo matematico general.
- Las plantillas de problemas verbales no vistas en entrenamiento solo se han probado ligeramente, por lo que puede fallar en enunciados reales fuera de distribucion.
- Los programas Python los ejecuta el llamante; deben ejecutarse en un sandbox con timeout por riesgo de codigo arbitrario.
- Las cifras de validacion y dev_synth son optimistas por seleccion de enrutado y por ser in-distribution respecto a los generadores propios.
- Riesgo de alucinacion en razonamiento CoT fuera del dominio entrenado.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Gemma Terms of Use: restricciones para uso comercial segun los terminos del modelo base.
- Idioma limitado al ucraniano; no se garantiza calidad en castellano ni en otras lenguas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/partum/hw4-gemma3-4b-ukr-math-sft5
- Repositorio de codigo, generadores, evaluacion y libreta: https://github.com/partum55/hw4-ukr-math
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
