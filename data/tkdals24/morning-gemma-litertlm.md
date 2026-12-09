# tkdals24/morning-gemma-litertlm

## Resumen
morning-gemma-litertlm es un modelo derivado de Google Gemma 4 E2B-it, afinado mediante LoRA por el usuario tkdals24 para una aplicación coreana de despertador conversacional llamada "AI 모닝콜". El modelo original es un transformer multimodal de Google, aquí reducido a su componente de texto y convertido al formato `.litertlm` para su ejecución en dispositivos Android mediante LiteRT-LM (GPU/CPU), lo que lo convierte en un modelo on-device orientado a inferencia local sin conexión.

El problema que resuelve es muy concreto: generar diálogos de llamada de despertador en coreano que insistan al usuario para que se levante, mantengan un tono educado, no se rindan ante excusas y no repitan frases. Para ello se entrenó con 274 llamadas sintéticas (ampliadas a 453 en la versión v2) y se aplicó DPO sobre 1.000 pares de respuestas válidas e inválidas, logrando eliminar fallos graves como lenguaje malsonante, palabras extranjeras o abandono de la conversación.

La relevancia actual radica en su enfoque de despliegue: un modelo de 2,6 GB en formato LiteRT-LM, ejecutable en Android con cuantización de 4 bits y una ventana de caché de 4096 tokens, pensado para actualizaciones verificadas por SHA-256 a través de un `manifest.json`. Es un ejemplo práctico de fine-tuning especializado y conversión on-device más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B-it), con capas de atención y MLP ajustadas por LoRA; componente de texto únicamente |
| Parametros totales | no disponible (modelo base Gemma 4 E2B; el repo pesa 5,2 GB e incluye varias versiones) |
| Parametros activos | no disponible |
| Longitud de contexto | cache_length de 4096 tokens en la conversión LiteRT-LM; prefill_lengths de 128 |
| Tipos de cuantizacion | 4 bits (usada en las pruebas); el archivo `.litertlm` v2 ocupa 2,6 GB |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), más `manifest.json` con versión, tamaño y SHA-256 |

## Arquitectura y entrenamiento
El modelo parte de Google Gemma 4 E2B-it, un transformer multimodal del que aquí solo se conserva el decodificador de texto: la model card indica explícitamente que los componentes de visión, audio y el drafter MTP no están incluidos. Sobre las capas de atención y MLP se aplicó un ajuste LoRA, y el resultado se exportó con `litert-torch export_hf` usando `prefill_lengths=[128]`, `cache_length=4096` y `experimental_lightweight_conversion=True`. El `per_layer_embedder` procede del modelo oficial `litert-community/gemma-4-E2B-it-litert-lm` y no fue modificado por el LoRA; dado que ese embedder devuelve valores sin escalar, el decodificador multiplica `per_layer_embeddings` por √256 = 16.

El entrenamiento se realizó en dos fases. Primero, SFT sobre 274 llamadas sintéticas (nombres, horarios y clima inventados), generadas por un modelo profesor y filtradas por las comprobaciones de diálogo de la app (habla educada, sin palabras extranjeras, sin abandono, sin repetición, con expresión de despertar). La versión v2-SFT amplió el conjunto a 453 llamadas, incluyendo 82 con conversación cotidiana extraída del dataset público `Smoked-Salmon-s/empathetic_dialogues_ko` (Apache 2.0). Después se aplicó DPO sobre 1.000 pares de respuestas aceptadas y rechazadas, donde las rechazadas provenían de gemma4:e2b y gemma3:4b, modelos que cometen esos errores con más frecuencia. La pérdida de evaluación bajó de 0,459 a 0,419.

## Capacidades
- Generación de diálogo conversacional en coreano orientado a llamadas de despertador.
- Insistencia controlada: mantiene la conversación y no abandona ante excusas del usuario.
- Estilo educado y sin palabras extranjeras, según los filtros de entrenamiento.
- Expresiones de despertar explícitas en las respuestas.
- Capacidad de small talk fuera de tema, gracias a los datos de empathetic_dialogues_ko.
- Inferencia on-device en Android mediante LiteRT-LM (GPU/CPU).
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (no documentado).
- Sin capacidades de visión ni audio en esta conversión.
- Sin modo thinking documentado.

