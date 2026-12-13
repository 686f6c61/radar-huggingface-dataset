# peijix/pygmalion-350m

## Resumen

pygmalion-350m es un modelo de lenguaje conversacional especializado en roleplay, desarrollado originalmente por PygmalionAI como un fine-tune del modelo base facebook/opt-350m de Meta AI. La versión aquí descrita es un reempaquetado publicado por el usuario peijix que moderniza el repositorio original: convierte los pesos de formato pickle a safetensors en fp16, añade un tokenizador rápido y una plantilla de chat compatible con transformers actuales, sin reentrenar los pesos.

El modelo resuelve un problema concreto: el repositorio original de 2022 solo distribuía pesos en formato `.bin` (pickle) y carecía de tokenizador rápido, lo que dificultaba su uso con versiones modernas de la librería transformers. Este reempaquetado mantiene los mismos pesos pero los hace directamente utilizables en pipelines actuales.

Con 331 millones de parámetros y una ventana de contexto de 2048 tokens, es un modelo muy pequeño orientado a generación de diálogo con personajes. Su relevancia es principalmente histórica y educativa: permite experimentar con fine-tuning conversacional y roleplay en hardware muy modesto (menos de 1 GB de VRAM), aunque sus capacidades son limitadas por su tamaño y su fecha de origen (2022).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OPT-350M) |
| Parametros totales | 331.196.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | fp16 (pesos publicados); fp32 para CPU; otras cuantizaciones no disponibles en el repo |
| Idiomas soportados | en (inglés) |
| Licencia | OPT-175B License Agreement (uso no comercial, solo investigación) |
| Formato de pesos | safetensors (fp16), tokenizer.json (tokenizador rápido) |

## Arquitectura y entrenamiento

La arquitectura es la de OPT-350M: un transformer decoder-only con 24 capas, tamaño oculto de 1024, 16 cabezas de atención y una ventana de contexto de 2048 tokens. El fine-tune original fue realizado por PygmalionAI con ColossalAI sobre una única GPU de 6 GB en menos de una hora, partiendo de un dataset de diálogo de aproximadamente 50 MB que fue recortado a 273 KB tras observar que el modelo convergía con cerca del 7 % de los datos.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni sobre el uso de RLHF o DPO. El fine-tune original incluyó datos NSFW, según advierte la propia model card. El reempaquetado de peijix no reentrena los pesos: solo convierte a safetensors fp16, añade tokenizador rápido, plantilla de chat con el formato de persona de Pygmalion, valores de muestreo por defecto en `generation_config.json` y re-guarda la configuración con una versión actual de transformers. El autor indica que las salidas coinciden con el checkpoint fp32 original salvo por el redondeo normal de fp16.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, orientada a diálogo con personajes.
- Roleplay con formato de persona: el prompt define el personaje mediante `[CHARACTER]'s Persona:` y el usuario actúa siempre como `You`.
- Escritura de acciones entre asteriscos (`*acciones*`), convención típica de los modelos de roleplay de la época.
- Generación de texto general limitada, heredada del modelo base OPT-350M.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Experimentación educativa con fine-tuning conversacional: el modelo sirve para estudiar cómo un fine-tune pequeño sobre OPT-350M transforma un modelo base en un generador de diálogo con personajes, con un coste computacional mínimo.
- Prototipado de chatbots de rol en local: gracias a su tamaño reducido (menos de 1 GB de VRAM en fp16), permite iterar rápidamente en un portátil o en una GPU de gama baja antes de escalar a modelos mayores.
- Pruebas de plantillas de prompt y formatos de persona: el repositorio incluye `apply_chat_template` con `char_name`, lo que facilita validar el formato de Pygmalion (`Persona`, `<START>`, `You:`, `[CHARACTER]:`) en pipelines propios.
- Generación de diálogo sintético para datasets de prueba: se puede usar para producir conversaciones de ejemplo en tareas de evaluación de pipelines de datos, asumiendo la baja calidad del modelo.
- Demostraciones de inferencia en CPU: con `dtype=torch.float32` y sin `device_map`, el modelo funciona en CPU, útil para talleres o entornos sin GPU.
- Benchmarking de infraestructura: por su tamaño, sirve como caso de prueba ligero para validar despliegues con transformers, text-generation-inference u otros runners antes de pasar a modelos de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp16 (662 MB de pesos); en fp32 en CPU, aproximadamente 1,3 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna, e incluso en CPU.
- Opciones de despliegue: transformers (soporte nativo con `AutoModelForCausalLM`), text-generation-inference (etiqueta `text-generation-inference` en el repo). No se documenta soporte explícito para llama.cpp, Ollama ni TGI con cuantización GGUF en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| peijix/pygmalion-350m | 331 M | 2048 | OPT-175B (no comercial) | Hugging Face, safetensors fp16 |
| PygmalionAI/pygmalion-350m | 331 M | 2048 | no listada en el repo original | Hugging Face, solo `.bin` pickle, sin tokenizador rápido |
| peijix/pygmalion-1.3b | no disponible | no disponible | no disponible | Hugging Face |
| facebook/opt-350m | 331 M | 2048 | OPT-175B (no comercial) | Hugging Face |

La comparativa de rendimiento con modelos alternativos no está disponible en la información proporcionada. La diferencia principal frente al repositorio original de PygmalionAI es el formato de pesos (safetensors fp16 frente a pickle fp32), el tokenizador rápido y la plantilla de chat integrada.

## Limitaciones y advertencias

- Modelo muy pequeño (331 M) y de 2022: olvida información, se contradice y pierde el personaje con rapidez, según reconoce el propio autor.
- Riesgo elevado de alucinación y de deriva de personaje en conversaciones largas.
- Ventana de contexto limitada a 2048 tokens.
- Solo soporta inglés.
- El fine-tune original incluyó datos NSFW: no es apto para menores, aunque las entradas normales suelen producir salidas normales.
- Licencia OPT-175B License Agreement: uso no comercial, solo para investigación. El uso comercial está restringido.
- El repositorio original de Pygmalion no listaba su propia licencia, lo que añade incertidumbre jurídica sobre el fine-tune.
- El modelo tiende a seguir escribiendo la línea del usuario; es necesario detener la generación en `"\nYou:"`.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran esas funciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/peijix/pygmalion-350m
- Modelo base del fine-tune: https://huggingface.co/PygmalionAI/pygmalion-350m
- Modelo base original: https://huggingface.co/facebook/opt-350m
- Repositorio hermano pygmalion-1.3b: https://huggingface.co/peijix/pygmalion-1.3b
- Repositorio hermano pygmalion-2.7b: https://huggingface.co/peijix/pygmalion-2.7b
- Repositorio hermano pygmalion-6b: https://huggingface.co/peijix/pygmalion-6b
- ColossalAI: https://www.colossalai.org/
