# Tryll/tinyasr-pl-cs-sk-sherpa-onnx-int8

## Resumen

TinyASR pl-cs-sk para sherpa-onnx (int8) es una conversión a ONNX con cuantización dinámica int8 del checkpoint multilingüe checo-polaco-eslovaco de TinyASR, un modelo de reconocimiento automático del habla (ASR) publicado por Telegram Messenger. La conversión la ha realizado el usuario Tryll y no se trata de una versión oficial del proyecto TinyASR.

El modelo resuelve la necesidad de ejecutar ASR offline en tres idiomas eslavos occidentales (cs, pl, sk) con un grafo ONNX pequeño y pesos cuantizados a int8, pensado para integrarse en el runtime sherpa-onnx. Su relevancia radica en que permite desplegar transcripción de voz en local, sin GPU obligatoria, con un tamaño de repositorio de aproximadamente 0,1 GB.

El artefacto se distribuye como pesos ONNX externos (`*.weights`) compartidos por un grafo pequeño por idioma (encoder, decoder y joiner para cs, pl y sk). No se dispone de información pública sobre arquitectura interna, número de parámetros ni longitud de contexto en la model card, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de TinyASR; formato citado como TZF4 y TZF7 en el script de exportación) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica (ONNX Runtime dynamic int8); el decoder recurrente permanece en float32 |
| Idiomas soportados | checo (cs), polaco (pl), eslovaco (sk) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con datos externos (`.weights`), un grafo por idioma (`encoder`, `decoder`, `joiner`) y `tokens.txt` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del checkpoint original ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO). Sí se indica que la exportación se realizó con `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, modificado para leer el número de salidas de duración desde los pesos y aceptar los formatos TZF4 y Zipformer TZF7. La cuantización se aplicó con cuantización dinámica int8 de ONNX Runtime, manteniendo el decoder recurrente en float32.

El checkpoint de origen es la revisión `044d057f3a5b9145c0ffd9a4db7f9353ddf376b7` de TinyASR, con SHA-256 `99b744b4505b02047c22ee38949e4bf1ca22593c711cca316b54e425dd9ae358`. Los pesos se almacenan una sola vez en archivos `*.weights` compartidos entre los grafos por idioma, lo que reduce el tamaño total del repositorio.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en checo, polaco y eslovaco.
- Decodificación mediante `greedy_search` en el runtime sherpa-onnx.
- Ejecución offline con modelos ONNX locales, sin dependencia de servicios en la nube.
- Selección de idioma por carga de los ficheros correspondientes (`encoder.cs.onnx`, `decoder.cs.onnx`, `joiner.cs.onnx`, etc.).
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Transcripción offline en aplicaciones de escritorio: integración mediante el binario `sherpa-onnx-offline` con los ficheros de un idioma permite transcribir grabaciones WAV locales sin conexión a internet.
- Subtitulado de contenidos en checo, polaco o eslovaco: el tamaño reducido del modelo (repositorio de unos 0,1 GB) facilita procesar lotes de audio en máquinas sin GPU.
- Dictado por voz en herramientas internas: el modelo int8 puede incrustarse en aplicaciones de productividad que requieran privacidad de datos, al no enviar audio a servidores externos.
- Procesamiento de llamadas o reuniones en entornos empresariales de Europa central: la cobertura simultánea de cs, pl y sk permite transcribir materiales multilingües cargando el grafo del idioma correspondiente.
- Investigación en ASR de bajo consumo: sirve como referencia cuantizada para comparar calidad int8 frente a float32 en los mismos idiomas.
- Pipelines de análisis de audio en servidores modestos: al no requerir GPU y mantener el decoder en float32 solo para la parte recurrente, es viable en CPUs con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo ONNX int8 de aproximadamente 0,1 GB de repositorio, se espera ejecución en CPU sin GPU.
- GPU recomendadas: no disponible; el uso documentado es mediante `sherpa-onnx-offline`, que no exige GPU.
- Cabe en GPU de consumo: previsiblemente sí, por el tamaño reducido, aunque no hay datos oficiales de consumo de memoria.
- Opciones de despliegue: sherpa-onnx (build posterior a 2.0.4 con soporte TinyASR) y decodificación `greedy_search`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| TinyASR pl-cs-sk sherpa-onnx int8 (este) | no disponible | no disponible | cs, pl, sk | Apache-2.0 | ONNX int8 |
| TelegramMessenger/TinyASR (checkpoint original) | no disponible | no disponible | multilingüe (incluye cs, pl, sk) | Apache-2.0 | safetensors |
| Otras alternativas ASR de sherpa-onnx | no disponible | no disponible | no disponible | no disponible | ONNX |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es una release oficial de TinyASR: la conversión la ha realizado Tryll y puede divergir del comportamiento del checkpoint original.
- Requiere una build de sherpa-onnx posterior a la 2.0.4 con soporte TinyASR; versiones anteriores no cargarán los grafos.
- Todos los ficheros (`*.onnx`, `*.weights`, `tokens.txt`) deben mantenerse en la misma carpeta, ya que los pesos se comparten mediante datos externos.
- La cuantización int8 puede degradar la precisión de transcripción respecto al checkpoint float32; no se publican métricas que lo cuantifiquen.
- Solo cubre checo, polaco y eslovaco; no hay soporte documentado para otros idiomas.
- No se documentan sesgos, tasas de alucinación ni limitaciones de duración de audio.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar el aviso de licencia y el archivo `LICENSE` incluido.

## Enlaces

- Hugging Face: https://huggingface.co/Tryll/tinyasr-pl-cs-sk-sherpa-onnx-int8
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint de origen (pl-cs-sk, float32): https://huggingface.co/TelegramMessenger/TinyASR/blob/044d057f3a5b9145c0ffd9a4db7f9353ddf376b7/checkpoints/float32/pl-cs-sk/model.safetensors
- Script de exportación citado: `scripts/tiny_asr/export_onnx.py` del repositorio sherpa-onnx (no se proporciona URL en la información disponible)
