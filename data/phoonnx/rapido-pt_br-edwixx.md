# Phoonnx/rapido-pt_br-edwixx

## Resumen

rapido-pt_br-edwixx es un modelo de síntesis de voz (text-to-speech) en formato ONNX, empaquetado por Phoonnx a partir del modelo upstream edwixx/rapido-tts del autor edwixx. Está diseñado específicamente para portugués de Brasil (pt-BR) y se distribuye bajo licencia Apache 2.0. El modelo emplea la arquitectura Rapido, un esquema de TTS orientado a inferencia ligera mediante ONNX Runtime, lo que facilita su despliegue en entornos Python y en el ecosistema de asistentes de voz OVOS.

El paquete está pensado para su uso con la librería phoonnx, que actúa como motor de ejecución tanto en Python como en OVOS. El repositorio ocupa 0,3 GB y contiene pesos en fp32 según la información de licencia del modelo upstream. No se trata de un modelo de lenguaje generativo, sino de un sintetizador acústico que convierte texto en audio, por lo que sus capacidades se limitan a la generación de voz a partir de texto normalizado.

La relevancia de este modelo radica en su integración dentro de una colección más amplia de voces Rapido empaquetadas para phoonnx, lo que permite a desarrolladores de asistentes de voz incorporar una voz en portugués brasileño con licencia permisiva y formato ONNX listo para producción. No se dispone de información sobre el tamaño de parámetros, la longitud de contexto ni los datos de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rapido (TTS, ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (según información de licencia del upstream) |
| Idiomas soportados | pt-BR (portugués de Brasil) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura es Rapido, un esquema de síntesis de voz empaquetado para su ejecución mediante ONNX Runtime a través de la librería phoonnx. El modelo upstream es edwixx/rapido-tts, del que este paquete es una conversión y distribución. La model card indica que el modelo trabaja a nivel de grafemas (graphemes) para pt-BR, con 42 unidades y precisión fp32, según la nota de licencia incluida.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino supervisado. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal, dado que se trata de un modelo acústico de TTS y no de un transformer generativo de texto.

## Capacidades

- Síntesis de voz a partir de texto en portugués de Brasil (pt-BR).
- Conversión de grafemas a audio mediante la arquitectura Rapido.
- Ejecución en formato ONNX, compatible con ONNX Runtime.
- Integración con la librería phoonnx en Python y en el ecosistema OVOS.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni agentes.
- No dispone de capacidades de visión ni audio de entrada.
- Capacidad multilingüe limitada exclusivamente al portugués de Brasil.

## Casos de uso

- Asistentes de voz en portugués brasileño: el modelo puede integrarse en OVOS o en aplicaciones Python mediante phoonnx para generar respuestas habladas en pt-BR, aprovechando su formato ONNX para inferencia ligera.
- Lectura de notificaciones y alertas: en aplicaciones de domótica o sistemas de monitorización, el modelo puede convertir mensajes de texto en audio para notificaciones por voz en portugués de Brasil.
- Audiolibros y lectura de contenido: dado su carácter de TTS, puede emplearse para narrar texto previamente normalizado con scriptconv, aunque sin control documentado sobre prosodia o emoción.
- Accesibilidad: conversión de texto a voz para personas con discapacidad visual en entornos de habla portuguesa brasileña, con despliegue local gracias al formato ONNX.
- Sistemas de atención telefónica automatizada: generación de respuestas de voz pregrabadas dinámicamente en portugués de Brasil, con la ventaja de una licencia Apache 2.0 que permite uso comercial.
- Integración en pipelines de CI/CD para pruebas de voz: al ser un modelo ONNX ligero (0,3 GB), puede ejecutarse en entornos de integración continua para validar la síntesis de voz en aplicaciones de asistente.
- Prototipado rápido de interfaces de voz: desarrolladores que necesiten una voz en pt-BR pueden usar el paquete directamente con phoonnx sin necesidad de entrenar un modelo propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,3 GB en fp32, por lo que la huella de memoria es reducida y probablemente inferior a 1 GB en la mayoría de configuraciones.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de 0,3 GB, es probable que funcione en GPU consumer como RTX 3060, RTX 4060 o superiores, así como en CPU.
- Cabe en GPU consumer: sí, por el tamaño reducido del repositorio (0,3 GB).
- Opciones de despliegue: ONNX Runtime a través de phoonnx (Python y OVOS). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos sobre otros modelos TTS comparables en la información suministrada.

## Limitaciones y advertencias

- El modelo solo soporta portugués de Brasil (pt-BR); no es multilingüe.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- La model card indica que el índice de voces de phoonnx no lista una voz para este modelo, lo que puede afectar a su integración automática en OVOS.
- No se dispone de información sobre sesgos, riesgo de alucinación acústica o calidad de la prosodia.
- La licencia es Apache 2.0, lo que permite uso comercial, pero se recomienda verificar la licencia del modelo upstream edwixx/rapido-tts.
- El modelo está empaquetado en fp32; no se documentan otras cuantizaciones, lo que puede limitar optimizaciones de latencia.
- No se documentan limitaciones de contexto ni de idioma más allá del pt-BR.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/rapido-pt_br-edwixx
- Modelo upstream: https://huggingface.co/edwixx/rapido-tts
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
- Colección Rapido: https://huggingface.co/collections/Phoonnx/rapido-6af8ecbfc1860f5bc2c6c670
