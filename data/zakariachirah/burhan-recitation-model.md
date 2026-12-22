# zakariachirah/burhan-recitation-model

## Resumen

`zakariachirah/burhan-recitation-model` es un paquete de inferencia para reconocimiento automático de voz (ASR) especializado en recitación del Corán en árabe. No es un modelo original: se trata de una copia byte a byte de los ficheros `model.int8.onnx` y `tokens.txt` del modelo `Abdou/quran-asr-tiny` (commit `a291b33fd5a31cc4f212363ee1ba2d56d9710b49`), redistribuida bajo licencia MIT para que la aplicación BURHAN no dependa de un repositorio de terceros.

El artefacto se distribuye en formato ONNX cuantizado a int8 y está pensado para ejecutarse con la librería `sherpa-onnx`, lo que permite desplegarlo en dispositivos con recursos limitados (móviles, Raspberry Pi, navegador vía WASM) sin necesidad de GPU. Su tamaño es muy reducido: el fichero de pesos ocupa 18 850 806 bytes (aproximadamente 18,8 MB) y el vocabulario `tokens.txt` apenas 180 bytes.

Su relevancia es acotada pero clara: cubre un nicho concreto (transcripción de recitación coránica en árabe) con un modelo ligero, verificable por hash SHA-256 y con licencia permisiva. El repositorio no incluye información sobre arquitectura interna, datos de entrenamiento ni métricas de evaluación, por lo que esta ficha se limita a documentar lo que el autor publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR en formato ONNX; la model card no detalla la topología) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (fichero `model.int8.onnx`) |
| Idiomas soportados | árabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8.onnx`) + `tokens.txt` |
| Libreria de inferencia | sherpa-onnx |
| Tamano del fichero de pesos | 18 850 806 bytes (~18,8 MB) |
| Tamano de `tokens.txt` | 180 bytes |
| SHA-256 de `model.int8.onnx` | `58de6db034bb4f6516b3bc1c68e7a0ac4e77abffe603a550ee87b39dcd0c7ac6` |
| SHA-256 de `tokens.txt` | `75b53814499cee84a07c7b7a318524d30bcaf84273c0f8b28a04176023e8c74f` |
| Tamano del repo | 0.0 GB (según la ficha de Hugging Face) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo. Se sabe únicamente que es un sistema de reconocimiento de voz en árabe orientado a recitación coránica, exportado a ONNX y cuantizado a int8, y que se ejecuta mediante `sherpa-onnx`. El nombre del modelo original (`quran-asr-tiny`) sugiere una variante compacta, pero no se publican detalles sobre número de capas, tipo de encoder/decoder, mecanismo de atención ni tamaño de vocabulario.

Tampoco se documentan los datos de entrenamiento: no hay información sobre número de horas de audio, composición del corpus, hablantes, técnicas de aumento de datos ni si se aplicó algún tipo de ajuste fino o destilación. El autor de esta copia indica explícitamente que no ha modificado los ficheros y que todo el mérito corresponde a Abdou, autor original del modelo.

## Capacidades

- Reconocimiento automático de voz (ASR) en árabe, orientado específicamente a recitación del Corán.
- Transcripción de audio a texto en árabe mediante `sherpa-onnx`.
- Ejecución en CPU y en dispositivos de recursos limitados gracias a la cuantización int8 y al formato ONNX.
- Verificación de integridad mediante SHA-256 de los ficheros distribuidos.
- No se documentan capacidades de traducción, diarización, puntuación, tool calling, agentes, visión ni audio más allá del ASR.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Aplicaciones móviles de recitación coránica: integrar el modelo con `sherpa-onnx` para transcribir la recitación del usuario en tiempo real y compararla con el texto esperado, aprovechando que los pesos ocupan menos de 19 MB y caben en cualquier dispositivo.
- Corrección de recitación (tajwid): usar la transcripción obtenida para señalar discrepancias entre lo recitado y el versículo de referencia, en una app educativa tipo BURHAN.
- Búsqueda por voz dentro de un corpus coránico: permitir al usuario pronunciar un fragmento y localizar el versículo correspondiente en una base de datos indexada.
- Transcripción offline en dispositivos sin conexión: al no requerir GPU ni servicios en la nube, el modelo puede ejecutarse en Raspberry Pi o en el navegador vía ONNX Runtime Web para escuelas y mezquitas con conectividad limitada.
- Accesibilidad para personas con discapacidad visual: dictado de versículos o navegación por voz en aplicaciones de lectura del Corán.
- Automatización de la generación de subtítulos en vídeos de recitación: procesar grabaciones y producir transcripciones en árabe para archivos y plataformas de vídeo.
- Verificación de integridad en pipelines de distribución: el hash SHA-256 publicado permite a la aplicación BURHAN comprobar que los ficheros descargados no han sido alterados antes de cargarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en sentido estricto; el modelo está cuantizado a int8 y pesa ~18,8 MB, por lo que puede ejecutarse en CPU con menos de 100 MB de RAM en tiempo de ejecución (estimación basada en el tamaño de los pesos, no en datos publicados).
- GPU recomendadas: no se requieren; el formato ONNX y la librería `sherpa-onnx` están orientados a inferencia en CPU.
- Compatibilidad con GPU de consumo: irrelevante, el modelo cabe en cualquier dispositivo; no se publican requisitos de GPU.
- Opciones de despliegue: `sherpa-onnx` (librería indicada en la model card), ONNX Runtime en general, y potencialmente ONNX Runtime Web para navegador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `zakariachirah/burhan-recitation-model` | no disponible (~18,8 MB int8) | no disponible | árabe | MIT | ONNX + tokens.txt | Copia de `Abdou/quran-asr-tiny` para la app BURHAN |
| `Abdou/quran-asr-tiny` | no disponible | no disponible | árabe | MIT | ONNX | Modelo original del que procede esta copia |
| Whisper (variantes tiny/base) | 39 M / 74 M | 30 s de audio | multilingüe (incluye árabe) | MIT | safetensors, GGUF, ONNX | Modelo generalista; no especializado en recitación coránica |
| Otros ASR árabes en sherpa-onnx | no disponible | no disponible | árabe | variable | ONNX | No se dispone de datos concretos en la información proporcionada |

La comparativa se limita a lo anterior porque no se han proporcionado métricas ni fichas de modelos alternativos especializados en recitación coránica.

## Limitaciones y advertencias

- El repositorio no incluye información sobre arquitectura, datos de entrenamiento ni evaluación; cualquier decisión de producción basada en este modelo debe apoyarse en pruebas propias.
- Es una copia sin modificación de `Abdou/quran-asr-tiny`; los posibles sesgos, errores o limitaciones del modelo original se heredan íntegramente.
- El modelo está especializado en recitación coránica en árabe; su rendimiento fuera de ese dominio (árabe coloquial, otros dialectos, otras lenguas) no está documentado y previsiblemente será inferior.
- No se publican métricas de tasa de error (WER/CER) ni de latencia, por lo que no es posible estimar su calidad frente a alternativas.
- La licencia MIT permite uso comercial, pero conviene conservar el aviso de copyright original del autor (Abdou) incluido en `LICENSE`.
- El repositorio figura con 0 descargas y 0 likes y un tamaño declarado de 0.0 GB, lo que sugiere que la ficha de Hugging Face puede no reflejar correctamente el contenido; conviene verificar los ficheros y sus hashes antes de usarlo.
- No se documenta el vocabulario ni el formato exacto de `tokens.txt` (180 bytes es un tamaño muy reducido), lo que puede limitar la cobertura de caracteres o diacríticos árabes; debe validarse con el modelo original.
- Riesgo de alucinación en ASR: como en cualquier sistema de reconocimiento de voz, puede producir transcripciones plausibles pero incorrectas, especialmente con audio ruidoso o recitación rápida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zakariachirah/burhan-recitation-model
- Modelo original: https://huggingface.co/Abdou/quran-asr-tiny
- Librería sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- ONNX Runtime: https://onnxruntime.ai/
