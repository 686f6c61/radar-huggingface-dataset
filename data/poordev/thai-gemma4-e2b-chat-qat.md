# poordev/thai-gemma4-e2b-chat-qat

## Resumen

Thai-Gemma4-E2B-Chat-QAT es un ajuste fino del modelo google/gemma-4-E2B-it orientado a conversacion informal en tailandes. Lo desarrolla el usuario poordev y esta pensado explicitamente para "charlar de forma natural" en lugar de responder a preguntas y respuestas formales. El autor documenta que versiones anteriores fallaban porque el 92% de los datos de entrenamiento eran Q&A/instrucciones, lo que producia respuestas de "asistente descriptivo"; esta version invierte la proporcion hasta un 70% de chat real frente a un 30% de Q&A.

El modelo parte de la arquitectura Gemma 4 E2B (la variante eficiente de Google DeepMind) y se ha sometido a un pipeline de SFT en dos fases, abliteration (eliminacion de rechazos), entrenamiento consciente de cuantizacion (QAT) y calibracion con imatrix para producir un GGUF IQ4_XS de 3.06 GiB ejecutable en CPU. La model card reporta 3.22B parametros en la parte de texto (tras eliminar las torres de vision y audio) y una ventana de contexto de 128K.

Es relevante ahora por dos motivos: demuestra un flujo completo de cuantizacion QAT + imatrix aplicado a un modelo pequeno para despliegue en CPU, y explora el nicho de modelos conversacionales con jerga generacional tailandesa (Gen-Z) y sin censura, un caso de uso poco cubierto por los modelos multilingues generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B, base google/gemma-4-E2B-it) |
| Parametros totales | 3.22B en texto (segun model card); 1.391.607 en safetensors del repo |
| Parametros activos | no disponible |
| Longitud de contexto | 128K |
| Tipos de cuantizacion | IQ4_XS (4.25 bpw), GGUF; entrenamiento QAT 4-bit (group 64, STE) |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | CC-BY-SA 4.0 (pesos); modelo base Apache 2.0 |
| Formato de pesos | GGUF (transformers como libreria declarada) |
| Vocabulario | 262.144 tokens |
| Tamano del repo | 3.3 GB (GGUF IQ4_XS: 3.06 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Gemma 4 E2B. Sobre esa base, el autor aplica un pipeline en seis etapas documentado en la model card: (1) SFT v3 con 54.883 conversaciones, 1.616 pasos y loss 1.284; (2) SFT v3.5 con 17.529 conversaciones chat-first, 1.169 pasos, con un 99% de las muestras incluyendo system prompt; (3) abliteration sobre las capas 10-17 con fuerza 0.55, que segun el autor reduce los rechazos de 4/5 a 0/5; (4) pasada QAT de 400 pasos con cuantizacion simulada 4-bit (grupo 64, straight-through estimator); (5) calibracion imatrix con 200 fragmentos de chat tailandes real (23.914 lineas); y (6) cuantizacion final a IQ4_XS.

La composicion del dataset de entrenamiento es un punto central: 8.311 mensajes de chat real de Discord tailandes (2016-2022, filtrados por coherencia), 26.000 ejemplos de curriculum de chat generados, 6.000 ejercicios de jerga Gen-Z (terminos como "อ่อม", "ทำถึง", "ชีเสิร์ฟ", "Rizz", "Mid", "Ick") y 9.000 pares de Q&A tailandes (corpus Han de PyThaiNLP). La innovacion tecnica destacable es la combinacion de QAT con calibracion imatrix especifica para tailandes, que el autor mide como una mejora de 2,1x en procesamiento de prompt frente a un Q4_K_M convencional en su hardware de referencia.

## Capacidades

- Generacion de texto conversacional en tailandes con registro informal, coloquial y de jerga Gen-Z.
- Conversacion multi-turno con memoria de contexto amplia (128K tokens).
- Respuestas breves y naturales orientadas a chat, no a formato de asistente descriptivo.
- Comprension y generacion en ingles (idioma secundario declarado).
- Modelo "uncensored" (abliterated): no aplica rechazos de seguridad por defecto.
- No soporta tool calling ni function calling.
- No soporta vision ni audio (las torres correspondientes se eliminan del modelo base).
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Modo thinking disponible en la plantilla de chat, pero el autor recomienda desactivarlo para uso conversacional.

## Casos de uso

- Chatbot de comunidad en Discord o Telegram: el modelo esta entrenado con chat real de Discord tailandes y respuestas cortas, por lo que encaja en conversaciones informales multi-turno con jerga local.
- Moderacion asistida y acompanamiento en foros tailandeses: puede generar respuestas empaticas y coloquiales a mensajes de usuarios (el ejemplo de la model card muestra respuestas de apoyo ante estres laboral).
- Prototipado de asistentes de bajo coste en CPU: el GGUF IQ4_XS de 3.06 GiB se ejecuta con llama.cpp en un i5-12400F a 14,9 tok/s de generacion, lo que permite desplegar sin GPU.
- Generacion de contenido para redes sociales en tailandes informal: el curriculum de jerga Gen-Z permite producir textos con registro juvenil para campanas o cuentas de marca.
- Investigacion sobre abliteration y QAT: el pipeline documentado (capas 10-17, fuerza 0.55, QAT 400 pasos, imatrix) sirve como caso de estudio reproducible para tecnicas de cuantizacion consciente.
- Simulacion de personajes o companeros conversacionales: el formato chat-first con system prompt obligatorio permite definir una persona ("amigo de chat") y mantenerla en el dialogo.
- Educacion del idioma: como modelo bilingue th/en puede usarse para practicar conversacion informal en tailandes, aunque no para ensenanza formal de gramatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de rendimiento de inferencia:

| Metrica | Valor | Hardware |
|---|---|---|
| Tamano de archivo | 3.06 GiB | IQ4_XS 4.25 bpw |
| Procesamiento de prompt | 382 tok/s | i5-12400F, 6 hilos |
| Generacion | 14.9 tok/s | i5-12400F, 6 hilos |
| Mejora vs Q4_K_M (prompt) | 2.1x mas rapido | mismo hardware |
| Mejora vs Q4_K_M (generacion) | 2.5% mas rapido | mismo hardware |
| Loss SFT v3 | 1.284 | 1.616 pasos |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU en el formato GGUF IQ4_XS; en GPU, el archivo de 3.06 GiB cabe holgadamente en 6-8 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) para inferencia acelerada; A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 8 GB o mas.
- Despliegue en CPU: llama.cpp (llama-cli), LM Studio; el autor cita ggml-org/llama.cpp como herramienta de referencia.
- Otros motores: no se documenta soporte verificado en vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: 14,9 tok/s de generacion y 382 tok/s de prompt en un i5-12400F con 6 hilos (datos del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| poordev/thai-gemma4-e2b-chat-qat | 3.22B (texto) | 128K | th, en | CC-BY-SA 4.0 | Chat informal tailandes, abliterated, GGUF QAT |
| google/gemma-4-E2B-it (base) | no disponible | 128K | multilingue | Apache 2.0 | Modelo base oficial, con vision/audio, censurado |
| Modelos tailandeses especializados (p. ej. familia Typhoon) | no disponible | no disponible | th, en | no disponible | Citado en credits como fuente de datos (Typhoon-S de SCB 10X) |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer diferencias de rendimiento con alternativas.

## Limitaciones y advertencias

- Enfocado a charla, no a conocimiento: el autor advierte que las preguntas factuales especializadas pueden recibir respuestas incorrectas.
- Sin soporte de tool calling, vision ni audio.
- Modelo uncensored (abliterated): puede generar contenido sensible; el autor pide uso responsable conforme a la ley.
- Requiere system prompt en practicamente todas las interacciones (el 99% del entrenamiento lo incluye); sin el, las respuestas son anormalmente cortas.
- Es obligatorio desactivar el modo thinking (enable_thinking: false); de lo contrario el modelo emite etiquetas think en lugar de la respuesta.
- Capacidad de razonamiento limitada por el tamano (3.2B).
- Licencia CC-BY-SA 4.0 en los pesos: impone atribucion y compartir igual, lo que puede condicionar el uso comercial.
- El modelo base es Apache 2.0, pero la licencia del derivado es mas restrictiva; conviene revisar la compatibilidad en produccion.
- Riesgo de alucinacion inherente a modelos pequenos y a un dataset centrado en conversacion informal.
- Idiomas limitados a tailandes e ingles; no hay garantia de calidad en castellano.
- El numero de parametros declarado en la model card (3.22B) no coincide con el recuento de safetensors del repo (1.391.607), probablemente porque el repo solo contiene el GGUF cuantizado; conviene verificar antes de integrar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/poordev/thai-gemma4-e2b-chat-qat
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- llama.cpp (ggml-org): https://github.com/ggml-org/llama.cpp
- PyThaiNLP (corpus Han): https://github.com/PyThaiNLP/pythainlp
- SEACrowd (SEADialogues): https://github.com/SEACrowd/seacrowd-datahub
- SCB 10X (Typhoon-S): https://opentyphoon.ai
