# SIDGHZ/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B-GGUF es la versión cuantizada en formato GGUF del modelo LFM3-Omni-2B de Liquid AI, un modelo ómnimodal disenado para ejecución local en CPU y GPU. Este repositorio, publicado por el usuario SIDGHZ, empaqueta los pesos originales en GGUF para su uso con llama.cpp, LM Studio, Ollama y Llama.app, manteniendo las capacidades de entrada de texto, imagen, vídeo y audio, y de salida en texto y voz.

El modelo subyacente pertenece a la familia LFM3 de Liquid AI y está pensado para despliegue en dispositivo (on-device). Con aproximadamente 1.728 millones de parámetros, es un modelo compacto que prioriza la eficiencia frente a la escala, lo que lo hace adecuado para entornos con recursos limitados donde se necesita procesamiento multimodal sin depender de la nube.

La relevancia de esta ficha radica en que combina tres características poco habituales en modelos de este tamaño: modalidad any-to-any (texto, imagen, vídeo, audio como entrada; texto y voz como salida), soporte de 23 idiomas y una licencia LFM 1.0 que permite uso comercial bajo condiciones. La versión GGUF facilita además la integración en stacks de inferencia local ya existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ómnimodal de la familia LFM3; detalles en la model card original) |
| Parametros totales | 1.728.801.600 (1,73 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio incluye etiquetas de cuantización; en los ejemplos se usa Q4_K_M) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr (23 idiomas) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la información proporcionada. La model card del repositorio GGUF remite a la model card original de LiquidAI/LFM3-Omni-2B para los detalles de arquitectura y entrenamiento. Lo que sí se confirma es que se trata de un modelo ómnimodal con pipeline any-to-any: acepta texto, imágenes, vídeo y audio como entrada, y genera texto y voz como salida. El modelo base cuenta con 1.728.801.600 parámetros y está etiquetado como "non-reasoning", es decir, no incorpora un modo de razonamiento explícito ni etiquetas think.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. La model card del repositorio GGUF únicamente indica que se trata de una conversión a GGUF del modelo original y que requiere versiones recientes de llama.cpp (b11960 / v0.8.0 o superior), lo que sugiere que la integración con llama.cpp se añadió recientemente para soportar las modalidades de audio y visión.

## Capacidades

- Comprensión de texto, imágenes, vídeo y audio como entrada (modelo ómnimodal).
- Generación de texto y de voz (speech output) como salida.
- Reconocimiento automático de voz (ASR) mediante el prompt de sistema "Perform ASR in <language>".
- Conversaciones de voz en tiempo real a través de la API WebSocket `/v1/realtime` de `llama serve`, incluyendo llamadas a herramientas (tool calls).
- Soporte de tool calling / function calling (mencionado explícitamente para conversaciones de voz en tiempo real).
- Capacidades multilingües en 23 idiomas, incluyendo español, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso, polaco, danés, griego, finés, hebreo, neerlandés, sueco y turco.
- Modelo no-reasoning: no incorpora un modo de razonamiento explícito; se recomienda `--reasoning off` en llama serve.
- Muestreo recomendado: decodificación greedy (temperatura 0) para texto; para salida de voz, temperatura de audio 0.4 y penalización de repetición de audio 1.2.

## Casos de uso

