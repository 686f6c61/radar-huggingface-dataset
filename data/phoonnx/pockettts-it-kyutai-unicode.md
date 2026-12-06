# Phoonnx/pockettts-it-kyutai-unicode

## Resumen

pockettts-it-kyutai-unicode es un modelo de síntesis de voz (text-to-speech) en italiano, desarrollado originalmente por Kyutai dentro de su familia Pocket TTS y empaquetado en formato ONNX por Phoonnx para su uso con la librería `phoonnx`. El modelo convierte texto en audio a partir de los puntos de código Unicode del texto de entrada, sin un fonemizador específico del idioma, y está pensado para inferencia ligera en CPU.

El empaquetado incluye cinco grafos ONNX (modelo de flujo principal, acondicionador de texto, flujo, decodificador Mimi y codificador Mimi) en dos precisiones: fp32 (439,5 MB) e int8 (165,1 MB). Según la model card, el factor de tiempo real medido en un AMD Ryzen 5 7600 con 4 hilos es de 0,310 en fp32 y 0,196 en int8, lo que lo sitúa por debajo del tiempo real en CPU de consumo.

Su relevancia práctica está en ofrecer TTS italiano de bajo coste computacional integrable en asistentes de voz como OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, con 26 voces disponibles bajo licencia CC BY 4.0. No es un modelo de propósito general ni compite en calidad con sistemas TTS neuronales de gran escala: su valor es el tamaño reducido y la facilidad de despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (modelo de flujo con decodificador y codificador Mimi) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 e int8 (grafos ONNX precompilados) |
| Idiomas soportados | italiano (`it`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`flow_lm_main`, `text_conditioner`, `flow_lm_flow`, `mimi_decoder`, `mimi_encoder`) |
| Tamano del repositorio | 0,8 GB |
| Entrada de texto | puntos de código Unicode del texto |
| Factor de tiempo real (fp32) | 0,310 (mediana de 3 ejecuciones) |
| Factor de tiempo real (int8) | 0,196 (mediana de 3 ejecuciones) |
| Memoria pico (fp32) | 915 MiB |
| Memoria pico (int8) | 640 MiB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pocket TTS de Kyutai, compuesta por un modelo de flujo principal (`flow_lm_main`), un acondicionador de texto (`text_conditioner`), un módulo de flujo (`flow_lm_flow`), el decodificador Mimi (`mimi_decoder`) y el codificador Mimi (`mimi_encoder`). La conversión a ONNX procede de `KevinAHM/pocket-tts-onnx/onnx/italian`, y el modelo upstream es `kyutai/pocket-tts/languages/italian`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco detalla innovaciones de decodificación más allá del propio pipeline de flujo con códecs Mimi. El front-end de texto no usa un fonemizador dependiente del idioma: `phoonnx` delega en `scriptconv` con `UnicodeCodepointPhonemizer`, que normaliza el texto y lo convierte en puntos de código Unicode como entrada del modelo.

## Capacidades

- Síntesis de voz a partir de texto en italiano, con salida en formato WAV.
- Generación de audio con 26 voces distintas identificadas por nombre (`alba`, `anna`, `azelma`, `bill_boerst`, `caro_davy`, `charles`, `cosette`, `eponine`, `estelle`, `eve`, `fantine`, `george`, `giovanni`, `jane`, `javert`, `jean`, `juergen`, `lola`, `marius`, `mary`, `michael`, `paul`, `peter_yearsley`, `rafael`, `stuart_bell`, `vera`).
- Inferencia en CPU con memoria pico contenida (640 MiB en int8, 915 MiB en fp32).
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No es multilingüe: únicamente italiano.

## Casos de uso

