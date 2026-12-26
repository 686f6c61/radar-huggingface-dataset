# tablinum/Moon-Beam-2-8B-A1B-NVFP4

## Resumen

Moon-Beam 2 · 8B-A1B · NVFP4 GGUF es una cuantizacion en formato NVFP4 (4 bits nativo de NVIDIA) del modelo tablinum/Moon-Beam-2-8B-A1B, una mezcla de expertos (MoE) de aproximadamente 8.000 millones de parametros totales con unos 1.000 millones activos por token. El autor, tablinum, la distribuye como un unico archivo GGUF de 5,48 GB pensado para GPU NVIDIA y para ejecutarse con builds de llama.cpp que admitan NVFP4 (el autor ha verificado el archivo con el build mbloop-b2).

El modelo destaca por su ventana de contexto de 3.145.728 tokens y por su asociacion con terrabeam, un proxy que mantiene un "session ledger" para recuperar informacion en conversaciones muy largas. Segun la model card, con ese ledger Moon-Beam 2 resolvio 77 de 100 tareas de Staircase en conversaciones de hasta 3M tokens, frente a 8 sin el; la propia model card aclara que, cuando se le da el pasaje correcto directamente, el modelo resuelve 99 de 100, de modo que la mejora procede del mecanismo de recuperacion y no solo de la ventana de contexto.

Es relevante ahora porque demuestra un patron habitual en el ecosistema 2026: modelos MoE pequenos (8B totales, 1B activos) combinados con herramientas externas de memoria y contexto, cuantizados a 4 bits para caber en una una sola GPU de consumo o de gama profesional, con licencia MIT abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer; arquitectura interna detallada no disponible |
| Parametros totales | 7.893.392.800 (segun metadatos del Hub) |
| Parametros activos | Aproximadamente 1.000 millones por token |
| Longitud de contexto | 3.145.728 tokens (maximo); el ejemplo de ejecucion usa 32.768 |
| Tipos de cuantizacion | NVFP4 (4 bits, formato de NVIDIA) en un unico archivo GGUF de 5,48 GB; existen otras builds GGUF separadas |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF con cuantizacion NVFP4 (imatrix indicado en los tags) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con cerca de 7,9 mil millones de parametros totales y aproximadamente 1.000 millones activos por token, lo que reduce el coste de inferencia respecto a un transformer denso de tamano equivalente. La model card no detalla el numero de expertos, el enrutador ni la composicion del dataset de entrenamiento; tampoco indica si hubo RLHF, DPO u otras fases de alineacion ni el numero de tokens de preentrenamiento.

La informacion disponible menciona una fase de entrenamiento de contexto largo posterior ("Checkpoint 1" seria Moon-Beam 2 antes de esa fase) y la dependencia operativa de terrabeam, un proxy que actua sobre peticiones de 8.192 caracteres o mas, gestiona un ledger de sesion con formato tablinum y puede descargar una biblioteca de referencia de 6,6 GB para preguntas factuales ("--no-engram" permite omitirla). El autor recomienda no usar decodificacion voraz ni temperatura baja porque pueden provocar bucles de repeticion en razonamiento largo; sugiere temperatura 1.0, top-p 0.95 y top-k 20. La model card incluye una comparacion de fidelidad de la cuantizacion frente a los pesos completos, con un 96,45% de coincidencia de siguiente token y un valor de KL divergence cuyo dato exacto no aparece completo en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, con modo de razonamiento (etiquetas think) y soporte del flag --keep-reasoning en terrabeam.
- Razonamiento matematico avanzado: la model card reporta resultados en GSM8K, GSM8K-Platinum, MATH-500, AIME 2024/2025/2026, HMMT, IMO-AnswerBench y Humanity's Last Exam.
- Procesamiento de documentos y conversaciones muy largas: ventana de hasta 3.145.728 tokens y caso de prueba AA-LCR sobre documentos largos.
- Recuperacion de informacion en contexto extenso cuando se combina con el session ledger de terrabeam.
- Compatibilidad con endpoints (tag endpoints_compatible) para desplegar como servidor tipo OpenAI mediante llama-server.
- Capacidades multilingues limitadas al ingles segun los metadatos del Hub.
- Tool calling, function calling y uso como agente multi-paso: no documentado en la informacion disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Analisis de conversaciones extensas de empresa: el modelo puede procesar hilos de hasta 3M tokens, y con terrabeam se resuelven tareas de seguimiento sobre una conversacion que crece y cambia, como muestran las 77/100 tareas de Staircase.
- Atencion al cliente con historial largo: desplegado en llama-server detras del proxy de terrabeam, el modelo puede responder con el ledger de sesion activo sobre interacciones de muchas horas sin reenviar todo el historial.
- Automatizacion de tareas de oficina: la model card reporta un 89,6% en WorkBench (432 tareas de oficina en conversaciones de 8K a 256K tokens) con el ledger, frente al 27,3% sin el, lo que lo hace adecuado para asistentes documentales.
- Razonamiento matematico y resolucion de problemas en un servidor local: sus cifras en GSM8K (95,15% en los pesos finales con una pasada) permiten usarlo para tutoria o generacion de problemas con verificacion.
- Evaluacion de contexto largo en investigacion: el modelo sirve como banco de pruebas para estudiar el efecto de memorias externas (ledger, bibliotecas de referencia) frente a la ventana de contexto bruta.
- Despliegue en entornos con GPU NVIDIA de gama unica: el archivo NVFP4 de 5,48 GB cabe en GPUs con 8-16 GB de VRAM usando llama.cpp con soporte NVFP4, lo que permite prototipar localmente un MoE de 8B.
- Generacion de codigo y soporte de agentes: no documentado en la informacion disponible; no se recomienda para flujos de tool calling sin validacion previa.

