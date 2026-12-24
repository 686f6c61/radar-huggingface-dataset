# qualcomm/MeloTTS-ZH

## Resumen

MeloTTS-ZH es la exportación optimizada para dispositivos Qualcomm del modelo de síntesis de voz MeloTTS, un sistema text-to-speech (TTS) de la librería MeloTTS de MyShell AI, portado y empaquetado por Qualcomm AI Hub Models. El repositorio proporciona pesos ya exportados y compilados con Qualcomm AI Hub Workbench para su ejecución en NPU de chipsets Snapdragon y Dragonwing, y es compatible con el Qualcomm Voice AI SDK. El modelo resuelve la síntesis de voz en chino dentro de dispositivos móviles y de borde, priorizando ejecución en tiempo real con baja latencia y consumo energético contenido, sin depender de la nube.

La versión distribuidas en Hugging Face está en formato PyTorch compilado para el runtime VOICE_AI de Qualcomm (QAIRT 2.51) y se ofrece en dos precisiones: `mixed_with_float` y `w8a16` (pesos de 8 bits, activaciones de 16 bits). No se comunica el número de parámetros, la longitud de secuencia soportada ni la arquitectura interna del modelo en la información disponible. Es relevante para desarrolladores que integran TTS en aplicaciones Android, automoción, IoT o PC con chips Snapdragon, donde ejecutar el pipeline sin conexión y con aceleración NPU es un requisito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS de MeloTTS; arquitectura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w8a16, mixed_with_float (precisiones de la compilacion VOICE_AI) |
| Idiomas soportados | chino (variante ZH); MeloTTS base soporta ingles, chino, coreano, japones y espanol |
| Licencia | MIT |
| Formato de pesos | pesos PyTorch exportados y compilados para Qualcomm AI Hub; paquetes .zip por chipset y runtime VOICE_AI |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento. Se indica que este repositorio parte de la implementación MeloTTS-ZH disponible en el repositorio oficial de MeloTTS de MyShell AI (github.com/myshell-ai/MeloTTS), una librería TTS multilingüe orientada a síntesis de voz de alta calidad. Qualcomm no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en esta variante.

La innovación diferencial de esta distribución es el proceso de compilación y perfilado con Qualcomm AI Hub Workbench: los pesos se exportan, compilan y perfilan para el runtime VOICE_AI de QAIRT 2.51, con precisión mixta o cuantización w8a16, de modo que el modelo se ejecuta sobre la NPU del chipset (Hexagon) en lugar de en CPU o GPU. La lista de paquetes disponibles cubre Snapdragon 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite, X Plus 8-Core, Dishagonwing IQ-8275, IQ-9075, QCS8550 (proxy), SA8775P y SA7255P, entre otros.

## Capacidades

- Generación de audio a partir de texto en chino (text-to-audio), orientada a tiempo real.
- Ejecución completamente en dispositivo sin conexión, sobre NPU Qualcomm mediante el runtime VOICE_AI.
- Integración con el Qualcomm Voice AI SDK para despliegue nativo en Android y otras plataformas compatibles.
- Compatibilidad con dos perfiles de precisión (w8a16 y mixed_with_float) para equilibrar huella de memoria y calidad de voz.
- Exportación y recompilación con configuraciones propias mediante la librería ai-hub-models.

## Casos de uso

