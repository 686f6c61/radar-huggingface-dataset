# NSBarker/chatterbox

## Resumen

Chatterbox es un sistema de síntesis de voz (text-to-speech) de código abierto desarrollado por Resemble AI, publicado bajo licencia MIT y distribuido a través de Hugging Face. El modelo resuelve el problema de la generación de voz natural y la clonación de voz zero-shot sin necesidad de entrenamiento adicional, ofreciendo control de exageración emocional que no estaba disponible en alternativas abiertas previas. La versión destacada, Chatterbox Multilingual V3, mantiene un tamaño de 0,5B parámetros y amplía la cobertura a 23 idiomas, incluyendo español, con mejoras en similitud de hablante y reducción de alucinaciones respecto a versiones anteriores.

El modelo está construido sobre un backbone Llama de 0,5B parámetros y se entrenó con 0,5 millones de horas de datos limpios. Su relevancia actual radica en que compite directamente con sistemas propietarios como ElevenLabs en evaluaciones comparativas, manteniendo una licencia permisiva y la posibilidad de despliegue local. El repositorio de Hugging Face ocupa 13,9 GB y la librería asociada es `chatterbox`, con pipeline `text-to-speech`.

La familia incluye además un Single Language Pack con finetunes dedicados para chino, español latinoamericano, portugués brasileño, español de España, portugués de Portugal e hindi, orientados a aplicaciones sensibles al dialecto y a la región.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone Llama de 0,5B parámetros (transformer) para TTS |
| Parámetros totales | 500M (0,5B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | 23: árabe, danés, alemán, griego, inglés, español, finlandés, francés, hebreo, hindi, italiano, japonés, coreano, malayo, neerlandés, noruego, polaco, portugués, ruso, sueco, suajili, turco y chino |
| Licencia | MIT |
| Formato de pesos | No disponible |
| Librería | chatterbox |
| Pipeline | text-to-speech |
| Tamaño del repositorio | 13,9 GB |
| Entrenamiento | 0,5M horas de datos limpios |

## Arquitectura y entrenamiento

Chatterbox utiliza un backbone Llama de 0,5B parámetros adaptado para síntesis de voz. El modelo incorpora inferencia guiada por alineamiento (alignment-informed inference) para mejorar la estabilidad de la generación, lo que reduce la continuación no deseada y las repeticiones. Según la model card, se entrenó con 0,5 millones de horas de datos limpios, aunque no se detalla la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica más destacable es el control de exageración emocional (exaggeration control), que permite ajustar la intensidad expresiva de la voz generada. El modelo también expone parámetros de clasificador libre de guía (CFG) para controlar el pacing y la fidelidad al hablante de referencia. Las salidas incorporan marcado de agua (watermarking) para trazabilidad. La versión V3 se centra en mejorar la similitud del hablante, reducir alucinaciones y producir habla más natural y conversacional en contextos multilingües.

## Capacidades

- Generación de voz a partir de texto (text-to-speech) en 23 idiomas.
- Clonación de voz zero-shot a partir de audio de referencia.
- Control de exageración emocional e intensidad expresiva.
- Ajuste de CFG para controlar el pacing y la fidelidad al hablante.
- Inferencia guiada por alineamiento para mayor estabilidad.
- Marcado de agua en las salidas de audio.
- Script de conversión de voz incluido.
- Finetunes dedicados por idioma y variante regional (Single Language Pack).
- No se menciona soporte de tool calling, agentes ni capacidades multimodales de visión o audio de entrada más allá de la referencia de voz.

## Casos de uso

- Localización de contenido audiovisual: generar locuciones en 23 idiomas con una misma voz clonada, manteniendo la identidad del hablante gracias a las mejoras de similitud de V3.
- Doblaje y variantes regionales: usar el Single Language Pack para español de España, español latinoamericano, portugués de Portugal y portugués brasileño cuando el dialecto sea crítico.
- Agentes conversacionales de voz: integrar el modelo en pipelines de atención al cliente con clonación de voz de marca y control de CFG para ajustar el ritmo de respuesta.
- Creación de contenido para vídeo, juegos y memes: aprovechar el control de exageración para voces expresivas o dramáticas con `exaggeration` elevado y `cfg` bajo.
- Accesibilidad y lectura de texto: convertir documentos y contenidos extensos en audio con voces personalizadas para usuarios con discapacidad visual.
- Producción de pódcasts y audiolibros: clonar la voz del creador y generar capítulos completos con pacing ajustable.
- Prototipado de asistentes de voz: desplegar localmente con licencia MIT sin costes de API para pruebas de concepto y desarrollo.

## Benchmarks y rendimiento

La model card indica que Chatterbox ha sido comparado con sistemas propietarios como ElevenLabs y que resulta preferido de forma consistente en evaluaciones lado a lado, con un enlace a Podos para la evaluación de percepción. Sin embargo, no se proporcionan cifras numéricas de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,5B parámetros el modelo es ligero y cabe en GPU de consumo, aunque el tamaño del repositorio (13,9 GB) sugiere múltiples componentes y checkpoints.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabría en RTX 4090, RTX 3090 y GPUs de gama media, así como en A100 y H100 para despliegues de mayor escala.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con varios GB de VRAM, aunque no se detalla el requisito exacto.
- Opciones de despliegue: la librería `chatterbox` es la vía principal; también hay demos en Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para el modelo abierto; la model card menciona latencia inferior a 200 ms únicamente para el servicio comercial de Resemble AI.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Chatterbox Multilingual V3 | 0,5B | 23 | MIT | Hugging Face, Spaces, librería chatterbox | Control de exageración, watermarking, clonación zero-shot |
| Chatterbox (inglés) | 0,5B | Inglés | MIT | Hugging Face | Ajuste de CFG y exageración para TTS creativo |
| Single Language Pack | 0,5B cada uno | 6 finetunes | MIT | Hugging Face | Especialización por idioma y dialecto |
| ElevenLabs | No disponible | Múltiples | Propietaria | API comercial | Referencia cerrada en evaluaciones lado a lado |

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos específicos en la información disponible.
- Riesgo de alucinación: la model card reconoce que versiones anteriores presentaban continuación no deseada, repeticiones y habla fuera de prompt; V3 está optimizada para reducirlos, pero el riesgo persiste.
- Limitaciones de idioma: aunque se cubren 23 idiomas, la calidad puede variar entre ellos y los finetunes dedicados solo existen para seis variantes.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, sin restricciones adicionales indicadas.
- Caveats para producción: las salidas llevan watermarking, lo que puede afectar a flujos que requieran audio sin marcar; no se especifican requisitos de hardware ni latencias para el modelo abierto.
- La información disponible no detalla la composición del dataset de entrenamiento ni si hubo fases de alineamiento con preferencias humanas.

## Enlaces

- Hugging Face: https://huggingface.co/NSBarker/chatterbox
- Demo de muestras: https://resemble-ai.github.io/chatterbox_demopage/
- Space Chatterbox: https://huggingface.co/spaces/ResembleAI/Chatterbox
- Space Multilingual TTS V3: https://huggingface.co/spaces/ResembleAI/Chatterbox-Multilingual-TTS-V3
- Evaluación Podos: https://podonos.com/resembleai/chatterbox
- Sitio de Resemble AI: https://resemble.ai
