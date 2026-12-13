# taagedal/wav2vec2-word-aligners-coreml

## Resumen

`taagedal/wav2vec2-word-aligners-coreml` es una colección de alineadores de palabras (word aligners) basados en wav2vec2 y empaquetados en formato Core ML para su uso en aplicaciones nativas de Apple. No se trata de un modelo único, sino de un repositorio que agrupa dieciocho archivos comprimidos correspondientes a nueve modelos base de reconocimiento de voz, cada uno en dos versiones de pesos (8 bits y float16). El autor, taagedal, los publica como componente auxiliar de su aplicación Aagedal Media Converter.

La función principal no es la transcripción directa, sino el alineamiento forzado (forced alignment) a nivel de palabra: tras una transcripción inicial con Whisper, la aplicación recalcula los tiempos de inicio y fin de cada palabra mediante CTC sobre uno de estos modelos. Esto permite generar subtítulos cuyos límites coincidan exactamente con el habla, resolviendo el problema típico de desajuste temporal en subtitulado automático.

Los modelos cubren diez idiomas (noruego bokmål, noruego nynorsk, sueco, inglés, alemán, español, francés, italiano y portugués) y proceden de fuentes consolidadas como NbAiLab, KBLab, Facebook AI y los modelos XLSR-53 de jonatasgrosman. Son conversiones de formato sin reentrenamiento: no se han modificado los pesos, solo se han adaptado a `.mlpackage` para ejecución en el Neural Engine y la GPU de dispositivos Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder Transformer, cabeza CTC) |
| Parametros totales | no disponible de forma agregada; los modelos base van de ~95 M (base) a ~300 M (large/300m) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelos acústicos, no de contexto textual) |
| Tipos de cuantizacion | 8 bits (por defecto, ~mitad de tamano) y float16 original |
| Idiomas soportados | no, nb, nn, sv, en, de, es, fr, it, pt |
| Licencia | per-file (Apache-2.0, CC0-1.0 según el modelo de origen) |
| Formato de pesos | Core ML `.mlpackage` dentro de archivos `.zip` con `aligner.json` |

## Arquitectura y entrenamiento

Cada archivo contiene un `Wav2Vec2CTC.mlpackage` y un `aligner.json` que describe la configuración del alineador. La arquitectura subyacente es wav2vec2 con cabeza CTC: un extractor de características convolucional que procesa la onda de audio en bruto, seguido de un encoder Transformer y una capa de clasificación CTC sobre el vocabulario de caracteres del idioma correspondiente. El alineamiento forzado se realiza proyectando la transcripción conocida sobre la matriz de emisiones CTC para obtener los tiempos por palabra.

No hay entrenamiento propio en este repositorio. Se trata de conversiones de formato de modelos ya publicados por terceros: `NbAiLab/nb-wav2vec2-300m-bokmaal-v2`, `NbAiLab/nb-wav2vec2-300m-nynorsk`, `KBLab/wav2vec2-large-voxrex-swedish`, `facebook/wav2vec2-base-960h` y los modelos `jonatasgrosman/wav2vec2-large-xlsr-53-{german,spanish,french,italian,portuguese}`. La conversión se realizó con scripts propios (`scripts/convert-wav2vec2-core...`, truncado en la model card) y no se retrenaron pesos. La innovación técnica es el empaquetado Core ML con cuantización a 8 bits y verificación de integridad mediante SHA-256 por archivo.

## Capacidades

- Alineamiento forzado de palabras sobre audio ya transcrito, con marcas de tiempo de inicio y fin por palabra.
- Reconocimiento de voz CTC (la cabeza del modelo permite decodificación directa, aunque el uso previsto es el alineamiento).
- Cobertura multilingüe: noruego bokmål, noruego nynorsk, sueco, inglés, alemán, español, francés, italiano y portugués.
- Ejecución nativa en Apple Silicon mediante Core ML (Neural Engine y GPU).
- Dos variantes de pesos por idioma: 8 bits (por defecto en la app) y float16.
- Verificación de integridad por SHA-256 y compilación en el dispositivo por parte de la aplicación anfitriona.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un componente acústico especializado.

## Casos de uso