- Asistentes de voz domésticos en OVOS: el modelo se integra como módulo TTS en `mycroft.conf` y permite que un asistente local responda en italiano sin depender de servicios en la nube, gracias a su memoria pico de 640 MiB en int8.
- Lectura de notificaciones y avisos en aplicaciones de escritorio: con un factor de tiempo real de 0,196 en int8, puede sintetizar frases cortas en menos tiempo del que dura el audio, lo que permite generar avisos bajo demanda en un hilo de fondo.
- Audiolibros o podcasts de bajo coste: el modelo puede generar narración continua por fragmentos con una de las 26 voces disponibles, aunque conviene verificar la consistencia prosódica entre fragmentos.
- Sistemas de accesibilidad para personas con discapacidad visual: lectura de texto en pantalla en italiano con un consumo de memoria que cabe en equipos de gama baja.
- Prototipado de interfaces conversacionales en italiano: permite validar flujos de diálogo con voz real antes de invertir en un TTS comercial de mayor calidad.
- Pruebas automatizadas de pipelines de audio: sirve para generar corpus sintéticos de audio en italiano en CI, dado que el modelo es pequeño y determinista en su configuración fp32.
- Dispositivos embebidos o Raspberry Pi: el factor de tiempo real inferior a 1 en CPU de escritorio sugiere viabilidad en hardware modesto, aunque no se han publicado mediciones en ARM.

## Benchmarks y rendimiento

| Metrica | fp32 | int8 |
|---|---|---|
| Tamano de ficheros | 439,5 MB | 165,1 MB |
| Memoria pico | 915 MiB | 640 MiB |
| Factor de tiempo real | 0,310 | 0,196 |
| Word error rate (reconocedor) | 0,077 y 0,083 (dos ejecuciones) | 0,074 |
| Chequeo de 30 frases | pasa | falla (frase 9 a 1,72x la longitud fp32; rango permitido 0,80–1,25) |

Mediciones realizadas en un AMD Ryzen 5 7600 con 4 hilos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM/RAM estimada: 915 MiB en fp32 y 640 MiB en int8 de memoria pico residente.
- GPU recomendadas: no se han publicado mediciones en GPU; el modelo está empaquetado para inferencia ONNX en CPU.
- Cabe en cualquier GPU de consumo moderna por memoria, pero no hay datos de rendimiento en GPU.
- Despliegue mediante `phoonnx` (Python) o el plugin `ovos-tts-plugin-phoonnx` para OVOS.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que son entornos orientados a modelos de lenguaje, no a TTS.
- Latencia: factor de tiempo real de 0,310 (fp32) y 0,196 (int8) en CPU AMD Ryzen 5 7600 con 4 hilos; el throughput no se detalla más allá de esta métrica.

## Comparativa con modelos similares

| Modelo | Idioma | Tamano | Memoria pico | Licencia | Formato |
|---|---|---|---|---|---|
| pockettts-it-kyutai-unicode (int8) | Italiano | 165,1 MB | 640 MiB | CC BY 4.0 | ONNX |
| pockettts-it-kyutai-unicode (fp32) | Italiano | 439,5 MB | 915 MiB | CC BY 4.0 | ONNX |
| Otras variantes Pocket TTS de la colección Phoonnx | Según variante | no disponible | no disponible | CC BY 4.0 | ONNX |

No se dispone de datos de benchmarks comparativos con otros sistemas TTS (Piper, Coqui TTS, Kokoro, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta italiano; no es un modelo multilingüe.
- La variante int8 falla el chequeo de las 30 frases de referencia: la frase 9 se sintetiza a 1,72 veces la longitud de la versión fp32, fuera del rango permitido (0,80–1,25). Para producción con control de duración, usar fp32.
- El word error rate medido con un reconocedor es de 0,074 en int8 y de 0,077–0,083 en fp32, lo que indica cierta pérdida de inteligibilidad en ambos casos.
- No hay información publicada sobre sesgos de voz, prosodia o cobertura de dominios.
- Riesgo de alucinación acústica no caracterizado en la model card.
- La licencia CC BY 4.0 permite uso comercial con atribución; es necesario citar al autor original (Kyutai) y respetar los términos.
- No se documentan limitaciones de longitud de texto de entrada; el modelo se ha validado con frases cortas (30 frases de chequeo).
- El front-end Unicode no aplica normalización fonética dependiente del idioma, lo que puede afectar a la pronunciación de siglas, números o préstamos.
- El repositorio tiene 107 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Phoonnx/pockettts-it-kyutai-unicode)
- [Upstream Kyutai Pocket TTS italiano](https://huggingface.co/kyutai/pocket-tts/tree/main/languages/italian)
- [Conversión ONNX de KevinAHM](https://huggingface.co/KevinAHM/pocket-tts-onnx/tree/main/onnx/italian)
- [Colección Pocket TTS de Phoonnx](https://huggingface.co/collections/Phoonnx/pocket-tts-6af8ea95fad812f585a5cb91)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
