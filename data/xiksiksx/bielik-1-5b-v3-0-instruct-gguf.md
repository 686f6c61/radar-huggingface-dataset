# Xiksiksx/Bielik-1.5B-v3.0-Instruct-GGUF

## Resumen

Bielik-1.5B-v3.0-Instruct-GGUF es la versión cuantizada en formato GGUF del modelo Bielik-1.5B-v3.0-Instruct, desarrollado por SpeakLeash y ACK Cyfronet AGH. Se trata de un modelo de lenguaje causal decoder-only de 1.596 millones de parámetros, especializado en polaco, pensado para ejecución local en hardware modesto mediante llama.cpp y sus derivados.

El repositorio, publicado por el usuario Xiksiksx, ofrece conversiones fp16 y q8_0 del modelo base original. Su relevancia radica en que permite desplegar un instructivo en polaco en equipos de consumo sin GPU dedicada o con VRAM limitada, manteniendo la licencia Apache 2.0 del modelo original.

Al estar cuantizado, el autor advierte de que la calidad de respuesta puede degradarse y de que aumenta el riesgo de alucinaciones respecto al modelo en precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal decoder-only (transformer) |
| Parametros totales | 1.596.507.648 (aproximadamente 1,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, q8_0 |
| Idiomas soportados | Polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de aproximadamente 1,6B parámetros. Deriva de Bielik-1.5B-v2, sobre el que se ha realizado un ajuste fino instructivo para producir Bielik-1.5B-v3.0-Instruct, del cual esta publicación es la conversión GGUF. El desarrollo corresponde a SpeakLeash y ACK Cyfronet AGH.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni de innovaciones técnicas concretas como decodificación especulativa o atención lineal. La model card únicamente indica que el modelo es de tipo causal decoder-only y que está orientado a conversación.

## Capacidades

- Generación de texto conversacional en polaco, con plantilla ChatML.
- Ajuste fino instructivo: responde a instrucciones y mantiene conversaciones multi-turno.
- Compatibilidad con el ecosistema GGUF (llama.cpp, Ollama y derivados).
- Uso en modo chat mediante plantillas compatibles con Ollama.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional local en polaco: el modelo puede gestionar diálogos mediante la plantilla ChatML especificada en la model card, ejecutándose en portátiles sin GPU dedicada gracias a las cuantizaciones fp16 y q8_0.
- Aplicaciones de escritorio o CLI con llama.cpp: integración directa como servidor local para tareas de generación de texto en polaco.
- Prototipado con Ollama: mediante el Modelfile incluido en la model card, se puede cargar el modelo con la plantilla correcta y los tokens de parada (`<|im_end|>`, `<|im_start|>`).
- Interfaces web de inferencia local (text-generation-webui, KoboldCpp, LM Studio, GPT4All): el formato GGUF permite cargar el modelo en estas herramientas sin conversión adicional.
- Evaluación de modelos pequeños en polaco: útil para investigación comparativa sobre modelos de 1,6B en un idioma menos cubierto por los modelos mayoritarios.
- Despliegue en entornos con restricciones de recursos: la licencia Apache 2.0 facilita su uso comercial en aplicaciones internas con hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,6 GB en fp16 y algo más de 0,85 GB en q8_0, según el tamaño de los pesos.
- Cabe en GPU de consumo: cualquier GPU con 2-3 GB de VRAM o superior (por ejemplo, GTX 1650, RTX 3050, RTX 3060, RTX 4090) puede ejecutarlo con holgura.
- También puede ejecutarse en CPU mediante llama.cpp, dado el reducido tamaño del modelo.
- Opciones de despliegue documentadas: llama.cpp, Ollama (con el Modelfile proporcionado), text-generation-webui, KoboldCpp, GPT4All, LM Studio, LoLLMS Web UI, Faraday.dev, llama-cpp-python, candle y ctransformers (este último con soporte limitado para modelos recientes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Bielik-1.5B-v3.0-Instruct-GGUF (este) | 1,6B | No disponible | Apache 2.0 | GGUF | Hugging Face |
| Bielik-1.5B-v3.0-Instruct (base) | 1,6B | No disponible | Apache 2.0 | Safetensors | Hugging Face |
| Bielik-1.5B-v2 | 1,6B | No disponible | Apache 2.0 | No disponible | Hugging Face |

No se dispone de modelos comparables de la misma categoría (pequeños orientados al polaco) con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización reduce la calidad de respuesta y puede incrementar las alucinaciones, según advierte el propio autor.
- El modelo está entrenado y orientado exclusivamente al polaco; el rendimiento en otros idiomas no está garantizado.
- La longitud de contexto no está especificada en la información disponible.
- Es necesario respetar la plantilla ChatML exacta: `<|im_start|>role` con un espacio tras `<|im_start|>`; Ollama añade el token BOS desde los metadatos GGUF, por lo que no debe añadirse `<s>` manualmente.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias del autor sobre la degradación por cuantización deben tenerse en cuenta en producción.
- El repositorio no presenta descargas ni likes, lo que indica que no tiene un historial de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xiksiksx/Bielik-1.5B-v3.0-Instruct-GGUF
- Modelo base: https://huggingface.co/speakleash/Bielik-1.5B-v3.0-Instruct
- Informe técnico: https://arxiv.org/abs/2505.02550
- SpeakLeash: https://speakleash.org/
- ACK Cyfronet AGH: https://www.cyfronet.pl/
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com/
