# ttsfree/mirror-ttsfree-bodo-tts-fs2-onnx

## Resumen
Mirror no modificado de los ficheros de runtime del modelo de síntesis de voz en bodo `ttsfree/bodo-tts-fs2-onnx`, publicado por el proyecto TTSFree4U. Se trata de un modelo FastSpeech2 con vocoder MB-MelGAN entrenado por AAII/Xobdo sobre el corpus AI4Bharat Rasa Bodo (CC BY 4.0), convertido a grafos ONNX cuantizados a int8 y empaquetado para inferencia en navegador. El repositorio tiene 0,1 GB y contiene únicamente tres grafos: encoder, decoder y variance predictor.

El problema que resuelve es la disponibilidad de una voz en bodo (lengua de la familia tibeto-birmana hablada en Assam, India) en un formato que un navegador pueda descargar y ejecutar sin servidor. El mirror fija una revisión concreta del repo de origen (`b436fbee731f0f5d4b827594c2035c20e02049ea`) y verifica los tres ficheros por SHA-256, de modo que la voz sigue funcionando aunque el repo de origen se mueva o desaparezca.

Es relevante para desarrolladores que trabajan en TTS de bajos recursos, despliegue ONNX en cliente y cadenas de conversión FastSpeech2 a int8; también como ejemplo de trazabilidad de licencias al redistribuir pesos derivados de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (encoder, decoder y variance predictor no autorregresivos) con vocoder MB-MelGAN |
| Parametros totales | no disponible (tamanos de los grafos int8: encoder 24 357 627 bytes, decoder 25 553 653 bytes, variance predictor 2 843 920 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS sin ventana de contexto textual) |
| Tipos de cuantizacion | int8 para encoder, decoder y variance predictor; vocoder upstream en fp32 sin cambios |
| Idiomas soportados | bodo (Assam, India); no se documenta soporte multilingue |
| Licencia | Apache-2.0 (pesos y modelo); dataset de entrenamiento AI4Bharat Rasa Bodo, CC BY 4.0 |
| Formato de pesos | ONNX (`decoder-int8.onnx`, `encoder-int8.onnx`, `variance_predictor-int8.onnx`) |

## Arquitectura y entrenamiento
FastSpeech2 es un sistema TTS no autorregresivo que predice mel-espectrogramas a partir de fonemas y duracciones de forma paralela, lo que evita el bucle autoregresivo y da latencias estables. El modelo añade el variance predictor, que estima variables de prosodia (pitch, energía, duracciones) condicionadas al texto, y emplea un vocoder MB-MelGAN (multi-band, de la familia de MelGAN, licencia MIT-family) para convertir el mel-espectrograma en audio. La implementación base es ESPnet (Apache-2.0).

El entrenamiento original corresponde a `aaiiaxom/bodo-tts-aaii-fs2-mb`, de AAII/Xobdo, sobre el dataset Rasa Bodo de AI4Bharat (CC BY 4.0). Las conversiones a ONNX int8 las realiza el proyecto TTSFree4U; no se documenta recuento de tokens de audio, horas de grabación, ni técnicas de refuerzo tipo RLHF/DPO, que en TTS normalmente se sustituyen por pérdidas sobre espectrograma y verificación perceptual, pero no se especifica aquí.

## Capacidades
- Síntesis de voz en bodo a partir de texto (convertido a fonemas), con salida de audio generada por el vocoder MB-MelGAN.
- Modelo no autorregresivo: inferencia en paralelo con duración fijada, adecuada para ejecución en cliente.
- Inferencia ONNX int8 pensada para navegador: los tres grafos suman unos 52,9 MB, lo que facilita descarga y ejecución en WebAssembly/WebGPU.
- Control de prosodia mediante el variance predictor (predicción de energía, pitch y duración).
- Verificación de integridad por SHA-256 para cada fichero.
- No se documentan capacidades de tool calling, agentes, visión, razonamiento o multilingüismo.
- No se documenta streaming incremental ni clonación de voz.

## Casos de uso
- Lectura de textos en bodo en aplicaciones móviles sin conectividad: al ejecutarse en navegador con ONNX y pesos int8 de ~53 MB, se puede hacer caché local y funcionar offline.
- Accesibilidad para personas con discapacidad visual usuarios de bodo: aplicaciones de lectura en voz alta de contenido web o documentos mediante WebAssembly.
- Integración en servicios de noticias locales en Assam: generación de versiones habladas de titulares con el modelo cargado en servidor mediante ONNX Runtime.
- Reserva de disponibilidad de voz en producción: el mirror fija una revisión y SHA-256 de los grafos, de modo que un pipeline de TTS puede descargar y validar los ficheros de forma reproducible aunque el repo de origen cambie.
- Prototipado de cadenas TTS de bajos recursos: servir de base para medidas de inteligibilidad y comparativas de FastSpeech2+MB-MelGAN cuantizado a int8 frente al modelo fp32.
- Educación bilingüe: lectura asistida de materiales en bodo con salida de audio pregenerada y almacenada en CDN para reducir carga en dispositivos de gama baja.
- Telefonía o mensajería de bajo ancho de banda: el modelo produce audio desde texto en servidor; al ser pequeño, cabe en instancias pequeñas (CPU) y reduce costes de GPU frente a modelos TTS grandes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MOS, RTF ni comparativas objetivas de inteligibilidad.