## Benchmarks y rendimiento

Datos de la model card (porcentaje de acierto). Los valores de "Checkpoint 1" corresponden a Moon-Beam 2 antes del entrenamiento de contexto largo, segun la model card:

| Test | Moon-Beam 1 | Checkpoint 1 (dos pasadas) |
|---|---:|---:|
| GSM8K-Platinum | 98,10% | 97,77% |
| GSM8K | 95,53% | 95,38% |
| MATH-500 | 86,00% | 87,40% |
| AIME 2024 | 72,08% | 75,42% |
| AIME 2026 | 60,83% | 64,17% |
| AIME 2025 | 55,00% | 60,00% |
| GPQA Diamond | 54,17% | 60,86% |
| HMMT Feb 2025 | 52,92% | 43,75% |
| HMMT Feb 2026 | 31,82% | 34,09% |
| IMO-AnswerBench | 18,75% | 32,00% |
| Humanity's Last Exam | 5,89% | 6,81% |

Pesos finales de Moon-Beam 2 (una pasada, modo de ejecucion de esta build): GSM8K 95,15%, GSM8K-Platinum 98,18% y AA-LCR 35%. El autor indica que no ha ejecutado las otras nueve pruebas sobre los pesos finales.

Resultados de recuperacion en contexto largo:

| Evaluacion | Sin ledger | Con ledger de terrabeam |
|---|---:|---:|
| Staircase (100 tareas, 8K-3M tokens) | 8/100 | 77/100 |
| Staircase con pasaje correcto dado | 99/100 | no aplica |
| WorkBench (432 tareas, 8K-256K tokens) | 27,3% | 89,6% |

Fidelidad de la cuantizacion NVFP4 frente a los pesos completos: 96,45% de coincidencia en el siguiente token sobre texto mixto retenido; la KL divergence aparece truncada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo NVFP4 ocupa 5,48 GB; con la cache KV para contexto largo se necesita VRAM adicional que el autor indica ajustar "hasta donde permita la memoria de la GPU" (maximo 3.145.728 tokens).
- GPU recomendadas: NVIDIA con soporte de NVFP4; la model card no enumera modelos concretos.
- GPU de consumo: un archivo de 5,48 GB cabe en GPUs NVIDIA de 8 GB o mas, aunque el margen para contexto largo sera reducido.
- Software: builds de llama.cpp con lectura de NVFP4 (el autor verifico el build mbloop-b2, con paquete CUDA para Linux x64); servidor con llama-server y, opcionalmente, terrabeam 0.7.5 (proxy y ledger) por delante.
- Despliegue alternativo: la propia model card recomienda la build GGUF estandar (tablinum/Moon-Beam-2-8B-A1B-GGUF) para la mayoria de usuarios; opciones como vLLM, Ollama o TGI no estan documentadas para esta cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros recomendados: --temp 1.0, --top-p 0.95, --top-k 20; evitar decodificacion voraz y temperaturas bajas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Moon-Beam 2 8B-A1B NVFP4 (este) | 7,89B totales / ~1B activos | 3.145.728 tokens | MIT | Un solo GGUF NVFP4 de 5,48 GB; ledger via terrabeam |
| tablinum/Moon-Beam-2-8B-A1B | no disponible | no disponible | no disponible | Pesos completos (base de esta cuantizacion) |
| tablinum/Moon-Beam-2-8B-A1B-GGUF | 7,89B totales / ~1B activos (la card remite a ella) | 3.145.728 tokens | no disponible | Build GGUF estandar, la recomendada por el autor |
| Moon-Beam 1 | no disponible | no disponible | no disponible | Referencia de comparacion en los benchmarks del autor |

No se han identificado en la informacion disponible otros modelos comparables de terceros (por ejemplo, MoE de 8B con contexto multimillonario en NVFP4).

## Limitaciones y advertencias

- Idioma: solo ingles segun los metadatos; el rendimiento en castellano u otros idiomas no esta documentado.
- Alucinacion: la model card incluye una biblioteca de referencia de 6,6 GB para preguntas factuales en terrabeam, lo que sugiere que el modelo base puede ser menos fiable en hechos sin ese apoyo.
- Contexto largo: la ventana de 3M tokens no se aprovecha por si sola; sin el ledger de terrabeam, la resolucion de tareas de Staircase cae a 8/100.
- Decodificacion: no usar greedy ni temperatura baja; el autor advierte de bucles de repeticion en razonamiento largo.
- Contexto practico: el ejemplo de ejecucion usa 32K tokens; el resto requiere memoria de GPU y el autor no documenta comportamiento a todas las longitudes.
- Dependencia de terceros: la lectura de NVFP4 depende de builds de llama.cpp no estandar (mbloop-b2), lo que limita la portabilidad a otros runtimes.
- Fase de entrenamiento: las cifras de nueve de las once pruebas estandar corresponden a Checkpoint 1 (anterior al entrenamiento de contexto largo) y no han sido verificadas sobre los pesos finales.
- Licencia: MIT, sin restricciones conocidas para uso comercial; conviene revisar los terminos de terrabeam y del build de llama.cpp utilizados.
- Rendimiento en tool calling y agentes no documentado; no asumir compatibilidad sin pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4
- Build GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Pesos completos: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Paper: https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
- Dataset Staircase: https://huggingface.co/datasets/tablinum/staircase
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam (version 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5)
- Build de llama.cpp mbloop-b2: https://github.com/chadstthomas-svg/llama.cpp/releases/tag/mbloop-b2
