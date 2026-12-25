# quynhphuong1209/Rehab-Qwen3.5-2B-GGUF

## Resumen

Rehab-Qwen3.5-2B-GGUF es un modelo de generacion de texto en vietnamita e ingles, adaptado mediante LoRA a partir de Qwen/Qwen3.5-2B por el usuario quynhphuong1209. Su proposito es redactar respuestas de rehabilitacion a partir de pasajes de referencia que se le suministran en el mensaje de sistema, pensado para integrarse en un sistema mayor llamado Rehab AI Monitor que incorpora un recuperador multilingue E5 y comprobaciones de salida.

El modelo se distribuye en formato GGUF cuantizado en Q4_K_M (1,3 GB de repositorio), listo para ejecutarse con llama.cpp. No es un modelo autonomo de conocimiento clinico: el autor advierte explicitamente de que las protecciones del sistema Rehab AI Monitor no estan presentes al usar el GGUF aisladamente y de que no debe emplearse para decisiones clinicas.

Su relevancia actual es limitada pero ilustrativa: muestra un flujo completo de especializacion de bajo coste (congelado de capas iniciales, LoRA de rango 16 en las seis ultimas capas, fusion y cuantizacion) sobre un modelo base pequeno de 2B, con un dataset de solo 2.424 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-2B); adaptacion LoRA fusionada |
| Parametros totales | 2B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B. Se congelaron las primeras 18 capas y se entrenaron adaptadores LoRA de rango 16 sobre las seis ultimas capas durante 2 epocas, con 2.424 ejemplos derivados de materiales preparados del proyecto, incluyendo preguntas y respuestas sinteticas. Los adaptadores se fusionaron en el modelo base antes de la cuantizacion Q4_K_M.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales mas alla del propio proceso de adaptacion LoRA y la cuantizacion para llama.cpp. El autor indica que el modelo esta pensado para recibir un pasaje de referencia en el mensaje de sistema y una pregunta en el mensaje de usuario, manteniendo las respuestas ancladas a dicho pasaje.

## Capacidades

- Generacion de texto conversacional en vietnamita e ingles, orientada a redactar respuestas de rehabilitacion a partir de material de referencia proporcionado.
- Condicionamiento por pasaje: el modelo espera un pasaje de referencia en el mensaje de sistema y una pregunta en el de usuario.
- Soporte de conversaciones multi-turno (tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documenta soporte multilingue mas alla de vietnamita e ingles.

## Casos de uso

- Borrador de respuestas informativas en rehabilitacion: el modelo redacta respuestas a partir de un pasaje de referencia suministrado en el mensaje de sistema, util como primer borrador que un profesional revisa antes de su uso.
- Asistente de consulta documental en vietnamita e ingles: integrado tras un recuperador (como el E5 multilingue mencionado por el autor) para responder preguntas sobre materiales de rehabilitacion previamente indexados.
- Prototipado de sistemas RAG de bajo coste: al ser un GGUF de 1,3 GB con licencia Apache 2.0, sirve para validar pipelines de recuperacion y generacion en entornos con recursos limitados.
- Generacion de preguntas y respuestas sinteticas de dominio: el propio proceso de entrenamiento sugiere su uso para ampliar datasets de rehabilitacion con pares pregunta-respuesta.
- Despliegue local en CPU o GPU modesta con llama.cpp: adecuado para pruebas de concepto en portatiles o servidores sin GPU dedicada, dado el tamano reducido del archivo cuantizado.
- Evaluacion academica de adaptacion LoRA en modelos de 2B: el repositorio documenta el proceso (capas congeladas, rango, epocas, numero de ejemplos) y puede servir como referencia metodologica reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona 60 ejemplos reservados para evaluacion, pero advierte que comparten parte de la formulacion de preguntas con el entrenamiento y que no establecen generalizacion a nuevos pacientes ni eficacia clinica. No se proporcionan metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB para el archivo Q4_K_M; el consumo real anadira el overhead de llama.cpp y la cache KV, no cuantificados en la informacion disponible.
- GPU recomendadas: no disponible; por el tamano del archivo cabe en practicamente cualquier GPU consumer, aunque no se documentan pruebas.
- Cabe en GPU consumer: si, con la cuantizacion Q4_K_M publicada; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp (libreria declarada en el repositorio), con soporte de Qwen3.5 requerido segun el autor; compatible con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rehab-Qwen3.5-2B-GGUF | 2B (no verificado) | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible en esta ficha | no disponible | HF |
| Alternativas de 2B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria; el unico comparable directo documentado es el modelo base Qwen/Qwen3.5-2B, del que este modelo deriva por adaptacion LoRA.

## Limitaciones y advertencias

- El autor advierte explicitamente de que no debe usarse para decisiones clinicas.
- Las protecciones del sistema Rehab AI Monitor (recuperador E5 multilingue, pasajes por rol y comprobaciones de salida) no estan presentes al usar el GGUF de forma aislada.
- Riesgo de alucinacion: el modelo puede malinterpretar preguntas o producir consejos o cifras no respaldados por el pasaje de referencia.
- Los 60 ejemplos reservados comparten formulacion de preguntas con el entrenamiento; no demuestran generalizacion a nuevos pacientes ni eficacia clinica.
- Cobertura linguistica limitada a vietnamita e ingles.
- Entrenamiento con solo 2.424 ejemplos, lo que limita la amplitud de dominio.
- La cuantizacion Q4_K_M puede introducir perdida de precision respecto al modelo fusionado en precision completa.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias clinicas del autor deben respetarse en cualquier despliegue en produccion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quynhphuong1209/Rehab-Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Modelo base (raiz): https://huggingface.co/Qwen/Qwen3.5-2B