- Atención al cliente por voz: el modelo puede gestionar conversaciones de voz en tiempo real mediante la API `/v1/realtime` de `llama serve`, combinando ASR, generación de respuesta y síntesis de voz en un único flujo, lo que permite construir asistentes telefónicos o de chat de voz sin depender de servicios en la nube.
- Transcripción de reuniones y notas de voz: usando el prompt de sistema "Perform ASR in <language>" y pasando un archivo de audio, el modelo transcribe en cualquiera de los 23 idiomas soportados, adecuado para actas, subtítulos o indexación de contenido hablado.
- Descripción de imágenes y vídeo para accesibilidad: el modelo acepta imágenes y vídeo como entrada y puede generar descripciones textuales, útil para generar texto alternativo, audiodescripciones o resúmenes de contenido visual en aplicaciones de accesibilidad.
- Asistentes locales en dispositivos de borde: al ser un modelo de 1,73 mil millones de parámetros en GGUF, puede ejecutarse en CPU y GPU de consumo mediante llama.cpp, LM Studio u Ollama, lo que permite asistentes multimodales sin conexión en portátiles, mini-PC o dispositivos embebidos.
- Procesamiento de documentos con contenido mixto: combinando entrada de imagen (capturas, escaneos) y texto, el modelo puede extraer y resumir información de documentos que mezclan texto e imágenes, integrándose en pipelines de digitalización.
- Agentes conversacionales con tool calling: la combinación de tool calling y conversaciones de voz en tiempo real permite construir agentes que, por ejemplo, consultan una base de datos o reservan una cita mientras mantienen una conversación hablada con el usuario.
- Traducción y localización multimodal: con soporte de 23 idiomas y entrada de audio e imagen, se puede usar para traducir contenido hablado o visual (por ejemplo, carteles o subtítulos) en flujos de localización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de 1,73 mil millones de parámetros, una cuantización Q4_K_M ronda los 1-1,5 GB de pesos, aunque los proyectores de visión y audio añaden memoria adicional; las cifras exactas no se indican en la información proporcionada.
- GPU recomendadas: no disponibles en la información. El modelo está pensado para CPU y GPU mediante llama.cpp, por lo que debería funcionar en GPUs de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo y el formato GGUF, aunque no se confirma con datos oficiales.
- Opciones de despliegue: llama.cpp (b11960 / v0.8.0 o superior), Llama.app (macOS y Windows; requiere llama.cpp v0.8.0+), LM Studio (con motor llama.cpp 2.65.1 o superior; entrada de imagen), Ollama (`ollama run lfm3-omni`, versión v0.40.12 o superior; imagen y audio en macOS), y `llama serve` con API compatible con OpenAI en `http://localhost:8080`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa. Se indica "no disponible".

## Limitaciones y advertencias

- Modelo no-reasoning: no incorpora un modo de razonamiento explícito; en `llama serve` debe usarse `--reasoning off`. No es adecuado para tareas que requieran cadenas de razonamiento largas o verificación paso a paso.
- Riesgo de alucinación: como todo modelo generativo, puede producir información incorrecta o inventada, especialmente en tareas de ASR o descripción de imágenes con contenido ambiguo.
- Limitaciones de contexto: no se ha publicado la longitud de contexto, por lo que no se puede garantizar el comportamiento en conversaciones o documentos largos.
- Restricciones de licencia: la licencia es LFM 1.0 (lfm1.0), etiquetada como "other". Es imprescindible revisar el archivo LICENSE del repositorio antes de un uso comercial, ya que las condiciones concretas no se detallan en la información proporcionada.
- Dependencia de versiones recientes de herramientas: requiere llama.cpp b11960 / v0.8.0 o superior, LM Studio con motor llama.cpp 2.65.1 o superior, y Ollama v0.40.12 o superior; versiones anteriores pueden no soportar las modalidades de audio o vídeo.
- Diferencias entre backends: la entrada de vídeo solo se menciona para Llama.app; LM Studio se limita a imagen y Ollama a imagen y audio en macOS, lo que limita la portabilidad de la funcionalidad completa entre herramientas.
- Repositorio de terceros: esta versión GGUF la publica el usuario SIDGHZ, no Liquid AI; la calidad de la cuantización y su fidelidad respecto al modelo original no están verificadas oficialmente en la información disponible.
- Idiomas: aunque se listan 23 idiomas, no se especifica el nivel de calidad por idioma; el rendimiento puede variar y no está cuantificado.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/SIDGHZ/LFM3-Omni-2B-GGUF
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Model card de referencia de la familia LFM3: https://huggingface.co/LiquidAI/LFM3-1.7B
- API de Liquid AI: https://console.liquid.ai/dashboard
- Playground: https://playground.liquid.ai/
- Documentación: https://docs.liquid.ai/lfm/getting-started/welcome
- Blog de LFM3: https://www.liquid.ai/blog/lfm3
- Llama.app: https://llama.app
- LM Studio: https://lmstudio.ai
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b11960 / v0.8.0: https://github.com/ggml-org/llama.cpp/releases/tag/v0.8.0
- Release de Ollama v0.40.12: https://github.com/ollama/ollama/releases/tag/v0.40.12
