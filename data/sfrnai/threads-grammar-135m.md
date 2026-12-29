# SFRNai/Threads-Grammar-135M

## Resumen

Threads-Grammar-135M es un modelo de reescritura de texto en inglés desarrollado por SFRNai, afinado sobre SmolLM2-135M de Hugging Face TB (135 millones de parámetros totales). Su propósito es corregir mayúsculas, puntuación, ortografía, frases concatenadas y errores gramaticales habituales en mensajes cortos de móvil, con un enfoque explícito de ejecución local en el dispositivo sin acceso a red. Forma parte de la familia Threads Models y está pensado para integrarse en el teclado SFRN SpiritBoard.

Es relevante porque demuestra que un modelo de 135 millones de parámetros, cuantizable y desplegable en GPU de consumo o incluso en CPU/móvil, puede alcanzar una tasa de acierto de frase completa del 94,4% en un conjunto sellado de 1.000 mensajes de teléfono cuando se combina con un pipeline de postprocesado (beam search, guardas de reglas, selector con puntuación de modelo y comprobaciones de lenguaje). Es un caso práctico de corrección gramatical orientada a privacidad y baja latencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (misma arquitectura y tokenizador que SmolLM2-135M) |
| Parámetros totales | 134.515.008 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de SmolLM2-135M; valor concreto no especificado en la información disponible) |
| Tipos de cuantización | no disponible en la model card; al ser safetensors y compatible con SmolLM2-135M, admite cuantizaciones estándar de llama.cpp/AWQ/GPTQ, pero no se listan oficialmente |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tensor names y shapes idénticos a SmolLM2-135M) |

## Arquitectura y entrenamiento

La arquitectura es la de SmolLM2-135M, un transformer causal de 134,5 millones de parámetros con el mismo tokenizador. El modelo no introduce cambios estructurales: los pesos usan los mismos nombres y formas de tensor que el modelo base, por lo que es intercambiable en herramientas que esperan un checkpoint Llama-compatible.

El entrenamiento se realizó con datos generados internamente por el autor: pares de texto con errores y pares escritos manualmente. No se emplearon conjuntos públicos de corrección. Según la model card, la versión actual (25 de diciembre de 2026) añade entrenamiento con frases de estilo de aprendices elaboradas internamente, lo que mejora el rendimiento en escritura de aprendices a costa de una ligera bajada en el test de mensajes de móvil frente a la versión anterior (24 de diciembre de 2026). El formato de prompt se especifica por identificadores de token, no por texto: `[1] texto sucio [2] texto limpio [0]`, alimentando `[1] + sucio + [2]` y decodificando hasta `[0]`. No se documenta uso de RLHF o DPO.

El pipeline completo que produce los resultados publicados incluye búsqueda por haz con 4 candidatos, una guarda basada en reglas, un selector que combina la puntuación del modelo con 0,6 veces la puntuación del SmolLM2-135M original (más 1 si el texto no cambia) y dos comprobaciones finales con modelo de lenguaje. El código del pipeline no está en el repositorio: los pesos por sí solos obtienen puntuaciones inferiores.

## Capacidades

- Corrección gramatical en inglés para mensajes cortos: mayúsculas, puntuación, ortografía, frases concatenadas y errores gramaticales frecuentes.
- Reescritura de texto sucio a texto limpio mediante formato de prompt basado en identifiers de token.
- Ejecución totalmente local en el dispositivo, sin acceso a red, orientada a privacidad.
- Capacidad de corrección de escritura de aprendices (mejorada en la versión actual con datos de estilo learner).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidad especial: modelo pequeño (135 M) pensado para integración en teclados y aplicaciones on-device.

## Casos de uso