## Requisitos de hardware
- Grafos int8 de ~52,9 MB en total (encoder 24,4 MB, decoder 25,6 MB, variance predictor 2,8 MB), más el vocoder fp32 del modelo upstream, no incluido en este repo.
- Inferencia en CPU viable: al ser FastSpeech2 no autorregresivo con pesos int8, las latencias son estables y no dependen de la longitud de secuencia autoregreesiva; no se documentan valores de RTF.
- Cabe en GPU de consumo (RTX 3060, RTX 4090) sin problema por tamaño, pero no es el objetivo: el formato ONNX está pensado para navegador y CPU.
- Opciones de despliegue: ONNX Runtime (WebAssembly/WebGPU en navegador, versión nativa en servidor); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo de texto.
- No se documentan requisitos específicos de VRAM ni throughput medido; el tamaño de ~53 MB int8 sugiere huella de memoria por debajo de 1 GB incluyendo activaciones y vocoder.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ttsfree/mirror-ttsfree-bodo-tts-fs2-onnx` | FastSpeech2 + MB-MelGAN, ONNX int8 | ~53 MB en grafos int8 | no aplica | Apache-2.0 | Hugging Face |
| `aaiiaxom/bodo-tts-aaii-fs2-mb` | FastSpeech2 + MB-MelGAN, fp32 | no disponible | no aplica | Apache-2.0 | Hugging Face (repositorio de origen) |
| Otros TTS de bajos recursos basados en VITS o FastSpeech2 | VITS / FastSpeech2 | no disponible en la informacion proporcionada | no aplica | variables | no disponible |

Para bodo, la alternativa directa es el modelo original en fp32 de AAII/Xobdo; este mirror sólo añade la cuantización int8 y la fijación por hash. No hay comparativas de calidad entre ambos en la información disponible.

## Limitaciones y advertencias
- Es un mirror, no un modelo propietario: la titularidad y licencia de los pesos corresponden a los autores originales (AAII/Xobdo, Apache-2.0).
- La licencia Apache-2.0 aplica al modelo, pero el dataset de entrenamiento (AI4Bharat Rasa Bodo) es CC BY 4.0 y exige atribución; conviene conservar la cadena de atribución en producción.
- Sólo bodo: no hay evidencia de cobertura multilingüe ni de manejo de textos con mezcla de inglés.
- Riesgo de alucinación/artefactos en TTS: en FastSpeech2 no existe "alucinación" en el sentido de texto, pero sí artefactos, saltos y errores de prosodia en textos largos o fuera de dominio; no hay métricas publicadas.
- El repositorio no incluye el vocoder fp32 en su tabla de ficheros; el despliegue depende de obtener el grafo upstream o de incluirlo externamente, lo que puede romper la reproducción si el origin repo cambia.
- El mirror no documenta pasos de evaluación de calidad ni pruebas de compatibilidad de ONNX Runtime con las versiones de navegador objetivo.
- No se documenta si los grafos int8 son estáticos o dinámicos ni si requieren calibración específica; el nombre `-int8` sugiere cuantización estática, pero no se confirma.
- Advertencia: los sitios `ttsfree.com`, `ttsfree.net` y `ttsfree.in` aparecidos en la búsqueda web no están acreditados aquí como relacionados con el proyecto TTSFree4U; no adjuntan documentación de este modelo.

## Enlaces
- Modelo (mirror): https://huggingface.co/ttsfree/mirror-ttsfree-bodo-tts-fs2-onnx
- Repositorio original de pesos: https://huggingface.co/ttsfree/bodo-tts-fs2-onnx
- Modelo FastSpeech2 + MB-MelGAN de origen: https://huggingface.co/aaiiaxom/bodo-tts-aaii-fs2-mb
- Proyecto TTSFree4U: https://ttsfree4u.vercel.app
- Dataset de entrenamiento (referencia): AI4Bharat Rasa Bodo, CC BY 4.0 (no se proporciona URL directa en la informacion).
- Implementaciones base citadas: ESPnet (Apache-2.0) y MB-MelGAN (licencia MIT-family), sin URL en la información.
- Sitios externos mencionados en la búsqueda, sin relación documentada con el modelo: https://ttsfree.com/, https://ttsfree.net/en, https://ttsfree.in/
