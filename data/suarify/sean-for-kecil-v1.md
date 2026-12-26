# Suarify/sean-for-kecil-v1

## Resumen

sean-for-kecil-v1 es un modelo de síntesis de voz (text-to-speech) de un solo hablante para bahasa Melayu de Malasia, publicado por Suarify en formato ONNX. Forma parte del proyecto kecil-tts y está pensado para generar voz personalizada en malayo a partir de texto, con conversión de grafemas a fonemas (G2P) específica para malayo, normalizador de texto y lexicones incluidos en el propio repositorio.

El modelo se distribuye como pesos ONNX en dos variantes: fp32 sin cuantizar (34,8 MB) como opción recomendada, e int8 (8,49 MB) como alternativa de menor tamaño. Genera audio mono a 24 kHz y se ejecuta con `onnxruntime` y `numpy`, lo que permite despliegue en CPU sin infraestructura GPU.

Es relevante porque cubre un nicho poco servido —TTS en malayo de Malasia con voz concreta y licencia restrictiva— con evaluación publicada sobre un conjunto held-out de 60 filas, aunque el propio autor la califica como material de release candidate y no reivindica calidad universal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX de síntesis de voz; arquitectura interna no detallada en la ficha) |
| Parametros totales | no disponible (peso fp32 de 34,8 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (text-to-speech, sin ventana de contexto) |
| Tipos de cuantizacion | fp32 (model.onnx) e int8 (model_int8.onnx) |
| Idiomas soportados | malayo (ms); explícitamente no es Singlish ni Manglish |
| Licencia | other |
| Formato de pesos | ONNX |
| Frecuencia de salida | 24 kHz mono WAV |
| Libreria de inferencia | ONNX Runtime (Python, `onnxruntime` + `numpy`) |
| Tamano del repo | 0,0 GB reportado en Hugging Face |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que se ejecuta en ONNX y que el pipeline incluye un módulo `kecil_tts/` con G2P malayo, normalizador, lexicones e inferencia ONNX. No se especifican datos de entrenamiento, número de tokens, composición del dataset, ni si hubo alineamiento tipo RLHF/DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

Sí se documenta un proceso de evaluación held-out mediante el sistema STT Scicom Tiny Malaysian (Transducer y CTC, sin Whisper) sobre 60 filas. El resultado principal del modelo publicado (noVC raw fp32) es de 0,0583 CER y 0,1426 WER en el Transducer, y 0,0728 CER / 0,1864 WER en CTC. El autor aclara que la variante publicada es "noVC raw fp32" y que no se reclama una aceptación de calidad universal.

## Capacidades

- Generación de voz sintética en malayo de Malasia para un único hablante (voz personalizada "sean").
- Conversión text-to-speech end-to-end con G2P y normalizador de texto en malayo incluidos en `kecil_tts/`.
- Salida de audio a 24 kHz mono en formato WAV.
- Ejecución vía ONNX Runtime, apta para CPU y para entornos con restricciones de recursos.
- Variante int8 disponible para reducir el peso del modelo a 8,49 MB.
- Script mínimo de inferencia (`infer.py`) que permite generar un WAV a partir de una frase en la línea de comandos.
- No disponible: tool calling, modo agente, razonamiento multi-paso, visión, audio de entrada, capacidades multilingües más allá del malayo.

## Casos de uso

- Locución de contenido en malayo en proyectos de código abierto: el modelo puede generar narraciones para vídeos, tutoriales o audiolibros breves en bahasa Melayu usando la voz personalizada "sean", ejecutando la inferencia con `onnxruntime` sobre CPU.
- Asistentes de voz locales para aplicaciones en malayo: al pesar 34,8 MB en fp32 y 8,49 MB en int8, se integra en dispositivos con recursos limitados para leer respuestas del sistema en tiempo real.
- Prototipado de interfaces con TTS en malayo: útil para desarrolladores que quieren añadir voz a un chatbot o formulario sin depender de servicios en la nube, como primer paso antes de adoptar un servicio comercial.
- Generación de avisos y anuncios cortos: frases como el ejemplo de la ficha ("Saya pernah makan nasi lemak.") se sintetizan en WAV a 24 kHz para avisos en aplicaciones de mensajería o sistemas de megafonía interna.
- Investigación en TTS para lenguas de Malasia: el repositorio incluye G2P, lexicones y un conjunto de evaluación held-out con CER/WER medidos frente a un STT transducer y CTC, lo que sirve como línea base reproducible.
- Integración en cadenas de audio offline: al no requerir GPU ni librerías pesadas (solo `onnxruntime` y `numpy`), se puede empaquetar en contenedores pequeños o scripts de procesamiento por lotes.
- Evaluación de cuantización: la pareja fp32/int8 permite medir el compromiso tamaño-calidad en una aplicación concreta antes de fijar la variante de producción.

## Benchmarks y rendimiento

Evaluación held-out con el sistema Scicom Tiny Malaysian STT (Transducer y CTC, sin Whisper), 60 filas:

| Metrica | Variante | CER | WER |
|---|---|---|---|
| Transducer E2E | noVC raw fp32 | 0,0583 | 0,1426 |
| CTC E2E | noVC raw fp32 | 0,0728 | 0,1864 |

No se han publicado resultados de benchmarks en la informacion disponible para la variante int8 ni comparativos con otros modelos TTS.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es ONNX y no requiere GPU. En fp32 ocupa 34,8 MB de disco y en int8 8,49 MB.
- GPU recomendadas: no disponibles; la ficha no documenta inferencia en GPU ni requisitos específicos.
- Cabe en cualquier GPU consumer (e incluso en CPU) por el tamaño reducido del peso, aunque no se ha publicado un análisis de aceleración por hardware.
- Opciones de despliegue: ONNX Runtime en Python (`pip install onnxruntime numpy` + `python infer.py "..." -o out.wav`), y los artefactos `model.onnx` / `model_int8.onnx` pueden integrarse en cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles. La ficha no ofrece mediciones de velocidad de generación.

## Comparativa con modelos similares

No se han documentado en la información disponible modelos comparables de TTS en malayo ni datos de otros sistemas con los que contrastar parámetros, contexto, rendimiento o licencia. La única referencia de evaluación es el STT Scicom Tiny Malaysian usado como evaluador, no como modelo alternativo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sean-for-kecil-v1 | no disponible (34,8 MB fp32 / 8,49 MB int8) | no aplica | CER 0,0583 / WER 0,1426 (Transducer) | other | ONNX en Hugging Face |
| Alternativas TTS en malayo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor indica que el modelo no maneja bien números, fechas, nombres, términos raros ni cambios de código (code-switching).
- Se documentan artefactos leves de final de palabra, sonido "aguado" y cierta cualidad robótica.
- No es un modelo Singlish ni Manglish; solo se contempla malayo de Malasia.
- El propio autor lo describe como material de release candidate y no reclama aceptación de calidad universal.
- Licencia "other": las condiciones concretas no están detalladas en la información disponible y hay que consultar el repositorio; el autor restringe el uso a aplicaciones de voz legítimas y prohíbe suplantación o fraude.
- Riesgo de sesgos y de alucinación: no disponible (no se ha documentado un análisis de sesgos ni comportamiento fuera del dominio).
- En el momento de la ficha el modelo tiene 0 descargas y 0 likes, lo que reduce la evidencia pública sobre robustez en producción.
- El tamaño del repo aparece como 0,0 GB en Hugging Face, dato que debe verificarse contra `manifest.json`.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/sean-for-kecil-v1
- Space de demostración: https://huggingface.co/spaces/Suarify/sean-for-kecil
- Repositorio GitHub: https://github.com/dragonjump/sean-for-kecil
- Página del proyecto: https://dragonjump.github.io/sean-for-kecil/