- Corrección en teclados móviles: integrado como módulo de reescritura dentro del teclado SFRN SpiritBoard, el modelo corrige el texto del usuario antes de enviarlo, con inferencia local que evita enviar datos a servidores.
- Mensajería y chats de baja latencia: el tamaño de 135 M permite corregir mensajes de hasta una frase con latencia de milisegundos en GPU de consumo o de decenas de milisegundos en CPU, adecuado para autocompletado y corrección en tiempo real.
- Aplicaciones de privacidad estricta: al no requerir red ni servicios externos, encaja en entornos sanitarios, legales o corporativos donde no se permite sacar texto del dispositivo.
- Preprocesado de datos de usuario: normalizar mensajes ruidosos (mayúsculas, puntuación, spelling) antes de alimentar otro modelo o pipeline de análisis, mejorando la calidad de la entrada.
- Asistencia a estudiantes de inglés: la versión actual está entrenada con frases de estilo aprendiz, por lo que puede usarse para señalar y corregir errores comunes en ejercicios cortos.
- Prototipado rápido de corrección gramatical: por su licencia Apache 2.0 y tamaño reducido, es un punto de partida económico para equipos que quieren afinar su propio corrector sin partir de un modelo grande.
- Evaluación comparativa de pipelines: sirve como caso de estudio de cómo un pipeline de beam search, guardas de reglas y selección con modelo base mejora sustancialmente las métricas frente a los pesos solos.

## Benchmarks y rendimiento

Resultados publicados por el autor (pesos actuales del 25 de diciembre de 2026, pipeline completo):

| Test | Resultado |
|---|---|
| JFLEG test (scorer oficial) | 55,2 GLEU |
| CoNLL-2014 (scorer oficial) | 33,5 F0.5 |
| Test sellado, 1.000 mensajes de teléfono, coincidencia estricta de frase completa | 944 / 1.000 = 94,4% |

Versión anterior (24 de diciembre de 2026):

| Test | Resultado |
|---|---|
| Test sellado (1.000 mensajes de teléfono) | 953 / 1.000 |
| JFLEG test | 53,8 GLEU |

Nota: los resultados corresponden al pipeline completo (búsqueda por haz con 4 candidatos, guarda de reglas, selector combinado con SmolLM2-135M y dos comprobaciones de lenguaje). Los pesos solos obtienen puntuaciones inferiores, sin cifras publicadas. No se han publicado resultados de benchmarks adicionales ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 0,27 GB para los pesos (134,5 M de parámetros en 16 bits), más activaciones y caché KV mínimas; el repositorio ocupa 1,1 GB por incluir pesos y ficheros adicionales.
- En cuantización de 8 bits: en torno a 0,14 GB de pesos; en 4 bits, en torno a 0,07 GB.
- GPU recomendadas: no requiere GPU dedicada; cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1650) y también funciona en CPU moderna e integrada.
- Cabe en GPU de consumo y en dispositivos móviles de gama media; es apto para ejecución on-device.
- Opciones de despliegue: compatible con llama.cpp y Ollama por ser Llama-compatible con safetensors; también con Transformers de Hugging Face. La model card no documenta despliegues con vLLM o TGI, pero al ser un transformer Llama estándar son compatibles en principio.
- Latencia y throughput: no disponible; no se publican cifras oficiales de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Threads-Grammar-135M | 134,5 M | no disponible | 94,4% coincidencia exacta en 1.000 mensajes; 55,2 GLEU en JFLEG | Apache 2.0 | Hugging Face (SFRNai/Threads-Grammar-135M) |
| SmolLM2-135M (base) | 135 M | no disponible | Referencia base; no es un corrector gramatical especializado | Apache 2.0 | Hugging Face (HuggingFaceTB/SmolLM2-135M) |
| Modelos de corrección gramatical tipo GECToR / T5-small | no disponible | no disponible | No hay datos comparables en la información disponible | variable | variable |

Los datos de comparación con otros modelos de corrección gramatical no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo de lenguaje pequeño, puede introducir cambios no solicitados o inventar correcciones; el pipeline de guardas mitiga este riesgo, pero los pesos solos no.
- Rendimiento dependiente del pipeline: las cifras publicadas (94,4%, 55,2 GLEU) se obtienen solo con el pipeline completo; el código del pipeline no está en el repositorio, por lo que reproducirlas exige reimplementarlo.
- Solo inglés: no soporta castellano ni otros idiomas.
- Sin datos de contexto, cuantizaciones ni rendimiento oficiales: la model card no publica longitud de contexto, soporte de cuantizaciones ni cifras de latencia.
- Datos de entrenamiento cerrados: los datos son generados internamente y no se publican, lo que dificulta auditar sesgos o cobertura.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero las redistribuciones y modelos derivados deben conservar el fichero NOTICE y acreditar "Threads Models by SFRNai" y el modelo base SmolLM2-135M de Hugging Face TB.
- Modelo muy poco adoptado (52 descargas, 0 likes en el momento de la consulta); no hay comunidad ni soporte más allá del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/SFRNai/Threads-Grammar-135M
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
