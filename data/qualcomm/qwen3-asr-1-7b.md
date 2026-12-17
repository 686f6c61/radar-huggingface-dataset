# qualcomm/Qwen3-ASR-1.7B

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automático del habla (ASR) de 1.700 millones de parámetros desarrollado originalmente por el equipo Qwen y redistribuido por Qualcomm en una versión optimizada para sus dispositivos. El modelo está construido sobre la capacidad de comprensión de audio de Qwen3-Omni y soporta identificación de idioma y transcripción en 30 idiomas y 22 dialectos del chino, manteniéndose robusto en audio con ruido, voz cantada y canciones con música de fondo.

El repositorio de Qualcomm no contiene los pesos originales en formato estándar de PyTorch, sino artefactos preexportados y compilados para ejecutarse en chipsets Snapdragon y Dragonwing mediante el runtime GenieX (basado en llama.cpp) y la librería Qualcomm AI Hub Models. La relevancia de esta ficha radica en que ofrece una vía de despliegue de ASR de calidad en el propio dispositivo (on-device), sin depender de la nube, con cuantización q8_0 y ventanas de contexto configurables de 512 y 4096 tokens.

La licencia es Apache 2.0 y el pipeline declarado es `automatic-speech-recognition`. La model card no detalla la arquitectura interna ni los datos de entrenamiento, por lo que varios campos de especificaciones se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de la familia Qwen3-ASR, construido sobre la comprensión de audio de Qwen3-Omni; detalles internos no publicados en la model card) |
| Parámetros totales | 1.700 millones (1.7B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 512 y 4096 tokens (configuraciones evaluadas en la tabla de rendimiento) |
| Tipos de cuantización | q8_0 (formato GGUF, runtime GENIEX_LLAMACPP) |
| Idiomas soportados | 30 idiomas y 22 dialectos del chino (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (q8_0) para GenieX/llama.cpp; artefactos compilados específicos de Qualcomm AI Hub |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Se indica únicamente que Qwen3-ASR es un modelo de reconocimiento del habla del equipo Qwen construido sobre la comprensión de audio de Qwen3-Omni, y que esta versión de Qualcomm se basa en la implementación pública `Qwen/Qwen3-ASR-1.7B`. No se especifican número de tokens de entrenamiento, composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable de este repositorio no está en el modelo en sí, sino en el proceso de exportación y compilación para hardware Qualcomm: los pesos se empaquetan en GGUF q8_0 y se ejecutan con el runtime GenieX (GENIEX_LLAMACPP), con la posibilidad de reexportar con pesos personalizados, formas de entrada a medida y configuraciones de dispositivo mediante la librería `ai-hub-models`. La model card menciona que el modelo mantiene robustez en audio ruidoso, voz cantada y canciones con música de fondo, lo que sugiere un entrenamiento orientado a condiciones acústicas adversas, aunque no se aportan detalles.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Identificación de idioma (language identification) integrada en el pipeline ASR.
- Cobertura de 30 idiomas y 22 dialectos del chino.
- Robustez declarada frente a audio con ruido, voz cantada y música de fondo.
- Ejecución en el propio dispositivo (on-device) sobre chipsets Qualcomm Snapdragon y Dragonwing.
- Soporte de ventanas de contexto de 512 y 4096 tokens para audio largo.
- No se documentan capacidades de tool calling, agentes, visión, matemáticas ni razonamiento multi-paso; el pipeline declarado es exclusivamente ASR.

## Casos de uso

- Transcripción en tiempo real en dispositivos móviles: el modelo se ejecuta con GenieX sobre Snapdragon 8 Elite a 27-34 tokens/s con contexto de 512 tokens, lo que permite dictado y subtitulado en directo sin conexión a la nube.
- Subtitulado de vídeo y audio largo: con la ventana de 4096 tokens el modelo procesa segmentos extensos manteniendo velocidades de 10-26 tokens/s según el chipset, adecuado para generar subtítulos de conferencias o podcasts.
- Asistentes de voz on-device: integrado en un asistente local, el modelo transcribe la entrada de voz y la identificación de idioma permite atender usuarios multilingües sin enviar audio a servidores externos.
- Transcripción de reuniones y notas de voz: la robustez frente a ruido y música de fondo lo hace apto para grabaciones de oficina o entornos domésticos con contaminación acústica.
- Aplicaciones de accesibilidad: dictado y transcripción para personas con discapacidad auditiva o motora en dispositivos sin conectividad, aprovechando la licencia Apache 2.0 para redistribución.
- Procesamiento de audio en el borde (edge computing): en chipsets Dragonwing IQ-8275 e IQ-9075, con velocidades de 2-24 tokens/s, el modelo puede ejecutarse en gateways industriales o dispositivos IoT que transcriben comandos de voz localmente.
- Transcripción de contenido musical y cantado: la model card destaca robustez en voz cantada y canciones con música de fondo, útil para indexación de catálogos musicales o karaoke.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (WER, MMLU, etc.) en la información disponible. La model card únicamente proporciona métricas de velocidad de respuesta (tokens por segundo) por chipset y longitud de contexto, con cuantización q8_0 y runtime GENIEX_LLAMACPP:

| Chipset | Contexto | Rango de tokens/s observado |
|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy | 512 | 29,3 - 33,9 |
| Snapdragon 8 Elite Gen 5 For Galaxy | 4096 | 11,4 - 22,5 |
| Snapdragon 8 Elite For Galaxy | 512 | 27,6 - 30,1 |
| Snapdragon 8 Elite For Galaxy | 4096 | 10,7 - 20,0 |
| Snapdragon X2 Elite | 512 | 36,1 - 47,8 |
| Snapdragon X2 Elite | 4096 | 20,3 - 26,0 |
| Snapdragon X Elite | 512 | 22,6 - 43,0 |
| Snapdragon X Elite | 4096 | 13,4 - 21,7 |
| Dragonwing IQ-8275 | 512 | 4,2 - 17,2 |
| Dragonwing IQ-8275 | 4096 | 2,3 - 10,5 |
| Dragonwing IQ-9075 | 512 | 13,1 - 23,8 |

Los rangos reflejan las tres mediciones por configuración que aparecen en la tabla original; la model card no aclara la causa de la variabilidad entre ejecuciones.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: con cuantización q8_0, un modelo de 1.7B ocupa aproximadamente 1,7-1,9 GB de memoria para los pesos, más overhead del runtime. No se proporciona una cifra oficial en la model card.
- GPU recomendadas: el repositorio está orientado a chipsets Qualcomm (Snapdragon 8 Elite, 8 Elite Gen 5, X Elite, X2 Elite, Dragonwing IQ-8275 e IQ-9075). No se documenta soporte para GPU NVIDIA/AMD en esta ficha.
- Cabe en GPU de consumo: no aplica directamente; el despliegue previsto es en SoC móviles y de borde. Al ser un GGUF q8_0, podría ejecutarse con llama.cpp en hardware genérico, pero no está validado en esta model card.
- Opciones de despliegue: GenieX (quickstart oficial de Qualcomm AI Hub), runtime GENIEX_LLAMACPP, y exportación personalizada mediante la librería `ai-hub-models` de Qualcomm. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: según la tabla de rendimiento, entre 2,3 y 47,8 tokens/s dependiendo del chipset y del contexto (512 o 4096 tokens).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo orientativo, la categoría de referencia sería la de modelos ASR de ~1-2B parámetros ejecutables on-device; sin embargo, no se aportan cifras de WER ni de rendimiento comparado para establecer una tabla rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-ASR-1.7B (Qualcomm) | 1,7B | 512 / 4096 tokens | Apache 2.0 | GGUF q8_0 vía GenieX; artefactos Qualcomm AI Hub |
| Alternativas ASR ~1-2B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al ser un sistema ASR, son previsibles sesgos acústicos y dialectales según la composición del dataset de entrenamiento, que no se detalla.
- Riesgo de alucinación en transcripción: como todo modelo generativo de ASR, puede producir texto plausible pero incorrecto en audio de baja calidad o silencios; no se aportan tasas de error.
- Limitaciones de contexto: las configuraciones evaluadas son de 512 y 4096 tokens; no se garantiza el comportamiento con ventanas mayores.
- Cobertura lingüística: se declaran 30 idiomas y 22 dialectos del chino, pero no se publica la lista ni el rendimiento por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribución con atribución; no obstante, el uso de los artefactos compilados puede estar sujeto a los términos de Qualcomm AI Hub y del runtime GenieX, que no se detallan en la model card.
- Caveat de producción: el repositorio no contiene pesos PyTorch estándar, sino artefactos preexportados para hardware Qualcomm; desplegar en otra plataforma requiere reexportar con `ai-hub-models` o recurrir al modelo original `Qwen/Qwen3-ASR-1.7B`.
- La tabla de rendimiento muestra tres mediciones por configuración sin explicar la variabilidad; conviene validar el throughput en el dispositivo objetivo antes de dimensionar un despliegue.
- No se documentan capacidades de tool calling, agentes ni razonamiento; no debe asumirse que el modelo sirva para tareas distintas del ASR.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/Qwen3-ASR-1.7B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Pesos GGUF q8_0 (Unsloth): https://huggingface.co/unslothai/Qwen3-ASR-1.7B-GGUF/resolve/main/Qwen3-ASR-1.7B-Q8_0.gguf
- Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/qwen3_asr_1_7b
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/qwen3_asr_1_7b
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Quickstart de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Paper referenciado (arXiv:2601.21337): https://arxiv.org/abs/2601.21337
