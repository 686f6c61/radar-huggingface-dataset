# Suarify/kecil-tts-firdaus-v0.1

## Resumen

Kecil-TTS Firdaus v0.1 es un modelo de síntesis de voz (text-to-speech) en bahasa melayu (malayo de Malasia) con voz masculina, desarrollado por Suarify. Se distribuye como un único archivo ONNX cuantizado a int8 de 8,47 MB y 7,9 millones de parámetros, pensado para ejecutarse íntegramente en el navegador mediante transformers.js (WebGPU o WASM) o en un solo hilo de CPU en Python, sin llamadas a servidor y sin coste de API.

El modelo es un estudiante pequeño destilado de voz sintética: parte de los pesos de Yati v0.5 (otra voz del mismo autor) y aplica la receta denominada Path-B, que convierte 1.281 clips de Yati con ChatterboxVC hacia la referencia `am_fenrir`, normaliza sonoridad y reentrena la parte de texto, el decodificador y una etapa adversarial corta. El identificador interno de entrenamiento es `fenrir`.

Es relevante por su extrema ligereza y su despliegue totalmente offline, pero también por su honestidad editorial: el propio autor advierte de que es una versión temprana y tosca, con calidad robótica medida (UTMOS medio de 1,843) y sin métrica CER publicada. Es, por tanto, una pieza útil para experimentación con TTS en el navegador y para casos donde el tamaño y la privacidad pesan más que la naturalidad de la voz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS destilado, base Paradee-8M v1.3; pesos en ONNX) |
| Parámetros totales | 7,9 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (archivo `onnx/model_quantized.onnx`) |
| Idiomas soportados | bahasa melayu (Malasia), código `ms` |
| Licencia | CC BY 4.0 (pesos y código); léxicos `lexicon_e.json` derivados de Wiktionary bajo CC BY-SA 4.0 |
| Formato de pesos | ONNX (un único archivo de 8,47 MB); distribución Python vía wheel `kecil_tts-0.1.0-py3-none-any.whl` |

Otros datos técnicos: salida de audio a 24 kHz mono; entradas `input_ids` (int64, forma `[1,T]`) y `speed` (float32, forma `[1]`); 0 operaciones en float64; parcheado para WebGPU.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que deriva de Paradee-8M v1.3 (Sahil Mahendrakar) y de los pesos de Yati v0.5, y de que el modelo es un estudiante pequeño destilado de voz sintética. La receta Path-B consiste en convertir 1.281 clips de Yati con ChatterboxVC a la referencia `am_fenrir`, normalizar la sonoridad y reentrenar la parte de texto, el decodificador y una etapa adversarial corta partiendo de los pesos de Yati v0.5. El checkpoint final usado es el adversarial, porque un checkpoint sin GAN obtuvo una puntuación aún menor (UTMOS 1,27).

Los datos de entrenamiento son exclusivamente voz sintética: frases en malayo procedentes de Tatoeba, Wikipedia en malayo y plantillas propias, usadas solo como prompts de texto, leídas por Chatterbox Multilingual (Resemble AI, MIT) con una voz de referencia sintética de Kokoro y, en algunas voces, convertidas a una segunda voz sintética con conversión de voz de Chatterbox. No se usaron grabaciones de personas reales. El módulo de marca de agua Perth de Resemble AI se desactivó en el entorno de generación, por lo que el audio de entrenamiento puede no llevar marca de agua. No se especifican el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz a partir de texto en bahasa melayu (Malasia) con voz masculina.
- Salida de audio a 24 kHz mono.
- Control de velocidad mediante la entrada `speed` (float32).
- Ejecución en navegador con transformers.js, tanto en WebGPU como en WASM.
- Ejecución en Python en un solo hilo de CPU con onnxruntime.
- Funcionamiento totalmente offline: no requiere servidor ni API, y los datos no salen del dispositivo.
- Huella mínima: un único archivo ONNX de 8,47 MB.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz en aplicaciones web offline: el modelo se carga con transformers.js en una pestaña del navegador y genera audio en el propio dispositivo, lo que resulta adecuado para aplicaciones de accesibilidad o lectura de contenido sin enviar texto a un servidor.
- Privacidad en el procesamiento de texto: al no requerir API ni conexión, encaja en escenarios donde el texto a sintetizar es sensible y no debe salir del dispositivo, como herramientas internas de empresas.
- Prototipado rápido de interfaces de voz en malayo: con 8,47 MB y una instalación vía wheel de Python, permite integrar TTS en demos y pruebas de concepto con coste de infraestructura prácticamente nulo.
- Sistemas embebidos y de bajos recursos: un único archivo ONNX de menos de 10 MB y ejecución en un hilo de CPU lo hacen viable en dispositivos con poca memoria o sin GPU.
- Educación y aprendizaje de malayo: puede generar pronunciaciones de frases para materiales didácticos, siempre que se advierta de que la voz es sintética y de calidad limitada.
- Pruebas de pipelines de audio y evaluación de TTS: sirve como referencia ligera para comparar latencia, consumo y calidad frente a otros modelos en entornos de investigación.
- Generación de avisos o mensajes cortos predecibles: para anuncios de sistema o mensajes de plantilla donde la naturalidad no es crítica y prima el tamaño reducido.

