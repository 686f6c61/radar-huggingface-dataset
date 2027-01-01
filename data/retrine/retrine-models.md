# Retrine/retrine-models

## Resumen

Retrine/retrine-models es un repositorio agregado de modelos precompilados en formato Core ML publicado por Retrine, destinado a funcionalidades de audio y letras que se ejecutan en el dispositivo (on-device). No contiene un modelo base propio, sino dos artefactos derivados de terceros empaquetados para su ejecución en la Neural Engine (ANE) de dispositivos Apple con iOS 17 o iOS 18: un alineador forzado de letras basado en Meta omniASR-CTC-300M v2 y un separador de seis pistas basado en BS-RoFormer SW. El repositorio ocupa 0,4 GB y fue creado el 1 de enero de 2027.

El interés de este repositorio reside en la distribución de modelos de audio listos para producción en iOS, sin necesidad de conversión ni de dependencias de servidor: los pesos están cuantizados y particionados explícitamente para aprovechar la ANE, y se acompañan de un `manifest.json` con tamaños exactos y hashes SHA-256 para verificación de integridad. Es relevante para desarrolladores de aplicaciones de música, karaoke o edición de audio que necesiten inferencia local con latencia baja y sin enviar audio del usuario a la nube.

Dado que se trata de una colección de artefactos y no de una model card convencional, la mayoría de los parámetros de especificación (licencia, idiomas, cuantización oficial del modelo original, benchmarks) no están documentados en la información disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos: Meta omniASR-CTC-300M v2 (reconocimiento de voz CTC, empaquetado Core ML) y BS-RoFormer SW (separación de fuentes, empaquetado Core ML) |
| Parametros totales | 300M en el alineador ASR; no disponible para BS-RoFormer SW |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Core ML 6-bit palettized en el alineador; no disponible para el separador |
| Idiomas soportados | No disponible (la model card indica «multilingual» para el alineador, sin listado) |
| Licencia | No disponible |
| Formato de pesos | Core ML; el alineador está dividido en 5 partes para la ANE de iOS 17+ |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento de los modelos subyacentes. El componente `LyricsTiming/1/` empaqueta Meta omniASR-CTC-300M v2, un modelo de reconocimiento de voz con salida Connectionist Temporal Classification (CTC) de 300 millones de parámetros, convertido a Core ML con cuantización palettizada de 6 bits y dividido en cinco partes para encajar en la Neural Engine de iOS 17 o superior; se emplea para alineación forzada de letras (forced alignment), es decir, asignar marcas temporales a cada palabra o línea sobre audio musical. El componente `SingSix/` empaqueta BS-RoFormer SW, un separador de fuentes basado en RoFormer (transformer con atención rotatoria) con seis pistas de salida —voz, batería, bajo, guitarra, piano y residual— compilado para la ANE de iOS 18+.

La innovación práctica del repositorio es de despliegue más que de modelado: la partición en cinco fragmentos, la cuantización palettizada y el empaquetado Core ML permiten ejecutar ambos modelos en hardware de Apple sin GPU dedicada. No se indica en la información disponible si hubo ajuste fino, RLHF, DPO ni datos de entrenamiento propios.

## Capacidades

- Alineación forzada de letras sobre audio: asignación de marcas temporales a texto de letras sincronizado con una pista musical.
- Separación de audio en seis pistas: voz, batería, bajo, guitarra, piano y residual.
- Ejecución completamente local en dispositivos Apple mediante Core ML y la Neural Engine (ANE).
- Soporte multilingüe en el alineador, según la descripción del autor, sin listado de idiomas.
- Verificación de integridad mediante `manifest.json` con tamaños en bytes y checksums SHA-256.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni matemáticas.

## Casos de uso

- Karaoke y sincronización de letras en apps iOS: el alineador omniASR-CTC-300M v2 asigna tiempos a cada palabra de la letra sobre la canción, ejecutándose en la ANE sin enviar el audio a un servidor.
- Edición de audio no destructiva en el dispositivo: el separador de seis pistas permite silenciar o aislar voz, batería, bajo, guitarra o piano en una app de edición para iOS 18+.
- Extracción de pistas para práctica instrumental: aislar la pista de acompañamiento (todo menos voz) para músicos que estudian un tema, con procesado local y sin subida de archivos.
- Transcripción y subtitulado de contenido musical: combinar la salida CTC con la alineación temporal para generar subtítulos sincronizados de canciones o piezas habladas.
- Remezcla y mashup creativo: separar stems para reorganizar o sustituir una pista concreta en un flujo de producción móvil.
- Privacidad y cumplimiento en aplicaciones de audio: al ejecutarse todo en el dispositivo, evita el tratamiento de audio personal en servidores de terceros, útil en contextos con requisitos de protección de datos.
- Prototipado rápido en iOS: los artefactos Core ML y el manifiesto con hashes permiten integrar los modelos en Xcode sin pipeline de conversión propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Ejecución exclusiva en dispositivos Apple con Core ML: el alineador requiere iOS 17 o superior para la ANE; el separador requiere iOS 18 o superior.
- VRAM dedicada: no aplica; la inferencia se realiza en la Neural Engine y memoria unificada del dispositivo. No se especifican requisitos mínimos de RAM.
- GPU de escritorio (A100, H100, RTX 4090): no aplica a estos artefactos Core ML; no se documenta una versión alternativa en formato safetensors o GGUF.
- Tamaño del repositorio: 0,4 GB en total, repartido entre ambos artefactos y el manifiesto.
- Opciones de despliegue: Core ML en iOS 17+ y iOS 18+; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Retrine/retrine-models (omniASR-CTC-300M v2 + BS-RoFormer SW) | Core ML, audio | 300M (ASR); no disponible (separador) | No disponible | No disponible | Hugging Face, 0 descargas |
| Meta omniASR-CTC-300M v2 (original) | ASR CTC | 300M | No disponible | No disponible | Modelo de referencia del que deriva el artefacto Core ML |
| BS-RoFormer SW (original) | Separación de fuentes | No disponible | No disponible | No disponible | Modelo de referencia del que deriva el artefacto Core ML |

La comparativa se limita a los modelos originales de los que derivan los artefactos, ya que la información disponible no identifica alternativas comparables en formato Core ML para iOS.

## Limitaciones y advertencias

- El repositorio no incluye model card técnica con licencia, idiomas ni arquitectura detallada; la licencia figura como no disponible, por lo que no puede confirmarse el uso comercial.
- No hay resultados de benchmarks ni métricas de calidad (WER en alineación, SDR/SIR en separación) publicados en la información disponible.
- La ejecución está restringida a iOS 17+ (alineador) e iOS 18+ (separador); no hay variantes para Android, Linux, Windows ni servidores.
- Las capacidades multilingües del alineador se anuncian sin listado de idiomas ni cobertura verificada.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción ni mantenimiento continuado.
- Riesgo de alucinación y sesgos: no evaluables con la información disponible; en alineación forzada, errores de transcripción pueden desplazar marcas temporales.
- Conviene verificar los checksums SHA-256 del `manifest.json` antes de integrar los pesos en una aplicación distribuida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Retrine/retrine-models
- Manifiesto de tamaños y checksums: https://huggingface.co/Retrine/retrine-models/blob/main/manifest.json
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
