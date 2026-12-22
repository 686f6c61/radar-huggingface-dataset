# uisikdag/gemma4-e4b-turkish-mlx-4bit

## Resumen

Gemma 4 E4B Turkish MLX 4-bit es un ajuste fino por instrucciones del modelo Gemma 4 E4B-it de Google, especializado en turco y empaquetado para Apple Silicon mediante la librería MLX. Lo publica Ümit Işıkdağ (usuario `uisikdag` en Hugging Face) y se distribuye como un modelo autónomo: el adaptador LoRA ya está fusionado en los pesos cuantizados a 4 bits, de modo que no hace falta cargar ningún fichero de adaptador adicional.

El modelo parte del checkpoint `mlx-community/gemma-4-e4b-it-4bit` y se ha entrenado durante una época sobre el conjunto de datos `TFLai/Turkish-Alpaca` (51.214 ejemplos de entrenamiento). El resultado es un modelo de texto que responde a instrucciones en turco con un estilo corto, directo y en texto plano, sin Markdown. Se ha eliminado la parte multimodal (imagen y audio) del checkpoint base durante la fusión, por lo que solo conserva capacidades de generación de texto.

Su relevancia radica en que demuestra un flujo de ajuste fino eficiente en parámetros (LoRA de 13,8 millones de parámetros entrenables, el 0,185 %) ejecutado íntegramente en un Mac mini con 16 GB de memoria unificada, y en que ofrece una alternativa ligera (3,9 GB) para aplicaciones en turco sobre hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B-it), con adaptador LoRA fusionado; arquitectura exacta no disponible |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (longitud máxima de secuencia usada en entrenamiento: 1.024 tokens) |
| Tipos de cuantizacion | 4-bit affine, group size 64 |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se basa en Gemma 4 E4B-it, un transformer multimodal de Google del que se han descartado las partes de imagen y audio durante la fusión, conservando únicamente la torre de texto. Sobre el checkpoint base cuantizado a 4 bits en MLX se aplicó un ajuste fino LoRA en las últimas 16 de las 42 capas, con rango 16, escala 20 y dropout 0,05, lo que supone 13,8 millones de parámetros entrenables (0,185 % del total). La pérdida se calculó únicamente sobre los tokens de respuesta (prompt enmascarado).

El entrenamiento se realizó durante una época sobre `TFLai/Turkish-Alpaca` (revisión `90f95895618a12d28ba99e9bff0c211920d488ec`), con 51.214 ejemplos de entrenamiento, 500 de validación y 200 de test (semilla 42). Se usaron 12.804 micro-lotes de 4 (6.402 actualizaciones con acumulación de gradiente 2), optimizador AdamW, 100 actualizaciones de calentamiento y decaimiento coseno de 1e-4 a 1e-6, con longitud máxima de secuencia de 1.024 tokens. El entrenamiento se ejecutó en un Mac mini con Apple M4 y 16 GB de memoria unificada (pico de 8,96 GB con gradient checkpointing) durante unas 21 horas, con MLX 0.33.0 y MLX-LM 0.32.2. La fusión se hizo con `mlx_lm.fuse`: des-cuantizar, sumar la actualización LoRA y re-cuantizar a 4 bits.

## Capacidades

