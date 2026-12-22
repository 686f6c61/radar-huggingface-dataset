# xd00x/Neurolenin-2B-v2-GGUF

## Resumen

Neurolenin-2B-v2-GGUF es la version cuantizada en formato GGUF del modelo Neurolenin-2B-v2, un ajuste fino en ruso desarrollado por el usuario xd00x sobre la base Qwen/Qwen3.5-2B. El modelo esta especializado en generacion de texto con estilo de roleplay en ruso, entrenado sobre el dataset propio xd00x/Neurolenin-v2, que segun la model card contiene fragmentos literales de una fuente denominada PSS junto con preguntas autenticas y reconstruidas y respuestas estilizadas.

El modelo cuenta con 2.390.384.448 parametros en pesos completos (aproximadamente 2,4 mil millones) y se distribuye en cuantizaciones GGUF para su uso con llama.cpp. Su relevancia radica en ser un ejemplo de ajuste fino pequeno (LoRA de rango 64 seguido de DPO) orientado a un nicho linguistico concreto, el ruso, con un pipeline de evaluacion automatica documentado por el autor.

La model card advierte explicitamente de que las respuestas no son citas ni testimonios historicos, que pueden aparecer hechos inventados y respuestas sesgadas, y que los mecanismos de seguridad del modelo base han sido modificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | 2.390.384.448 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de llama-server de la model card) |
| Tipos de cuantizacion | GGUF: Q4_K_M y BF16 |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y aplica un ajuste fino supervisado (SFT) con un adaptador LoRA de rango 64 durante una epoca sobre 11.824 dialogos de entrenamiento. Segun la model card, esos dialogos incluyen fragmentos literales de PSS, preguntas autenticas y reconstruidas, y respuestas estilizadas. Posteriormente se aplica DPO (Direct Preference Optimization) sobre 540 pares de preferencia, donde el par positivo es una respuesta de referencia y el negativo es un error fresco generado por la propia modelo SFT.

Los adaptadores LoRA se fusionaron en los pesos base, la matriz de salida se separo de las embeddings y se aplico una correccion denominada head-fix. La model card indica que el modelo requiere soporte para la arquitectura qwen35 en llama.cpp y que el modo de razonamiento debe desactivarse (parametro --reasoning off). No se proporcionan datos sobre el numero total de tokens de entrenamiento ni sobre la composicion detallada del dataset mas alla de lo indicado.

## Capacidades

- Generacion de texto conversacional en ruso con estilo de roleplay.
- Capacidad de mantener contexto de dialogo multi-turno si se pasa la historia completa, segun indica el autor.
- Modo de razonamiento desactivado por defecto; la model card indica que debe usarse con --reasoning off.
- Capacidad de incorporar correcciones del usuario cuando se reenvia el historial completo de la conversacion.
- No se documentan capacidades de vision, audio, tool calling ni function calling.
- No se documentan capacidades de agentes ni razonamiento multi-paso.

## Casos de uso

- Roleplay conversacional en ruso: el modelo esta entrenado especificamente para respuestas estilizadas en ruso, por lo que puede usarse en escenarios de personajes o simulacion de interlocutores dentro de un nicho linguistico concreto.
- Generacion de dialogos de ficcion en ruso: util para autores que necesiten borradores de conversaciones con un registro estilizado, siempre que se revise el contenido por la advertencia de hechos inventados.
- Prototipos de chatbots en ruso de baja latencia: al ser un modelo de 2,4B en GGUF Q4_K_M, puede desplegarse en hardware modesto para pruebas de concepto de asistentes conversacionales en ruso.
- Experimentacion academica con tecnicas de ajuste fino: el pipeline documentado (LoRA + DPO + head-fix) sirve como caso de estudio reproducible para investigadores que quieran replicar el metodo sobre otros dominios.
- Evaluacion de modelos con juez local: el autor documenta un protocolo de comparacion ciega por pares con un modelo juez local sobre 600 escenarios, reutilizable como metodologia de evaluacion automatica.
- Despliegue local con llama.cpp: el formato GGUF y el ejemplo de llama-server permiten integrar el modelo en aplicaciones de escritorio o servidores locales sin dependencias de nube.

## Benchmarks y rendimiento

La model card incluye una evaluacion automatica de comparacion ciega por pares entre v2 y v1 sobre 600 escenarios, con orden de respuestas aleatorizado y un modelo juez local. El autor advierte de que no es una evaluacion experta.

| Metrica | v1 | v2 |
|---|---|---|
| Victorias en comparacion ciega (600 escenarios) | 145 | 284 |
| Empates | 171 | 171 |
| Tasa de victoria v2 | - | 66,2% (sign test p=1,8e-11) |
| Language | 2,64 | 3,54 |
| Depth | 1,61 | 2,30 |
| Position | 2,41 | 2,14 |
| History | 2,49 | 2,42 |
| Role | 4,71 | 4,80 |
| Reaction | 2,19 | 2,32 |
| Coherence | 2,27 | 2,57 |
| Pares que consideran ambas versiones de las condiciones iniciales | 16,0% | 12,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion Q4_K_M, aproximadamente 1,5-2 GB de VRAM; con BF16, aproximadamente 5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para Q4_K_M (RTX 3060, RTX 4060, etc.); para BF16 se recomienda al menos 8 GB (RTX 3070, RTX 4070 o superior).
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas para la version Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama y cualquier runtime compatible con GGUF y soporte para la arquitectura qwen35.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Neurolenin-2B-v2-GGUF | 2,39B | 8192 (segun ejemplo) | Ruso | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | Multilingue | No disponible | No disponible |
| Neurolenin-2B-GGUF (v1) | ~2,39B | No disponible | Ruso | Apache 2.0 | GGUF |

La comparativa con otros modelos de roleplay en ruso de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que las respuestas no son citas ni testimonios historicos y que pueden contener hechos inventados.
- Se documentan posibles respuestas sesgadas.
- Los mecanismos de seguridad del modelo base han sido modificados, lo que implica un riesgo adicional en produccion.
- El modelo esta entrenado unicamente en ruso; no se garantiza un rendimiento adecuado en otros idiomas.
- La evaluacion de calidad se basa en un modelo juez local y no en expertos humanos, segun reconoce el autor.
- La puntuacion de "position" empeora de v1 a v2 (2,41 a 2,14) y la de "history" tambien desciende ligeramente (2,49 a 2,42), lo que sugiere posibles regresiones en el seguimiento de condiciones iniciales e historial.
- Requiere soporte especifico para la arquitectura qwen35 en el runtime de llama.cpp.
- El modo de razonamiento debe desactivarse explicitamente.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias sobre contenido inventado y sesgos deben tenerse en cuenta en cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xd00x/Neurolenin-2B-v2-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/xd00x/Neurolenin-v2
- Modelo anterior (v1): https://huggingface.co/xd00x/Neurolenin-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
