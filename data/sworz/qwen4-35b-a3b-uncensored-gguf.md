# sworz/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una colección de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario sworz y cuantizada por AtomicChat. Se trata de una variante "abliterated" (sin censura) del modelo base, orientada a ejecución local con llama.cpp y con soporte declarado para entradas de imagen y texto (pipeline `image-text-to-text`).

El modelo pertenece a la familia Qwen4 de Alibaba y, por su nomenclatura, es un modelo de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. La versión publicada aquí redistribuye el modelo en formatos GGUF con cuantizaciones dinámicas de AtomicChat (prefijo AD-), en dos revisiones (v1.8 y v6), e incluye una LoRA de reparación opcional para la v6.

Su relevancia radica en que permite desplegar un modelo multimodal de gran tamaño en hardware de consumo mediante cuantización agresiva, a costa de renunciar a las salvaguardas de contenido del modelo original. La información disponible en la model card es limitada en cuanto a arquitectura, datos de entrenamiento y benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida por la nomenclatura A3B; no detallada en la información disponible |
| Parámetros totales | 35B (según el nombre del modelo; no verificado) |
| Parámetros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M (lista parcial en la información disponible); también BF16, FP8 y NVFP4 en safetensors (v1.8) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors, MLX 4-bit |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen4-35B-A3B más allá de la nomenclatura, que sugiere un transformer con mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos. El pipeline declarado es `image-text-to-text`, lo que indica capacidad multimodal de entrada (imagen y texto).

La variante publicada aplica "abliteration", una técnica de modificación de pesos que elimina o atenúa las direcciones de activación asociadas al rechazo de contenido, dando lugar a un modelo "uncensored". La cuantización se realiza con el método imatrix de AtomicChat (cuantizaciones dinámicas AD-). La revisión v6 incorpora una LoRA de reparación separada (`Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf`); según la model card, en 2.400 ejecuciones emparejadas, la v6 con Repair generó un 19,1 % menos de tokens de salida y tardó un 17,1 % menos que la v1.8. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Ejecución local mediante llama.cpp y Atomic Chat.
- Variante sin censura (abliterated) que reduce los rechazos de contenido.
- Soporte de cuantizaciones de baja precisión (hasta IQ2_XXS) para hardware limitado.
- LoRA de reparación opcional en la versión v6 para reducir verbosidad y latencia.
- Soporte de tool calling, agentes y modo de razonamiento extendido: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local sin filtros de contenido: el modelo puede desplegarse en estaciones de trabajo con llama.cpp para conversaciones sobre temas que los modelos alineados rechazan, gracias a la abliteración aplicada sobre el modelo base.
- Análisis de imágenes en local: al declarar el pipeline `image-text-to-text`, puede emplearse para describir o extraer información de imágenes sin enviar datos a servicios en la nube, útil en entornos con requisitos de privacidad.
- Investigación sobre seguridad y alineación: la variante uncensored permite estudiar el comportamiento de modelos sin salvaguardas y comparar con el modelo base alineado.
- Evaluación de cuantizaciones: la disponibilidad de múltiples formatos (IQ2_XXS a Q4_K_M) permite medir el impacto de la cuantización en calidad y velocidad para elegir el equilibrio adecuado en producción.
- Generación de texto creativo sin restricciones temáticas: escritura de ficción o guiones con contenido sensible que los modelos con filtros rechazarían.
- Prototipado de aplicaciones multimodales en hardware de consumo: las cuantizaciones de 2-4 bits permiten ejecutar un modelo de 35B en GPU de gama alta para consumo o en Apple Silicon mediante MLX.
- Integración en pipelines de desarrollo con llama.cpp: la disponibilidad de GGUF y de una LoRA de reparación que reduce tokens y latencia facilita su uso en herramientas de línea de comandos y scripts automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas comparativas internas entre las versiones v1.8 y v6 con Repair: un 19,1 % menos de tokens de salida y un 17,1 % menos de tiempo en 2.400 ejecuciones emparejadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia orientativa, un modelo MoE de 35B totales y 3B activos en cuantización de 4 bits requiere aproximadamente 18-22 GB para los pesos; las cuantizaciones IQ2_XXS e IQ2_XS reducirían esa cifra a unos 10-13 GB. Estas cifras son estimaciones basadas en el tamaño nominal y no en datos publicados.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de consumo de gama alta (RTX 4090 de 24 GB) con cuantizaciones de 4 bits o inferiores, y en GPUs profesionales como A100 o H100 con cuantizaciones mayores.
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 y similares con cuantizaciones de 2-4 bits, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: llama.cpp (formato principal), Atomic Chat, MLX 4-bit (variante publicada aparte). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles, salvo la mejora relativa del 17,1 % en tiempo de la v6 con Repair frente a la v1.8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 35B totales / 3B activos (no verificado) | No disponible | Apache 2.0 | GGUF, safetensors, MLX | Variante abliterated, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (no verificado) | No disponible | Apache 2.0 | safetensors | Modelo original con salvaguardas |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos suficientes para una comparativa rigurosa |

## Limitaciones y advertencias

- La abliteración elimina salvaguardas de contenido: el modelo puede generar contenido dañino, ilegal o inseguro sin rechazarlo. No es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; al tratarse de una modificación de pesos, la calidad puede degradarse respecto al modelo base.
- La información sobre arquitectura, contexto, idiomas y entrenamiento es escasa; no se puede verificar el tamaño real de parámetros ni el contexto máximo.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.
- El repositorio ocupa 517,5 GB, lo que implica descargas muy grandes si se quieren todas las cuantizaciones; conviene descargar solo los shards necesarios.
- Las cuantizaciones de 2 bits (IQ2_XXS, IQ2_XS) degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior.
- Las versiones v1.8 y v6 comparten nombres de archivo: deben guardarse en carpetas separadas para evitar confusiones.
- No se dispone de información sobre sesgos conocidos ni sobre el rendimiento en idiomas distintos del inglés.

## Enlaces

- Hugging Face: https://huggingface.co/sworz/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de AtomicChat (referenciado en la model card): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Variante MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Colección Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- API no censurada: https://aimlapi.com/uncensored-ai-api
