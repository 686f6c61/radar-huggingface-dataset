# peijix/pygmalion-1.3b

## Resumen

Pygmalion-1.3b es un fine-tune conversacional de EleutherAI/pythia-1.3b-deduped orientado a roleplay y diálogo, desarrollado originalmente por PygmalionAI. Esta ficha concreta, publicada por el usuario peijix, no reentrena el modelo: es un reempaquetado que mantiene los mismos pesos (mismo sha256 en `model.safetensors`) y solo corrige los ficheros de configuración para que el modelo funcione correctamente con versiones actuales de transformers.

El modelo resuelve el problema de generar respuestas de personaje coherentes en conversaciones multi-turno con un formato de prompt concreto basado en persona y turnos alternos. Con 1.515 millones de parámetros y una arquitectura GPT-NeoX de 24 capas, es un modelo pequeño pensado para experimentación local y despliegues con recursos limitados, no para tareas de razonamiento general.

Su relevancia actual es principalmente arqueológica y práctica: permite reproducir el comportamiento de la primera generación de modelos de roleplay open source en hardware modesto (unos 3 GB de VRAM en fp16), con una configuración saneada (chat template, `generation_config.json`, pad token y tokenizer corregidos) que el repositorio original no ofrecía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | 1.515.311.488 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (el autor solo documenta fp16 y bfloat16) |
| Idiomas soportados | en (inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT-NeoX con 24 capas, tamaño oculto de 2048 y 16 cabezas de atención, sobre el checkpoint Pythia 1.3B deduped de EleutherAI. El fine-tune original se realizó con ColossalAI sobre 56 MB de datos de diálogo (parte reales, parte parcialmente generados por máquina), aproximadamente 11,4 millones de tokens durante 5440 pasos en una única GPU de 24 GB, en poco menos de 21 horas.

No se documenta en la información disponible el uso de RLHF, DPO ni ninguna técnica de alineación posterior. La innovación de este reempaquetado es puramente de ingeniería de configuración: se añade una chat template con el formato de prompt propio del modelo (línea en blanco en lugar de `<START>`), se traslada la lista `bad_words_ids` de `config.json` a `generation_config.json` para que vuelva a aplicarse, se define el pad token `<|padding|>`, se limpia la configuración del tokenizer (que apuntaba a una ruta de caché local de la máquina de entrenamiento) y se eliminan logs de tensorboard y ficheros `.bin` duplicados.

## Capacidades

- Generación de texto conversacional y de roleplay con formato de persona y turnos alternos.
- Mantenimiento de personaje a lo largo de conversaciones multi-turno dentro de la ventana de 2048 tokens.
- Generación de respuestas con estilo definido mediante descripción de persona en el prompt de sistema.
- Finalización de texto genérica heredada del modelo base Pythia.
- Soporte de chat template vía `apply_chat_template` con parámetro `char_name`.
- Parada controlada de generación mediante `stop_strings=["\nYou:"]` para evitar que el modelo escriba el turno del usuario.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento (etiquetas think no presentes).
- No tiene capacidades de visión, audio ni multimodalidad.
- Multilingüismo limitado al inglés.

## Casos de uso

- Prototipado de personajes conversacionales en local: el modelo permite iterar sobre descripciones de persona y estilos de respuesta en una GPU de consumo, con un coste de VRAM de unos 3 GB en fp16, ideal para validar ideas antes de escalar a modelos mayores.
- Investigación sobre formatos de prompt y chat templates: sirve como banco de pruebas para estudiar cómo afecta la estructura persona/turnos a la coherencia conversacional en modelos pequeños.
- Generación de diálogos sintéticos para aumento de datos: puede producir intercambios estilo roleplay en inglés que luego se filtran y se usan para entrenar o evaluar otros sistemas conversacionales.
- Aplicaciones de entretenimiento offline: al caber en GPUs de consumo y en CPU con bfloat16, es viable integrarlo en demos de escritorio o juegos narrativos sin conexión.
- Reproducción de experimentos históricos: permite replicar los resultados de la primera generación de modelos Pygmalion con la configuración corregida, útil para trabajos de comparación académica.
- Evaluación de riesgos de contenido: al estar entrenado con datos NSFW, sirve para estudiar comportamientos no deseados y diseñar filtros o clasificadores de seguridad en pipelines de moderación.
- Fine-tuning posterior ligero: su tamaño y licencia permiten usarlo como base para ajustes específicos de dominio conversacional en inglés con recursos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB en fp16 para inferencia.
- En CPU se recomienda `dtype=torch.bfloat16` y omitir `device_map`.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin aprovechar su capacidad.
- Cabe holgadamente en GPU de consumo, incluidas las de gama de entrada con 6-8 GB.
- Opciones de despliegue: transformers (documentado por el autor), text-generation-inference (etiqueta presente en el repo), y en principio llama.cpp/Ollama si se generan pesos GGUF, aunque no se documenta en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| peijix/pygmalion-1.3b | 1.515 M | 2048 | AGPL-3.0 | en | Reempaquetado con config corregida |
| PygmalionAI/pygmalion-1.3b | 1.515 M | 2048 | AGPL-3.0 | en | Original, config sin corregir |
| peijix/pygmalion-2.7b | no disponible | no disponible | no disponible | en | Hermano mayor del mismo set, menos divagante según el autor |
| EleutherAI/pythia-1.3b-deduped | 1.3 B aprox. | 2048 | Apache-2.0 (modelo base) | en | Base sin fine-tune conversacional |

## Limitaciones y advertencias

- El fine-tune original incluyó datos NSFW y el modelo genera contenido explícito en determinadas situaciones; no es apto para menores.
- Tendencia documentada a quedarse atrapado repitiendo frases o frases completas.
- El autor señala que divaga bastante más que la variante de 2.7b.
- Ventana de contexto de solo 2048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Solo inglés; no hay soporte multilingüe.
- Riesgo de alucinación alto por tamaño reducido y datos de entrenamiento limitados (11,4 millones de tokens).
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte para uso en red, lo que puede condicionar el uso comercial en servicios expuestos a usuarios.
- Requiere parar la generación en `"\nYou:"`; de lo contrario el modelo escribe también el turno del usuario.
- El repositorio tiene muy pocas descargas y likes, sin validación comunitaria amplia.
- No dispone de benchmarks publicados que permitan comparar su calidad de forma objetiva.

## Enlaces

- [Hugging Face: peijix/pygmalion-1.3b](https://huggingface.co/peijix/pygmalion-1.3b)
- [Modelo original: PygmalionAI/pygmalion-1.3b](https://huggingface.co/PygmalionAI/pygmalion-1.3b)
- [Modelo base: EleutherAI/pythia-1.3b-deduped](https://huggingface.co/EleutherAI/pythia-1.3b-deduped)
- [Variante hermana: peijix/pygmalion-350m](https://huggingface.co/peijix/pygmalion-350m)
- [Variante hermana: peijix/pygmalion-2.7b](https://huggingface.co/peijix/pygmalion-2.7b)
- [Variante hermana: peijix/pygmalion-6b](https://huggingface.co/peijix/pygmalion-6b)
