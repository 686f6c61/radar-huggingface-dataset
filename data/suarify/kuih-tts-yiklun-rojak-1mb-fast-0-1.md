# Suarify/kuih-tts-yiklun-rojak-1mb-fast-0.1

## Resumen

Yiklun · Rojak · Kuih TTS 1MB Fast 0.1 es un modelo de sintesis de voz (text-to-speech) desarrollado por Suarify, diseñado para generar audio a 24 kHz mono a partir de texto en inglés, malayo y mandarín, con enfasis especial en Singlish, Manglish y texto mezclado entre idiomas. El modelo se publica en formato ONNX y su grafo pesa apenas 987.449 bytes, lo que lo convierte en una solucion extremadamente compacta para sintesis en entornos con recursos muy limitados.

Deriva de Suarify/kuih-tts-yiklun-rojak-1mb-v0.1 y se centra en la eficiencia: la version Fast retiene los pesos del hablante, sustituye un banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador. Esta orientacion hacia el despliegue ligero lo hace relevante para aplicaciones embebidas, navegador o movil, donde el tamano del modelo y la latencia son restricciones criticas.

El repositorio tiene un tamano de 0.0 GB y, en el momento de la consulta, registra 0 descargas y 0 likes, lo que indica un lanzamiento muy reciente y poco difundido. La licencia no esta disponible publicamente en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en sintesis armonica con banco armonico sustituido por suma en forma cerrada; grafo ONNX |
| Parametros totales | 987.449 bytes de pesos en ONNX (numero de parametros no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS condicionado por texto de entrada) |
| Tipos de cuantizacion | No disponible (se distribuye unicamente el grafo ONNX Fast 0.1) |
| Idiomas soportados | en (inglés), ms (malayo), zh (mandarín); incluye Singlish y Manglish |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un sistema de sintesis de voz construido sobre un sintetizador armonico: genera el habla combinando componentes armonicos cuya envolvente de amplitud se normaliza de forma precalculada. El grafo Fast 0.1 retiene los pesos de hablante del modelo base (kuih-tts-yiklun-rojak-1mb-v0.1) y aplica tres optimizaciones: reemplaza el banco armonico explicito por una suma en forma cerrada, precomputa la normalizacion de solapamiento entre tramas y simplifica la interpolacion del limitador de escala. El resultado es un archivo ONNX de 987.449 bytes que sintetiza audio a 24 kHz en un solo canal.

No se dispone de informacion sobre el numero de tokens o horas de audio utilizado en el entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de ajuste como RLHF o DPO. El model card indica que la version Fast (0.1) es independiente de la version de entrenamiento, y que el runtime y los recursos de pronunciacion requieren almacenamiento adicional fuera del grafo de pesos.

## Capacidades

- Sintesis de texto a voz a 24 kHz mono desde texto en inglés, malayo y mandarín.
- Soporte de Singlish y Manglish, incluyendo texto mezclado (code-switching) entre inglés, malayo y mandarín.
- Control de prosodia mediante parametros de pitch (en semitonos), range (escala del movimiento de pitch) y speed (velocidad de lectura).
- Generacion de audio con normalizacion de solapamiento y limitacion de escala; las 60 comprobaciones de sintesis produjeron salida finita y no silenciosa por debajo del nivel maximo.
- Integracion via ONNX, con un script `synth.py` que acepta el texto de entrada y el archivo WAV de salida.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni agentes (no aplica a un modelo TTS).
- No se documentan capacidades de vision ni de audio de entrada.

## Casos de uso

