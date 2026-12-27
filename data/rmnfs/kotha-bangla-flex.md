# rmnfs/kotha-bangla-flex

## Resumen

Kotha Bangla Flex (GGUF) es una conversión no oficial a formato GGUF del modelo de reconocimiento automático del habla bodhan-ai/indic-transcribe-flex, desarrollado por Bodhan AI / AI4Bharat. La ha preparado el usuario rmnfs para la aplicación de dictado Kotha y está orientada a la transcripción de voz en bengalí (bangla) en modo offline.

Su rasgo distintivo es que un mismo fichero de pesos genera dos salidas alternativas: texto en escritura bengalí o en letras latinas (romanizado, también llamado banglish), conmutables mediante un ajuste del motor. Con 1.229.877.232 parámetros y dos cuantizaciones publicadas (Q4_K_M y Q8_0), el objetivo es ejecutar transcripción en local con un consumo de memoria de entre 1,1 y 1,7 GB, sin depender de servicios en la nube.

Es relevante por tres motivos: cubre un idioma con poca oferta de ASR offline de calidad, expone un modo romanizado pensado para teclados y flujos de trabajo en latín, y proporciona artefactos ligeros listos para un motor C++ (transcribe.cpp). Se publicó el 24 de diciembre de 2026 y acumula 581 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base de reconocimiento automatico del habla; se ejecuta con transcribe.cpp) |
| Parametros totales | 1.229.877.232 (metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no aplica de forma directa; audio de entrada a 16 kHz mono) |
| Tipos de cuantizacion | Q4_K_M (891 MB) y Q8_0 (1,41 GB); formato GGUF |
| Idiomas soportados | Bengalí (bn); modo romanizado banglish mediante el token `<|romanized|>` |
| Licencia | Indic Open Model License v1.0 (permite uso comercial con condiciones, incluida la linea de credito) |
| Formato de pesos | GGUF (libreria transcribe.cpp, probado con 0.1.3) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura en la información proporcionada: la model card de esta conversión remite al modelo original bodhan-ai/indic-transcribe-flex para el entrenamiento, la precisión y los usos previstos. Lo que sí consta es que se trata de una cuantización del modelo base y que los pesos no se han reentrenado.

Las modificaciones respecto al original son tres: conversión a GGUF con cuantizaciones Q4_K_M (generada desde los pesos oficiales) y Q8_0 (con todos los pesos verificados frente a los oficiales); redirección del ajuste `stt.canary.special.nopnc_id` al token `<|romanized|>` del modelo; y la convención de que desactivar la puntuación (`--no-pnc`) equivale a escribir en letras latinas. Esta última es una decisión del conversor para que un motor sin modificar pueda usar el modo romanizado. La configuración GGUF y el vocabulario siguen la conversión de TheAnimatrix.

## Capacidades

- Reconocimiento automático del habla en bengalí, con salida en escritura bengalí.
- Salida en letras latinas (romanizado / banglish) activable con `--no-pnc`.
- Ejecución totalmente offline con transcribe.cpp.
- Entrada de audio a 16 kHz mono; control de marcas de tiempo mediante `--timestamps none`.
- Selección de idioma mediante `-l bn`.
- No añade puntuación: la puntuación no está soportada en estos artefactos.
- Soporte de tool calling, agentes, visión, audio bidireccional o modo de razonamiento: no disponible.

## Casos de uso

- Dictado de notas en bengalí en escritorio: el usuario habla y obtiene texto en escritura bengalí con un consumo de memoria de unos 1,1 GB (Q4_K_M), sin enviar audio a servidores externos, algo útil para datos personales o entornos sin conectividad.
- Entrada de texto para usuarios que escriben en banglish: con `--no-pnc` el modelo transcribe directamente a letras latinas, lo que evita transliterar manualmente y encaja con teclados en latín y con sistemas que no manejan la escritura bengalí.
- Subtitulado o actas de reuniones en bengalí: procesado por lotes de ficheros WAV de 16 kHz mono con transcribe-cli, integrable en un pipeline de scripts; la salida sin marcas de tiempo reduce el ruido cuando solo se necesita texto.
- Transcripción de entrevistas o trabajo de campo con conectividad limitada: el modelo cabe en 1,7 GB de memoria en su versión Q8_0, de modo que puede ejecutarse en portátiles modestos o equipos sin GPU.
- Normalización de audio para conjuntos de datos: generar transcripciones de referencia en bengalí para corpus de voz antes de etiquetado humano, dado que el modelo funciona sin red y a coste marginal nulo.
- Integración en aplicaciones de accesibilidad: entrada por voz para usuarios con dificultades motrices que necesiten dictar en bengalí o banglish, empaquetando los pesos GGUF junto a la aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria para Q4_K_M: aproximadamente 1,1 GB (fichero de 891 MB).
- Memoria para Q8_0: aproximadamente 1,7 GB (fichero de 1,41 GB).
- GPU recomendadas: no disponible; la model card no especifica GPU ni backend acelerado.
- Cabida en GPU de consumo: no hay datos. Por tamaño, ambos ficheros caben holgadamente en cualquier GPU con 4 GB de VRAM o más, pero no se documenta soporte de aceleración por GPU en esta conversión.
- Despliegue: transcribe.cpp (probado con la versión 0.1.3) mediante `transcribe-cli`; se requiere audio de 16 kHz mono.
- Latencia y throughput: no disponibles.
- Tamaño total del repositorio: 2,3 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rmnfs/kotha-bangla-flex (Q4_K_M / Q8_0) | 1.229.877.232 | Audio 16 kHz mono | Sin benchmarks publicados en esta informacion | Indic Open Model License v1.0 | GGUF en Hugging Face, ejecutable con transcribe.cpp |
| bodhan-ai/indic-transcribe-flex | No disponible | Audio 16 kHz mono (no confirmado en esta informacion) | No disponible | Indic Open Model License v1.0 | Pesos oficiales en Hugging Face |
| TheAnimatrix/indic-transcribe-flex-gguf | No disponible | Audio 16 kHz mono (no confirmado en esta informacion) | No disponible | No disponible en esta informacion | GGUF en Hugging Face |

## Limitaciones y advertencias

- No añade puntuación: la salida carece de signos, lo que limita su uso directo en textos formales.
- Riesgo de confusiones en palabras, especialmente con voz baja o poco clara; hay que revisar el texto importante.
- Evaluación muy limitada: solo se probó bengalí, con un conjunto pequeño de grabaciones cotidianas de un único hablante. No hay datos sobre otros acentos, dialectos, ruido de fondo, varios hablantes o habla espontánea.
- Es una conversión no oficial, sin afiliación ni respaldo de Bodhan AI ni de AI4Bharat.
- Licencia Indic Open Model License v1.0: permite uso gratuito y comercial con condiciones, entre ellas mantener la línea de crédito a Bodhan AI / AI4Bharat. Revisar LICENSE.md antes de distribuir producto.
- El modo romanizado depende de una convención del conversor (`--no-pnc`) y no de una interfaz estándar del modelo; otros motores pueden no reproducir el comportamiento.
- Riesgo de alucinación del propio modelo base en segmentos de audio ininteligibles: no hay información específica sobre este punto.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rmnfs/kotha-bangla-flex
- Modelo base: https://huggingface.co/bodhan-ai/indic-transcribe-flex
- Conversión GGUF de referencia (TheAnimatrix): https://huggingface.co/TheAnimatrix/indic-transcribe-flex-gguf
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia del modelo: LICENSE.md (incluido en el repositorio del modelo)
