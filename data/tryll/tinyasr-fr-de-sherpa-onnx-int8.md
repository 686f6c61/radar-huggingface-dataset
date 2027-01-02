# Tryll/tinyasr-fr-de-sherpa-onnx-int8

## Resumen

TinyASR fr-de para sherpa-onnx (int8) es una conversión a ONNX con cuantización dinámica int8 del checkpoint fr-de de TinyASR, un modelo de reconocimiento automático del habla (ASR) desarrollado por TelegramMessenger. La conversión la publica el usuario Tryll y no constituye una release oficial del proyecto TinyASR.

El modelo resuelve la transcripción de voz a texto en alemán y francés con un enfoque orientado a eficiencia: un tamaño de repositorio de 0,1 GB y un único conjunto de pesos compartido entre grafos pequeños por idioma. Está pensado para integrarse en sherpa-onnx, un runtime de inferencia offline que permite ejecutar ASR en local sin dependencias de servicios en la nube.

Es relevante para desarrolladores que necesitan transcripción multilingüe (de/fr) en dispositivos con recursos limitados, ya que la cuantización int8 reduce la huella de memoria y el formato ONNX facilita el despliegue en C++, Python o aplicaciones embebidas a través de sherpa-onnx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyASR (encoder-decoder tipo Zipformer/TZF, exportado a ONNX; formatos TZF4 y Zipformer TZF7) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamico (ONNX Runtime dynamic int8); decoder recurrente en float32 |
| Idiomas soportados | aleman (de), frances (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (datos externos en `*.weights`), tokens en `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint fr-de de TinyASR (revisión `044d057f3a5b9145c0ffd9a4db7f9353ddf376b7`, SHA-256 `19893e6e4377780f2636779680c6eedee512498f2fb7038c7a78d9e093e5c70b`), exportado mediante el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, modificado para leer el número de salidas de duración desde los pesos y aceptar los formatos TZF4 y Zipformer TZF7. La arquitectura subyacente es de tipo encoder-decoder con bloques Zipformer/TZF, habitual en modelos ASR eficientes.

La cuantización se realizó con cuantización dinámica int8 de ONNX Runtime, dejando el decoder recurrente en float32 para preservar estabilidad numérica. Los pesos se almacenan una sola vez en archivos `*.weights` (datos externos de ONNX) y se comparten entre un grafo pequeño por idioma. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) offline en alemán y francés.
- Decodificación mediante `greedy_search` en sherpa-onnx.
- Ejecución local sin servicios en la nube gracias al runtime sherpa-onnx.
- Compartición de pesos entre idiomas para reducir el espacio en disco.
- Selección de idioma por archivos de grafo (`encoder.de.onnx`, `decoder.de.onnx`, `joiner.de.onnx` o los equivalentes `fr`).
- No se documentan capacidades de tool calling, agentes, visión, audio generation ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas en alemán o francés: el modelo convierte audio a texto en local con sherpa-onnx, evitando enviar datos sensibles a servicios externos y funcionando en entornos sin conectividad.
- Subtitulado y transcripción de vídeo en producción: integrable en pipelines de procesamiento de audio mediante la CLI `sherpa-onnx-offline` o la API de sherpa-onnx, con un huella de 0,1 GB adecuada para servidores modestos.
- Asistentes de voz embebidos en dispositivos: al ser ONNX int8 y compartir pesos entre idiomas, cabe en dispositivos con poca memoria y permite alternar entre alemán y francés seleccionando los grafos correspondientes.
- Dictado por voz en aplicaciones de escritorio: el formato ONNX y el runtime sherpa-onnx permiten empaquetar el modelo en aplicaciones nativas sin GPU.
- Sistemas de atención al cliente con grabaciones: transcripción por lotes de llamadas en alemán o francés para análisis de calidad y búsqueda de texto.
- Investigación en ASR multilingüe: punto de partida ligero para evaluar el rendimiento de TinyASR en de/fr con cuantización int8 y comparar frente a versiones float32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,1 GB, por lo que la inferencia puede ejecutarse en CPU con memoria modesta; no se especifica el consumo exacto.
- GPU recomendadas: no disponible. Al ser un modelo ONNX int8 con decoder en float32, es viable en CPU; no se documentan requisitos de GPU.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU consumer con unos pocos GB de VRAM, aunque no hay cifras oficiales.
- Opciones de despliegue: sherpa-onnx (build posterior a 2.0.4 con soporte TinyASR) mediante `sherpa-onnx-offline`; al ser ONNX, también puede cargarse con ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| TinyASR fr-de sherpa-onnx int8 (este) | no disponible | no disponible | de, fr | Apache-2.0 | ONNX int8 |
| TinyASR fr-de float32 (TelegramMessenger) | no disponible | no disponible | de, fr | Apache-2.0 | safetensors |
| Otras alternativas ASR offline | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar con alternativas concretas.

## Limitaciones y advertencias

- Es una conversión no oficial de Tryll; no es una release de TinyASR y puede no estar mantenida.
- Requiere una build de sherpa-onnx posterior a 2.0.4 con soporte TinyASR y decodificación `greedy_search`.
- Los archivos `*.weights` son datos externos compartidos por los grafos de cada idioma; deben mantenerse todos en la misma carpeta o la carga fallará.
- Solo soporta alemán y francés; no hay cobertura de otros idiomas.
- La cuantización int8 puede degradar la precisión respecto al checkpoint float32; no se publican métricas de dicha degradación.
- Riesgo de alucinación y errores en audio ruidoso o con acentos no representados: no hay información sobre sesgos del modelo base.
- Licencia Apache-2.0 heredada de TinyASR; se permite uso comercial, pero conviene revisar el archivo `LICENSE` incluido.
- No se documentan límites de duración de audio ni de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/Tryll/tinyasr-fr-de-sherpa-onnx-int8
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint fr-de float32: https://huggingface.co/TelegramMessenger/TinyASR/blob/044d057f3a5b9145c0ffd9a4db7f9353ddf376b7/checkpoints/float32/fr-de/model.dequantized.safetensors
- sherpa-onnx (script de exportación `scripts/tiny_asr/export_onnx.py`): no disponible en la información proporcionada.
