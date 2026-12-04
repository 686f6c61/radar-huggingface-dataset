# YuujiLab/Gemma4-26B-A4B-Uncensored-HauhauCS-Mirror

## Resumen

Gemma4-26B-A4B-Uncensored-HauhauCS-Mirror es un espejo de archivo del modelo HauhauCS/Gemma4-26B-A4B-Uncensored-HauhauCS-Balanced, un ajuste fino sin rechazo (uncensored) del modelo multimodal google/gemma-4-26B-A4B-it. Lo publica YuujiLab con el objetivo declarado de preservar a largo plazo las cuantizaciones GGUF y el proyector multimodal, no de desarrollar un modelo nuevo. El trabajo de cuantizacion, calibracion imatrix y eliminacion de rechazos corresponde al autor original HauhauCS.

Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 25.233.142.046 parametros totales y aproximadamente 4 mil millones de parametros activos por token, segun indica el sufijo A4B del nombre. Es multimodal: acepta entrada de imagen y texto y genera texto (pipeline image-text-to-text), lo que lo hace apto para tareas de vision-lenguaje ademas de generacion de texto puro.

Su relevancia actual radica en dos factores: por un lado, ofrece una variante sin filtros de rechazo sobre una base Gemma 4 reciente, algo demandado por la comunidad para tareas creativas y de investigacion; por otro, al distribuirse en GGUF con perfil de cuantizacion Q4_K_P calibrado con imatrix, permite ejecutar un modelo MoE multimodal de 25B en hardware de consumo. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer multimodal, base google/gemma-4-26B-A4B-it |
| Parametros totales | 25.233.142.046 |
| Parametros activos | ~4B (por el sufijo A4B del nombre; no confirmado en la model card) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server con `-c 32768`) |
| Tipos de cuantizacion | GGUF Q4_K_P (perfil imatrix); proyector multimodal en f16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_P) y mmproj GGUF (f16) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer con capas de Mixture of Experts que activa aproximadamente 4 mil millones de parametros por token sobre un total de 25,2 mil millones. Incluye un proyector multimodal (mmproj) que conecta un codificador de vision con el decodificador de lenguaje, habilitando la entrada de imagenes junto al texto. Los detalles exactos de la arquitectura interna (numero de capas, dimension del experto, atencion) no se detallan en la model card del espejo.

El ajuste fino realizado por HauhauCS se orienta a eliminar los comportamientos de rechazo (un-refusal tuning), es decir, a reducir las negativas del modelo ante peticiones que el modelo base rechazaria. La cuantizacion Q4_K_P se calibro con imatrix, una tecnica que usa estadisticas de activacion para mejorar la fidelidad de la cuantizacion a 4 bits. No se especifican en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Razonamiento y respuesta a instrucciones heredados del modelo base Gemma 4.
- Entrada multimodal imagen-texto: procesa imagenes junto a texto gracias al proyector mmproj.
- Generacion de codigo y tareas de matematicas (capacidades propias de la familia Gemma 4; no verificadas en esta variante).
- Comportamiento sin rechazo (uncensored): responde a peticiones que el modelo base filtraria.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integracion con APIs tipo OpenAI.
- Soporte de plantilla Jinja para formateo de chat en llama-server (`--jinja`).
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.
- Idiomas: no disponible.

## Casos de uso

- Investigacion sobre alineacion y rechazo: permite estudiar como cambia el comportamiento de un modelo Gemma 4 al eliminar los filtros de negativa, comparando respuestas frente al modelo base.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa con tematicas que el modelo base rechazaria, aprovechando la ventana de 32K tokens para textos largos.
- Analisis de imagenes en local: con el mmproj f16 se pueden procesar capturas, diagramas o fotografias y generar descripciones o extraer informacion, todo en hardware propio.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion Q4_K_P reduce el peso a un tamano manejable (repo de 18,1 GB) para ejecucion con llama.cpp u Ollama.
- Prototipado de asistentes conversacionales: la compatibilidad con endpoints y la plantilla Jinja facilitan montar un servidor compatible con APIs de chat para pruebas internas.
- Archivado y preservacion: como espejo de archivo, sirve para garantizar disponibilidad de los pesos si el repositorio original desaparece.
- Evaluacion de cuantizacion imatrix: util para medir la perdida de calidad de un perfil Q4_K_P frente al modelo en precision completa en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio original de HauhauCS para benchmarks y discusiones, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_P ocupa aproximadamente 18 GB en disco; con overhead de contexto y cache KV se recomienda al menos 20-24 GB de VRAM para contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40/80 GB, H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (4090, 3090). En 16 GB requeriria cuantizaciones mas agresivas no incluidas en este espejo.
- Opciones de despliegue: llama.cpp / llama-server (con `--mmproj` para vision), Ollama, y potencialmente otros runners compatibles con GGUF. El tag `endpoints_compatible` sugiere servidores con API estilo OpenAI.
- Latencia y throughput: no disponibles. Al ser MoE con ~4B activos, el coste por token es inferior al de un denso de 25B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma4-26B-A4B-Uncensored-HauhauCS (este) | 25,2B totales, ~4B activos | 32K | Apache 2.0 | MoE multimodal, sin rechazo, GGUF Q4_K_P |
| google/gemma-4-26B-A4B-it (base) | 25,2B totales, ~4B activos | no disponible | Apache 2.0 | Modelo oficial con filtros de rechazo |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Al estar ajustado para eliminar rechazos, puede generar contenido inapropiado, ofensivo o potencialmente danino; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la eliminacion de rechazos no corrige este problema y puede agravar la confianza en respuestas erroneas.
- No se documentan los idiomas soportados ni el rendimiento multilingue de esta variante.
- La licencia Apache 2.0 se declara en la model card, pero conviene verificar las condiciones del modelo base Gemma 4 y del ajuste de HauhauCS antes de uso comercial.
- Es un espejo de archivo: puede no recibir actualizaciones ni correcciones del autor original.
- Solo se distribuye la cuantizacion Q4_K_P; no hay pesos en safetensors ni otras precisiones en este repositorio.
- El contexto de 32K es el valor del ejemplo de uso, no una especificacion oficial confirmada del modelo base.
- No se confirma soporte de tool calling ni de agentes multi-paso en esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YuujiLab/Gemma4-26B-A4B-Uncensored-HauhauCS-Mirror
- Modelo original (upstream): https://huggingface.co/HauhauCS/Gemma4-26B-A4B-Uncensored-HauhauCS-Balanced
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Perfil del autor del ajuste: https://huggingface.co/HauhauCS
