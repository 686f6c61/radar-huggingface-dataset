# XingChen-AGI/XingASR

## Resumen

XingASR es un kit de reconocimiento automático de voz (ASR) en chino desarrollado por XingChen-AGI, presentado como una solución industrial lista para usar. Se basa en una arquitectura Zipformer-Transducer de aproximadamente 162M de parámetros y soporta tanto reconocimiento en streaming como no streaming, con optimizaciones específicas para voz telefónica, múltiples dialectos y diversos escenarios de inferencia sobre hardware heterogéneo.

El repositorio de Hugging Face no contiene pesos en formato estándar (safetensors o GGUF), sino dos paquetes de runtime empaquetados en tar.gz: uno para el acelerador Ascend (OM, Linux AArch64, 1,23 GiB) y otro para ONNX Runtime (1,20 GiB), que incluyen respectivamente los modelos offline y online.

La relevancia actual del modelo radica en su enfoque de despliegue en producción: no requiere conversión de pesos ni frameworks de servicio adicionales, sino que se integra directamente en entornos Ascend o mediante ONNX Runtime, lo que facilita su uso en infraestructura de borde y servidores con aceleradores dedicados. La documentación completa, los resultados de evaluación y las guías de despliegue se mantienen en el repositorio de GitHub del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer-Transducer (reconocimiento de voz) |
| Parametros totales | Aproximadamente 162M |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (incluye múltiples dialectos, según la model card) |
| Licencia | No disponible |
| Formato de pesos | Paquetes de runtime: Ascend OM (tar.gz) y ONNX (tar.gz) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Zipformer-Transducer, un diseño de tipo transducer (RNN-T) con codificador Zipformer, orientado a reconocimiento de voz en streaming y offline. El modelo cuenta con aproximadamente 162M de parámetros y se distribuye en dos variantes dentro de cada paquete: una para decodificación en tiempo real (streaming) y otra para decodificación offline (no streaming).

La model card no detalla el volumen de datos de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Sí indica que el entrenamiento y las optimizaciones están orientados a voz telefónica y a múltiples dialectos del chino, aunque no se especifica la metodología concreta. Tampoco se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático de voz en chino, con soporte declarado para múltiples dialectos.
- Modo streaming (reconocimiento en tiempo real) y modo offline (reconocimiento no streaming), ambos incluidos en los paquetes de runtime.
- Optimización específica para voz telefónica.
- Inferencia sobre hardware Ascend mediante modelos OM (Linux AArch64) y sobre ONNX Runtime.
- No se documentan capacidades de traducción, diarización, puntuación, detección de idioma ni tool calling.

## Casos de uso

- **Transcripción de llamadas de atención al cliente**: el modelo está optimizado para voz telefónica y ofrece modo streaming, lo que permite transcribir conversaciones en tiempo real o procesar grabaciones por lotes en centros de contacto.
- **Subtitulado y transcripción en directo de contenido en chino**: la variante online permite alimentar un flujo de audio continuo y emitir transcripciones parciales, adecuada para subtitulado o seguimiento de reuniones.
- **Sistemas de voz para aplicaciones de borde en Ascend**: el paquete OM para Linux AArch64 permite desplegar el reconocimiento en dispositivos con acelerador Ascend sin dependencias de frameworks de aprendizaje profundo adicionales.
- **Procesamiento por lotes en servidores con ONNX Runtime**: la variante offline del paquete ONNX es adecuada para transcribir grandes volúmenes de audio archivado en pipelines de datos.
- **Dictado y entrada de voz en aplicaciones de escritorio o servidor**: el modelo puede integrarse como motor ASR mediante ONNX Runtime en servicios internos con peticiones de audio cortas.
- **Análisis de grabaciones telefónicas para control de calidad**: la combinación de optimización para telefonía y decodificación offline permite transcribir llamadas almacenadas y aplicar análisis posteriores sobre el texto generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del modelo: aproximadamente 162M de parámetros; los paquetes de runtime ocupan 1,23 GiB (Ascend OM) y 1,20 GiB (ONNX).
- Opciones de despliegue: modelos OM para aceleradores Ascend en Linux AArch64; modelos ONNX para inferencia con ONNX Runtime. Las versiones concretas de CANN, controladores y ONNX Runtime se especifican en la documentación de GitHub.
- GPU recomendadas: no disponible; el despliegue documentado se orienta a Ascend y a ONNX Runtime, sin especificar GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no disponible; no se documentan requisitos de VRAM ni compatibilidad con GPU de consumo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| XingASR | Aproximadamente 162M | No disponible | No disponible | Ascend OM, ONNX |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente en la documentación proporcionada para establecer una comparativa con modelos de la misma categoría (ASR en chino basados en transducer). No se han identificado alternativas concretas ni datos de rendimiento de las mismas en el material disponible.

## Limitaciones y advertencias

- La licencia no está indicada en la model card ni en los metadatos de Hugging Face, por lo que no puede confirmarse el uso comercial sin consultar el repositorio de GitHub.
- La model card indica explícitamente que las capacidades completas, los resultados de evaluación y la documentación de despliegue se encuentran en GitHub; este README solo describe el paquete de runtime v1.0.
- El modelo está orientado al chino y a sus dialectos; no se declara soporte para otros idiomas.
- No se proporcionan datos sobre sesgos, tasas de error, robustez frente a ruido o riesgo de alucinación en la transcripción.
- Los requisitos exactos de controladores, CANN y ONNX Runtime no se detallan en la model card, lo que puede complicar la reproducibilidad del despliegue.
- No hay información sobre cuantización ni sobre el comportamiento del modelo en hardware distinto de Ascend u ONNX Runtime.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/XingChen-AGI/XingASR
- Repositorio GitHub del proyecto: https://github.com/XingChen-AGI/XingASR
