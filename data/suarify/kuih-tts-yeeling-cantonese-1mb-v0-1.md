# Suarify/kuih-tts-yeeling-cantonese-1mb-v0.1

## Resumen

Kuih TTS Yeeling Cantonese 1MB v0.1 es un modelo de sintesis de voz (text-to-speech) en cantonés desarrollado por Suarify, publicado en Hugging Face bajo licencia Apache-2.0. Se trata de una version compacta del modelo original Yeeling Cantonese 9 MB v0.1, reducida al 10,6 % de su tamano: el fichero de voz ONNX ocupa 986.120 bytes (aproximadamente 1 MB), lo que supone una compresion del 89,4 % respecto al modelo de partida de 9.270.946 bytes.

El modelo resuelve la sintesis de voz en una unica lengua, el cantonés (codigo `yue`), aceptando texto en caracteres chinos tradicionales o simplificados y generando audio WAV mono a 24 kHz. Su relevancia radica en el despliegue en entornos con restricciones severas de almacenamiento o memoria: el peso del modelo cabe en menos de 1 MB, aunque el runtime de Python, ONNX Runtime y las dependencias de pronunciacion requieren espacio adicional.

La arquitectura concreta no se detalla en la informacion disponible; la model card describe un predictor de duracion compacto y un decodificador acustico residual de 144 canales, ajustados sobre 740 prompts a partir del modelo original. No se indica longitud de contexto ni numero de parametros en el sentido habitual de un transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de duracion compacto y decodificador acustico residual de 144 canales (detalles de red no disponibles) |
| Parametros totales | No disponible (peso ONNX de 986.120 bytes) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (peso ONNX ya comprimido) |
| Idiomas soportados | Cantonés (`yue`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`kuih-tts-yeeling-cantonese-1mb-v0.1.onnx`) |
| Frecuencia de salida | 24 kHz, mono, WAV |
| Tamano del repositorio | 0,0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

El modelo se obtiene por destilacion o compresion del Yeeling Cantonese 9 MB v0.1. Segun la model card, el predictor de duracion compacto y el decodificador acustico residual de 144 canales se ajustaron sobre 740 prompts, utilizando el checkpoint 600 del decodificador. El entrenamiento se detuvo de forma temprana tras un bloque de telemetria local.