## Benchmarks y rendimiento

Los únicos datos publicados son de calidad de voz (UTMOS) y de salud de F0, no de benchmarks de texto:

| Modelo | UTMOS medio / p10 |
|---|---|
| Chatterbox teacher (techo) | 3,553 / 3,162 |
| Yati v0.5 | 2,275 / 1,793 |
| Nicole v0.1 | 2,180 / 1,765 |
| Firdaus v0.1 (este modelo) | 1,843 / 1,465 |
| Michael v0.3.1 | 1,813 / 1,445 |

En filas retenidas, la salud de F0 presenta un 33 % de caída de sonoridad (voiced dropout), un 36 % de error V/UV y una ratio de span 10-90 de 2,35, frente al 18 %, 28 % y 3,35 de Yati. La cabeza log-F0 se recentró correctamente al rango de tono masculino (~122 Hz frente a ~200 Hz de Yati), lo que indica que es comportamiento genuino del modelo y no un fallo de configuración. No se publica todavía ninguna cifra de CER para esta voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo pesa 8,47 MB en int8, por lo que la huella de memoria es mínima.
- GPU recomendadas: no se especifican modelos concretos; el modelo está parcheado para WebGPU y puede ejecutarse en el navegador con aceleración por GPU.
- CPU: funciona en un solo hilo de CPU en Python con onnxruntime, sin GPU.
- Cabe en cualquier GPU de consumo y en dispositivos con recursos muy limitados; no requiere una GPU dedicada.
- Opciones de despliegue: transformers.js (WebGPU o WASM) en navegador; onnxruntime en Python con el paquete `kecil_tts`; distribución vía Hugging Face Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (UTMOS medio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Firdaus v0.1 (este modelo) | 7,9 M | no disponible | 1,843 | CC BY 4.0 | ONNX, transformers.js, Python |
| Yati v0.5 | no disponible | no disponible | 2,275 | no disponible en la información | mismo ecosistema Suarify |
| Nicole v0.1 | no disponible | no disponible | 2,180 | no disponible en la información | mismo ecosistema Suarify |
| Michael v0.3.1 | no disponible | no disponible | 1,813 | no disponible en la información | mismo ecosistema Suarify |

La comparación se limita a las voces del mismo autor recogidas en la model card; no se dispone de datos de parámetros, contexto ni licencia de las alternativas. Firdaus queda por debajo de Yati y Nicole en UTMOS y ligeramente por encima de Michael.

## Limitaciones y advertencias

- Calidad robótica reconocida por el propio autor: la prueba de escucha interna describe la voz como robótica, y el UTMOS medio (1,843) es inferior al de las otras voces del ecosistema.
- Salud de F0 deficiente: 33 % de caída de sonoridad, 36 % de error V/UV y ratio de span 10-90 de 2,35 en filas retenidas.
- Sin cifra de CER publicada, por lo que no hay una medida objetiva de inteligibilidad.
- Riesgo de alucinación o de pronunciación incorrecta no cuantificado; al ser un modelo de voz, el riesgo se traduce en audio mal pronunciado o ininteligible.
- Cobertura limitada a un único idioma (malayo de Malasia) y a una única voz masculina.
- El audio de entrenamiento es sintético y el módulo de marca de agua Perth se desactivó en la generación, por lo que la salida puede no llevar marca de agua; el autor pide declarar explícitamente que la voz es sintética.
- Licencia CC BY 4.0 para pesos y código, con obligación de atribución; los léxicos `lexicon_e.json` derivan de Wiktionary y están bajo CC BY-SA 4.0, lo que impone condiciones de compartir igual sobre esos archivos.
- Es una versión temprana (v0.1) publicada a petición explícita del autor pese a la calidad; no se recomienda para producción donde se exija naturalidad.
- No se documentan sesgos demográficos ni de otro tipo más allá de la limitación de idioma y voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-firdaus-v0.1
- Modelo base: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Voz Yati v0.5 (receta Path-B): https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0
- Wheel de Python: https://huggingface.co/Suarify/kecil-tts-firdaus-v0.1/resolve/main/dist/kecil_tts-0.1.0-py3-none-any.whl
- Archivo ONNX: `onnx/model_quantized.onnx` dentro del repositorio del modelo
- Créditos y licencias: archivo `NOTICE` del repositorio
- Dependencias citadas en la model card: Chatterbox Multilingual (Resemble AI), Kokoro-82M (hexgrad), misaki, WikiPron, g2p-id, Tatoeba y Wikipedia en malayo (sin URL directa disponible en la información proporcionada)
