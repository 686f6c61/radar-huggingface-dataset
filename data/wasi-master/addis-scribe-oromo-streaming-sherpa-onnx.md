# wasi-master/addis-scribe-oromo-streaming-sherpa-onnx

## Resumen

`addis-scribe-oromo-streaming-sherpa-onnx` es una exportación a ONNX del modelo de reconocimiento automático del habla (ASR) `addisai/addis-scribe-oromo-streaming`, orientado al idioma oromo (Oromiffa). El modelo original ha sido desarrollado por Addis AI y esta versión ha sido convertida por el usuario `wasi-master` mediante el exportador Nemotron 3.5 de sherpa-onnx, con cuantización int8 y un tamaño de fragmento (chunk) de 320 ms.

La exportación está pensada para su uso en WM Keyboard con la variante Offline Sherpa, es decir, para reconocimiento de voz en streaming sin conexión a red. El prompt propio del modelo (índice 59) actúa como `auto_prompt_id` del encoder, de modo que no es necesario configurar el idioma en el flujo de audio.

Su relevancia radica en que cubre un idioma de bajos recursos (oromo) con un formato ONNX ligero (0,7 GB de repositorio) y cuantización int8, lo que facilita el despliegue en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR de streaming exportado con el exportador Nemotron 3.5 de sherpa-onnx) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (ventana de audio en streaming con fragmentos de 320 ms) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | Oromo (Oromiffa) |
| Licencia | openmdw-1.1 (etiquetada como `other` en el repo) |
| Formato de pesos | ONNX (librería sherpa-onnx) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base `addisai/addis-scribe-oromo-streaming`. La model card indica únicamente que se ha exportado con el exportador Nemotron 3.5 de sherpa-onnx, lo que sugiere una arquitectura de encoder-decoder o similar compatible con dicho exportador, pero no se especifica el tipo exacto (transformer, conformer, etc.).

El entrenamiento original fue realizado íntegramente por Addis AI. No se proporcionan datos sobre el número de tokens de audio, la composición del dataset, técnicas de aumento de datos ni si se aplicó algún tipo de ajuste posterior. La exportación se realizó en el commit `75d604dfd2cd4e9b03665e017a9126112881cd4d` del modelo base, con cuantización int8 y fragmentos de 320 ms, y con el prompt del modelo (índice 59) configurado como `auto_prompt_id` del encoder.

## Capacidades

- Reconocimiento automático del habla (ASR) en streaming para el idioma oromo.
- Procesamiento de audio por fragmentos de 320 ms, adecuado para transcripción en tiempo real.
- Funcionamiento offline (sin conexión a red), según la integración con WM Keyboard Offline Sherpa.
- Selección automática de idioma mediante el prompt interno del encoder (`auto_prompt_id` en el índice 59), sin necesidad de configurar el idioma en el flujo.
- No se documentan capacidades de traducción, diarización, puntuación, marcas de tiempo ni tool calling.

## Casos de uso

- Dictado por voz en teclados móviles: el modelo está específicamente exportado para WM Keyboard con Offline Sherpa, de modo que se puede integrar en un teclado para transcribir dictado en oromo sin conexión.
- Transcripción offline en dispositivos sin conectividad: al ser un modelo ONNX cuantizado a int8 y de tamaño reducido (0,7 GB de repositorio), es adecuado para aplicaciones de campo o zonas con cobertura limitada.
- Subtitulado o transcripción de audio en tiempo real: los fragmentos de 320 ms permiten emitir texto parcial conforme llega el audio.
- Aplicaciones de accesibilidad: transcripción de voz a texto para usuarios con dificultades de escritura en oromo.
- Procesamiento de audio en el borde (edge computing): el formato ONNX permite ejecutar el modelo en dispositivos con CPU sin GPU dedicada.
- Investigación lingüística en idiomas de bajos recursos: sirve como punto de partida para experimentos de ASR en oromo y para comparar con otros modelos del mismo idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,7 GB y los pesos están cuantizados a int8, por lo que el consumo de memoria debería ser inferior a 1 GB.
- GPU recomendadas: no disponible; el modelo está orientado a ejecución en CPU mediante sherpa-onnx.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido y la cuantización int8, aunque no se especifican modelos concretos.
- Opciones de despliegue: sherpa-onnx (librería principal), con integración en WM Keyboard Offline Sherpa; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| addis-scribe-oromo-streaming-sherpa-onnx | No disponible | No disponible | Oromo | openmdw-1.1 | Hugging Face (ONNX) |
| addisai/addis-scribe-oromo-streaming | No disponible | No disponible | Oromo | No disponible | Hugging Face (modelo base) |
| Otros modelos ASR para oromo | No disponible | No disponible | Oromo | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (ASR en streaming para oromo) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un modelo para un idioma de bajos recursos, es probable que el rendimiento varíe según el dialecto y la calidad del audio, pero no se documenta.
- Riesgo de alucinación: no se documenta; en ASR, los errores de transcripción pueden producir texto incorrecto, especialmente con ruido o acentos no representados en el entrenamiento.
- Limitaciones de contexto o idioma: el modelo está orientado exclusivamente al oromo; no se indica soporte multilingüe.
- Restricciones de licencia: la licencia es openmdw-1.1 (etiquetada como `other`); es necesario revisar el archivo LICENSE del repositorio para conocer las condiciones exactas de uso comercial.
- Caveats para producción: el modelo está exportado específicamente para sherpa-onnx y WM Keyboard Offline Sherpa; su uso fuera de ese ecosistema puede requerir conversiones adicionales. No se han publicado métricas de precisión (WER) ni benchmarks.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wasi-master/addis-scribe-oromo-streaming-sherpa-onnx
- Modelo base: https://huggingface.co/addisai/addis-scribe-oromo-streaming
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/wasi-master/addis-scribe-oromo-streaming-sherpa-onnx/blob/main/LICENSE
