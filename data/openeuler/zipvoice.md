# openEuler/zipvoice

## Resumen

ZipVoice-Distill (IB-Robot) es una distribución empaquetada del modelo de síntesis de voz ZipVoice en su variante destilada, publicada por el proyecto openEuler dentro del repositorio `openEuler/zipvoice`. El modelo combina un decodificador de flow-matching con un vocoder Vocos para convertir texto en audio PCM mono a 24 kHz, y se distribuye en múltiples formatos compilados para despliegue en placa y en host.

Lo relevante de este repositorio no es el modelo en sí (cuyos pesos proceden de la release oficial `zipvoice_distill` de k2-fsa/ZipVoice en ModelScope), sino el empaquetado multi-backend: módulos OM para Ascend 310P y 310B, exportaciones ONNX dinámicas para CPU en Ubuntu y módulos HMM compilados para Houmo xh2/TCIM. Todos comparten un mismo contrato de inferencia (`tensor_model/zipvoice/synthesize`) y los mismos activos auxiliares (tokens, vocoder y prompts de referencia).

El repositorio ocupa 2,4 GB y está orientado a robótica y despliegue en el borde (edge deployment) dentro del framework IB-Robot. La licencia del código y del empaquetado es Apache-2.0, mientras que los pesos del modelo siguen la licencia upstream de k2-fsa/ZipVoice.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador flow-matching (ZipVoice) + vocoder Vocos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (capacidad de texto fija de 256 tokens en el bucket de 310P) |
| Tipos de cuantizacion | no disponible (se distribuyen módulos compilados: OM, ONNX y HMM) |
| Idiomas soportados | no disponible (el preprocesado usa `emilia-zh-cn2an-jieba-pypinyin`, lo que sugiere chino mandarín) |
| Licencia | Apache-2.0 (código y empaquetado); pesos según licencia upstream de k2-fsa/ZipVoice |
| Formato de pesos | OM (Ascend), ONNX, HMM (Houmo), PyTorch (`vocos/pytorch_model.bin`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema de ZipVoice: un codificador de texto que procesa la entrada lingüística y un decodificador de flow-matching que genera las características acústicas, seguido de un vocoder Vocos que produce la onda de audio. La variante distribuida es la destilada (`zipvoice_distill`), con destilación de CFG que permite reducir el número de pasos de difusión: 4 pasos en el despliegue Ascend 310P y 8 pasos por defecto en la ruta ONNX de host.

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La procedencia de los pesos está documentada: las exportaciones ONNX se reexportaron desde la release oficial de k2-fsa/ZipVoice en ModelScope, con sha256 fijado en el manifiesto; el par OM de 310P se convirtió desde el mismo modelo con formas fijas (`text_capacity=256`, `flow_frames=1537`); y el par HMM de Houmo xh2 se compiló para el runtime TCIM 2.5.0. Los activos compartidos (`tokens.txt`, `vocos/pytorch_model.bin`, `prompts/default.npz`) son idénticos byte a byte entre todos los despliegues.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto y audio de referencia (prompt) para clonación de voz.
- Salida de audio PCM mono en float32 a 24 kHz mediante el vocoder Vocos.
- Inferencia en múltiples backends: Ascend ACL (310P1 y 310B1), ONNX Runtime CPU y Houmo HMM (xh2/TCIM).
- Contrato de inferencia unificado (`tensor_model/zipvoice/synthesize`) con entradas `tts.text`, `prompt_audio`, `prompt_sample_rate` y `prompt_text`, y salida `tts.audio`.
- Preprocesado lingüístico integrado mediante `emilia-zh-cn2an-jieba-pypinyin-fixed-golden-prompt-v1` (normalización de texto chino con jieba y pypinyin).
- Destilación CFG para reducir pasos de difusión (4 pasos en 310P).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá del prompt de referencia.

## Casos de uso

- Síntesis de voz en robot integrado: el despliegue `ascend_310p` o `ascend_310b` permite generar locuciones en la propia placa Ascend sin depender de un servidor externo, usando el contrato común del framework IB-Robot.
- Asistentes de voz en el borde con Houmo xh2: el par HMM compilado para TCIM 2.5.0 está pensado para placas Houmo LQ50/M50, con un contrato de velocidad entero positivo para controlar el ritmo de síntesis.
- Servicio TTS en host Linux: la ruta `ubuntu_onnx` con ONNX Runtime CPU permite servir síntesis de voz en un servidor estándar con formas dinámicas y 8 pasos de difusión por defecto.
- Clonación de voz con prompt de referencia: el modelo acepta `prompt_audio`, `prompt_sample_rate` y `prompt_text`, lo que permite condicionar la voz generada a un locutor de referencia concreto.
- Integración en pipelines de robótica conversacional: al compartir un único contrato de inferencia entre despliegues, el mismo código de aplicación puede ejecutarse en placa Ascend, en placa Houmo o en host sin cambios en la lógica de llamada.
- Generación de avisos y locuciones dinámicas: el bucket fijo de 256 tokens de texto en 310P cubre mensajes cortos de sistema, alertas y respuestas de diálogo típicas en robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 2,4 GB, incluyendo todos los artefactos compilados de los cuatro despliegues.
- GPU/acceleradores objetivo: Ascend 310P1, Ascend 310B1, Houmo xh2 (LQ50/M50) y CPU x86 con ONNX Runtime.
- No se indica compatibilidad con GPU consumer (RTX 4090 y similares) en la información disponible.
- Opciones de despliegue: runtime unificado de IB-Robot (`voice_tts_service` con `bundle_path: models/zipvoice`), selección de despliegue `ubuntu_onnx`, `ascend_310p`, `ascend_310b` o `houmo_xh2`; ONNX Runtime para CPU; ACL para Ascend; TCIM 2.5.0 para Houmo.
- Latencia y throughput: no disponibles. Se conoce únicamente el número de pasos de difusión por despliegue (4 en 310P, 8 por defecto en ONNX).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la información proporcionada para establecer una comparativa cuantitativa con otros modelos TTS.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZipVoice-Distill (este repo) | no disponible | no disponible | Apache-2.0 (empaquetado); pesos según k2-fsa/ZipVoice | Hugging Face (`openEuler/zipvoice`) |
| k2-fsa/ZipVoice (upstream) | no disponible | no disponible | según upstream | ModelScope (`zipvoice_distill`) |
| Alternativas TTS | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los idiomas soportados no están declarados; el preprocesado (`emilia-zh-cn2an-jieba-pypinyin`) apunta a chino mandarín, por lo que el soporte de otros idiomas no está garantizado.
- En el despliegue Ascend 310P las formas son fijas (`text_capacity=256`, `flow_frames=1537`), lo que limita la longitud máxima de texto y de audio generado en esa ruta.
- El número de pasos de difusión difiere entre despliegues (4 en 310P frente a 8 en ONNX), por lo que la calidad y la latencia pueden no ser idénticas entre backends.
- Los pesos del modelo siguen la licencia upstream de k2-fsa/ZipVoice, distinta de la Apache-2.0 del empaquetado; es necesario revisar esa licencia antes de un uso comercial de los pesos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado benchmarks ni evaluaciones de calidad de audio.
- No se documentan sesgos conocidos, tasas de alucinación ni métricas de fidelidad de clonación de voz.
- La ruta Houmo xh2 depende del runtime TCIM 2.5.0 y de un contrato de velocidad entero positivo, lo que restringe el rango de control del ritmo de habla.

## Enlaces

- Hugging Face: https://huggingface.co/openEuler/zipvoice
- Framework IB-Robot: https://atomgit.com/openeuler/IB_Robot
- Modelo upstream (referenciado en la model card): k2-fsa/ZipVoice, release `zipvoice_distill` en ModelScope (URL exacta no disponible en la información proporcionada)
