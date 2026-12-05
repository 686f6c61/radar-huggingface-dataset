# sapinsapin/kuya-j-gemma4-e2b

## Resumen

Kuya J v3 (Gemma 4 E2B) es un ajuste fino mediante LoRA del modelo google/gemma-4-E2B-it, desarrollado por el usuario sapinsapin para el proyecto BetterGov.ph. Su proposito es actuar como motor de un asistente offline para servicios publicos filipinos: el modelo no almacena conocimiento factual, sino que aprende a invocar una herramienta de busqueda (`search_kb`) con palabras clave en ingles y a redactar la respuesta en el idioma del usuario utilizando exclusivamente los registros recuperados, citando siempre la fuente.

El modelo parte de una base Gemma 4 con aproximadamente 2.000 millones de parametros efectivos (4.628.569.635 parametros totales en los pesos safetensors) y capacidad de entrada de texto e imagen. El ajuste se aplica unicamente al modelo de lenguaje mediante un adaptador LoRA de rango 16; el codificador de vision y el audio permanecen sin modificar. La relevancia actual reside en su enfoque de "modelo pequeno + recuperacion de datos": demuestra que un modelo de 2B puede resolver consultas administrativas en ocho idiomas filipinos de bajos recursos si se le entrena para buscar y citar en lugar de memorizar.

