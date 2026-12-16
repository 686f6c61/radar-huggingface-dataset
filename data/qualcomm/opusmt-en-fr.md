# qualcomm/OpusMT-En-Fr

## Resumen

OpusMT-En-Fr es una exportación optimizada por Qualcomm del modelo de traducción automática neuronal Opus-MT English-to-French, originalmente desarrollado por el grupo de investigación de Lenguajes de la Universidad de Helsinki (Helsinki-NLP). El modelo traduce texto en inglés a francés y está basado en la arquitectura Marian Transformer, una arquitectura encoder-decoder originalmente diseñada para traducción automática neuronal.

Qualcomm ha adaptado el modelo para inferencia en el borde (edge inference) dividiéndolo en componentes de encoder y decoder con mecanismos de atención modificados, y lo distribuye como parte de su ecosistema Qualcomm AI Hub Models. El modelo admite secuencias de entrada de hasta 256 tokens y está pensado para despliegue en dispositivos con chipsets Snapdragon y Dragonwing mediante el Qualcomm Voice AI SDK.

Su relevancia radica en que permite traducción inglés-francés completamente en dispositivo (on-device), sin conexión a la nube, en móviles, PC y plataformas embebidas con hardware Qualcomm, con licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian Transformer (encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | ingles a frances (direccion unica) |
| Licencia | Apache 2.0 |
| Formato de pesos | artefactos pre-exportados para Qualcomm Voice AI SDK (QAIRT 2.51); libreria PyTorch |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian Transformer, un transformer encoder-decoder estándar para traducción automática neuronal. Qualcomm ha modificado la implementación para separar el modelo en dos componentes (encoder y decoder) con mecanismos de atención adaptados, lo que facilita la compilación y el despliegue en los aceleradores de hardware de los chipsets Qualcomm (CPU, GPU Adreno y NPU Hexagon).

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo original Opus-MT de Helsinki-NLP se entrena sobre corpus de traducción paralelos de OPUS, pero estos detalles no aparecen en la documentación disponible de esta exportación.

## Capacidades

- Traducción automática de inglés a francés con secuencias de entrada de hasta 256 tokens.
- Generación de texto en francés a partir de texto en inglés (tarea de traducción, no generación libre).
- Inferencia en dispositivo (on-device) en hardware Qualcomm: Snapdragon 8 Elite, Snapdragon X Elite, Snapdragon X Plus, Dragonwing IQ-8275, QCS8550, SA8775P, IQ-9075, SA7255P, SA8295P, entre otros.
- Despliegue mediante el Qualcomm Voice AI SDK y exportación personalizada con la librería Qualcomm AI Hub Models.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Traducción en tiempo real en aplicaciones móviles sin conexión: el modelo se ejecuta en el NPU/GPU del dispositivo con ventana de 256 tokens, adecuado para traducir mensajes, correos o textos breves en inglés a francés sin enviar datos a la nube.
- Subtitulado y traducción de interfaces de usuario en sistemas embebidos: integrable mediante el Voice AI SDK en dispositivos Snapdragon para traducir cadenas de UI o avisos del sistema.
- Traducción en vehículos y sistemas de infoentretenimiento: los chipsets SA8295P y SA8775P están orientados a automoción, donde el modelo puede traducir avisos o contenido de pantallas.
- Asistentes de voz bilingües en dispositivos IoT y wearables: combinado con reconocimiento y síntesis de voz, permite conversaciones inglés-francés en local.
- Traducción de documentación técnica en herramientas de desarrollo para PC con Snapdragon X Elite/X Plus: integrable en editores o visores para traducir fragmentos de hasta 256 tokens.
- Procesamiento por lotes de textos cortos en entornos con requisitos de privacidad: al ejecutarse en local, evita el envío de datos sensibles (sanitario, legal, corporativo) a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card menciona que el modelo "exhibe un rendimiento robusto para tareas de traducción del mundo real" y que puede generar traducciones "con alta precisión", pero no incluye métricas cuantitativas (BLEU, chrF, METEOR u otras) ni comparativas numéricas.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita. Por el tamaño típico de los modelos Opus-MT (decenas de millones de parámetros), la huella es pequeña y cabe holgadamente en memoria de dispositivos móviles; el modelo se distribuye en precisión float y w8a16.
- GPU recomendadas: el modelo está optimizado para chipsets Qualcomm con NPU Hexagon y GPU Adreno, incluyendo Snapdragon 8 Elite Gen 5, Snapdragon 8 Elite, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon X Plus 8-Core, Snapdragon 8 Gen 1, Dragonwing IQ-8275, QCS8550, SA8775P, IQ-9075, SA7255P y SA8295P.
- Cabe en GPU consumer: sí, en el sentido de que se ejecuta en GPU integradas de plataformas Snapdragon (portátiles y móviles). No hay datos de ejecución en GPUs NVIDIA/AMD de escritorio en la documentación.
- Opciones de despliegue: Qualcomm Voice AI SDK (QAIRT 2.51), Qualcomm AI Hub Workbench para compilar, perfilar y evaluar, y la librería Qualcomm AI Hub Models (v0.69.0) para exportación personalizada. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. La model card indica que hay una sección de "performance summary" con detalles por dispositivo, pero los valores numéricos no aparecen en el extracto disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qualcomm/OpusMT-En-Fr | Marian Transformer (encoder-decoder) | 256 tokens | EN→FR | Apache 2.0 | Artefactos pre-exportados para Qualcomm Voice AI SDK |
| Helsinki-NLP/opus-mt-en-fr (original) | Marian Transformer | no disponible en esta ficha | EN→FR | Apache 2.0 | Hugging Face, pesos PyTorch |
| Otros modelos Opus-MT (p. ej. en-es, en-de) | Marian Transformer | no disponible en esta ficha | pares de idiomas con EN | Apache 2.0 | Hugging Face |

La diferencia principal entre esta exportación de Qualcomm y el modelo original de Helsinki-NLP es el empaquetado: Qualcomm ofrece artefactos compilados y perfilados para chipsets Snapdragon y Dragonwing, con precisión float y w8a16, mientras que el original se distribuye como pesos PyTorch estándar. No se dispone de datos comparativos de rendimiento entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Dirección única: solo traduce de inglés a francés; no soporta la dirección inversa ni otros pares de idiomas.
- Contexto limitado a 256 tokens: no es adecuado para documentos largos sin segmentación previa.
- Sesgos conocidos: no documentados en la información proporcionada; al ser un modelo de traducción entrenado con corpus OPUS, puede heredar sesgos de género y culturales de esos datos.
- Riesgo de alucinación: en traducción automática el riesgo se manifiesta como omisiones, adiciones o traducciones incorrectas en textos ambiguos o fuera de dominio; no hay evaluación publicada en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; sin restricciones adicionales documentadas.
- Dependencia de hardware Qualcomm: los artefactos pre-exportados están compilados para chipsets y versiones específicas de QAIRT (2.51); fuera de ese ecosistema habría que usar el modelo original de Helsinki-NLP o reexportar con la librería AI Hub Models.
- El pipeline declarado en Hugging Face es "text-generation", aunque la tarea real es traducción; conviene tenerlo en cuenta al integrarlo con herramientas que infieran la tarea a partir del pipeline tag.
- No hay información sobre el número de parámetros ni sobre el dataset de entrenamiento en la documentación disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/OpusMT-En-Fr
- Implementación original Opus-MT (Helsinki-NLP): https://github.com/Helsinki-NLP/Opus-MT
- Librería Qualcomm AI Hub Models (v0.69.0): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/opus_mt_en_fr
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm Package Manager (Voice AI Translation SDK): https://qpm.qualcomm.com/#/main/tools/details/VoiceAI_Translation
- Página corporativa de Qualcomm: https://www.qualcomm.com/
- Información de la compañía: https://www.qualcomm.com/company
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
