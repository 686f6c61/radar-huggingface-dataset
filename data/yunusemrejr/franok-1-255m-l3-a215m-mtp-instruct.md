# yunusemrejr/Franok-1-255M-L3-A215M-MTP-Instruct

## Resumen

Franok-1-255M-L3-A215M-MTP-Instruct es un modelo de lenguaje experimental de tipo híbrido y MoE desarrollado por yunusemrejr, pensado para uso local y orientado a conversación en inglés y turco. Combina capas Mamba-2 con atención multi-query y un esquema de mezcla de expertos con un experto compartido y cuatro expertos enrutados por capa, además de una cabeza de predicción multi-token (MTP) y una cabeza de incertidumbre.

El modelo declara 256.264.861 parámetros únicos y 215.871.480 evaluaciones de parámetros activos por token, con una ventana de contexto de 16.384 tokens y un vocabulario de 16.384 entradas con embeddings de entrada y salida compartidos. La versión 2.9.0 incorpora un adaptador de instrucciones fusionado en los pesos nativos, GGUF y WebGPU.

Su relevancia radica en ser un caso de estudio de arquitectura eficiente (Mamba-2 + MoE + MTP) con despliegue en llama.cpp, navegador WebGPU y una app de escritorio, aunque sus propias evaluaciones muestran un rendimiento muy limitado en generación exacta y recuperación de información en conversaciones largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + atención multi-query, MoE con 1 experto compartido y 1 de 4 enrutados por capa, con cabeza MTP y cabeza de incertidumbre |
| Parametros totales | 256.264.861 únicos |
| Parametros activos | 215.871.480 evaluaciones por token |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF), Q4 en 9 shards WebGPU, BF16 nativo |
| Idiomas soportados | Inglés y turco |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16 nativo), GGUF, WebGPU (manifest con 9 shards Q4) |

## Arquitectura y entrenamiento

La arquitectura se organiza en ocho capas físicas que forman una secuencia de 16 capas: un núcleo de cuatro capas se ejecuta tres veces entre dos capas de entrada y dos de salida. Cada capa emplea Mamba-2, atención multi-query y un bloque MoE con un experto compartido y uno de cuatro expertos enrutados. El tokenizador tiene 16.384 entradas y comparte la tabla de embeddings entre entrada y salida.

El entrenamiento partió de pesos originales del proyecto. La continuación bilingüe añadió 159.989.760 tokens de entrenamiento en inglés y turco. El ajuste de instrucciones cubrió 154.038 conversaciones, de las cuales 62.449 eran multiturno, procesando 88.848.877 tokens de entrada, de los que 25.247.295 contribuyeron a la pérdida de respuesta; el ejemplo más largo tuvo 8.800 tokens de entrada. Se entrenaron adaptadores de rango 32 en 36 proyecciones (atención, Mamba-2 y experto compartido), con 3.062.337 parámetros entrenables en total entre adaptadores y cabeza de incertidumbre. La pérdida de respuesta en validación (2.076 ejemplos) bajó de 3,6009 a 2,4957 en la última actualización.

Los datos de instrucción incluyen OpenAssistant, Aya, GSM8K, ROPES, SmolTalk, Turkish Chat Max 25K y ejemplos sintéticos de Franok. Los datos de ARC se usaron como filtro de solapamiento y conjunto de evaluación, aunque el autor advierte que el filtro no descarta toda contaminación.

## Capacidades

- Generación de texto conversacional en inglés y turco.
- Modo instructivo con adaptador fusionado en pesos nativos, GGUF y WebGPU.
- Soporte de conversación multiturno (62.449 conversaciones multiturno en el ajuste).
- Cabeza de predicción multi-token (MTP) en el checkpoint nativo; no usada por llama.cpp estándar.
- Cabeza de incertidumbre separada para estimar falta de información (con errores de clasificación documentados).
- Ejecución en navegador WebGPU y en app de escritorio Ubuntu.
- Integración con llama.cpp mediante GGUF Q4_K_M.
- Herramientas opcionales de la app (búsqueda de conversación, lectura de pasajes, diccionarios, hechos locales) que se ejecutan aparte del decodificador.
- No se documentan capacidades de visión, audio, tool calling ni function calling.

## Casos de uso

- Asistente conversacional local en inglés y turco: el modelo puede mantener diálogos multiturno en un equipo de escritorio sin GPU dedicada, con un rendimiento medido de 123,4 tokens generados por segundo en CPU Ryzen 5 7530U con cuatro hilos.
- Despliegue en navegador mediante WebGPU: los nueve shards Q4 permiten ejecutar el modelo en un navegador compatible con WebGPU sin adaptador separado, útil para demos y prototipos.
- Experimentación con arquitecturas híbridas Mamba-2 + MoE: el checkpoint nativo y el repositorio permiten estudiar el comportamiento de una pila de 8 capas físicas expandida a 16 con MoE y MTP.
- Evaluación de cabeza de incertidumbre: útil como caso de estudio de clasificadores de "información ausente", aunque el propio autor reporta 0/110 aciertos en preguntas respondibles y 50/50 fallos en no respondibles a umbral 0,5.
- Integración en pipelines de llama.cpp: el GGUF Q4_K_M permite servir el modelo con `llama-cli` y contexto de 16.384 tokens con KV cache cuantizada (q8_0), adecuado para entornos con recursos limitados.
- Búsqueda aumentada con fuentes locales: la app permite el modo "Sources only", que busca sin generación libre, útil cuando se prioriza trazabilidad sobre fluidez.
- Prototipado de asistentes de bajo coste en CPU: al ser un modelo de ~256M parámetros con ~216M activos, puede ejecutarse en portátiles sin GPU, aunque con calidad limitada.