- **Sintesis en navegador o movil**: el grafo ONNX de menos de 1 MB permite cargar el modelo en clientes web o aplicaciones moviles para leer anuncios, notificaciones o respuestas de forma local, sin depender de la red y con un coste de memoria minimo.
- **Asistentes de voz para mercados de Malasia y Singapur**: el soporte nativo de Singlish y Manglish lo hace idoneo para asistentes conversacionales que atienden en el registro linguistico local, donde otros TTS multi-idioma fallan al mezclar inglés y malayo en la misma frase.
- **Sistemas embebidos y kioscos fisicos**: la ligereza del modelo permite ejecutar sintesis de voz en dispositivos con CPU limitada (mostradores de atencion, paneles informativos, terminales de transporte) sin GPU.
- **Lectura de contenido multilingue**: para aplicaciones de noticias o boletines que alternan frases en mandarín, malayo e inglés, el modelo puede leer el texto tal cual sin segmentarlo por idioma.
- **Generacion de audios para pruebas y desarrollo de UX**: la sintesis local y rapida facilita prototipados de interacciones de voz, pruebas de accesibilidad (lectura de pantalla) y generacion de ficheros WAV de prueba en pipelines de desarrollo.
- **Aplicaciones educativas de idiomas**: puede emplearse para producir muestras de pronunciacion en malayo, mandarín y Singlish, utiles en ejercicios de escucha o aplicaciones de aprendizaje de idiomas locales.
- **Locuciones de relleno en produccion de contenido**: para videos y podcast con mezcla de idiomas, el modelo permite generar locuciones de demostracion o sustitucion con coste de computo minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card solo informa de una validacion de 60 comprobaciones de sintesis que produjeron salida finita y no silenciosa por debajo del nivel maximo, con longitudes de demostracion coincidentes con la fuente compacta; el propio autor aclara que estas comprobaciones no establecen precision de pronunciacion, equivalencia perceptiva ni velocidad especifica por dispositivo.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el grafo de pesos ocupa 987.449 bytes, de modo que la huella de memoria es minima; puede ejecutarse en CPU sin necesidad de GPU.
- **GPU recomendadas**: no se especifican GPU concretas; dado el tamano, cualquier GPU o incluso una CPU moderna es suficiente.
- **Consumer GPU**: cabe con holgura en cualquier GPU consumer (e incluso en dispositivos sin GPU dedicada), aunque no se han publicado datos de latencia por hardware.
- **Opciones de despliegue**: ONNX Runtime (via `synth.py`), integraciones en navegador y movil basadas en ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo TTS).
- **Latencia y throughput estimados**: no disponibles; el autor indica que la velocidad depende del dispositivo y no cuenta con mediciones publicadas.
- **Dependencias**: requiere `requirements.txt` del repositorio y el modelo de spaCy `en_core_web_sm`, ademas de recursos de runtime y pronunciacion con almacenamiento adicional.

## Comparativa con modelos similares

No disponible. No se han publicado datos de parametros, contexto, rendimiento, licencia ni disponibilidad de modelos comparables en la informacion proporcionada, mas alla de la referencia al modelo base Suarify/kuih-tts-yiklun-rojak-1mb-v0.1 del que deriva esta version.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kuih-tts-yiklun-rojak-1mb-fast-0.1 | 987.449 bytes en ONNX | No aplica (TTS) | No disponible | https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-fast-0.1 |
| kuih-tts-yiklun-rojak-1mb-v0.1 | No disponible | No aplica (TTS) | No disponible | https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.1 |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Licencia no disponible**: el model card no declara licencia, por lo que no se puede confirmar la autorizacion para uso comercial ni para redistribucion; conviene contactar con el autor antes de integrarlo en produccion.
- **Validacion limitada**: las 60 comprobaciones automaticas solo verifican que la salida sea finita, no silenciosa y por debajo del nivel maximo; no se ha demostrado precision de pronunciacion ni equivalencia perceptiva frente al modelo base.
- **Alcance de idiomas**: aunque soporta inglés, malayo y mandarín, el model card no detalla cobertura por dialecto ni patrones de pronunciacion; la calidad en Singlish y Manglish no esta cuantificada.
- **Sin benchmark publico**: no hay cifras de MOS, WER perceptual, latencia ni throughput, lo que impide comparar con alternativas sin evaluacion propia.
- **Dependencias adicionales**: el archivo ONNX de 987.449 bytes no es autosuficiente; el runtime y los recursos de pronunciacion ocupan almacenamiento extra, y el repositorio (0.0 GB en total) debe descargarse completo para ejecutar `synth.py`.
- **Riesgo de alucinacion de pronunciacion**: al tratarse de un sintetizador armonico ligero sin validacion linguistica publicada, pueden aparecer errores de entonacion o de silabas en textos no vistos, especialmente en mezclas de idioma densas.
- **Procedencia de los datos**: no se informa del dataset de entrenamiento, por lo que no se pueden evaluar sesgos de hablante, tono o cobertura demografica.
- **Uso de etiquetas de sintesis**: el model card no describe control avanzado de expresividad mas alla de pitch, range y speed; no hay SSML ni control por fonemas documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.1/tree/cf40dd2a78c5c85b251059ccbb4a60b1e1c8fadc
- Grafo ONNX: kuih-tts-yiklun-rojak-1mb-fast-0.1.onnx (dentro del repositorio)
- Previsualizacion de audio: samples/preview.wav (dentro del repositorio)
- Comparativa de audio: samples/comparison.wav (dentro del repositorio)
- Datos de validacion: validation.json (dentro del repositorio)
- Script de ejecucion local: synth.py y requirements.txt (dentro del repositorio)
