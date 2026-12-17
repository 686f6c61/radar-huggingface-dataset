# SakuraAngelbap/cjk-live-translator

## Resumen

`SakuraAngelbap/cjk-live-translator` es un repositorio de Hugging Face que distribuye una aplicación de traducción en tiempo real de audio, vídeo e imagen para las combinaciones de chino (tradicional y simplificado), japonés y coreano. El autor, SakuraAngelbap, publica el proyecto en version 3.0.0 con dos artefactos principales: un APK de Android (Android 10 a 16, API 29 a 36, arquitectura arm64-v8a) y un ejecutable único para Windows 10/11 x64, además de una variante comprimida que requiere .NET 8 de escritorio.

El repositorio no contiene un modelo de pesos propio, sino un paquete de distribución que integra varios modelos de terceros y motores de inferencia locales. En concreto, el README describe el uso de `llama.cpp` como motor de inferencia offline y permite descargar distintos modelos de traducción: `Hy-MT3-1.8B` (1,28 GB, licencia Apache 2.0), `HY-MT1.5-1.8B` (1,08 GB) y `Qwen2.5-0.5B-Instruct` (468 MB). El objetivo declarado es ofrecer traducción 100 % local sin claves de API, sin VPN y sin dependencia de servicios en la nube restringidos por región.

