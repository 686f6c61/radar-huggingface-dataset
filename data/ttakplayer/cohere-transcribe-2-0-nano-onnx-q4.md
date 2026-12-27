# ttakplayer/cohere-transcribe-2.0-nano-onnx-q4

## Resumen

Cohere Transcribe 2.0 Nano ONNX Q4 es una conversión no oficial y cuantizada a 4 bits del modelo ASR `CohereLabs/cohere-transcribe-2.0-nano`, publicada por el usuario ttakplayer y destinada a transcripción de voz en dispositivo mediante sherpa-onnx. El artefacto está pensado para la aplicación Android TTAK Player y no cuenta con el respaldo ni la revisión de Cohere Labs.

La conversión exporta encoder y decoder a ONNX, cuantiza los pesos a 4 bits con cuantización k-quant (bloque de 32 y esquema asimétrico) y añade salidas auxiliares para obtener marcas temporales por palabra. El repositorio ocupa 0,5 GB y soporta 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh) bajo licencia Apache 2.0.

Es relevante para desarrolladores que necesitan ejecutar reconocimiento automático de voz multilingüe en móviles o dispositivos con recursos limitados sin depender de servidores remotos. La contrapartida principal es una ventana de decoder reducida a 256 posiciones, lo que restringe el uso a fragmentos de audio de unos 20 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para reconocimiento automático de voz (modelo base Cohere Transcribe 2.0 Nano; no se detalla la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | 256 posiciones en el decoder (reducido desde 1024 en el modelo original) |
| Tipos de cuantizacion | 4 bits, k-quant, bloque de 32, asimétrica |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con ficheros `.data` externos (encoder.onnx + encoder.data, decoder.onnx + decoder.data) y `tokens.txt` |

## Arquitectura y entrenamiento

Se trata de una conversión del modelo `CohereLabs/cohere-transcribe-2.0-nano` (commit `d99838e261282b5198596c33d7a106ca66230ff0`) exportada a ONNX con el script de exportación de sherpa-onnx. El componente encoder pesa 387.615.408 bytes en `encoder.data` y el decoder 115.527.680 bytes en `decoder.data`; los grafos ONNX y el fichero de tokens son de tamaño reducido.

Los cambios respecto al modelo original son: exportación a ONNX mediante sherpa-onnx; cuantización de pesos a 4 bits (k-quant, bloque de 32, asimétrica); adición de una salida `ctc_logits` en el encoder para obtener marcas temporales por palabra junto con una tabla de tokens en los metadatos; y reducción de la caché del decoder de 1.024 a 256 posiciones. No se aportan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset ni uso de RLHF/DPO).

## Capacidades

- Reconocimiento automático de voz en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Transcripción de fragmentos de audio de hasta aproximadamente 20 segundos por pasada, a causa de la caché de decoder de 256 posiciones.
- Marcas temporales por palabra gracias a la salida `ctc_logits` añadida en el encoder y a la tabla de tokens almacenada en los metadatos, siempre que se use una build modificada de sherpa-onnx.
- Ejecución en dispositivo (on-device) en Android a través de la aplicación TTAK Player.
- No se documentan capacidades de tool calling, agentes, razonamiento multimodal, visión, audio a texto con diarización ni modo de razonamiento explícito.

## Casos de uso

- Transcripción en tiempo real en Android: TTAK Player descarga el modelo y transcribe fragmentos cortos (hasta unos 20 segundos) localmente, sin enviar audio a servidores.
- Dictado por voz en aplicaciones móviles: integración mediante sherpa-onnx para convertir voz en texto en 14 idiomas con pesos de 4 bits que caben en el almacenamiento de un teléfono.
- Notas de reuniones por bloques: división previa del audio en segmentos de ~20 segundos y transcripción secuencial, aprovechando las marcas temporales para reconstruir el texto con referencias de tiempo.
- Subtitulado de clips cortos: uso de las marcas por palabra para alinear subtítulos en vídeos breves grabados en dispositivo.
- Procesamiento offline en entornos sin conectividad: periodismo de campo, inspecciones industriales o atención en zonas rurales donde no hay acceso a la nube.
- Transcripción multiidioma en aplicaciones de accesibilidad: soporte a usuarios que hablan alguno de los 14 idiomas cubiertos en interfaces de voz locales.
- Prototipado de pipelines ASR embebidos: validación de sherpa-onnx en dispositivos de bajo consumo antes de adoptar el modelo base sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,5 GB, de los cuales ~503 MB corresponden a los ficheros `.data` del encoder y el decoder.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; con pesos de 4 bits y ~503 MB de datos, la huella debe ser del orden de cientos de megabytes, apta para dispositivos móviles de gama media.
- GPU recomendadas: no disponible. El modelo está orientado a ejecución en dispositivo con sherpa-onnx, que ofrece backends de CPU y aceleración por hardware según la build.
- Cabe en GPU de consumo: no disponible como dato verificado; el tamaño de los pesos permite esperar que quepa en cualquier GPU de consumo, pero no hay cifras publicadas.
- Opciones de despliegue: sherpa-onnx (requerido; las marcas temporales necesitan una build modificada), app Android TTAK Player. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto decoder | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ttakplayer/cohere-transcribe-2.0-nano-onnx-q4 | Conversión ONNX 4 bits no oficial | 256 posiciones | 14 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| CohereLabs/cohere-transcribe-2.0-nano (original) | Modelo ASR base sin cuantizar | 1024 posiciones | 14 (según la conversión) | Apache 2.0 | Hugging Face, modelo oficial de Cohere Labs |
| Otras conversiones sherpa-onnx de ASR | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de comparativas de rendimiento frente a modelos alternativos.

## Limitaciones y advertencias

- Conversión no oficial: no está creada, revisada ni respaldada por Cohere; el autor es ttakplayer y el uso previsto es la app TTAK Player.
- Ventana reducida: la caché del decoder se recorta de 1.024 a 256 posiciones, por lo que el modelo debe aplicarse a fragmentos de unos 20 segundos; audio más largo requiere segmentación previa.
- Marcas temporales condicionadas: requieren una build modificada de sherpa-onnx, no la versión estándar.
- Riesgo de degradación por cuantización: la cuantización a 4 bits puede afectar a la precisión de la transcripción frente al modelo original, aunque no hay datos publicados que lo cuantifiquen.
- Riesgo de alucinación y errores en nombres propios, siglas y audio con ruido o acentos marcados: no se documentan evaluaciones de robustez.
- Cobertura idiomática limitada a 14 idiomas; no consta soporte para otros.
- Adopción mínima: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin verificación comunitaria.
- Licencia Apache 2.0: permite uso comercial y modificación siempre que se mantengan las atribuciones correspondientes al modelo base.
- En producción conviene validar la precisión frente al modelo base sin cuantizar antes de sustituirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ttakplayer/cohere-transcribe-2.0-nano-onnx-q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Commit del modelo base: `d99838e261282b5198596c33d7a106ca66230ff0`
