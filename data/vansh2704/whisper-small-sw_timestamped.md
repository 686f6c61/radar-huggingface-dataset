# vansh2704/whisper-small-sw_timestamped

## Resumen
`vansh2704/whisper-small-sw_timestamped` es una exportación a ONNX del modelo `pplantinga/whisper-small-sw`, un ajuste fino de `openai/whisper-small` para reconocimiento automático del habla (ASR) en suajili, preparada específicamente para `transformers.js`. La particularidad de esta versión es que exporta las atenciones cruzadas del decodificador con el diseño `_timestamped`, lo que permite obtener marcas temporales a nivel de palabra desde el navegador o en entornos JavaScript sin depender de Python.

El modelo deriva de Whisper Small, un transformer encoder-decoder con unos 242 millones de parámetros y una ventana de audio de 30 segundos por segmento. Al estar cuantizado en 8 y 4 bits, el repositorio completo ocupa unos 0,9 GB, lo que facilita su despliegue en clientes web mediante `transformers.js` o en entornos con recursos limitados.

Su relevancia es acotada pero concreta: cubre transcripción con timestamps en suajili, un idioma con menos recursos que otros del top-100 de Whisper, y ofrece tres niveles de cuantización (fp32, 8-bit y 4-bit) en un único repositorio listo para consumir desde JavaScript.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | ~242 millones (heredados de whisper-small) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | fp32, 8-bit y 4-bit (ONNX) |
| Idiomas soportados | Suajili (sw) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`, `encoder_model_q4.onnx`, `decoder_model_merged_q4.onnx`) |

## Arquitectura y entrenamiento
La arquitectura es la de Whisper Small: un encoder y un decodificador de tipo transformer, diseñado para recibir espectrogramas de audio y generar tokens de texto. El modelo original fue entrenado por OpenAI sobre datos de audio supervisados y ajustado para suajili por `pplantinga`. Esta exportación concreta no introduce cambios arquitectónicos, salvo la preservación de las atenciones cruzadas en un layout `_timestamped` que permite calcular marcas temporales por palabra.

El repositorio incluye `generation_config.json` copiado de `openai/whisper-small` con cabezas de alineación y tokens de idioma. No se detallan en la información disponible el número de tokens de audio usados, la composición exacta del dataset de ajuste fino, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Reconocimiento automático del habla en suajili.
- Generación de marcas temporales a nivel de palabra mediante las atenciones cruzadas exportadas.
- Ejecución en entornos JavaScript y navegador con `transformers.js` sobre ONNX.
- Tres formatos de precisión: fp32, 8-bit y 4-bit, para balancear calidad y tamaño.
- Procesamiento de ventanas de audio de 30 segundos por segmento (característica de Whisper Small).
- No dispone de capacidades de tool calling, agentes, visión ni razonamiento multi-paso.

## Casos de uso
- Transcripción de audio en suajili en aplicaciones web: el modelo puede integrarse en `transformers.js` para transcribir directamente en el navegador sin enviar datos a un servidor, gracias al formato ONNX y la cuantización 8-bit.
- Subtitulado con marcas temporales: el layout `_timestamped` permite generar subtítulos SRT o VTT con tiempos por palabra, útil en plataformas de vídeo y accesibilidad.
- Aplicaciones offline de transcripción: al ocupar 0,9 GB y soportar 4-bit, el modelo puede ejecutarse en dispositivos Edge o portátiles sin GPU dedicada.
- Alineación de datos de audio en suajili: investigadores que necesiten segmentar corpus de audio en suajili pueden usar las marcas temporales para construir datasets paralelos texto-audio.
- Búsqueda por voz en suajili: transcripción rápida en clientes web para formularios, asistentes o buscadores con comandos hablados.
- Análisis de llamadas o entrevistas: transcripción con timestamps de grabaciones de campo en suajili, procesada localmente para preservar privacidad.
- Prototipado con `transformers.js`: base para desarrolladores que quieran experimentar con Whisper en JavaScript antes de pasar a una versión más grande.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; orientativamente un Whisper Small fp32 requiere alrededor de 1-2 GB de VRAM, y las versiones 8-bit y 4-bit reducen significativamente ese consumo.
- GPU recomendadas: no disponible; al ser un modelo de 242 millones de parámetros, cualquier GPU moderna con al menos 2 GB de VRAM podría ejecutarlo en fp32.
- Cabe en GPU consumer: sí, previsiblemente en GPUs integradas y dedicadas de gama baja (GTX 1650, RTX 3050, etc.), aunque no se especifica en la información proporcionada.
- Opciones de despliegue: `transformers.js` (principalmente), y ONNX Runtime; no se mencionan otras opciones como vLLM o Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vansh2704/whisper-small-sw_timestamped` | ~242 M | Ventanas de 30 s | sw | Apache-2.0 | ONNX para transformers.js |
| `pplantinga/whisper-small-sw` | ~242 M | Ventanas de 30 s | sw | Apache-2.0 | PyTorch / safetensors (no especificado) |
| `openai/whisper-small` | ~242 M | Ventanas de 30 s | Multilingüe (~99 idiomas) | Apache-2.0 | PyTorch / transformers |

La principal diferencia con `pplantinga/whisper-small-sw` es el formato (ONNX con atenciones exportadas para timestamps frente al modelo original en PyTorch) y el enfoque de despliegue en JavaScript. Frente a `openai/whisper-small`, esta versión está especializada en suajili, aunque se pierde la cobertura multilingüe.

## Limitaciones y advertencias
- Específico de un único idioma (suajili); no cubre otros idiomas.
- Puede presentar el sesgo típico de Whisper en acentos o variantes dialectales de suajili no representadas en el ajuste fino.
- Riesgo de alucinación en segmentos largos de silencio o audio de baja calidad, como ocurre habitualmente en modelos Whisper.
- La cuantización 4-bit puede degradar la precisión y la calidad de las marcas temporales respecto a fp32.
- Las marcas temporales por palabra dependen de las cabezas de alineación heredadas de `openai/whisper-small`; su precisión en suajili no se ha validado con benchmarks en la información disponible.
- No hay datos publicados de evaluación, por lo que no se puede garantizar su rendimiento en producción sin pruebas propias.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones del modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/vansh2704/whisper-small-sw_timestamped
- Modelo base: https://huggingface.co/pplantinga/whisper-small-sw
- Modelo original: https://huggingface.co/openai/whisper-small
- Repositorio de `transformers.js`: no incluido en la información proporcionada
- Paper de Whisper: no incluido en la información proporcionada