La relevancia del proyecto reside en su enfoque de despliegue en el dispositivo (on-device) para dispositivos móviles y equipos de sobremesa con recursos limitados, combinando reconocimiento automático de voz (ASR), reconocimiento óptico de caracteres (OCR), traducción neuronal y conversión de variantes regionales del chino (OpenCC) en una única aplicación. El tamaño del repositorio es de 0,6 GB y no consta información sobre licencia, idiomas ni pipeline en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio distribuye artefactos de aplicación, no un modelo propio; integra modelos de terceros ejecutados con llama.cpp) |
| Parametros totales | No disponible para el repositorio en si; los modelos integrados van de 0,5 B a 1,8 B de parametros |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el README menciona una memoria de contexto de 3 frases para la traduccion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino tradicional (incluido uso de Taiwan), chino simplificado, japones, coreano; OCR multilingue con PP-OCRv6 Small que anade ingles |
| Licencia | No disponible en los metadatos del repositorio; el modelo integrado Hy-MT3-1.8B se declara Apache 2.0 |
| Formato de pesos | No disponible (los modelos se descargan como archivos de 468 MB a 1,28 GB compatibles con llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no publica arquitectura ni proceso de entrenamiento propios. La arquitectura efectiva es la de una aplicación cliente que orquesta varios componentes: un motor de inferencia `llama.cpp` para los modelos de traducción, un motor de ASR basado en `sherpa-onnx v2.0.4` con el modelo `Fun-ASR-Nano-2512` (aproximadamente 251 MB, con una precisión declarada del 93 % en entornos de campo lejano y ruidoso) y un detector de actividad de voz `TEN-VAD` (332 KB). Para OCR, la versión móvil usa Google ML Kit offline (chino tradicional y simplificado, japonés y coreano) y la versión de escritorio usa `PP-OCRv6 Small` (aproximadamente 31 MB), un modelo unificado multilingüe.

La innovación técnica destacada en el README es la combinación de dos etapas de traducción: durante el habla, ML Kit offline (aproximadamente 30 MB) genera texto de forma inmediata; al completarse la frase o al traducir una imagen, el modelo local `Hy-MT3-1.8B` realiza la traducción refinada incorporando una memoria de contexto de tres frases. También se integra OpenCC para la conversión instantánea entre chino simplificado y chino tradicional de Taiwan (por ejemplo, `视频` a `影片`, `软件` a `軟體`, `网络` a `網路`). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en los modelos subyacentes.

## Capacidades

- Traducción en tiempo real de audio y vídeo entre chino (tradicional y simplificado), japonés y coreano.
- Traducción de imágenes mediante OCR offline.
- Reconocimiento automático de voz (ASR) offline con `sherpa-onnx` y `Fun-ASR-Nano-2512`, orientado a entornos ruidosos y con música de fondo.
- Detección de actividad de voz (VAD) con `TEN-VAD` para segmentación precisa en entornos ruidosos.
- Conversión instantánea entre chino simplificado y chino tradicional de Taiwan mediante OpenCC.
- Traducción refinada con memoria de contexto de tres frases usando `Hy-MT3-1.8B`.
- Modo de traducción rápida con ML Kit durante el habla y refinado posterior con el modelo local.
- Funcionamiento 100 % offline sin claves de API ni VPN.
- Soporte de Android 10 a 16 (API 29 a 36, arm64-v8a con compatibilidad de páginas de 16 KB) y Windows 10/11 x64.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Subtitulado en directo de vídeo en japonés, coreano o chino: la aplicación captura el audio, lo transcribe con `Fun-ASR-Nano-2512` y lo traduce con `Hy-MT3-1.8B`, lo que permite ver subtítulos en tiempo real sin conexión a internet durante viajes o en entornos con restricciones de red.
- Traducción de conversaciones presenciales en viajes: el modo de dos etapas (ML Kit para respuesta inmediata y el modelo local para el refinado) reduce la latencia percibida en diálogos cara a cara entre hablantes de chino, japonés y coreano.
- Traducción de menús, carteles y documentos impresos: el OCR offline (ML Kit en móvil, PP-OCRv6 Small en escritorio) extrae el texto y el modelo de traducción lo convierte, con tolerancia declarada a errores de OCR en imágenes.
- Accesibilidad para personas con discapacidad auditiva: la transcripción y traducción de audio a texto en tiempo real permite seguir contenido audiovisual en otro idioma sin depender de servicios en la nube.
- Uso en entornos con requisitos de privacidad o redes aisladas: al no requerir claves de API ni conexión, es adecuado para instituciones que no pueden enviar audio o imágenes a servicios externos.
- Integración en flujos de trabajo de escritorio en Windows: el ejecutable único con `llama.cpp` CPU permite desplegar traducción local en equipos sin GPU dedicada, por ejemplo en puestos de atención al público o en estaciones de trabajo ofimáticas.
- Procesamiento de vídeo grabado: la misma tubería de ASR más traducción puede aplicarse a grabaciones para generar subtítulos traducidos sin subir el material a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README menciona que `Hy-MT3-1.8B` supera a varias API comerciales en pruebas propias y que `Fun-ASR-Nano-2512` alcanza una precisión del 93 % en entornos de campo lejano y ruidoso, pero no se aportan cifras de benchmarks estandarizados (MMLU, HumanEval, GSM8K, BLEU, COMET u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los modelos integrados ocupan entre 468 MB (`Qwen2.5-0.5B-Instruct`), 1,08 GB (`HY-MT1.5-1.8B`) y 1,28 GB (`Hy-MT3-1.8B`) en disco; el README indica que la versión de Windows usa el motor CPU de `llama.cpp`.
- GPU recomendadas: no disponibles. El despliegue documentado es en CPU (Windows) y en dispositivo móvil Android (arm64-v8a).
- Cabe en GPU de consumo: no se documenta; el enfoque declarado es la ejecución en CPU y en móvil.
- Opciones de despliegue: aplicación Android (APK) y ejecutable Windows x64; el motor de inferencia subyacente es `llama.cpp`. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El README describe una estrategia de dos etapas (ML Kit inmediato y refinado posterior con el modelo local) para reducir la latencia percibida, sin cifras concretas.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable a otros modelos de traducción, sino un paquete de aplicación que integra modelos de terceros. Como referencia de los modelos incluidos:

| Modelo integrado | Parametros | Tamano en disco | Licencia | Contexto |
|---|---|---|---|---|
| Hy-MT3-1.8B | 1,8 B | 1,28 GB | Apache 2.0 | No disponible |
| HY-MT1.5-1.8B | 1,8 B | 1,08 GB | No disponible | No disponible |
| Qwen2.5-0.5B-Instruct | 0,5 B | 468 MB | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas como NLLB, M2M-100 o los modelos de traducción de la familia Qwen.

## Limitaciones y advertencias

- El repositorio no declara licencia en los metadatos de Hugging Face; antes de un uso comercial es necesario verificar la licencia de la aplicación y de cada modelo integrado (el README solo indica Apache 2.0 para `Hy-MT3-1.8B`).
- No se documentan sesgos conocidos ni evaluación de calidad de traducción con métricas estandarizadas; las afirmaciones de superioridad frente a API comerciales son declaraciones del autor sin datos verificables.
- El alcance lingüístico se limita a chino (tradicional y simplificado), japonés y coreano, con inglés solo en el OCR de escritorio; no hay soporte documentado para otras lenguas.
- La memoria de contexto se limita a tres frases, lo que puede degradar la coherencia en discursos largos o con referencias lejanas.
- El reconocimiento de voz y el OCR dependen de modelos auxiliares (Fun-ASR-Nano-2512, TEN-VAD, ML Kit, PP-OCRv6 Small) cuyas licencias y condiciones de uso no se detallan en la información disponible.
- La ejecución en CPU con `llama.cpp` implica latencias mayores que en GPU; no se aportan cifras de rendimiento para validar la experiencia en tiempo real.
- El proyecto se distribuye como binarios (APK y EXE) sin código fuente visible en la información proporcionada, lo que dificulta la auditoría de seguridad y privacidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni comunidad que permita evaluar su fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/SakuraAngelbap/cjk-live-translator
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