- Asistentes de voz en Android: el modelo puede ejecutarse en la NPU de un Snapdragon 8 Elite sin conexión, generando respuestas habladas en chino con baja latencia y sin enviar texto a la nube.
- Sistemas de navegación y automoción: en chips como SA8775P o SA7255P, el modelo ofrece locuciones en chino paso a paso integradas en la cabina, con ejecución local que evita la dependencia de la conectividad celular.
- Lectores de pantalla y accesibilidad: una aplicación Android puede convertir notificaciones, correos o feeds en audio utilizando el SDK de Qualcomm y los paquetes `mixed_with_float` o `w8a16` según la tolerancia a calidad.
- IoT y dispositivos de borde: en Dragonwing IQ-8275 o QCS8550, MeloTTS-ZH puede generar instrucciones verbales en chino desde dispositivos de poca memoria, aprovechando la compilación w8a16 para reducir el espacio ocupado.
- PCs Copilot+ con Snapdragon X Elite o X2 Elite: integración en aplicaciones de escritorio nativas que requieren TTS local en chino sin consumir CPU ni GPU.
- Pruebas de entorno y pipelines de agentes conversacionales: el modelo puede servir como capa de salida de audio para agentes LLM que ejecutan en el mismo dispositivo Snapdragon, completando un bucle de diálogo local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección de "Performance summary" alojada en la librería ai-hub-models para consultar el rendimiento por dispositivo, pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- Los modelos están compilados específicamente para NPUs Qualcomm (Snapdragon y Dragonwing), no para GPU NVIDIA ni Apple Silicon.
- Chipsets soportados documentados: Snapdragon 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, 8 Elite Extreme Gen 6, X Elite, X2 Elite, X Plus 8-Core, Dragonwing IQ-8275, IQ-9075 y QCS8550 (proxy), SA8775P, SA7255P.
- Runtime: VOICE_AI de QAIRT 2.51; precisa el SDK Hardware-specific que se descarga desde Qualcomm Package Manager.
- Precisión recomendada: `w8a16` para reducir huella de memoria en móviles; `mixed_with_float` para mayor fidelidad de audio.
- VRAM no aplica: se ejecuta sobre NPU; el consumo de memoria exacto por chipset no está disponible en la información proporcionada.
- Despliegue: paquetes pre-exportados desde AI Hub Models o exportación personalizada con la librería qai_hub_models; el runtime alternativo es el Qualcomm Voice AI SDK.
- Throughput y latencia estimados: no disponibles (ver "Performance summary" de la librería para valores por dispositivo).

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| MeloTTS-ZH (Qualcomm) | TTS neuronal | Chino | MIT | PyTorch compilado VOICE_AI | Optimizado para NPU Snapdragon |
| MeloTTS (MyShell AI, original) | TTS neuronal | Ingles, chino, coreano, japones, espanol | MIT | PyTorch | Ejecución en CPU/GPU; sin compilación NPU |
| Piper | TTS neuronal (VITS) | Multiples | MIT | ONNX/GGUF | Enfoque en CPU y edge, sin compilacion para NPU Qualcomm |
| Coqui TTS (XTTS) | TTS neuronal | Multiples con clonación | MPL-2.0 y otros | PyTorch | Mayor huella de memoria y entrenamiento; no orientado a NPU móvil |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Sólo se documenta el lenguaje chino en esta variante ZH; la model card no confirma la lista de idiomas en la ficha de Hugging Face ("no disponibles").
- No se dispone de parámetros, tamaño de contexto, ni detalles de entrenamiento, lo que dificulta estimar calidad o sesgos a partir de la ficha.
- La compilación está ligada a chipsets y versiones concretas de QAIRT; cambiar de chipset requiere recompilar el modelo.
- La licencia MIT permite uso comercial y modificación, pero conviene verificar las licencias de los componentes base de MeloTTS y del Voice AI SDK de Qualcomm.
- No hay benchmarks ni métricas de calidad (MOS, WER) publicadas en la información disponible; el rendimiento "en tiempo real" debe verificarse en el chipset destino.
- Al tratarse de un modelo TTS, no admite tool calling, agentes ni razonamiento; cualquier recomendación sobre estas capacidades es inaplicable.
- Los repositorios de Qualcomm no incluyen el dataset de entrenamiento ni políticas de filtrado de contenido; en producción conviene añadir controles propios sobre el texto de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MeloTTS-ZH
- Repositorio MeloTTS (MyShell AI): https://github.com/myshell-ai/MeloTTS
- Qualcomm AI Hub Models (variante melotts_zh): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/melotts_zh
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Registro Qualcomm: https://myaccount.qualcomm.com/signup
- Qualcomm Voice AI SDK (Qualcomm Package Manager): https://qpm.qualcomm.com/#/main/tools/details/VoiceAI_TTS