## Benchmarks y rendimiento

| Métrica | Original | 2.9.0 |
|---|---:|---:|
| Pérdida de respuesta en inglés (menor es mejor) | 5,164 | 4,133 |
| Pérdida de respuesta en turco (menor es mejor) | 9,546 | 4,010 |
| Respuestas en inglés preferidas con la pregunta correcta | 34/55 | 40/55 |
| Respuestas en turco preferidas con la pregunta correcta | 27/55 | 41/55 |
| Respuestas exactas por generación greedy | 0/110 | 0/110 |
| Respuesta esperada en cualquier parte de la réplica | 0/110 | 2/110 |
| ARC-Easy, normalizado por longitud | 30/96 | 30/96 |
| ARC-Easy, sin pregunta | 31/96 | 33/96 |
| Código exacto recordado de una conversación | 0/24 | 0/24 |
| Código proporcionado cuando no había uno vigente | 0/24 | 9/24 |

Rendimiento local en AMD Ryzen 5 7530U con cuatro hilos CPU (llama-bench, tres repeticiones): 446,5 tokens de prompt por segundo en un prompt de 128 tokens y 123,4 tokens generados por segundo en una generación de 64 tokens.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~256M parámetros únicos, la inferencia en BF16 ronda los 0,5-1 GB de pesos, y en Q4_K_M aproximadamente 0,2-0,3 GB, más KV cache para 16.384 tokens.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU y WebGPU.
- Cabe en GPU de consumo: sí, por tamaño, aunque no hay datos oficiales de VRAM ni de rendimiento en GPU.
- Opciones de despliegue: llama.cpp (`llama-cli` con `-c 16384 -ctk q8_0 -ctv q8_0 -cnv`), checkpoint nativo PyTorch con el loader del proyecto, navegador WebGPU y app Ubuntu.
- Latencia y throughput: 446,5 tok/s de prompt y 123,4 tok/s de generación en CPU Ryzen 5 7530U con cuatro hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Franok-1-255M-L3-A215M-MTP-Instruct | 256M únicos / 216M activos | 16.384 | MIT | Hugging Face, GGUF, WebGPU |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo puede inventar hechos y perder el hilo de las correcciones; recomienda verificar contra la fuente original.
- Generación exacta muy baja: 0/110 respuestas exactas en greedy y solo 2/110 con la respuesta esperada en cualquier parte de la réplica.
- Recuperación en conversaciones largas: con 48 conversaciones y 4, 48 o 160 intercambios distractores, el decodificador no reprodujo ninguno de los 24 códigos activos y proporcionó un código en 9 casos donde no había uno vigente. Una ventana de 16.384 tokens no garantiza recuerdo.
- Cabeza de incertidumbre con errores: a umbral 0,5 marcó 0/110 preguntas respondibles como falta de información y falló 50/50 preguntas no respondibles.
- Contaminación potencial: el filtro de solapamiento con ARC no descarta toda contaminación.
- Idiomas: solo inglés y turco; no hay soporte documentado de otros idiomas.
- llama.cpp estándar no usa las cabezas MTP ni de incertidumbre; solo el backbone desenrollado de 16 capas.
- La capa heredada de polaco pertenece al modelo original y no debe combinarse con estos pesos.
- El delta de `adapters/2.9.0/` solo debe aplicarse al checkpoint base de `continuation/2.9.0/native_hf/`; aplicarlo al checkpoint raíz lo duplicaría.
- Licencia MIT: permite uso comercial, pero el modelo no está validado para producción por calidad.

## Enlaces

- Hugging Face: https://huggingface.co/yunusemrejr/Franok-1-255M-L3-A215M-MTP-Instruct
- Repositorio GitHub: https://github.com/yunusemrejr/Franok
- App web: https://franok.yunusemrevurgun.com/
- Descargas app Ubuntu: https://franok.yunusemrevurgun.com/downloads/ubuntu
- Documentación de continuación: https://github.com/yunusemrejr/Franok/blob/main/docs/franok-1-continuation.md
- Evaluación bilingüe: https://github.com/yunusemrejr/Franok/blob/main/eval/franok1/continuation.py
- Muestra de ciencia ARC: https://github.com/yunusemrejr/Franok/blob/main/eval/franok1/ARC.md
- Test de historial largo: https://github.com/yunusemrejr/Franok/blob/main/eval/franok1/long_chat.py
- Pesos originales: https://huggingface.co/yunusemrejr/Franok-1-255M-L3-A215M-MTP-Instruct/tree/f1befe27b16686d689bbb5709af2d6271649a653