El modelo se distribuye en tres formatos: un bundle LiteRT-LM de 3,0 GB con pesos int4 para Android, un GGUF Q4_K_M de 3,4 GB para llama.cpp y el adaptador LoRA en PEFT (97 MB). Su caso de uso esta acotado y bien delimitado: consultas sobre tasas, requisitos, lineas de atencion, dias festivos y cargos oficiales del gobierno filipino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B) con adaptador LoRA de rango 16 sobre el modelo de lenguaje |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible (el modelo base se describe como "unos 2B de parametros efectivos", pero no se detalla configuracion MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (bundle LiteRT-LM), Q4_K_M (GGUF); el adaptador se distribuye en safetensors |
| Idiomas soportados | en, tl, ceb, ilo, hil, war, pam, bcl (ingles, tagalo, cebuano, ilocano, hiligaynon, waray, kapampangan, bikol) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (Q4_K_M), litertlm (bundle LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E2B-it, un transformer multimodal con entrada de texto e imagen y aproximadamente 2.000 millones de parametros efectivos. Sobre el se aplica un adaptador LoRA de rango 16 que afecta solo al modelo de lenguaje; vision y audio quedan congelados. El entrenamiento utilizo 1.187 ejemplos sinteticos en ocho idiomas filipinos e ingles, generados por un modelo profesor a partir de registros oficiales y posteriormente filtrados. El dataset esta publicado como sapinsapin/kuya-j-distill. No se especifica el numero total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

La innovacion principal no es arquitectonica sino de flujo: el modelo aprende a invocar la herramienta `search_kb` con palabras clave en ingles antes de responder, y a construir la respuesta exclusivamente a partir de los resultados devueltos, copiando literalmente nombres, fechas, tasas y enlaces. Segun la model card, busca cuando debe en 122 de 126 preguntas de prueba, frente a 40 del Gemma 4 E2B original. El bundle LiteRT-LM se reexporto con operaciones fusionadas para GPU (`--apply_gpu_composites=True`) y dos tamanos de chunk de prefill (128 y 1024), lo que mejoro el rendimiento en telefono de 21 a 28 tokens por segundo. El autor senala que la brecha restante frente al archivo oficial de Google proviene de pesos de 2 bits con checkpoint quantization-aware y memoria de conversacion de 8 bits, que la herramienta publica de exportacion no puede reproducir.

## Capacidades

- Generacion de texto conversacional en ingles y en siete idiomas filipinos regionales.
- Tool calling / function calling: invoca `search_kb` con consultas en ingles y procesa los resultados devueltos.
- Razonamiento multi-paso acotado: decidir si buscar, formular la consulta, leer los resultados y redactar la respuesta con cita.
- Respuesta fundamentada: copia literal de nombres, fechas, tasas y enlaces de fuente; rechazo explicito cuando no hay registro.
- Entrada de imagen (heredada del modelo base, no reentrenada).
- Capacidad multilingue con cambio de idioma segun la pregunta del usuario.
- Restricciones aprendidas: no emite opiniones politicas ni consejo legal o medico.
- Formato de respuesta controlado: tres frases o menos, comenzando por el hecho y terminando con la linea de fuente.

## Casos de uso

- Asistente ciudadano offline en Android: la aplicacion integra el bundle LiteRT-LM y responde consultas sobre tramites (por ejemplo, coste de un certificado NBI o linea de atencion del SSS) sin conexion, usando registros guardados y fechados. El modelo es adecuado porque su tamano de 3,0 GB int4 cabe en un telefono moderno y su latencia mediana es de 1,5 s hasta la primera palabra.
- Atencion al ciudadano en idiomas regionales: un usuario plantea la pregunta en cebuano, waray o ilocano y el modelo busca en ingles y responde en ese mismo idioma, lo que cubre poblaciones que no consultan habitualmente en tagalo o ingles.
- Verificacion de tasas y requisitos administrativos: el modelo copia literalmente importes y fechas de los registros recuperados y cita la fuente, lo que permite a la aplicacion validar cada cantidad y nombre antes de mostrar la respuesta.
- Consulta de lineas de atencion y horarios oficiales: con la herramienta de busqueda como unica fuente, el modelo devuelve el numero o el horario exacto del registro y evita inventar datos de contacto.
- Integracion en puntos de informacion fisicos o quioscos: al ejecutarse en llama.cpp con el GGUF Q4_K_M (3,4 GB), puede desplegarse en hardware de bajo coste sin GPU dedicada para consultas de servicios publicos.
- Evaluacion y prototipado de asistentes para lenguas de bajos recursos: el adaptador LoRA publicado (97 MB) permite reproducir el ajuste y experimentar con nuevos dominios de recuperacion sin reentrenar el modelo base completo.
- Filtrado de consultas fuera de dominio: el modelo aprende a no buscar en saludos o conversacion trivial y a declarar en una frase que no tiene registro cuando los resultados no responden, lo que reduce respuestas inventadas en produccion.

## Benchmarks y rendimiento

Los datos publicados en la model card son de comportamiento y latencia, no de benchmarks academicos estandar:

| Metrica | Kuya J v3 | Gemma 4 E2B original |
|---|---|---|
| Busca cuando debe (122/126 preguntas de prueba) | 122 | 40 |
| Preguntas de historial correctas con palabras propias (sobre 40) | 21 | no disponible |
| Tokens por segundo en Snapdragon 8 Elite (GPU) | 28 | 43 |
| Primera palabra en Snapdragon 8 Elite (GPU) | 1,5 s | 1,3 s |
| Respuesta completa en Snapdragon 8 Elite (GPU) | 3,8 s | 3,2 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,0 GB en int4 (bundle LiteRT-LM) y 3,4 GB en Q4_K_M (GGUF), segun los tamanos de archivo publicados.
- GPU recomendadas: en movil, Snapdragon 8 Elite con GPU (datos medidos); en servidor no se especifican modelos concretos.
- Cabe en GPU de consumo: si, por el tamano de pesos; no se detallan modelos concretos de NVIDIA ni AMD.
- Opciones de despliegue: LiteRT-LM 0.20.0 o superior en Android (obligatorio para las operaciones fusionadas; en 0.18.1 cae a CPU con unos 9 s hasta la primera palabra), llama.cpp, Ollama y LM Studio con el GGUF, y PEFT para recargar el adaptador.
- Latencia y throughput: 28 tokens/s, 1,5 s hasta la primera palabra y 3,8 s para respuesta completa en Snapdragon 8 Elite con GPU (medianas sobre 40 preguntas de historial). El primer export rendia 21 tokens/s, 2,3 s y 5,2 s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuya J v3 (Gemma 4 E2B) | 4.628.569.635 totales, ~2B efectivos | no disponible | LoRA para busqueda y respuesta citada en 8 idiomas filipinos | gemma | Hugging Face (adaptador, GGUF, LiteRT-LM) |
| google/gemma-4-E2B-it | ~2B efectivos | no disponible | Modelo base multimodal texto e imagen | gemma | Hugging Face |
| Gemma 4 E2B original en LiteRT-LM | ~2B efectivos | no disponible | Bundle oficial optimizado para Android | gemma | Hugging Face (archivo de Google) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada. La comparacion disponible se limita al comportamiento de busqueda (122 frente a 40 invocaciones correctas) y al rendimiento en dispositivo (28 frente a 43 tokens/s).

## Limitaciones y advertencias

- El modelo no contiene conocimiento factual propio: depende por completo de la herramienta `search_kb` y de la calidad y actualidad de los registros que la aplicacion le suministre.
- Riesgo de alucinacion si la aplicacion no valida importes, fechas y nombres; la model card indica que la app comprueba cada dato antes de mostrarlo, lo que sugiere que el modelo por si solo no es suficiente.
- Cobertura limitada a servicios publicos filipinos; fuera de ese dominio su utilidad es marginal.
- Idiomas soportados acotados a ingles y siete lenguas filipinas; no se documenta soporte de espanol ni de otras lenguas.
- Longitud de contexto no disponible, lo que impide planificar conversaciones largas con garantias.
- El bundle LiteRT-LM requiere la version 0.20.0 o superior; en versiones anteriores el rendimiento cae drasticamente (unos 9 s hasta la primera palabra).
- El rendimiento movil medido (28 tokens/s) queda por debajo del archivo oficial de Google (43 tokens/s) por limitaciones del proceso de exportacion publico.
- Licencia gemma: el uso comercial esta sujeto a los terminos de la licencia de Gemma, que deben revisarse antes de desplegar el modelo en produccion.
- El adaptador se entreno con datos sinteticos (1.187 ejemplos), lo que puede introducir sesgos del modelo profesor y limitar la diversidad de formulaciones.
- No se han publicado evaluaciones de sesgo, robustez ni seguridad mas alla de las restricciones aprendidas en el prompt de sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sapinsapin/kuya-j-gemma4-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/sapinsapin/kuya-j-distill
- Repositorio de la aplicacion Kuya J: https://github.com/mr-jones123/kuya-j
- BetterGov.ph: https://bettergov.ph
- Primer export del bundle LiteRT-LM (commit 5bdb83c): https://huggingface.co/sapinsapin/kuya-j-gemma4-e2b/blob/5bdb83c76778846d013704b17f95cef3fe72f25e/kuyaj-v3.litertlm