El pipeline original que sirvio de base utilizo audio teacher de OmniVoice (`k2-fsa/OmniVoice`), con SenseVoiceSmall (FunAudioLLM) como comprobacion del modelo, y texto de entrenamiento procedente del corpus `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0). La conversion a jyutping se realizo con ToJyutping y la conversion de alfabetos con OpenCC. El modelo acepta parametros de sintesis: velocidad (multiplicador), rango de tono (multiplicador) y tono en semitonos.

## Capacidades

- Sintesis de voz en cantonés a partir de texto en caracteres chinos tradicionales o simplificados.
- Generacion de audio WAV mono a 24 kHz.
- Control de velocidad de habla mediante multiplicador.
- Control de rango de tono mediante multiplicador y de tono en semitonos.
- Ejecucion mediante ONNX Runtime en Python.
- No se documentan capacidades de razonamiento, generacion de texto, tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Integracion en aplicaciones de lectura de texto en cantonés: el modelo convierte frases cortas a WAV de 24 kHz mediante `synth.py`, con un peso inferior a 1 MB que permite incluirlo en distribuciones ligeras.
- Sistemas embebidos o dispositivos con almacenamiento limitado: al ocupar 986.120 bytes el fichero ONNX, cabe en firmware o contenedores donde un modelo de 9 MB seria inviable, siempre que se disponga de Python y ONNX Runtime.
- Avisos y anuncios automatizados en cantonés: la API de sintesis admite velocidad y tono ajustables, lo que permite adaptar el habla a locuciones de megafonia o interfaces de voz.
- Pruebas de concepto de TTS cantonés en entornos de desarrollo: el modelo original de 9 MB actua como referencia y esta variante de 1 MB permite validar pipelines sin consumir cuota de almacenamiento.
- Generacion de locuciones para contenido educativo en cantonés: frases con caracteres tradicionales o simplificados se sintetizan de forma reproducible, con checksums y validacion documentados en `validation.json`.
- Investigacion comparativa sobre compresion de modelos TTS: la reduccion del 89,4 % respecto al original y la diferencia media de duracion del 3,45 % en diez frases de demostracion sirven como punto de partida para medir el impacto de la compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de validacion internas:

| Metrica | Resultado |
|---|---|
| Prompts de validacion con audio finito y no silencioso | 60 de 60 |
| Diferencia media absoluta de duracion (10 frases de demostracion) | 3,45 % |
| Reduccion de tamano respecto al modelo de 9 MB | 89,4 % |
| Prompts de ajuste | 740 |
| Checkpoint del decodificador | 600 |

La propia model card advierte de que estas pruebas no miden precision tonal, inteligibilidad ni naturalidad.

## Requisitos de hardware

- VRAM estimada: no disponible; el peso ONNX es de 986.120 bytes, por lo que la huella de memoria del modelo es minima y el consumo dominante sera el del runtime de Python y ONNX Runtime.
- GPU recomendadas: no disponible. No se especifican GPU concretas ni requisitos de aceleracion.
- Ejecucion en GPU de consumo: no disponible; por el tamano del fichero no se espera que sea un requisito.
- Opciones de despliegue: ONNX Runtime en Python, con las dependencias de `requirements.txt` e instrucciones de `python -m pip install -r requirements.txt`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yeeling Cantonese 1MB v0.1 | 986.120 bytes (ONNX) | Cantonés (`yue`) | No disponible | Apache-2.0 | Hugging Face, `Suarify/kuih-tts-yeeling-cantonese-1mb-v0.1` |
| Yeeling Cantonese 9 MB v0.1 | 9.270.946 bytes | Cantonés (`yue`) | No disponible | Apache-2.0 segun el modelo actual; el original se cita como CC BY 4.0 | Hugging Face, `Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1` |
| OmniVoice (`k2-fsa/OmniVoice`) | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible | Usado como teacher en el pipeline original |
| SenseVoiceSmall (FunAudioLLM) | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible | Usado como modelo de comprobacion |

## Limitaciones y advertencias

- Solo admite cantonés; no se documenta soporte de otras lenguas ni de mezcla de idiomas.
- Las pruebas de validacion no miden precision tonal, inteligibilidad ni naturalidad, por lo que la calidad perceptual no esta acreditada.
- El entrenamiento se detuvo de forma temprana tras un bloque de telemetria local, lo que puede afectar a la convergencia del ajuste.
- El modelo se ajusto sobre 740 prompts y un checkpoint concreto (600) del decodificador; se desconoce su generalizacion fuera del corpus de entrenamiento.
- Riesgo de alucinacion entendida como errores de pronunciacion o prosodia no evaluados; no hay datos sobre sesgos linguisticos.
- El peso ONNX es inferior a 1 MB, pero el entorno de ejecucion (Python, ONNX Runtime y dependencias de pronunciacion) requiere espacio adicional.
- La licencia Apache-2.0 se aplica con la salvedad de las licencias upstream declaradas en la model card (por ejemplo, CC BY 4.0 en fuentes de cantonés), cuyos terminos completos estan en `LICENSE` y `NOTICE` del repositorio `suarify/kuih-tts`.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-1mb-v0.1
- Modelo original Yeeling Cantonese 9 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- OmniVoice (`k2-fsa/OmniVoice`): https://huggingface.co/k2-fsa/OmniVoice
- Corpus de entrenamiento: https://huggingface.co/datasets/leeduckgo/cantonese-life-scenarios-corpus
- Muestras de audio: `samples/Yeeling_Cantonese_1MB.wav` y `samples/Yeeling_Cantonese_AB.wav` dentro del repositorio del modelo
- Validacion: `validation.json` dentro del repositorio del modelo
- Fichero ONNX: `kuih-tts-yeeling-cantonese-1mb-v0.1.onnx` dentro del repositorio del modelo
