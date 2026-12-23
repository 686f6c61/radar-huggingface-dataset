# shimotsukimerin/hinomori-shiho-ai

## Resumen

Hinomori Shiho AI es un ajuste fino (fine-tuning) del modelo base `google/gemma-4-E4B-it` desarrollado por el usuario shimotsukimerin. Su objetivo es simular la personalidad y el estilo de conversación de Hinomori Shiho, bajista de la banda Leo/need del videojuego *Project SEKAI: Colorful Stage! feat. Hatsune Miku*. El proyecto nace como un experimento amateur de ajuste de un modelo instructivo multilingüe (ingles y japones) para dotarlo de una personalidad de personaje concreta.

Tecnicamente, se trata de un LoRA completo en `bf16` (r=16, alpha=32) aplicado únicamente a las proyecciones del backbone de lenguaje, excluyendo los módulos de visión y audio del modelo base. El entrenamiento se realizó sobre 1.888 ejemplos bilingües equilibrados (944 en ingles y 944 en japones, con 591 conversaciones multiturno) extraidos de historias secundarias, conversaciones de área y la historia principal de Leo/need, además de preguntas y respuestas informales sobre el personaje.

El modelo se distribuye en formato safetensors y en dos cuantizaciones GGUF (Q8_0 y Q4_K_M), lo que permite ejecutarlo en equipos de consumo mediante Ollama o LM Studio. Su relevancia es limitada al ámbito del rol conversacional y fan-made: no es un modelo de propósito general ni cuenta con benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `google/gemma-4-E4B-it`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (~7,43 GB) y Q4_K_M (~4,0 GB); pesos base en safetensors |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | no disponible en la ficha de Hugging Face (el modelo base es Apache 2.0) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un modelo instructivo de Google. El ajuste se realizó mediante LoRA completo en `bf16` con rango 16 y `lora_alpha` 32, aplicado solo a las proyecciones del backbone de lenguaje; los módulos de visión y audio del modelo base quedan excluidos del ajuste. El entrenamiento empleó 1.888 ejemplos bilingües equilibrados (944 en ingles y 944 en japones), de los cuales 591 son conversaciones multiturno, curados a partir de historias secundarias de cartas, conversaciones de área, la historia principal de Leo/need y material de preguntas y respuestas casuales sobre el personaje.

Los hiperparámetros de entrenamiento fueron 2 épocas con una planificación de tasa de aprendizaje coseno (`lr=2e-4`, `warmup_steps=45`), alcanzando una pérdida final de entrenamiento de aproximadamente 0,51. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el interés técnico reside en el método de personalización mediante LoRA y en la disponibilidad de cuantizaciones GGUF listas para usar.

## Capacidades

- Generación de texto conversacional en ingles y japones, con personalidad fijada al personaje Hinomori Shiho.
- Mantenimiento de conversaciones multiturno (el conjunto de entrenamiento incluye 591 conversaciones de este tipo).
- Respuesta coherente con un prompt de sistema recomendado que describe la personalidad, gustos y estilo del personaje.
- Soporte de cuantización GGUF para ejecución local con Ollama y LM Studio.
- Capacidades heredadas del modelo base (posible visión y audio) no están ajustadas y no se garantiza su funcionamiento en el contexto del personaje.
- No se documenta soporte de tool calling, function calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Chatbot de personaje en local: el modelo puede mantener conversaciones multiturno en ingles o japones con la personalidad de Shiho, usando el prompt de sistema recomendado y los parámetros de muestreo sugeridos (`temperature=0.6`, `top_p=0.85`, `repeat_penalty=1.1`).
- Asistente de fan fiction: generar diálogos y escenas coherentes con el carácter del personaje a partir de indicaciones breves, aprovechando los ejemplos de lore incluidos en el entrenamiento.
- Integración en clientes de chat con memoria: el autor publica un cliente local con memoria en su repositorio de GitHub, pensado para conversaciones extensas con el personaje.
- Pruebas de personalización mediante LoRA: sirve como caso de estudio para desarrolladores que quieran replicar el proceso de ajuste de un modelo instructivo con datos bilingües y publicar cuantizaciones GGUF.
- Demostraciones educativas de cuantización: comparar el rendimiento y la calidad entre Q8_0 y Q4_K_M en un modelo de tamaño medio ejecutado en hardware de consumo.
- Experimentación con prompts de sistema: evaluar cómo distintos prompts de sistema modifican el comportamiento del personaje en un modelo ajustado con datos de rol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Según los tamaños de los archivos GGUF publicados, Q8_0 ocupa unos 7,43 GB y Q4_K_M unos 4,0 GB, por lo que la memoria necesaria será al menos esa cifra más el espacio de contexto y el overhead de ejecución.
- GPU recomendadas: no se especifican en la información disponible.
- Compatibilidad con GPU de consumo: el autor recomienda Q8_0 para equipos con 24-32 GB de RAM y Q4_K_M para equipos con 8-16 GB de RAM, lo que sugiere que puede ejecutarse en hardware de consumo.
- Opciones de despliegue: Ollama (con `Modelfile` incluido) y LM Studio; el formato safetensors permite otros runtimes compatibles con el modelo base, aunque no se documentan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hinomori Shiho AI | no disponible | no disponible | sin benchmarks publicados | no disponible (base Apache 2.0) | Hugging Face, GGUF y safetensors |
| `google/gemma-4-E4B-it` (base) | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otros fine-tunes de personajes sobre Gemma | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo es "funcional pero no esperes mucho"; la calidad del ajuste es amateur.
- Riesgo de alucinación y de salida fuera de personaje, especialmente fuera de los dominios cubiertos por el conjunto de entrenamiento.
- Solo se documentan ingles y japones; el comportamiento en otros idiomas no está garantizado.
- La licencia no está indicada en la ficha del modelo en Hugging Face; el modelo base es Apache 2.0, pero el autor declara que el ajuste es no comercial y fan-made, por lo que el uso comercial presenta incertidumbre legal.
- El personaje y la franquicia pertenecen a SEGA / Colorful Palette / Crypton Future Media; se trata de un modelo no oficial.
- El prompt de sistema recomendado es generado por IA según el autor, con orientación de Sekaipedia, y puede contener imprecisiones.
- No hay benchmarks ni evaluación cuantitativa publicada.
- Las capacidades de visión y audio del modelo base no fueron ajustadas y no se garantiza su correcto funcionamiento.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/shimotsukimerin/hinomori-shiho-ai)
- [Modelo base google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it)
- [Repositorio GitHub del autor (código de entrenamiento, scripts y cliente de chat)](https://github.com/shimotsukimerin/hinomori-shiho-ai)
