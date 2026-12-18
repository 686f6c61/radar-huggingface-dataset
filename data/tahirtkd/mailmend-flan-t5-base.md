# tahirtkd/mailmend-flan-t5-base

## Resumen

MailMend es un modelo de generacion de texto especializado en reescribir borradores de correo electronicos informales, telegraficos o con un tono brusco en correos claros, educados y profesionales. Lo desarrolla el usuario tahirtkd y se publica en Hugging Face bajo el identificador `tahirtkd/mailmend-flan-t5-base`. Parte del modelo base `google/flan-t5-base` de Google, un transformer encoder-decoder de tipo T5 con 247,6 millones de parametros, y se ha ajustado mediante fine-tuning supervisado sobre un conjunto de 896 pares de borrador y reescritura.

El problema que aborda es cotidiano: muchas personas, en especial profesionales noveles y hablantes no nativos de ingles, saben que quieren decir pero pierden tiempo puliendo el tono y la estructura. MailMend realiza esa transformacion en una sola pasada, con la instruccion prefijada "Rewrite this email to be clear and professional: ". Es relevante como ejemplo de modelo pequeno, de licencia permisiva (Apache 2.0) y facil de desplegar en hardware modesto, orientado a una tarea acotada de asistencia de escritura en lugar de a un uso generalista.

La ficha se basa unicamente en la informacion publicada en la model card y en los metadatos del Hub; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5 / Flan-T5) |
| Parametros totales | 247.577.856 (~247,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Flan-T5-base admite hasta 512 tokens de entrada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura T5 en su variante encoder-decoder, heredada de `google/flan-t5-base`, con 247,6 millones de parametros. Al ser un modelo seq2seq, recibe el borrador como texto de entrada y genera la reescritura como secuencia de salida, lo que encaja con tareas de transformacion de texto en lugar de generacion autoregresiva pura.

El ajuste se realizo durante 4 epocas sobre un dataset de 896 pares de borrador y reescritura, repartidos en 15 situaciones laborales cotidianas: solicitudes de permiso, prorrogas de plazo, peticiones de reunion, seguimientos, recordatorios de pago, disculpas, actualizaciones de estado, solicitudes de informacion, rechazos educados, notas de agradecimiento, quejas de clientes, candidaturas de empleo, reprogramaciones, presentaciones e informes de incidencias. Los borradores imitan la forma real de escribir de la gente y las reescrituras conservan los hechos (nombres, fechas, importes) mientras corrigen claridad y tono. El split de test de 90 filas queda reservado fuera del entrenamiento. La model card no documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el entrenamiento es de fine-tuning supervisado con el prefijo de instruccion indicado.

## Capacidades

- Generacion de texto orientada a la reescritura de correos electronicos en ingles.
- Transformacion de borradores telegraficos o de tono brusco en correos claros, educados y profesionales.
- Conservacion de hechos relevantes (nombres, fechas, importes) durante la reescritura, segun la model card.
- Cobertura de 15 situaciones laborales tipicas: permisos, plazos, reuniones, seguimientos, pagos, disculpas, estados, solicitudes, rechazos, agradecimientos, quejas, candidaturas, reprogramaciones, presentaciones e incidencias.
- Generacion con decodificacion por beam search (`num_beams=4` en el ejemplo de la model card) y limite de `max_new_tokens=256`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue no disponible: la model card restringe el uso al ingles.

## Casos de uso

- Asistencia de escritura para profesionales noveles: el modelo convierte un borrador rapido como "hi sir i wont come tomorrow fever. pls manage" en una solicitud de permiso educada con firma, reduciendo el tiempo de redaccion en correos laborales basicos.
- Soporte a hablantes no nativos de ingles: permite redactar en un ingles profesional y claro partiendo de una formulacion propia mas sencilla, sin necesidad de dominar el registro formal.
- Automatizacion de respuestas en bandejas compartidas: se puede integrar en un flujo que tome borradores internos y genere versiones pulidas antes del envio, gracias a su tamano reducido (247,6 M de parametros) y a su licencia Apache 2.0.
- Generacion de plantillas de correo para RR. HH.: solicitudes de permiso, prorrogas de plazo o candidaturas de empleo se pueden pre-redactar a partir de notas breves del empleado o reclutador.
- Recordatorios de pago y seguimientos comerciales: a partir de una nota como "where is the invoice?? need today", el modelo produce un recordatorio profesional que conserva el importe y la fecha.
- Gestion de quejas de clientes: reescritura de respuestas internas bruscas en comunicaciones diplomaticas antes de enviarlas al cliente.
- Prototipado de asistentes de escritura en local: al ser un modelo pequeno con pesos safetensors y licencia permisiva, sirve como base para experimentar con fine-tuning adicional o para desplegar en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un split de test de 90 filas reservado fuera del entrenamiento, pero no reporta metricas (BLEU, ROUGE, exactitud u otras) ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 247,6 M de parametros en precision completa (fp32) el modelo ocupa aproximadamente 1 GB de pesos, y en fp16/bf16 alrededor de 0,5 GB, a lo que se suma el overhead de activaciones y del tokenizador.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo cabe en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090, asi que tambien en A100 o H100 si se dispone de ellas.
- Cabe en GPU de consumo: si, por el tamano de 247,6 M de parametros; no se documenta un requisito minimo concreto.
- Opciones de despliegue: la model card muestra uso con `transformers` (`AutoTokenizer` y `AutoModelForSeq2SeqLM`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo T5 seq2seq, las opciones habituales de despliegue de modelos decoder-only no aplican directamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahirtkd/mailmend-flan-t5-base | 247,6 M | no disponible (base Flan-T5: hasta 512 tokens) | Reescritura de correos en ingles | Apache 2.0 | Hugging Face |
| google/flan-t5-base | 247,6 M | hasta 512 tokens | Instrucciones generales en ingles | Apache 2.0 | Hugging Face |
| google/flan-t5-large | ~780 M | hasta 512 tokens | Instrucciones generales en ingles | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base del que deriva y a su version grande, porque no se dispone de datos de benchmarks ni de otros modelos especializados en reescritura de correos en la informacion proporcionada. MailMend hereda tamano, arquitectura y licencia de `google/flan-t5-base`, y anade especializacion en la tarea de reescritura de correos mediante fine-tuning.

## Limitaciones y advertencias

- Solo ingles: la model card restringe el uso a correos laborales cortos en ingles.
- Dataset basado en plantillas: situaciones muy inusuales pueden recibir una reescritura generica.
- Riesgo de perder o alterar detalles: la model card advierte explicitamente de que el modelo puede omitir o modificar informacion; siempre hay que revisar la salida antes de enviarla.
- Tamano del dataset reducido (896 pares de entrenamiento, 90 de test): la cobertura de casos y la robustez frente a entradas fuera de distribucion son limitadas.
- Riesgo de alucinacion no cuantificado: no se reportan metricas de fidelidad factual ni de tasas de error.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/flan-t5-base`, tambien Apache 2.0.
- Caveat de produccion: al ser un modelo pequeno y especializado, no debe usarse como generador generalista ni como sustituto de revision humana en comunicaciones sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahirtkd/mailmend-flan-t5-base
- Modelo base: https://huggingface.co/google/flan-t5-base
- Dataset en Kaggle y codigo en GitHub: mencionados en la model card, pero sin URL concreta en la informacion proporcionada.
