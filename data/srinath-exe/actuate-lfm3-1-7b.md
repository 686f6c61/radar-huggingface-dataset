# srinath-exe/Actuate-LFM3-1.7B

## Resumen

Actuate-LFM3-1.7B es un ajuste fino (fine-tune) del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario srinath-exe, orientado a actuar como el "cerebro" de un agente de voz telefonico. El modelo recibe la transcripcion de lo que dice el cliente y decide que herramienta de negocio invocar (buscar un cliente, comprobar disponibilidad, reservar, cancelar, transferir) para despues emitir una o dos frases cortas que puedan leerse en voz alta. Resuelve el problema de la orquestacion de tool calling en entornos conversacionales de telefonia, donde la latencia y la naturalidad del habla son criticas.

El modelo parte de la arquitectura LFM3 de LiquidAI (1.728.801.536 parametros, aproximadamente 1,7 mil millones) y se ha entrenado mediante LoRA sobre el dataset nvidia/When2Call. La version actual es la v6 (diciembre de 2026) y segun la model card mejora sustancialmente a la base en correccion de juicio, reduccion de alucinaciones y F1 de tool calling, ademas de reducir la longitud media de las respuestas habladas.

Es relevante ahora porque propone un modelo pequeno (3,2 GB en bf16) que cabe en GPUs de consumo y esta especializado en un nicho concreto de produccion: agentes de voz para atencion al cliente. Su licencia lfm1.0 es restrictiva para uso comercial, lo que condiciona su adopcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LiquidAI LFM3), ajuste fino con LoRA |
| Parametros totales | 1.728.801.536 (aprox. 1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo se construye sobre LiquidAI/LFM3-1.7B, un transformer de aproximadamente 1,7 mil millones de parametros. El ajuste se realiza mediante LoRA sobre el dataset nvidia/When2Call, un conjunto orientado a decidir cuando y como invocar herramientas en conversaciones. La model card indica que el entrenamiento busca que el modelo extraiga nombres, horas, precios e identificadores de los resultados de las herramientas y produzca respuestas cortas y pronunciables.

Entre las innovaciones destacables del ajuste estan el uso de un system prompt estructurado (hechos del negocio, politicas, fecha actual y linea de calendario), la exposicion de herramientas como JSON Schema estilo OpenAI y la desactivacion del modo de razonamiento (thinking off) con temperatura 0 para inferencia determinista. El modelo admite multiples rondas de tool calling antes de emitir la respuesta hablada. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion completa del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional breve, orientada a lectura en voz alta.
- Tool calling y function calling con esquemas JSON estilo OpenAI.
- Razonamiento multi-paso con multiples rondas de llamadas a herramientas antes de responder.
- Extraccion de entidades (nombres, horas, precios, identificadores) a partir de resultados de herramientas.
- Manejo de ruido de reconocimiento de voz: la model card reporta mejoras de F1 de tool calling de 21,1 a 34,6 bajo ruido ASR.
- Generalizacion a negocios no vistos en entrenamiento (F1 de 29,8 a 37,5).
- Respuestas cortas y pronunciables (media de 33,1 palabras por respuesta).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Recepcion telefonica de clinicas y consultas: el modelo gestiona la conversacion, busca al paciente por telefono o nombre y comprueba disponibilidad antes de proponer una cita, apoyandose en sus herramientas y en el contexto de politicas del negocio.
- Reservas en restaurantes y servicios: interpreta la peticion del cliente, consulta huecos libres y confirma la reserva emitiendo una frase corta y natural apta para sintesis de voz.
- Atencion al cliente de comercio electronico: consulta el estado de pedidos, gestiona devoluciones y transferencias a un humano cuando la peticion queda fuera de alcance, con respuestas breves que evitan listas y markdown.
- Centros de llamadas de soporte tecnico de primer nivel: identifica al cliente, clasifica la incidencia y escala al departamento adecuado mediante llamadas a herramientas, manteniendo turnos cortos y baja latencia (196 ms p50 hasta accion completa en L40S).
- Agendamiento de citas en peluquerias y talleres: confirma fechas y horas extrayendo los datos de los resultados de las herramientas y pidiendo un dato faltante cada vez.
- Verificacion y actualizacion de datos de clientes: localiza al cliente por telefono, valida campos y actualiza el registro tras confirmacion explicita, respetando las politicas de acciones irreversibles.
- Triaje de llamadas entrantes: decide si la peticion puede resolverse con herramientas o requiere transferencia a una persona, reduciendo el tiempo hasta una accion completa.

## Benchmarks y rendimiento

Datos de la model card (conjunto de prueba fresco de diciembre de 2026, 405 elementos puntuados, mismos prompts, misma GPU L40S y mismo motor de servicio para base y ajustado):

| Metrica | Base LFM3-1.7B | Actuate v6 |
|---|---|---|
| Judged correct | 33,1% | 65,2% |
| Hallucination | 21,2% | 5,2% |
| Tool-call F1 | 26 | 37,1 |
| First call exact | 32,6 | 39,2 |
| Right action | 61,2 | 71,6 |
| Missed calls | 28,7 | 26 |
| Invalid calls | 16,3 | 10,5 |
| Speakable reply | 39,5% | 95,3% |
| Words per reply | 68,9 | 33,1 |

Comparativa v6 frente a v2 en el mismo test (135 elementos juzgados): judged correct 50,4% a 62,2%, hallucination 8,9% a 3,0%, tool-call F1 28,7 a 36,0, invalid calls 5,9% a 11,0% y missed calls 42,4% a 30,5%. Bajo ruido de reconocimiento de voz real, F1 de tool calling 21,1 a 34,6; en negocios no vistos en entrenamiento, F1 de 29,8 a 37,5. Tiempo hasta accion completa (L40S, p50): 287 ms en base frente a 196 ms en Actuate v6.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB en bf16 (pesos de 3,2 GB mas overhead), y del orden de 1-2 GB en cuantizaciones de 4 bits si se generan.
- GPU recomendadas: L40S (usada en los benchmarks), A100, H100 para produccion; RTX 4090 y RTX 3090 sobradas por VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM en bf16 y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: transformers con trust_remote_code y custom_code; compatible con endpoints; vLLM, TGI, llama.cpp y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: 196 ms p50 hasta accion completa en L40S segun la model card; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Actuate-LFM3-1.7B | 1,7B | no disponible | Tool calling para agentes de voz | lfm1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible | Modelo generalista | lfm1.0 | Hugging Face |
| Actuate v2 | 1,7B | no disponible | Version anterior del ajuste | lfm1.0 | Hugging Face (tag v2) |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado solo en ingles y en dominios de negocio concretos, puede fallar fuera de ese ambito.
- Riesgo de alucinacion: la model card reporta un 5,2% de alucinacion en el conjunto de prueba, no es cero; pueden aparecer datos inventados en escenarios no cubiertos.
- Limitaciones de contexto e idioma: solo ingles; longitud de contexto no disponible.
- Restricciones de licencia: licencia lfm1.0 (other), que condiciona el uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en produccion.
- Caveats para produccion: requiere un system prompt estructurado concreto, thinking off y temperatura 0; el modelo depende de un front-end de voz (ASR o modelo duplex) y de un backend de herramientas; la calidad cae con ruido ASR y en negocios no vistos en entrenamiento (F1 de 37,5 frente a 37,1 global).
- El ajuste se ha realizado con LoRA y el repositorio incluye adaptadores y pesos fusionados; conviene verificar la version (v6) y el tag v2 si se necesita reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/srinath-exe/Actuate-LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/When2Call
- Imagen comparativa base vs Actuate v6: https://huggingface.co/srinath-exe/Actuate-LFM3-1.7B/resolve/main/assets/lfm3_v6.png
- Licencia: https://huggingface.co/srinath-exe/Actuate-LFM3-1.7B/blob/main/LICENSE