- Generación de texto e instrucciones en turco, con respuestas cortas, directas y en texto plano sin Markdown.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Razonamiento: el modelo base tiene modo de razonamiento ("thinking"), pero este ajuste se entrenó y evaluó con dicho modo desactivado; es obligatorio pasar `enable_thinking=False`.
- Capacidades multilingües: limitadas al turco según la model card (idioma declarado: `tr`).
- Sin capacidades de visión ni audio: se eliminaron durante la fusión.
- Soporte de tool calling / function calling: no disponible (no se menciona en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Asistentes conversacionales en turco para aplicaciones de escritorio en Mac: el modelo se carga con MLX-LM en Apple Silicon y responde instrucciones en turco con un formato limpio y predecible, adecuado para integrarse en interfaces de chat locales.
- Generación de respuestas de soporte en turco con baja latencia: al ocupar 3,9 GB en disco y unos 4,54 GB de memoria en inferencia, puede ejecutarse en portátiles con 16 GB de memoria unificada sin GPU dedicada.
- Prototipado rápido de aplicaciones NLP en turco: permite validar pipelines de instrucciones (resúmenes, preguntas y respuestas, reescritura) antes de invertir en modelos mayores o en servicios en la nube.
- Servidor compatible con la API de OpenAI en local: mediante `mlx_lm.server` se puede exponer el modelo como endpoint HTTP para integrarlo en herramientas existentes que hablen el protocolo OpenAI.
- Educación y experimentación con ajuste fino eficiente: el repositorio asociado documenta el flujo completo (LoRA, fusión, evaluación) y sirve como referencia reproducible para entrenar modelos en hardware de consumo.
- Evaluación comparativa de cuantización y fusión: el modelo permite estudiar el compromiso entre precisión y velocidad al fusionar adaptadores LoRA en pesos de 4 bits (pérdida de test de 1,441 frente a 1,393 del adaptador separado, con un 8 % más de velocidad).
- Generación de texto en entornos sin conexión: al ser un modelo autónomo y local, es adecuado para escenarios con requisitos de privacidad o sin acceso a red.

## Benchmarks y rendimiento

Evaluación sobre 200 ejemplos de test reservados, con decodificación greedy y sin penalización por repetición:

| Metrica | Modelo base | Base + adaptador | Este modelo (fusionado) |
|---|---|---|---|
| Pérdida de test en tokens de respuesta (perplejidad) | 2,923 (18,6) | 1,393 (4,03) | 1,441 (4,22) |
| Word F1 frente a referencia | 16,2 | 33,6 | 33,0 |
| BLEU | 1,1 | 7,6 | 7,1 |
| chrF | 29,8 | 30,0 | 29,9 |
| Longitud media de respuesta (palabras; referencias: 37) | 156 | 37 | 41 |
| Respuestas con repetición en bucle | 0 | 10 | 16 |
| Velocidad de generación (tokens/s) | 36,4 | 34,3 | 37,1 |
| Memoria pico en inferencia | 4,54 GB | 4,59 GB | 4,54 GB |

No se han publicado resultados en benchmarks estándar como MMLU o TR-MMLU en la información disponible.

## Requisitos de hardware

- Memoria en inferencia: 4,54 GB de pico según la evaluación del autor (memoria unificada en Apple Silicon).
- Tamaño en disco: 3,9 GB (repo de 4,2 GB).
- Hardware recomendado: Mac con Apple Silicon (el entrenamiento se hizo en un Mac mini M4 con 16 GB); requisito de MLX-LM, por lo que no funciona en GPU NVIDIA ni CPU x86 sin conversión.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 8-16 GB de memoria unificada; no aplica a GPU dedicadas convencionales.
- Opciones de despliegue: MLX-LM (`mlx_lm.generate`, `mlx_lm.server` con API compatible con OpenAI). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 37,1 tokens/s en el hardware de evaluación; pico de memoria de 4,54 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma 4 E4B Turkish MLX 4-bit (este) | No disponible | No disponible | Apache 2.0 | Hugging Face, MLX | Ajuste fino en turco, solo texto, 4-bit |
| Gemma 4 E4B-it (base) | No disponible | No disponible | Apache 2.0 | Hugging Face | Multimodal, sin ajuste específico en turco; pérdida de test 2,923 frente a 1,441 |
| Gemma 4 E4B-it 4-bit + adaptador LoRA separado | No disponible | No disponible | Apache 2.0 | GitHub del autor | Mayor precisión (pérdida 1,393) pero 8 % más lento y requiere cargar el adaptador |
| Otros modelos ajustados en turco de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El ajuste fino cambió principalmente el estilo de las respuestas (más cortas, texto plano, más cercanas a las referencias); la similitud a nivel de carácter (chrF) no mejoró de forma significativa, por lo que el modelo aprendió poco contenido nuevo.
- El conjunto `Turkish-Alpaca` es una traducción automática de los datos Alpaca en inglés, con errores de traducción en algunas referencias.
- La evaluación se basa en 200 prompts y métricas automáticas; no se ejecutaron benchmarks en turco (como TR-MMLU o TurkishMMLU) ni evaluación humana. No se evaluaron alucinaciones, sicofancia ni sesgos.
- Es imprescindible desactivar el modo de razonamiento (`enable_thinking=False`): con él activado, el formato del prompt no coincide con el de entrenamiento.
- Con decodificación greedy sin penalización por repetición, el modelo fusionado entró en bucles de repetición en 16 de 200 prompts de test. Se recomienda aplicar una penalización por repetición (1,05 sobre los últimos 64 tokens, valor óptimo medido en el adaptador separado, no medido de forma independiente en el modelo fusionado).
- Solo se realizó un entrenamiento con una semilla.
- El modelo está restringido al turco y ha perdido las capacidades multimodales del checkpoint base.
- Licencia Apache 2.0, la misma que Gemma 4 y Turkish-Alpaca, sin restricciones adicionales conocidas para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uisikdag/gemma4-e4b-turkish-mlx-4bit
- Modelo base en Hugging Face: https://huggingface.co/mlx-community/gemma-4-e4b-it-4bit
- Gemma 4 E4B-it original: https://huggingface.co/google/gemma-4-E4B-it
- Conjunto de datos: https://huggingface.co/datasets/TFLai/Turkish-Alpaca
- Repositorio con código, adaptador y evaluación completa: https://github.com/uisikdag/gemma4-e4b-turkish-lora
- MLX-LM: https://github.com/ml-explore/mlx-lm
