# zain9981/cohere-transcribe-2.0-nano-onnx

## Resumen

`zain9981/cohere-transcribe-2.0-nano-onnx` es una conversión a ONNX del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano` (Apache-2.0), publicada por el usuario `zain9981`. Se trata de una variante de terceros, no oficial de Cohere, orientada a la inferencia ligera del modelo base con cuantización weight-only (encoder en 8 bits, decoder en 4 bits). El repositorio ocupa aproximadamente 0,5 GB e incluye los pesos en formato ONNX, además de archivos complementarios como el prompt en `nano_config.json` (configurado para árabe), el vocabulario y los filtros mel en texto plano.

El modelo resuelve transcripción de voz a texto, con foco en árabe (idioma declarado en la model card: `ar`) y un componente adicional para el alineamiento temporal de letras en recitación coránica (`mfa/`, basado en `Quran-Lab/mfa-quran-hafs`). Es relevante porque permite ejecutar un modelo de ASR de forma más eficiente en entornos sin soporte nativo del framework original, usando el formato ONNX y cuantización de pesos para reducir huella de memoria.

No se dispone de datos sobre tamaño de parámetros, longitud de contexto ni detalles de entrenamiento del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arquitectura del modelo base no detallada; conversión a ONNX con encoder y decoder separados con caché de clave/valor |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización weight-only: encoder 8-bit, decoder 4-bit |
| Idiomas soportados | Árabe (`ar`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es `CohereLabs/cohere-transcribe-2.0-nano`, pero no se documenta su arquitectura interna (tipo de transformer, número de capas, dimensiones, etc.). La versión publicada aquí se ha exportado a ONNX en dos componentes: un encoder y un decoder que utiliza caché de clave/valor, lo que habilita la generación autoregresiva eficiente durante la transcripción.

Los únicos cambios respecto al original son la exportación a ONNX y la cuantización weight-only (8 bits en el encoder y 4 bits en el decoder). El prompt incluido en `nano_config.json` está configurado para árabe, y el vocabulario y los filtros mel se han escrito como ficheros de texto plano para facilitar su carga fuera del framework original. No se han publicado detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineamiento (RLHF, DPO).

Se incluye además un subdirectorio `mfa/` con archivos compactos derivados de `Quran-Lab/mfa-quran-hafs` (Apache-2.0), que proporcionan el modelo acústico, diccionario y reglas convertidos para alineamiento fonético de recitación coránica. Esta conversión tampoco está respaldada oficialmente por Cohere ni por Quran-Lab.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en árabe, mediante pipeline `automatic-speech-recognition`.
- Transcripción de audio con un encoder y decoder separados, listo para inferencia con runtime ONNX.
- Soporte de caché de clave/valor en el decoder, lo que permite transcripciones secuenciales sin reprocesar el contexto completo en cada paso.
- Alineamiento temporal de letras orientado a recitación coránica mediante la carpeta `mfa/` (basada en `mfa-quran-hafs`).
- No se documenta soporte de tool calling, capacidades de agentes, visión, audio generativo ni modos de razonamiento extendido.

## Casos de uso

- Transcripción de audio en árabe en entornos sin GPU dedicada: el modelo, cuantizado a 8/4 bits y exportado a ONNX, puede ejecutarse en CPU o en GPUs modestas, lo que facilita la transcripción on-premise de grabaciones de baja latencia crítica.
- Integración en aplicaciones web o móviles mediante runtime ONNX: el formato compacto y los ficheros de vocabulario y filtros mel en texto plano permiten incluir el modelo en binarios o contenedores ligeros sin dependencias del framework de origen.
- Procesado de recitación coránica: la carpeta `mfa/` permite obtener marcas temporales a nivel de letra, útil para aplicaciones educativas de memorización y verificación de recitación.
- Transcripción por lotes de llamadas o entrevistas en árabe: el decoder con caché de clave/valor reduce el coste de generación en transcripciones largas segmentadas.
- Sistemas de subtitulado o accesibilidad en árabe: combinando el modelo de ASR con el alineamiento temporal, es posible generar subtítulos sincronizados.
- Preprocesado para pipelines de búsqueda o análisis: transcripción de archivos de audio de archivo para alimentar motores de búsqueda o sistemas de análisis de contenido.
- Prototipado en investigación de ASR en árabe: el formato ONNX simplifica el despliegue en experimentos de evaluación comparada con otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,5 GB en formato ONNX cuantizado (encoder 8 bits, decoder 4 bits), lo que sugiere una huella de memoria relativamente pequeña, aunque no se especifica el pico de VRAM en inferencia.
- GPU recomendadas: no disponibles; al ser un modelo pequeño y cuantizado, es probable que quepa en GPUs de consumo (p. ej. RTX 30/40 series), si bien no se aportan medidas concretas.
- Ejecución en CPU: viable por el formato ONNX y la cuantización, aunque no se han publicado cifras de latencia.
- Opciones de despliegue: runtime de ONNX (ONNX Runtime) y frameworks compatibles con ficheros ONNX. No se documenta integración específica con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zain9981/cohere-transcribe-2.0-nano-onnx` | no disponible | no disponible | no disponible | Apache-2.0 | ONNX cuantizado en HF |
| `CohereLabs/cohere-transcribe-2.0-nano` (base) | no disponible | no disponible | no disponible | Apache-2.0 | Pesos oficiales en HF |
| `Quran-Lab/mfa-quran-hafs` (alineamiento) | no disponible | no disponible | no disponible | Apache-2.0 | HF |
| Modelos ASR genéricos en ONNX (p. ej. Whisper ONNX) | no disponible en esta ficha | no disponible | no disponible | variable | HF |

No se dispone de datos comparativos de rendimiento ni de parámetros en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo de terceros: la conversión no está creada ni respaldada por Cohere; conviene validar su calidad frente al modelo base oficial.
- Idioma único: la model card declara únicamente árabe (`ar`); no se garantiza buen rendimiento en otros idiomas.
- Cuantización agresiva: 4 bits en el decoder pueden degradar la precisión de la transcripción respecto al modelo original; no hay benchmarks que cuantifiquen esa pérdida.
- Sin datos de benchmarks, tamaño de parámetros ni latencia medidos, por lo que las afirmaciones de eficiencia son inferidas del formato y la cuantización, no documentadas.
- El prompt en `nano_config.json` está fijado para árabe; usarlo con otro idioma requeriría ajustes no documentados.
- La carpeta `mfa/` es una conversión compacta de `mfa-quran-hafs`; tampoco está respaldada por Quran-Lab.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de los términos; conviene revisar el aviso de licencia del modelo base.
- Riesgo de alucinación y errores de transcripción propio de los sistemas ASR, especialmente con audio ruidoso o acentos no representados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zain9981/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo de alineamiento para recitación coránica: https://huggingface.co/Quran-Lab/mfa-quran-hafs
