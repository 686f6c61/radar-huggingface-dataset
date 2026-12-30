# ttsfree/silero-v5-cis-base-nostress-onnx

## Resumen

`ttsfree/silero-v5-cis-base-nostress-onnx` es una conversión a ONNX en fp16 del modelo acústico y vocoder Silero v5 CIS base (variante no-stress) desarrollado por el Silero Team. El modelo original está publicado bajo licencia MIT y forma parte de la familia de modelos de texto a voz de Silero. Esta conversión concreta ha sido realizada por el proyecto TTSFree4U para permitir que un sintetizador de voz basado en navegador descargue un fichero fijado y verificado mediante SHA-256.

El artefacto se centra en la exportación a ONNX con *opset* estándar 18, reescribiendo los operadores contrib de ONNX y convirtiendo los pesos a fp16 con `keep_io_types`. La etapa iSTFT no está incluida en el grafo: se ejecuta en JavaScript en el navegador, lo que reduce el tamaño del fichero y simplifica el despliegue web.

La relevancia de este repositorio es operativa más que investigadora: proporciona un artefacto ONNX reproducible para integrar voces Silero v5 CIS en entornos web o edge sin depender de PyTorch. El repositorio aparece vacío en el momento de la consulta (0.0 GB, 0 descargas, 0 likes), por lo que la disponibilidad práctica de los pesos debe verificarse directamente en la página de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acustico + vocoder Silero v5 CIS base (no-stress), grafo ONNX sin etapa iSTFT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | fp16 (conversion con `keep_io_types`) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos originales; codigo de exportacion de terceros bajo CC BY-NC-SA 4.0) |
| Formato de pesos | ONNX, opset 18 |

## Arquitectura y entrenamiento

Se trata de una exportación ONNX de dos componentes de la familia Silero v5 CIS base (no-stress): el modelo acústico y el vocoder. La conversión reescribe los operadores contrib personalizados de ONNX a operadores estándar del opset 18 y convierte los pesos a fp16 manteniendo los tipos de entrada y salida (`keep_io_types`). No se incluye el grafo de iSTFT, que se ejecuta íntegramente en JavaScript en el entorno del navegador.

La exportación parte del artefacto ONNX de terceros `LeCogito/tts-silero-v5-cis-base`, cuyo código de exportación está bajo CC BY-NC-SA 4.0, mientras que los pesos subyacentes conservan la licencia MIT del Silero Team. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del corpus, técnicas de ajuste (RLHF/DPO) ni innovaciones técnicas del modelo original en la información proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto de entrada.
- Variante no-stress, orientada a texto sin marcas de acento prosódico explícitas.
- Inferencia mediante ONNX Runtime (opset 18) en entornos web y edge.
- Ejecución en navegador: el vocoder y la etapa iSTFT en JavaScript permiten integrar la sintesis sin backend Python.
- Carga verificable mediante hash SHA-256 del fichero fijado.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni multilingüismo en la información disponible.

## Casos de uso

- Sintesis de voz en aplicaciones web estáticas: el fichero ONNX puede cargarse desde el navegador con ONNX Runtime Web y ejecutar el vocoder y la iSTFT en JavaScript, sin servidor de inferencia.
- Lectura de articulos y documentación: integración en lectores web o extensiones de navegador para convertir texto seleccionado en audio con un artefacto fijado y verificado por SHA-256.
- Asistentes de voz embebidos en el cliente: el modelo se descarga una vez y se cachea, lo que reduce la latencia de arranque en comparación con un servicio TTS remoto.
- Accesibilidad en entornos sin conectividad fiable: al ejecutarse localmente, la sintesis no depende de una API externa una vez descargado el fichero.
- Pruebas de integración continua de pipelines TTS: al ser un fichero ONNX determinista y versionado, sirve como referencia para validar conversiones, cuantizaciones y comportamiento de operadores en distintas versiones de ONNX Runtime.
- Prototipado de voces para investigación: permite comparar la salida fp16 frente al modelo original en PyTorch y medir el impacto de la conversión en calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el repositorio no publica el tamaño del fichero; aparece como 0.0 GB).
- GPU recomendadas: no disponible; al ser un modelo TTS en ONNX puede ejecutarse en CPU, GPU o WebGPU mediante ONNX Runtime, aunque no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: previsiblemente sí, dado que los modelos Silero v5 son ligeros y el artefacto está en fp16, pero no se dispone de cifras confirmadas.
- Opciones de despliegue: ONNX Runtime (nativo, Web o WebGPU), integración en navegador con la iSTFT en JavaScript. No se documentan exportaciones a GGUF ni compatibilidad con llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ttsfree/silero-v5-cis-base-nostress-onnx | no disponible | no disponible | no disponible | MIT (pesos) / CC BY-NC-SA 4.0 (codigo de exportacion) | Hugging Face (repositorio aparentemente vacio) |
| Silero v5 CIS base (original, PyTorch) | no disponible | no disponible | no disponible | MIT | GitHub del Silero Team |
| LeCogito/tts-silero-v5-cis-base (ONNX) | no disponible | no disponible | no disponible | Pesos MIT; exportacion CC BY-NC-SA 4.0 | Hugging Face |
| Otros modelos TTS ligeros (p. ej. Piper, VITS) | no disponible | no disponible | no disponible | variable | Hugging Face / GitHub |

No se dispone de datos comparativos de parámetros ni de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- El repositorio figura con tamaño 0.0 GB y sin descargas, por lo que los pesos pueden no estar disponibles o no haberse publicado correctamente.
- La licencia de los pesos es MIT, pero el código de exportación de `LeCogito/tts-silero-v5-cis-base` está bajo CC BY-NC-SA 4.0: conviene revisar la implicación de la cláusula no comercial antes de un uso comercial en producción.
- La variante no-stress no maneja marcas de acento prosódico; la prosodia puede ser menos expresiva que en variantes con estrés explícito.
- El grafo ONNX no incluye la etapa iSTFT: cualquier integración debe aportar esa etapa (en JavaScript o fuera del grafo), o el modelo no produce audio utilizable.
- Al ser un artefacto de terceros, no hay garantía de validación del Silero Team; es recomendable contrastar la calidad frente a la exportación original en PyTorch.
- No se documentan límites de longitud de texto, idiomas soportados ni sesgos concretos en la información disponible.
- Riesgo de alucinación: no aplica directamente a un modelo TTS, pero sí existe el riesgo de errores de pronunciación en texto fuera de la distribución de entrenamiento (no verificable con los datos disponibles).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ttsfree/silero-v5-cis-base-nostress-onnx
- Silero Models (GitHub): https://github.com/snakers4/silero-models
- Exportación ONNX base: https://huggingface.co/LeCogito/tts-silero-v5-cis-base
- Proyecto TTSFree4U: https://ttsfree4u.vercel.app
- TTSFree: https://ttsfree.com/
