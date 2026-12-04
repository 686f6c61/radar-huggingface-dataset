# talkxo/saymore-e1

## Resumen

Saymore E1 es un modelo de lenguaje de texto para inferencia en dispositivo (on-device), desarrollado por TalkXO como componente base de su aplicación Saymore. Se trata de una cuantización Q4_K_M del modelo Qwen3.5-0.8B-Base, publicada en formato GGUF para su ejecución con llama.cpp, conservando los tensores MTP (multi-token prediction) del modelo original. Con 772.845.888 parámetros totales y un repositorio de 0,5 GB, está pensado para ejecutarse íntegramente en local, sin conexión a servidores externos.

El modelo actúa como base sobre la que se cargan adaptadores LoRA específicos de tarea: E1 Rewrite (reescritura de texto) y E1 Autocomplete (autocompletado), que el autor anuncia para una publicación posterior. Por tanto, este repositorio no distribuye un modelo afinado para una tarea concreta, sino el sustrato cuantizado sobre el que se montan dichos adaptadores.

Su relevancia radica en el tamaño reducido (menos de 800 millones de parámetros), la licencia Apache 2.0 heredada de Qwen y el formato GGUF listo para llama.cpp, lo que lo sitúa en el segmento de modelos ligeros desplegables en hardware de consumo y dispositivos móviles. La información publicada por el autor es mínima: no se detallan datos de entrenamiento propios, benchmarks ni composición del dataset de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B-Base); no se detalla la variante exacta |
| Parametros totales | 772.845.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado) |
| Idiomas soportados | en, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `saymore-base-q4.gguf`, 541.903.424 bytes) |

## Arquitectura y entrenamiento

Saymore E1 no es un modelo entrenado desde cero: es una cuantización Q4_K_M de Qwen3.5-0.8B-Base, el modelo base de la familia Qwen3.5 desarrollado por el equipo Qwen. La model card indica explícitamente que se conservan los tensores MTP (multi-token prediction) del modelo original, lo que sugiere que la arquitectura base incorpora predicción multi-token como mecanismo de decodificación, aunque no se aportan detalles técnicos adicionales sobre cómo se aprovecha en esta cuantización.

No se publica información sobre el proceso de cuantización más allá del tipo (Q4_K_M) y el checksum SHA-256 del archivo. Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset ni si hubo fases de RLHF o DPO, ya que el autor no realizó ajuste propio sobre el modelo base en este repositorio. Los adaptadores LoRA anunciados (E1 Rewrite y E1 Autocomplete) constituirían el ajuste específico de tarea, pero no están disponibles en el momento de redactar esta ficha.

## Capacidades

- Generación de texto conversacional, heredada de las capacidades del modelo base Qwen3.5-0.8B-Base.
- Ejecución local completa mediante llama.cpp, sin dependencia de servicios en la nube.
- Soporte de adaptadores LoRA sobre la base (E1 Rewrite y E1 Autocomplete, anunciados pero no publicados).
- Idiomas: inglés (en) e hindi (hi), según los metadatos del repositorio.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite su despliegue tras una API compatible con el ecosistema de Hugging Face.
- Conservación de los tensores MTP del modelo original, potencialmente útil para decodificación especulativa o multi-token.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Procesamiento de texto en dispositivo móvil: el tamaño de 0,5 GB y la cuantización Q4_K_M permiten integrar el modelo en una aplicación móvil que funcione sin conexión, como hace la app Saymore de TalkXO.
- Reescribido de texto asistido: cargando el adaptador E1 Rewrite (cuando se publique) sobre esta base, se podría ofrecer reescritura de frases o párrafos en local dentro de un editor.
- Autocompletado en editores de texto: con el adaptador E1 Autocomplete, el modelo serviría para sugerencias de continuación de texto en tiempo real, aprovechando la baja latencia de un modelo de menos de 800 millones de parámetros.
- Asistentes de escritura sin conexión: aplicaciones de notas o correo que necesiten sugerencias lingüísticas sin enviar datos a servidores externos, relevante por privacidad.
- Prototipado rápido con llama.cpp: servir el modelo con `llama-server -m saymore-base-q4.gguf` para experimentar con una base ligera antes de añadir adaptadores propios.
- Investigación sobre cuantización y LoRA: el repositorio sirve como referencia para estudiar el efecto de Q4_K_M y la conservación de tensores MTP en modelos pequeños.
- Despliegue en hardware de bajos recursos: entornos embebidos o de gama baja donde un modelo de 0,5 GB en GGUF es viable frente a alternativas de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1 GB con la cuantización Q4_K_M publicada (archivo de 541 MB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4060 o superiores son más que suficientes. También puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (`llama-server`), y por extensión herramientas compatibles con GGUF como Ollama o llama-cpp-python. No se documenta soporte para vLLM o TGI con este archivo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera baja latencia en hardware consumer, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Saymore E1 | 772.845.888 | no disponible | Apache 2.0 | GGUF (Q4_K_M) | Cuantización de Qwen3.5-0.8B-Base con tensores MTP |
| Qwen3.5-0.8B-Base | ~0,8B (según modelo base) | no disponible | Apache 2.0 | safetensors (original) | Modelo original sin cuantizar; base de Saymore E1 |
| Alternativas de <1B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados de otros modelos comparables en la información proporcionada |

La comparación directa más relevante es con el propio Qwen3.5-0.8B-Base, del que Saymore E1 es una versión cuantizada. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con otras alternativas.

## Limitaciones y advertencias

- Modelo de menos de 800 millones de parámetros: capacidad de razonamiento y conocimiento factual limitada en comparación con modelos de mayor tamaño.
- Riesgo de alucinación inherente a modelos pequeños, especialmente en tareas de conocimiento abierto.
- Idiomas limitados a inglés e hindi según los metadatos; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No se documenta la longitud de contexto soportada, lo que impide planificar su uso en tareas de contexto largo.
- Los adaptadores E1 Rewrite y E1 Autocomplete no están publicados; el repositorio solo contiene la base cuantizada, por lo que las capacidades específicas de la app Saymore no son reproducibles todavía.
- No hay benchmarks publicados, por lo que no puede evaluarse su calidad frente a alternativas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base Qwen3.5-0.8B-Base, también Apache 2.0 según la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/talkxo/saymore-e1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Sitio del autor: https://talkxo.com