- Subtitulado automático con precisión temporal: tras transcribir con Whisper, se usa el alineador del idioma correspondiente para recalcular los límites de cada palabra y generar subtítulos SRT/VTT que empiecen y terminen exactamente con el habla.
- Postproducción de vídeo en macOS: integración en Aagedal Media Converter para re-temporizar subtítulos existentes sin intervención manual, aprovechando la ejecución en Neural Engine.
- Generación de transcripciones sincronizadas para podcasts: alinear la transcripción con el audio permite crear capítulos, búsqueda por palabra y resaltado en reproductores.
- Corpus lingüísticos y anotación fonética: obtener tiempos por palabra para estudios de prosodia o para alinear grabaciones con transcripciones en noruego, sueco o español.
- Doblaje y localización: los tiempos por palabra permiten ajustar la duración de locuciones dobladas o generar pistas de subtítulos para múltiples idiomas europeos.
- Herramientas de accesibilidad: subtítulos en tiempo casi real para contenido en noruego (bokmål y nynorsk), sueco, inglés o español en aplicaciones nativas de Apple.
- Investigación en ASR: usar los modelos CTC como referencia o componente de un pipeline de alineamiento en experimentos con lenguas nórdicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/tamaño en disco: los archivos de 8 bits pesan entre ~80 MB (inglés base) y ~274 MB (modelos large/300m); las versiones float16 entre ~175 MB y ~584 MB.
- Memoria en ejecución: los modelos base (~95 M de parámetros) caben holgadamente en cualquier dispositivo Apple moderno; los large (~300 M) requieren más memoria pero siguen siendo ligeros para Neural Engine.
- GPU recomendadas: no aplica GPU dedicada; el destino es Core ML en Apple Silicon (M1 en adelante) y, presumiblemente, dispositivos iOS/iPadOS compatibles.
- Cabe en GPU de consumo: sí, en el sentido de que cualquier Mac con Apple Silicon puede ejecutarlo; no está pensado para CUDA.
- Opciones de despliegue: Core ML (`.mlpackage`) exclusivamente; no hay versiones GGUF, ONNX ni safetensors publicadas en este repositorio.
- Latencia y throughput: no disponibles; dependen del dispositivo y de la longitud del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Uso |
|---|---|---|---|---|---|
| taagedal/wav2vec2-word-aligners-coreml | ~95 M–300 M por modelo | 9 idiomas (10 códigos) | Core ML | per-file (Apache-2.0/CC0) | Alineamiento forzado en Apple |
| facebook/wav2vec2-base-960h | ~95 M | en | PyTorch/safetensors | Apache-2.0 | ASR y alineamiento |
| jonatasgrosman/wav2vec2-large-xlsr-53-* | ~300 M | de, es, fr, it, pt | PyTorch/safetensors | Apache-2.0 | ASR y alineamiento |
| NbAiLab/nb-wav2vec2-300m-* | ~300 M | nb, nn | PyTorch/safetensors | Apache-2.0 | ASR noruego |

La diferencia principal frente a los modelos de origen es el formato (Core ML frente a PyTorch) y el empaquetado con cuantización y verificación de integridad; el rendimiento acústico es el de los modelos originales, ya que no se reentrenaron.

## Limitaciones y advertencias

- Son conversiones de formato, no modelos nuevos: heredan los sesgos y limitaciones de los modelos de origen (dominio, acento, calidad de grabación).
- El alineamiento forzado requiere una transcripción previa correcta; errores en el texto de entrada degradan la calidad de los tiempos.
- La licencia es "per-file": cada archivo tiene su propia licencia (Apache-2.0 o CC0-1.0) y debe verificarse antes de uso comercial; el repositorio en conjunto no tiene una licencia única.
- Dependencia exclusiva de Core ML: no se puede usar en Linux, Windows ni con vLLM/llama.cpp; requiere el ecosistema Apple.
- No hay benchmarks publicados en este repositorio; el rendimiento debe validarse empíricamente por idioma y dominio.
- El repositorio pesa 7,1 GB y contiene dieciocho archivos; conviene descargar solo el idioma necesario.
- La model card está truncada en la información proporcionada, por lo que podrían faltar detalles sobre el proceso de conversión y pruebas.
- Riesgo de alucinación bajo en el sentido generativo (no genera texto libre), pero el decodificado CTC puede producir alineamientos erróneos en audio ruidoso o con solapamiento de hablantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/taagedal/wav2vec2-word-aligners-coreml
- Licencia Apache-2.0 referenciada: https://huggingface.co/taagedal/wav2vec2-word-aligners-coreml/blob/main/LICENSE-Apache-2.0.txt
- Aplicación anfitriona (Aagedal Media Converter): https://github.com/aagedal/Aagedal-Media-Converter
- Modelo base noruego bokmål: https://huggingface.co/NbAiLab/nb-wav2vec2-300m-bokmaal-v2
- Modelo base noruego nynorsk: https://huggingface.co/NbAiLab/nb-wav2vec2-300m-nynorsk
- Modelo base sueco: https://huggingface.co/KBLab/wav2vec2-large-voxrex-swedish
- Modelo base inglés: https://huggingface.co/facebook/wav2vec2-base-960h
- Modelo base alemán: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-german
- Modelo base español: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-spanish
- Modelo base francés: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-french
- Modelo base italiano: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-italian
- Modelo base portugués: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-portuguese
