# qualcomm/OpusMT-En-Fr

## Resumen

OpusMT-En-Fr es un modelo de traduccion automatica neuronal (NMT) de ingles a frances, derivado del sistema Opus-MT de Helsinki-NLP y empaquetado por Qualcomm para inferencia en dispositivos con sus chipsets Snapdragon y Dragonwing. Aunque la etiqueta de pipeline en Hugging Face es `text-generation`, el modelo es en realidad un traductor seq2seq: el repositorio contiene el encoder y el decoder de Marian, divididos para ejecucion en el borde con mecanismos de atencion modificados. La optimizacion de Qualcomm se centra en despliegue movil y embebido, con artefactos compilados para el SDK Qualcomm Voice AI y el runtime QAIRT 2.51.

El modelo admite secuencias de entrada de hasta 256 tokens y esta pensado para traduccion de calidad en movil, automocion y dispositivos de borde sin depender de la nube. El repositorio ofrece paquetes pre-exportados en precision float y w8a16 para una lista de chipsets de las familias Snapdragon 8, Snapdragon X Elite y Dragonwing IQ.

Su relevancia practica es la traduccion en tiempo real y offline en hardware Qualcomm, con licencia Apache 2.0, una alternativa ligera frente a modelos de traduccion de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Marian (encoder-decoder), dividido en componentes para inferencia en borde con atencion modificada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 256 tokens de entrada |
| Tipos de cuantizacion | float y w8a16 (paquetes compartidos) |
| Idiomas soportados | ingles -> frances (traduccion directa); otros idiomas no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y paquetes pre-exportados VOICE_AI para QAIRT 2.51 (el repositorio se lista como pytorch) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Marian, un transformer encoder-decoder disenado por Helsinki-NLP para traduccion automatica neuronal. Qualcomm divide el encoder y el decoder en subgrafos separados y modifica el mecanismo de atencion para reducir el coste de inferencia en el borde. La longitud de contexto se limita a 256 tokens, suficiente para frases y parrafos cortos pero no para documentos largos sin segmentar.

Los datos de entrenamiento originales provienen del proyecto Opus-MT de Helsinki-NLP, con traducciones sobre datos masivos paralelos de Opus; Qualcomm no documenta un reentrenamiento adicional ni tecnicas de RLHF/DPO en este repositorio. Si se detalla que los paquetes se compilan, perfilan y evaluan con Qualcomm AI Hub Workbench para cada chipset objetivo.

## Capacidades

- Traduccion de ingles a frances con secuencias de hasta 256 tokens.
- Generacion de texto condicionada (traduccion auto-regresiva en el decoder).
- Ejecucion offline en dispositivos Qualcomm, sin necesidades de red.
- Compatible con el SDK Qualcomm Voice AI y el runtime QAIRT 2.51.
- Exportacion con configuraciones personalizadas mediante la libreria Qualcomm AI Hub Models v0.70.0.
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion en movil offline: traducir mensajes, textos de interfaz y correos en un telefono Snapdragon con contexto de 256 tokens entrando de una sola vez.
- Asistentes de voz en automocion: integrar la traduccion ingles->frances en sistemas de infoentretenimiento basados en SA8295P o SA8775P para instrucciones y dialogos cortos.
- Subtitulacion de proximidad: traducir titulos y frases breves en aplicaciones de video, segmentando la salida ASR en elementos de hasta 256 tokens.
- Traduccion de avisos y documentacion de producto en dispositivos IoT o industriales con chipset IQ-9075, sin salida a internet.
- Filtrado y localizacion de contenido en el borde: traducir campos de formularios y respuestas de cliente en apps bilingues que requieren cero latencia de red.
- Evaluacion y prototipado: compilar el modelo con Qualcomm AI Hub Models para medir latencia y precision en un chipset objetivo antes de integrarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de "performance summary" sobre precision en varios dispositivos, pero no incluye cifras de BLEU ni otros niveles en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para inferencia en borde con memoria compartida entre CPU, GPU y NPU.
- Plataformas soportadas: Snapdragon 8 Elite Gen 6, Snapdragon 8 Elite Extreme Gen 6, Snapdragon 8 Elite Gen 5 for Galaxy, Snapdragon 8 Elite for Galaxy, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon X Plus 8-Core, Snapdragon 8 Gen 1 y chipsets Dragonwing IQ-8275, IQ-9075, QCS8550 (proxy), SA8775P, SA7255P y SA8295P.
- Precision: paquetes float y w8a16 para cada chipset; el repositorio tambien contiene el modelo PyTorch.
- Despliegue: SDK Qualcomm Voice AI con QAIRT 2.51; compilacion y perfilado via Qualcomm AI Hub Workbench y la libreria ai-hub-models v0.70.0.
- GPU de escritorio: no disponible; no se documenta soporte para vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Prestaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qualcomm/OpusMT-En-Fr | no disponible | 256 tokens | no disponible | Apache 2.0 | Paquetes por chipset en HF y Qualcomm AI Hub |
| Helsinki-NLP/opus-mt-en-fr (base) | no disponible | no disponible | referencia del proyecto | no disponible en la informacion | HF |
| Modelos NMT generalistas en el borde | no disponible | no disponible | no disponible | no disponible | no disponible |

El paquete de Qualcomm es una reexportacion de Opus-MT, por lo que su calidad de traduccion debe ser comparable al modelo base de Helsinki-NLP; las cifras concretas no se han publicado en el repositorio.

## Limitaciones y advertencias

- La etiqueta de pipeline `text-generation` puede inducir a error: el modelo es de traduccion seq2seq, no un generador de texto general.
- Secuencia de entrada limitada a 256 tokens: los documentos largos deben segmentarse, con riesgo de perder coherencia entre fragmentos.
- Solo ingles -> frances; no se documenta soporte para otros pares de idiomas.
- No se publican cifras de calidad ni de sesgo, por lo que el uso en produccion requiere evaluacion propia con corpus representativo.
- Riesgo de alucinacion y de traducciones erroneas en terminologia tecnica, nombres propios y frases fuera de dominio.
- Dependencia de Qualcomm: los paquetes pre-exportados estan atados a chipsets y a QAIRT 2.51; usar otra plataforma requiere exportar el modelo PyTorch.
- No dispone de tool calling, agentes ni razonamiento multi-paso.
- Licencia Apache 2.0 permite uso comercial, pero revise las condiciones del SDK Qualcomm Voice AI, que se distribuye por separado y no se cubre en la licencia del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/OpusMT-En-Fr
- Implementacion base Opus-MT: https://github.com/Helsinki-NLP/Opus-MT
- Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/opus_mt_en_fr
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm Package Manager (SDK Voice AI): https://qpm.qualcomm.com/#/main/tools/details/VoiceAI_Translation
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