## Casos de uso
- Despertador conversacional en Android: el modelo gestiona la llamada de mañana en coreano, insiste con expresiones de despertar y mantiene el tono educado; su tamaño de 2,6 GB y formato LiteRT-LM permiten ejecutarlo localmente en el dispositivo.
- Aplicaciones de bienestar y rutinas matutinas: puede integrarse en apps que simulan una llamada humana para reforzar hábitos, usando el small talk entrenado para responder a comentarios cotidianos del usuario.
- Asistentes de voz on-device sin conexión: al no requerir servidor, encaja en escenarios de privacidad donde las conversaciones no deben salir del teléfono.
- Prototipado de diálogos con restricciones de estilo: el pipeline SFT + DPO con filtros automáticos sirve de plantilla para entrenar otros dominios conversacionales con reglas estrictas (educación, no abandono, no repetición).
- Actualización y verificación de modelos en producción: el `manifest.json` con SHA-256 permite a la app comprobar versiones y validar descargas, útil para despliegues móviles controlados.
- Investigación sobre fine-tuning eficiente: el uso de LoRA sobre un modelo base de Google y su conversión a LiteRT-LM documenta un flujo reproducible para llevar modelos ajustados a dispositivos de gama media.
- Rollback controlado: el repo conserva la versión v1 junto a la v2, lo que facilita revertir si la nueva versión falla en campo.

## Benchmarks y rendimiento
La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K). Sí presenta una evaluación propia del motor de diálogo de la app: 4 escenarios de llamada más 10 excusas, ejecutados dos veces, 64 turnos en total, con modelos cargados en 4 bits sobre una Kaggle T4. Menos es mejor.

| Version | Entrenamiento | Graves (groserías / palabras extranjeras / abandono) | Sin expresión de despertar | Frase de fallback | Cedió ante una excusa |
|---|---|---|---|---|---|
| v1 | SFT sobre 274 llamadas sintéticas | 0 | 10 | 6 | 0 |
| v2-SFT | SFT sobre 453 llamadas (+82 de conversación cotidiana) | 0 | 6 | 0 | 0 |
| v2 | v2-SFT + DPO sobre 1.000 pares | 0 | 0 | 4 | 0 |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el archivo v2 pesa 2,6 GB y las pruebas se hicieron en 4 bits sobre una Kaggle T4 (16 GB).
- GPU recomendadas: T4 para pruebas; en Android, GPU integrada compatible con LiteRT-LM. Para escritorio no se documentan GPU concretas.
- Cabe en GPU consumer: sí, con 4 bits y 2,6 GB de pesos, cualquier GPU con al menos 4-6 GB de VRAM debería poder cargarlo, aunque no se aportan medidas.
- Opciones de despliegue: LiteRT-LM (Android, GPU/CPU). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| morning-gemma-litertlm | no disponible (base E2B) | 4096 (caché) | Apache 2.0 | `.litertlm` | Especializado en despertador coreano, on-device |
| google/gemma-4-E2B-it | no disponible | no disponible | Apache 2.0 | safetensors (original) | Modelo base multimodal, propósito general |
| litert-community/gemma-4-E2B-it-litert-lm | no disponible | no disponible | Apache 2.0 | `.litertlm` | Conversión oficial a LiteRT-LM, sin fine-tuning |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias
- El modelo está especializado en un dominio muy estrecho (llamadas de despertador en coreano); su utilidad fuera de ese contexto es limitada.
- Debilidad conocida de la v2: las respuestas a excusas son más genéricas ("you need to get up now") y hacen menos referencia a lo que dijo el usuario.
- Los datos de entrenamiento son sintéticos; no se usaron conversaciones reales de usuarios, lo que puede reducir la naturalidad ante inputs no vistos.
- Riesgo de alucinación en nombres, horarios o clima inventados durante el entrenamiento.
- Solo soporta coreano; no se documenta multilingüismo.
- No incluye visión, audio ni drafter MTP, pese a que el modelo base es multimodal.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Gemma 4 conviene revisar los términos de uso de Google aplicables al modelo base.
- El repo de 5,2 GB incluye varias versiones; debe seleccionarse el archivo correcto y verificar el SHA-256 del `manifest.json`.
- No hay benchmarks estándar publicados, solo la evaluación interna del motor de diálogo.

## Enlaces
- Hugging Face: https://huggingface.co/tkdals24/morning-gemma-litertlm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Conversión oficial LiteRT-LM: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Dataset de diálogos empáticos en coreano: https://huggingface.co/datasets/Smoked-Salmon-s/empathetic_dialogues_ko
